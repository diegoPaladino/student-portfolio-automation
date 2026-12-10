"""One private, versioned scene pipeline for Studio, web, coverage and raster PDF."""
import copy
import hashlib
import io
import json
import os
import shutil
import threading
import uuid
from collections import OrderedDict
from datetime import datetime, timezone
from pathlib import Path
from PIL import Image, ImageOps
from src import core, pedagogy, settings
from src.experience_auth import AccessStore
from src.rendering.preview import region_layers, resolve_region_text, layout_template, is_cover_name
from src.rendering import typography, contrast
from src.rendering.smart_layout import generate, overlaps
from src.template_editor import model, backgrounds

_encoded_assets=OrderedDict()
_published_assets={}
_asset_lock=threading.Lock()
_engine_files=[Path(__file__),*(Path(__file__).parent/'rendering'/name for name in ('preview.py','typography.py','contrast.py','pdf.py','smart_layout.py')),
               *(settings.ROOT/'web/fonts').glob('*.ttf'),*(settings.ROOT/'web/art').glob('*.webp')]
ENGINE_SIGNATURE=hashlib.sha256(b''.join(p.read_bytes() for p in sorted(_engine_files) if p.is_file())).hexdigest()


def check_export_space(folder, needed):
    reserve=int(os.environ.get('PORTFOLIO_STORAGE_RESERVE_BYTES',2*1024**3))
    if reserve<0 or shutil.disk_usage(folder).free-needed<reserve:
        raise OSError('Reserva operacional insuficiente para exportação privada.')


def output_root():
    return Path(os.environ.get('PORTFOLIO_PRIVATE_OUTPUT',settings.ROOT/'private_output')).resolve()


def atomic_json(path, data):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    with temporary.open('x',encoding='utf-8') as stream:
        json.dump(data,stream,ensure_ascii=False,indent=2)
        stream.flush();os.fsync(stream.fileno())
    os.replace(temporary,path)


def select_templates(regenerate_projects=()):
    """Never save generated layouts over the teacher's persisted templates."""
    selected={}
    for identifier in model.list_templates():
        template=model.load_template(identifier)
        pid=template['project_id']
        if pid not in selected or (template['version'],template['id'])>(selected[pid]['version'],selected[pid]['id']):
            selected[pid]=template
    projects=core.rows('SELECT id,title FROM projects ORDER BY id')
    arts=backgrounds.discover({p['id'] for p in projects})
    for project in projects:
        pid=project['id']
        if pid in selected: continue
        art=next((p for module,version,p in arts if module==pid),None)
        if art:
            draft=model.new_template(backgrounds.import_named(art),pid,project['title'])
            draft['module_order']=pid
            selected[pid]=draft
    notes={}
    for pid,template in list(selected.items()):
        if pid in regenerate_projects:
            template=copy.deepcopy(template)
            template['regions']=[]
            template['derived_layout_regenerated']=True
            template['derived_contrast_aware']=True
            selected[pid]=template
        required={r['id'] for r in core.rows('SELECT id FROM requirements WHERE project_id=?',(pid,))}
        present={model.resolve_requirement(r['source']['requirement_id'])['id'] for r in template['regions'] if r['type']=='photo'}
        if not template['regions'] or not required.issubset(present):
            selected[pid],notes[pid]=generate(template,template.get('protected_regions',[]),contrast_aware=pid in regenerate_projects)
            selected[pid]['layout_notices']=notes[pid]
    return selected,notes


def evidence_for(student_id, requirement_id):
    rows=core.rows('''SELECT e.state,p.path FROM evidence e JOIN photos p ON p.id=e.photo_id
                     WHERE e.student_id=? AND e.requirement_id=?''',(student_id,requirement_id))
    if not rows: return 'inexistente',None
    row=rows[0]
    if row['state']!='Aprovada': return row['state'],None
    try:
        path=core.photo_path(row['path'])
        with Image.open(path) as image: image.verify()
        return 'Aprovada',path
    except FileNotFoundError:
        return 'arquivo indisponível',None
    except (OSError,ValueError,SyntaxError):
        return 'erro de carregamento',None


