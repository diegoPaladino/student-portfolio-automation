"""Tela Streamlit e ponte para o componente SVG local."""
import base64
import copy
import io
import uuid
from pathlib import Path
import streamlit as st
from PIL import Image,ImageOps
from src import core, pedagogy
from src.rendering import typography
from src.template_editor import model, backgrounds
from src.rendering.preview import layout_template, region_layers

HERE=Path(__file__).parent
_component=st.components.v2.component('portfolio_template_editor_006b2g',
    html=(HERE/'editor.html').read_text(encoding='utf-8-sig'),
    css=(HERE/'editor.css').read_text(encoding='utf-8-sig'),
    js=(HERE/'editor.js').read_text(encoding='utf-8-sig'))


def _background_uri(template):
    with Image.open(model.background_path(template['background']['file'])) as im:
        image=ImageOps.exif_transpose(im).convert('RGB')
        image.thumbnail((1400,6000))
        output=io.BytesIO();image.save(output,format='JPEG',quality=88)
    return 'data:image/jpeg;base64,'+base64.b64encode(output.getvalue()).decode('ascii')


def _layer_uri(image):
    output=io.BytesIO();image.save(output,format='PNG')
    return 'data:image/png;base64,'+base64.b64encode(output.getvalue()).decode('ascii')


