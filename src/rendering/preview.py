"""Composição em memória: sem PDF ou exportação de dados reais."""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageChops
from src import core, observability as obs
from src import pedagogy
from src.rendering import typography
from src.template_editor.model import validate_template, background_path, resolve_requirement
import copy


def font(size):
    for name in ('arial.ttf','DejaVuSans.ttf'):
        try: return ImageFont.truetype(name,size)
        except OSError: pass
    return ImageFont.load_default()


def fit_photo(photo,size,fit='contain',focus=(.5,.5),zoom=1):
    photo=ImageOps.exif_transpose(photo).convert('RGBA')
    if zoom>1:
        w,h=photo.size; cw,ch=max(1,round(w/zoom)),max(1,round(h/zoom))
        x,y=round((w-cw)*focus[0]),round((h-ch)*focus[1])
        photo=photo.crop((x,y,x+cw,y+ch))
    if fit=='cover': return ImageOps.fit(photo,size,method=Image.Resampling.LANCZOS,centering=focus)
    contained=ImageOps.contain(photo,size,method=Image.Resampling.LANCZOS)
    canvas=Image.new('RGBA',size,(255,255,255,0))
    canvas.alpha_composite(contained,((size[0]-contained.width)//2,(size[1]-contained.height)//2))
    return canvas


def mask_photo(layer,shape):
    if shape=='rect': return layer
    w,h=layer.size
    mask=Image.new('L',(w*3,h*3),0); draw=ImageDraw.Draw(mask)
    if shape=='circle':
        d=min(w,h)*3; x=(w*3-d)//2; y=(h*3-d)//2
        draw.ellipse((x,y,x+d-1,y+d-1),fill=255)
    else: draw.rounded_rectangle((0,0,w*3-1,h*3-1),radius=max(1,min(w,h)//3),fill=255)
    layer.putalpha(ImageChops.multiply(layer.getchannel('A'),mask.resize((w,h),Image.Resampling.LANCZOS)))
    return layer


def wrap_text(text,draw,face,width):
    lines=[]
    for paragraph in text.split('\n'):
        line=''
        for char in paragraph:
            if line and draw.textlength(line+char,font=face)>width:
                lines.append(line);line=''
            line+=char
        lines.append(line)
    return lines


def is_cover_name(template, region):
    source=region['source']
    return template['project_id']==0 and (source.get('kind')=='student_name' or source.get('field_id')=='GENERAL.student_name')


def _resolve_region_text(template, region, student_id=None, student=None, catalog=None):
    source=region['source'];kind=source.get('kind')
    if is_cover_name(template,region): return student['name'] if student else 'CRIANÇA DEMONSTRATIVA'
    if kind=='pedagogical':
        catalog=catalog or pedagogy.load_catalog()
        field=catalog['fields'][source['field_id']]
        text,_=pedagogy.resolve_text(source['field_id'],student_id,catalog)
        markers=[m['token'] for m in field.get('personalization',[]) if m.get('field')=='student_name']
        return pedagogy.personalize(text,student['name'].split()[0] if student else None,markers)
    if kind=='student_name': return student['name'].split()[0] if student else 'CRIANÇA DEMONSTRATIVA'
    if kind=='project_title':
        return core.rows('SELECT title FROM projects WHERE id=?',(template['project_id'],))[0]['title']
    return source.get('text','')


def resolve_region_text(template, region, student_id=None, student=None, catalog=None):
    text = _resolve_region_text(template, region, student_id, student, catalog)
    return text.upper() if region["type"] in ("title", "subtitle") else text

def layout_template(template, student_id=None):
    """Resolve e mede sem persistir. A pagina permanece fixa e normalizada."""
    validate_template(template)
    draft=copy.deepcopy(template)
    student=None
    if student_id is not None:
        rows=core.rows('SELECT name FROM students WHERE id=?',(student_id,))
        if not rows: raise ValueError('Aluno não encontrado.')
        student=rows[0]
    page_height=1080*template['background']['height']/template['background']['width']
    metrics={};warnings=[]
    catalog=None
    if any(r['source'].get('kind')=='pedagogical' for r in draft['regions']): catalog=pedagogy.load_catalog()
    for r in draft['regions']:
        if r['type']=='photo': continue
        text=resolve_region_text(draft,r,student_id,student,catalog)
        style=r.get('text_style',{})
        if is_cover_name(draft,r):
            # One shared composition rule: center over the entire page, including
            # templates whose original name box followed an offset portrait.
            r.update(x=.05,width=.90)
            # Reserve two readable lines without moving the portrait or artwork.
            limit=min([other['y'] for other in draft['regions']
                       if other is not r and other['y']>r['y']] or [.98])
            r['height']=min(.060,limit-r['y'])
            style=dict(style,font_family='Fredoka',align='center',wrap=True,weight='bold',line_height=1.12)
            r['auto_height']=False
            for size in range(max(56,round(style.get('font_size',40))),27,-1):
                m=typography.text_metrics(text,dict(style,font_size=size),round(r['width']*1080))
                if len(m['lines'])<=2 and not m['horizontal_overflow'] and m['required_height']<=r['height']*page_height: break
            r['text_style']=dict(style,font_size=size)
        else:
            m=typography.text_metrics(text,style,round(r['width']*1080))
        m['text']=text;metrics[r['id']]=m
        required=m['required_height']/page_height
        if r.get('auto_height',True): r['height']=min(max(.001,required),1-r['y'])
        if required>r['height']+1/page_height or m['horizontal_overflow']:
            warnings.append(f"{r['id']}: texto excede a região; conteúdo pode ser cortado no limite da arte ou da altura manual. Reposicione, aumente a largura/altura ou recalcule a altura. Fonte preservada.")
        if not text.strip(): warnings.append(f"{r['id']}: TEXTO AUSENTE — preencha ou associe um campo.")
        if not student and r['source'].get('kind')=='pedagogical' and '______' in text:
            warnings.append(f"{r['id']}: prévia genérica, marcador de nome preservado.")
    for i,a in enumerate(draft['regions']):
        for b in draft['regions'][i+1:]:
            if a['x']<b['x']+b['width'] and b['x']<a['x']+a['width'] and a['y']<b['y']+b['height'] and b['y']<a['y']+a['height']:
                warnings.append(f"{a['id']} / {b['id']}: sobreposição de regiões (permitida; confira a intenção).")
    return draft,metrics,warnings


def region_layers(template,student_id=None):
    """Camadas transparentes canonicas; compartilhadas por SVG e arquivo composto."""
    draft,metrics,warnings=layout_template(template,student_id)
    height=round(1080*template['background']['height']/template['background']['width'])
    if height*1080>20_000_000: raise ValueError('Prévia muito alta. Use uma arte de menor proporção.')
    layers={}
    for r in draft['regions']:
        w=max(1,round(r['width']*1080));h=max(1,round(r['height']*height))
        layer=Image.new('RGBA',(w,h),(0,0,0,0));pen=ImageDraw.Draw(layer)
        if r['type']=='photo':
            evidence=[]
            if student_id is not None:
                requirement=resolve_requirement(r['source']['requirement_id'])['id']
                evidence=core.rows("SELECT p.path FROM evidence e JOIN photos p ON p.id=e.photo_id WHERE e.student_id=? AND e.requirement_id=? AND e.state='Aprovada'",(student_id,requirement))
            if evidence:
                with Image.open(core.photo_path(evidence[0]['path'])) as im:
                    framing=core.rows('SELECT * FROM photo_framing WHERE student_id=? AND requirement_id=?',(student_id,requirement))
                    f=framing[0] if framing else r
                    layer=fit_photo(im,(w,h),r.get('fit','contain'),(f.get('focus_x',.5),f.get('focus_y',.5)),f.get('zoom',1))
            else:
                label='FOTO SINTÉTICA — SEM VALOR DE EVIDÊNCIA' if student_id is None else 'EVIDÊNCIA APROVADA AUSENTE'
                pen.rectangle((0,0,w-1,h-1),fill='#edf2f7',outline='#596b7d',width=2)
                pen.text((5,5),label,font=font(17),fill='#243442')
                warnings.append(f"{r['id']}: {label}")
            layer=mask_photo(layer,r.get('shape','rect'))
        else:
            m=metrics[r['id']];style=r.get('text_style',{})
            if is_cover_name(draft,r): style=dict(style,align='center')
            background=style.get('background','transparent')
            if background!='transparent': pen.rectangle((0,0,w,h),fill=background)
            for i,line in enumerate(m['lines']):
                y=m['padding']+i*m['line_height']
                if y>=h: break
                length=typography.measure(line,None,m['face'],m['spacing'])
                x={'left':m['padding'],'center':(w-length)/2,'right':w-length-m['padding']}[style.get('align','left')]
                typography.draw_spaced(pen,(x,y),line,m['face'],style.get('color','#243442'),m['spacing'])
        layers[r['id']]=layer
    return draft,layers,warnings


@obs.operation
def render_preview(template,student_id=None,width=1080):
    if type(width) is not int or not 200<=width<=1600: raise ValueError('Largura de prévia inválida.')
    draft,layers,warnings=region_layers(template,student_id)
    height=round(1080*template['background']['height']/template['background']['width'])
    with Image.open(background_path(template['background']['file'])) as im:
        canvas=ImageOps.exif_transpose(im).convert('RGBA').resize((1080,height),Image.Resampling.LANCZOS)
    for r in draft['regions']:
        canvas.alpha_composite(layers[r['id']],(round(r['x']*1080),round(r['y']*height)))
    result=canvas.convert('RGB')
    if width!=1080: result=result.resize((width,round(width*height/1080)),Image.Resampling.LANCZOS)
    return result,warnings