def adapt(template, student_id):
    """Omit missing evidence and unsupported individual assertions; no substitute photos."""
    draft=copy.deepcopy(template)
    requirements=core.rows('SELECT id,required FROM requirements WHERE project_id=? ORDER BY id',(draft['project_id'],))
    states={r['id']:evidence_for(student_id,r['id']) for r in requirements}
    available={rid for rid,(state,path) in states.items() if path is not None}
    photos=[r for r in draft['regions'] if r['type']=='photo']
    removed=[]
    retained=[]
    for region in draft['regions']:
        source=region['source'];field_id=source.get('field_id','')
        omit=False
        if region['type']=='photo':
            omit=model.resolve_requirement(source['requirement_id'])['id'] not in available
        elif '.caption_' in field_id:
            number=field_id.rsplit('_',1)[-1]
            omit=f"{draft['project_id']:02d}-{number}" not in available
        elif source.get('kind')=='pedagogical':
            field=pedagogy.load_catalog()['fields'][field_id]
            individual=pedagogy.current_edit(field_id,student_id)
            explicit=bool(individual and individual['text'] is not None)
            unsupported=(field.get('personalization') or field_id.endswith('.individual_call') or draft['project_id']==11)
            omit=bool(unsupported and len(available)<len(states) and not explicit and region['type'] not in ('title','subtitle','student_name'))
        elif region['type']=='caption' and len(available)<len(states):
            # A free caption has no reliable link to the surviving evidence.
            omit=True
        elif not available and region['type'] in ('caption','highlight','body_text') and source.get('kind')=='literal':
            # A literal has no provenance proving it is an authorized collective assertion.
            omit=True
        (removed if omit else retained).append(region)
    draft['regions']=retained
    present=[r for r in retained if r['type']=='photo']
    if len(present)==1 and len(photos)>1:
        # Recenter inside the existing photographic envelope only if text stays clear.
        x=min(r['x'] for r in photos);right=max(r['x']+r['width'] for r in photos)
        candidate=copy.deepcopy(present[0])
        candidate['width']=min(right-x,present[0]['width']*1.35)
        candidate['x']=x+(right-x-candidate['width'])/2
        if not any(overlaps(candidate,r,0) for r in retained if r is not present[0]):
            present[0].update(candidate)
    return draft,dict(states={rid:state for rid,(state,path) in states.items()},
                      approved=len(available),expected=len(states),omitted_regions=len(removed),
                      required=sum(r['required'] for r in requirements),
                      approved_required=sum(r['required'] for r in requirements if r['id'] in available))


def fit_export_text(template, student_id):
    """Prefer expansion; use measured, bounded font reduction only in derived scenes."""
    draft,metrics,_=layout_template(template,student_id)
    page_height=1080*draft['background']['height']/draft['background']['width']
    adjustments=[]
    for region in draft['regions']:
        if region['type']=='photo': continue
        measure=metrics[region['id']]
        if measure['required_height']<=region['height']*page_height+1 and not measure['horizontal_overflow']: continue
        style=copy.deepcopy(region.get('text_style',{}))
        if is_cover_name(draft,region): style.update(align='center',wrap=True)
        choices=[]
        # Expand height and width first, respecting all other retained regions.
        for width in (region['width'],max(region['width'],.96-region['x'])):
            measured=typography.text_metrics(measure['text'],style,round(width*1080))
            candidate=dict(region,width=width,height=max(region['height'],measured['required_height']/page_height))
            if (not measured['horizontal_overflow'] and candidate['y']+candidate['height']<=.98
                    and not any(overlaps(candidate,other,0) for other in draft['regions'] if other is not region)):
                choices.append(candidate);break
        if choices:
            region.update(choices[0]);region['auto_height']=False
            adjustments.append(dict(region=region['id'],action='expanded'))
            continue
        # Legibility floor in the 1080-pixel canonical coordinate system.
        minimum=20 if is_cover_name(draft,region) else 22
        for size in range(round(style.get('font_size',32))-1,minimum-1,-1):
            fitted=typography.text_metrics(measure['text'],dict(style,font_size=size),round(region['width']*1080))
            if fitted['required_height']<=region['height']*page_height and not fitted['horizontal_overflow']:
                region['text_style']=dict(style,font_size=size);region['auto_height']=False
                adjustments.append(dict(region=region['id'],action='font_fitted',font_size=size));break
    return draft,adjustments