def show():
    st.subheader('Editor de Templates')
    st.caption('Importe sua arte pronta. Desenhe regiões sobre o fundo; nenhuma arte é gerada pelo sistema.')
    if 'editor_flash' in st.session_state:
        st.success(st.session_state.pop('editor_flash'))
    catalog=pedagogy.load_catalog()
    projects=core.rows('SELECT * FROM projects ORDER BY id')
    project_map={0:'Abertura geral',**{p['id']:p['title'] for p in projects}}
    project_map=dict(sorted(project_map.items()))
    from src.template_editor.dashboard import show_dashboard, approvals
    st.markdown('### Módulos do portfólio')
    st.caption('Escolha um módulo para diagramar. Templates existentes são preservados.')
    try:
        arts=backgrounds.discover(project_map)
        approved=approvals()
    except (ValueError,OSError):
        arts=[]; approved={}
        st.warning('Não foi possível consultar as artes ou validações.')
    saved_by_project={pid:[] for pid in project_map}
    for identifier in model.list_templates():
        try:
            saved=model.load_template(identifier)
            saved_by_project.setdefault(saved['project_id'],[]).append(saved)
        except (ValueError,OSError):
            st.warning('Um template salvo está indisponível. Consulte o diagnóstico local.')
    active=st.session_state.get('editor_template')
    token=st.session_state.get('editor_token','')
    dirty=bool(active and (st.session_state.get('editor_dirty',False) or st.session_state.get('template_name_'+token,active['name'])!=active['name']))
    confirmed=not dirty or st.checkbox('Descartar alterações não salvas ao trocar de módulo.',key='catalog_discard_'+token)
    for pid,label in project_map.items():
        candidates=sorted(saved_by_project[pid],key=lambda t:(-t['version'],t['id']))
        named=[item for item in arts if item[0]==pid]
        left,right=st.columns([3,2])
        left.markdown(f'**{pid:02d} · {label}**')
        if candidates:
            selected=candidates[0]
            if len(candidates)>1:
                selected=left.selectbox('Template',candidates,format_func=lambda t:f"{t['name']} · v{t['version']}",key=f'catalog_saved_{pid}')
            valid=bool(selected['regions']) and approved.get(selected['id'])==selected['version']
            left.caption('Validado' if valid else 'Layout iniciado' if selected['regions'] else 'Template sem regiões')
            if right.button('Abrir template',key=f'catalog_open_{pid}',disabled=not confirmed):
                st.session_state.editor_template=model.load_template(selected['id'])
                st.session_state.editor_dirty=False
                st.session_state.editor_token=uuid.uuid4().hex
                st.session_state.pop('editor_preview',None)
                st.rerun()
        elif named:
            choice=named[0]
            if len(named)>1:
                choice=left.selectbox('Versão da arte',named,format_func=lambda item:item[2].name,key=f'catalog_art_{pid}')
            left.caption('Arte disponível · '+choice[2].name)
            if right.button('Diagramar',key=f'catalog_create_{pid}',disabled=not confirmed):
                try:
                    background=backgrounds.import_named(choice[2])
                    draft=model.new_template(background,pid,label)
                    draft['module_order']=pid
                    st.session_state.editor_template=draft
                    st.session_state.editor_dirty=True
                    st.session_state.editor_token=uuid.uuid4().hex
                    st.session_state.pop('editor_preview',None)
                    st.rerun()
                except (ValueError,OSError) as exc:
                    st.error(str(exc))
        else:
            left.caption('Aguardando arte-matriz na pasta backgrounds')
            right.button('Sem arte',key=f'catalog_missing_{pid}',disabled=True)
    show_dashboard(project_map)
    with st.expander('Criar template a partir de uma arte'):
        with st.form('new_template'):
            upload=st.file_uploader('Arte de fundo (PNG, JPEG ou WebP)',type=['png','jpg','jpeg','webp'])
            name=st.text_input('Nome do novo template',max_chars=120)
            project=st.selectbox('Projeto associado',list(project_map),index=1,format_func=project_map.get)
            if st.form_submit_button('Importar arte e criar rascunho',disabled=not confirmed):
                if not upload or not name.strip():
                    st.warning('Selecione uma arte e informe o nome.')
                else:
                    background=model.import_background(upload.getvalue())
                    st.session_state.editor_template=model.new_template(background,project,name.strip())
                    st.session_state.editor_dirty=True
                    st.session_state.editor_token=uuid.uuid4().hex
                    st.session_state.pop('editor_preview',None)
                    st.rerun()
    if 'editor_template' not in st.session_state:
        st.info('Importe uma arte ou abra um template para começar.')
        return
    template=st.session_state.editor_template
    st.write(f"{template['name']} · {project_map[template['project_id']]} · versão salva {template['version']}")
    st.caption('As coordenadas usam porcentagens da arte. Zoom e rolagem não alteram as posições. Salve antes de abrir ou criar outro template.')
    st.caption('Use Preencher textos do projeto para vincular textos vazios à referência e inserir introdução e legendas ausentes. As legendas usam o texto após a orientação FOTO, sem incluir essa orientação. Confira as posições e salve o template.')
    regenerate=st.checkbox('Gerar uma alternativa de diagramação do zero no próximo comando automático. A versão salva será preservada.',key='smart_regenerate_'+st.session_state.editor_token)
    new_name=st.text_input('Nome do template em edição',template['name'],key='template_name_'+st.session_state.editor_token,max_chars=120)
    mode=st.radio('Dados da prévia',['Sintéticos (sem evidências reais)','Aluno real — somente local'],key='editor_student_mode')
    sid=None
    if mode.startswith('Aluno real'):
        students=core.rows('SELECT id,name FROM students ORDER BY name')
        mapping={s['id']:s['name'] for s in students}
        sid=st.selectbox('Aluno para prévia local',list(mapping),format_func=mapping.get,key='editor_student_id') if mapping else None
        st.warning('Prévia local: somente fotos aprovadas. Não compartilhe capturas com dados da criança.')
        if sid is None: st.info('Cadastre um aluno para usar esta opção.');return
    else:
        st.info('Prévia genérica — não personalizada. Marcadores de nome permanecem visíveis.')
    requirements=core.rows('SELECT id,description FROM requirements WHERE project_id=? ORDER BY id',(template['project_id'],))
    for req in requirements:
        a,b=req['id'].split('-');req['alias']='CAPA_F01' if a=='00' else f'P{int(a):02d}_F{int(b):02d}'
    if sid is not None and requirements:
        with st.expander('Enquadramento individual da fotografia'):
            rid=st.selectbox('Fotografia para ajustar',[r['id'] for r in requirements],format_func=lambda k:next(r['alias'] for r in requirements if r['id']==k))
            existing=core.rows('SELECT * FROM photo_framing WHERE student_id=? AND requirement_id=?',(sid,rid))
            defaults=next((r for r in template['regions'] if r['type']=='photo' and model.resolve_requirement(r['source']['requirement_id'])['id']==rid),{})
            values=existing[0] if existing else defaults
            with st.form(f'framing_{sid}_{rid}'):
                z=st.slider('Zoom individual',1.0,2.0,float(values.get('zoom',1)),.05)
                x=st.slider('Foco horizontal individual',0.0,1.0,float(values.get('focus_x',.5)),.01)
                y=st.slider('Foco vertical individual',0.0,1.0,float(values.get('focus_y',.5)),.01)
                if st.form_submit_button('Salvar enquadramento individual'):
                    core.save_photo_framing(sid,rid,z,x,y);st.rerun()
            if st.button('Restaurar enquadramento do template',key=f'reset_framing_{sid}_{rid}'):
                with core.connection() as db:
                    db.execute('DELETE FROM photo_framing WHERE student_id=? AND requirement_id=?',(sid,rid))
                st.rerun()
    fields=pedagogy.text_fields(template['project_id'],catalog)
    effective_fields=[]
    for key,field in fields.items():
        text,level=pedagogy.resolve_text(key,sid,catalog)
        student_name=next((s['name'].split()[0] for s in students if s['id']==sid),None) if sid is not None else None
        text=pedagogy.personalize(text,student_name,[m['token'] for m in field.get('personalization',[]) if m.get('field')=='student_name'])
        shared_text,_=pedagogy.resolve_text(key,None,catalog) if sid is not None else (text,level)
        if field['type']=='subtitle':
            text=text.upper(); shared_text=shared_text.upper()
        effective_fields.append(dict(id=key,type=field['type'],text=text,literal_text=shared_text,level=level,
            label=pedagogy.field_label(key),group=pedagogy.field_group(key)))
    for field in effective_fields:
        if field['type']=='photo': continue
        style=typography.preset(field['type'])
        style['font_size']=min(style['font_size'],43 if field['type']=='title' else 26 if field['type']=='body_text' else 25)
        field['layout_heights']={str(w):typography.text_metrics(field['text'],style,round(w*1080))['required_height'] for w in (.82,.72,.62,.4)}
    section=catalog['sections'][pedagogy.section_for(template['project_id'],catalog)]
    if section.get('missing'):
        st.info('Campos ausentes no original (não serão inventados): '+', '.join(section['missing']))
    revision_key='editor_revision_'+st.session_state.editor_token
    revision=st.session_state.get(revision_key,0)
    # Composicao em memoria, sem escrever o template ou textos personalizados.
    template,layers,messages=region_layers(template,sid)
    st.session_state.editor_template=template
    background_key=template['background']['file']
    if st.session_state.get('editor_background_key')!=background_key:
        st.session_state.editor_background_key=background_key
        st.session_state.editor_background_uri=_background_uri(template)
    result=_component(data=dict(token=st.session_state.editor_token,template_id=template['id'],regions=template['regions'],revision=revision,
        layers={key:_layer_uri(layer) for key,layer in layers.items()},warnings=messages,
        project_id=template['project_id'],projects=[dict(id=k,label=f'Projeto {k} — {v}' if 1<=k<=10 else v) for k,v in project_map.items()],
        image=st.session_state.editor_background_uri,width=template['background']['width'],height=template['background']['height'],
        types=list(model.TYPES),requirements=requirements,fields=effective_fields,
        fonts=typography.families(),presets={kind:typography.preset(kind) for kind in model.TYPES}),key='visual_006b2g_'+st.session_state.editor_token,
        on_save_change=lambda:None,on_preview_change=lambda:None,on_fill_change=lambda:None,on_smart_change=lambda:None,on_project_change=lambda:None,on_draft_change=lambda:None)
    incoming=result.get('draft')
    if incoming and incoming.get('revision',0)>revision and not any(result.get(k) for k in ('save','preview','fill','project','smart')):
        draft=copy.deepcopy(template);draft['regions']=incoming['regions'];draft['name']=new_name.strip()
        model.validate_template(draft)
        st.session_state.editor_template=draft
        st.session_state.editor_dirty=True
        st.session_state[revision_key]=incoming['revision']
        st.rerun()
    smart=result.get('smart')
    if smart:
        from src.rendering.smart_layout import generate
        draft=copy.deepcopy(template)
        draft['regions']=smart['regions']
        if regenerate: draft['regions']=[]
        draft['name']=new_name.strip()
        draft,notices=generate(draft,template.get('protected_regions',[]),contrast_aware=regenerate)
        st.session_state.editor_template=draft
        st.session_state.editor_dirty=True
        st.session_state.editor_token=uuid.uuid4().hex
        st.session_state.editor_notices=notices
        st.session_state.editor_flash='Diagramação gerada no rascunho. Confira a composição antes de salvar.'
        st.rerun()
    project_change=result.get('project')
    if project_change:
        draft=copy.deepcopy(template)
        draft['regions']=project_change['regions']
        draft['name']=new_name.strip()
        try:
            draft=model.change_project(draft,project_change['project_id'])
        except ValueError:
            # Mensagens locais fixas do modelo; nunca texto de arquivo ou servico externo.
            st.warning('Não foi possível trocar o projeto. Ele precisa ter os mesmos campos de texto e requisitos fotográficos usados nas regiões atuais. Ajuste as regiões ou crie outro template.')
        else:
            st.session_state.editor_template=draft
            st.session_state.editor_dirty=True
            st.session_state.editor_token=uuid.uuid4().hex
            st.session_state.pop('editor_preview',None)
            st.session_state.editor_flash='Projeto alterado no rascunho. Confira os vínculos e salve o template.'
            st.rerun()
    fill=result.get('fill')
    if fill:
        draft=copy.deepcopy(template)
        draft['regions']=fill['regions']
        draft['name']=new_name.strip()
        draft,messages=model.fill_project_texts(draft)
        st.session_state.editor_template=draft
        st.session_state.editor_dirty=True
        st.session_state.editor_token=uuid.uuid4().hex
        st.session_state.editor_notices=messages
        st.session_state.editor_flash='Textos vinculados no rascunho. Confira a prévia e clique em Salvar template.'
        st.rerun()
    save=result.get('save');preview=result.get('preview')
    if save or preview:
        draft=copy.deepcopy(template)
        draft['regions']=(save or preview)['regions']
        draft['name']=new_name.strip()
        draft,_,_=layout_template(draft,sid)
        st.session_state[revision_key]=(save or preview).get('revision',revision)
        if save:
            saved=model.save_template(draft)
            st.session_state.editor_template=saved
            st.session_state.editor_dirty=False
            st.session_state.editor_flash=f"Template salvo — versão {saved['version']}."
        else:
            st.session_state.editor_template=draft
            st.session_state.editor_dirty=True
        st.rerun()
    st.caption('Prévia automática sobre a arte — alterações permanecem em rascunho até Salvar template. Contornos e alertas pertencem somente ao editor.')
    for notice in st.session_state.pop('editor_notices',[]): st.warning(notice)
    with st.expander('Textos pedagógicos — original, edição global e personalização',expanded=True):
        st.caption('Prioridade: personalização individual > edição global > original. Alterações globais preservam as personalizações. Sublinhados são substituídos pelo primeiro nome apenas na prévia do aluno.')
        field_id=st.selectbox('Campo pedagógico para editar',list(fields),format_func=pedagogy.field_label,key='pedagogy_field_'+st.session_state.editor_token)
        if field_id:
            field=fields[field_id]
            st.text_area('Texto original da professora',field['text'],disabled=True,key='original_'+field_id)
            st.caption(f"Origem: referência local, linhas {field['origin']['start_line']}–{field['origin']['end_line']}. Revise a associação antes de usar.")
            scope=st.radio('Alcance da edição',['Global — todos os alunos','Individual — aluno da prévia'],key='text_scope')
            edit_sid=sid if scope.startswith('Individual') else None
            if scope.startswith('Individual') and sid is None:
                st.info('Selecione Aluno real e o aluno na área de prévia para personalizar.')
            else:
                current=pedagogy.current_edit(field_id,edit_sid)
                revision=current['id'] if current else 0
                text,level=pedagogy.resolve_text(field_id,edit_sid,catalog)
                st.caption('Conteúdo efetivo: '+level+'. Edições e restaurações preservam histórico.')
                if edit_sid is None:
                    st.info('Edições globais não substituem os campos já personalizados por aluno.')
                key=f'edit_{field_id}_{edit_sid}_{revision}'
                with st.form('form_'+key):
                    edited=st.text_area('Texto editável',text,key=key,max_chars=10000,height=180)
                    save_text=st.form_submit_button('Salvar edição de texto')
                if save_text:
                    pedagogy.save_text(field_id,edited,edit_sid,revision)
                    st.session_state.pop('editor_preview',None)
                    st.session_state.editor_flash='Texto salvo. A prévia foi atualizada automaticamente.'
                    st.rerun()
                if st.button('Restaurar texto original neste alcance'):
                    # Individual recebe copia do original, independente da edicao global.
                    pedagogy.save_text(field_id,field['text'] if edit_sid else None,edit_sid,revision)
                    st.session_state.pop('editor_preview',None)
                    st.rerun()
                if edit_sid and st.button('Remover personalização e seguir texto global/original'):
                    pedagogy.save_text(field_id,None,edit_sid,revision)
                    st.session_state.pop('editor_preview',None)
                    st.rerun()
                revisions=pedagogy.history(field_id,edit_sid)
                if revisions:
                    selected_revision=st.selectbox('Revisão para recuperar',[row['id'] for row in revisions],format_func=lambda value:next(f"Revisão {r['id']} · {r['created']} UTC" for r in revisions if r['id']==value))
                    previous=next(row for row in revisions if row['id']==selected_revision)
                    st.text_area('Conteúdo da revisão',previous['text'] if previous['text'] is not None else '[Edição removida: seguir precedência]',disabled=True,key=f'history_{field_id}_{selected_revision}')
                    if st.button('Recuperar revisão selecionada'):
                        pedagogy.save_text(field_id,previous['text'],edit_sid,revision)
                        st.session_state.pop('editor_preview',None)
                        st.rerun()
        if st.button('Reimportar referência local preservando edições'):
            pedagogy.import_catalog()
            st.session_state.pop('editor_preview',None)
            st.rerun()

    artistic_tab, guidance_tab = st.tabs(['Camada art\u00edstica', 'Uso na matriz'])
    with artistic_tab:
        from src.template_editor.artistic import show as show_artistic
        show_artistic(st.session_state.editor_template, st.session_state.editor_background_uri)
    with guidance_tab:
        st.caption('A camada art\u00edstica utiliza revis\u00f5es do mesmo template. Salve as configura\u00e7\u00f5es para aplicar este m\u00f3dulo a todos os portf\u00f3lios na experi\u00eancia web. Os controles de regi\u00f5es e textos permanecem acima.')