def _asset(folder, image, width=1600, fmt='WEBP'):
    image=image.copy()
    image.thumbnail((width,12000),Image.Resampling.LANCZOS)
    # Re-encoding from pixels strips EXIF, GPS and source filenames.
    key=(image.mode,image.size,fmt,hashlib.sha256(image.tobytes()).digest())
    with _asset_lock:
        content=_encoded_assets.get(key)
        if content is not None: _encoded_assets.move_to_end(key)
    if content is None:
        clean=Image.new(image.mode,image.size);clean.paste(image)
        out=io.BytesIO();clean.save(out,format=fmt,quality=88,**({'method':2} if fmt=='WEBP' else {}))
        content=out.getvalue()
        with _asset_lock:
            _encoded_assets[key]=content
            while len(_encoded_assets)>32: _encoded_assets.popitem(last=False)
    name=hashlib.sha256(content).hexdigest()+'.'+fmt.lower()
    target=folder/name
    if not target.exists():
        check_export_space(folder,len(content)+1024**2)
        previous=_published_assets.get(name)
        if previous and previous.exists() and hashlib.sha256(previous.read_bytes()).hexdigest()==name.split('.')[0]:
            try:os.link(previous,target)
            except OSError:target.write_bytes(content)
        else:target.write_bytes(content)
        _published_assets[name]=target
    return name


def compose_module(template, student_id, folder):
    draft,coverage=adapt(template,student_id)
    student=core.rows('SELECT name FROM students WHERE id=?',(student_id,))[0]
    coverage['decorative_glyphs_replaced']=0
    # Publication-only styling: persisted, manually approved templates stay unchanged.
    for region in draft['regions']:
        if region['type']=='photo':continue
        value=resolve_region_text(draft,region,student_id,student)
        cleaned=value.translate({0x2728:None,0x1f31f:None,0x1f331:None})
        if cleaned!=value:
            region['source']=dict(kind='literal',text=cleaned)
            coverage['decorative_glyphs_replaced']+=len(value)-len(cleaned)
        kind=region['type'];style=region.setdefault('text_style',{})
        style.update(font_family='Fredoka' if kind in ('title','subtitle','student_name') else 'Bree Serif' if kind=='highlight' else 'Nunito',
                     weight='semibold' if kind in ('title','caption','student_name') else 'regular',background='transparent')
    draft,coverage['typography_adjustments']=fit_export_text(draft,student_id)
    resolved,layers,warnings=region_layers(draft,student_id)
    height=round(1080*draft['background']['height']/draft['background']['width'])
    with Image.open(model.background_path(draft['background']['file'])) as source:
        canvas=ImageOps.exif_transpose(source).convert('RGBA').resize((1080,height),Image.Resampling.LANCZOS)
    artwork=canvas.copy()
    content=Image.new('RGBA',canvas.size)
    coverage['contrast']=[]
    text=[];hotspots=[]
    publication_metrics=layout_template(draft,student_id)[1]
    for region in resolved['regions']:
        if region['type']!='photo':
            layer,checks=contrast.render_text(artwork,region,publication_metrics[region['id']],*layers[region['id']].size)
            layers[region['id']]=layer
            coverage['contrast'].append(dict(region=region['id'],lines=checks))
        canvas.alpha_composite(layers[region['id']],(round(region['x']*1080),round(region['y']*height)))
        content.alpha_composite(layers[region['id']],(round(region['x']*1080),round(region['y']*height)))
        if region['type']=='photo':
            rid=model.resolve_requirement(region['source']['requirement_id'])['id']
            state,path=evidence_for(student_id,rid)
            if path is not None:
                with Image.open(path) as source:
                    photo=ImageOps.exif_transpose(source).convert('RGB')
                    name=_asset(folder,photo)
                digest=core.rows('SELECT p.digest FROM evidence e JOIN photos p ON p.id=e.photo_id WHERE e.student_id=? AND e.requirement_id=?',(student_id,rid))[0]['digest']
                hotspots.append(dict(asset=name,requirement_id=rid,evidence_sha256=digest,box={k:region[k] for k in ('x','y','width','height')},
                                     label='Ampliar fotografia aprovada'))
        else:
            value=resolve_region_text(resolved,region,student_id,student)
            if value.strip(): text.append(dict(type=region['type'],text=value,box={k:region[k] for k in ('x','y','width','height')}))
    # Static premium ornament, placed only in a measured empty region.
    decoration=[]
    for x,y in ((.02,.72),(.76,.72),(.02,.40),(.76,.40),(.40,.88)):
        box=dict(x=x,y=y,width=.22,height=.22*1080/height)
        if not any(overlaps(box,r,.02) for r in resolved['regions']):
            art_path=settings.ROOT/'web/art'/('pinwheel.webp' if template['project_id']%2 else 'book.webp')
            if art_path.exists():
                with Image.open(art_path) as im:
                    im=im.convert('RGBA');im.thumbnail((238,238))
                    canvas.alpha_composite(im,(round(x*1080),round(y*height)))
                decoration.append(dict(id='pinwheel' if template['project_id']%2 else 'book',box=box))
            break
    rgb=canvas.convert('RGB')
    title=next((t['text'] for t in text if t['type']=='title'),template['name'])
    scene=dict(project=template['project_id'],title=title,template_version=template['version'],
               asset=_asset(folder,rgb,width=1080),background_asset=_asset(folder,artwork,width=1080),
               content_asset=_asset(folder,content,width=1080),ornaments=decoration,
               width=rgb.width,height=rgb.height,photos=hotspots,text=text)
    return scene,rgb,coverage,warnings


def export_student(student_id, templates, root=None, activate=False):
    root=Path(root or output_root()).resolve()
    root.mkdir(parents=True,exist_ok=True)
    check_export_space(root,32*1024**2)
    student=core.rows('SELECT name FROM students WHERE id=?',(student_id,))
    if not student: raise ValueError('Aluno inexistente.')
    fingerprint=input_fingerprint(student_id,templates)
    mapping_path=settings.DATA/'publication-map.json'
    mapping=json.loads(mapping_path.read_text(encoding='utf-8')) if mapping_path.exists() else {}
    subject=mapping.setdefault(str(student_id),uuid.uuid4().hex)
    atomic_json(mapping_path,mapping)
    release=uuid.uuid4().hex
    folder=root/'releases'/subject/release
    folder.mkdir(parents=True,exist_ok=False)
    scenes=[];pages=[];coverage=[];warnings=[]
    missing=sorted(set(p['id'] for p in core.rows('SELECT id FROM projects'))-set(templates))
    try:
        for pid,template in sorted(templates.items()):
            scene,image,report,notices=compose_module(template,student_id,folder)
            scenes.append(scene);pages.append(image)
            coverage.append(dict(project=pid,**report))
            warnings.extend(dict(project=pid,message=notice) for notice in notices)
        if not pages: raise ValueError('Nenhuma arte ou template disponível.')
        check_export_space(root,sum(page.width*page.height*3 for page in pages)+8*1024**2)
        # One ordinary PDF page per module; no pathological long-page dimensions.
        from src.rendering.pdf import save_pdf
        save_pdf(folder/'portfolio.pdf',pages,scenes)
        manifest=dict(schema_version=1,subject=subject,release=release,name=student[0]['name'],
                      year=2026,modules=scenes,pdf='portfolio.pdf')
        atomic_json(folder/'manifest.json',manifest)
        if input_fingerprint(student_id,templates)!=fingerprint:
            raise ValueError('Dados alterados durante a composição. Gere uma nova versão.')
        files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.iterdir() if p.is_file()}
        layout_notes={pid:t.get('layout_notices',[]) for pid,t in templates.items() if t.get('layout_notices')}
        report=dict(subject=subject,release=release,input_fingerprint=fingerprint,evidence=coverage,missing_modules=missing,warnings=warnings,layout_notes=layout_notes,
                    webp_encoding=dict(quality=88,method=2),
                    visual_complete=len(scenes)==13 and not warnings and not layout_notes and all(s['text'] for s in scenes),
                    human_approved=False,publication_ready=False,files=files,
                    bytes=sum(p.stat().st_size for p in folder.iterdir() if p.is_file()))
        atomic_json(folder/'coverage.json',report)
        # Completion marker is last. Interrupted releases stay inactive and intact.
        atomic_json(folder/'complete.json',dict(files=files))
        if activate: AccessStore(root).activate(subject,release)
        return report
    finally:
        for image in pages: image.close()


def verify_release(root, subject, release):
    folder=Path(root)/'releases'/subject/release
    try:
        marker=json.loads((folder/'complete.json').read_text(encoding='utf-8'))
        return bool(marker['files']) and all(Path(name).name==name and hashlib.sha256((folder/name).read_bytes()).hexdigest()==expected for name,expected in marker['files'].items())
    except (OSError,ValueError,KeyError,TypeError): return False


def export_batch(root=None, resume=None, progress=None, activate=False, regenerate_projects=()):
    root=Path(root or output_root()).resolve()
    run=root/'runs'/(resume+'.json' if resume else uuid.uuid4().hex+'.json')
    if resume and (len(resume)!=32 or any(c not in '0123456789abcdef' for c in resume)): raise ValueError('Execução inválida.')
    state=json.loads(run.read_text(encoding='utf-8')) if resume else dict(started_at=datetime.now(timezone.utc).isoformat(),items={})
    templates,layout_notes=select_templates(regenerate_projects)
    students=core.rows('SELECT id FROM students ORDER BY id')
    for index,student in enumerate(students):
        sid=student['id'];previous=state['items'].get(str(sid),{})
        fingerprint=input_fingerprint(sid,templates)
        if previous.get('status')=='complete' and previous.get('input_fingerprint')==fingerprint and verify_release(root,previous['subject'],previous['release']):
            if progress: progress(index+1,len(students),sid)
            continue
        try:
            report=export_student(sid,templates,root,activate)
            state['items'][str(sid)]=dict(status='complete',**report)
        except (ValueError,OSError) as error:
            # No external exception strings, filenames or personal data in summaries.
            state['items'][str(sid)]=dict(status='failed',error_type=type(error).__name__)
        atomic_json(run,state)
        if progress: progress(index+1,len(students),sid)
    state['layout_notes']=layout_notes
    state['finished_at']=datetime.now(timezone.utc).isoformat()
    atomic_json(run,state)
    return run,state


def input_fingerprint(student_id, templates):
    normalized=copy.deepcopy(templates)
    for template in normalized.values():
        template.pop('id',None)
        for region in template['regions']: region.pop('id',None)
    data=dict(engine_version='5.2',engine_signature=ENGINE_SIGNATURE,templates=normalized,
              student=core.rows('SELECT name FROM students WHERE id=?',(student_id,)),
              evidence=core.rows('SELECT e.requirement_id,e.state,p.path,p.digest FROM evidence e JOIN photos p ON p.id=e.photo_id WHERE e.student_id=? ORDER BY e.requirement_id',(student_id,)),
              framing=core.rows('SELECT * FROM photo_framing WHERE student_id=? ORDER BY requirement_id',(student_id,)),
              source=pedagogy.load_catalog()['source']['sha256'])
    for row in data['evidence']:
        row['available']=core.photo_path(row['path']).is_file()
        if row['available'] and hashlib.sha256(core.photo_path(row['path']).read_bytes()).hexdigest()!=row['digest']:
            raise ValueError('Falha de integridade de fotografia local. Reconcilie antes de exportar.')
    with core.connection() as db:
        if db.execute("SELECT 1 FROM sqlite_master WHERE name='pedagogical_edits'").fetchone():
            data['edits']=[dict(row) for row in db.execute('SELECT id,field_id,text FROM pedagogical_edits WHERE student_id IS NULL OR student_id=? ORDER BY id',(student_id,))]
    return hashlib.sha256(json.dumps(data,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
