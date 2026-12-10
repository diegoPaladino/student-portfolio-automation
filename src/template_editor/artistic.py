"""Small artistic tab reusing immutable template revisions and the actual DACE renderer."""
import base64
import copy
from pathlib import Path
import streamlit as st
from src import artistic_layer, settings
from src.template_editor import model

HERE = Path(__file__).parent


def component_spec():
    # Execute the exact Experience modules in the sandbox with in-memory synthetic art URLs.
    decorations = (settings.ROOT/'web/decorations.js').read_text('utf-8')
    start = decorations.index('export function ornament')
    stop = decorations.index('export function decorate')
    ornament = decorations[start:stop].replace('export function', 'function')
    engine = ''  # Canonical ornament slice also includes DACE/ADC functions.
    script = (HERE/'artistic.js').read_text('utf-8').replace('/* DACE_ENGINE */', ornament+'\n'+engine)
    css = (settings.ROOT/'web/app.css').read_text('utf-8') + '\n' + (settings.ROOT/'web/choreography.css').read_text('utf-8')
    css += '\n' + (HERE/'artistic.css').read_text('utf-8')
    return dict(html='<div id="artistic-editor"></div>', js=script, css=css)


_component = st.components.v2.component('portfolio_artistic_v53_2', **component_spec())


def show(template, background_uri):
    st.caption('Objetos decorativos não representam evidências. As configurações deste módulo atendem todos os portfólios na experiência web; PDFs existentes são preservados.')
    data = artistic_layer.registry()
    paths = {a['src'] for a in data['assets']}
    paths.update(p['src'] for a in data['assets'] for p in a.get('parts', []))
    replacements = {}
    for src in paths:
        path = (settings.ROOT/'web'/src.lstrip('/')).resolve()
        if path.is_relative_to((settings.ROOT/'web/art').resolve()) and path.is_file():
            mime = {'.webp': 'image/webp', '.png': 'image/png', '.svg': 'image/svg+xml'}[path.suffix]
            replacements[src] = 'data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()
    for asset in data['assets']:
        asset['src'] = replacements.get(asset['src'], '')
        for part in asset.get('parts', []): part['src'] = replacements.get(part['src'], '')
    module = dict(project=template['project_id'], width=template['background']['width'], height=template['background']['height'],
                  text=[dict(box={k:r[k] for k in ('x','y','width','height')}) for r in template['regions'] if r['type']!='photo'],
                  photos=[dict(box={k:r[k] for k in ('x','y','width','height')}) for r in template['regions'] if r['type']=='photo'],
                  artistic_layer=template.get('artistic_layer', dict(mode='auto', objects=[])))
    result = _component(data=dict(registry=data, module=module, background=background_uri,
                                 behaviors=artistic_layer.BEHAVIORS, limits=artistic_layer.LIMITS),
                       key='artistic_'+template['id']+'_'+str(template['version']), on_save_change=lambda:None)
    if result.get('save'):
        try:
            layer = artistic_layer.validate(result['save'])
            draft = copy.deepcopy(template); draft['artistic_layer'] = layer
            saved = model.save_template(draft)
        except (ValueError, OSError):
            st.error('Não foi possível salvar a camada artística. Confira os limites ou reabra a versão atual.')
        else:
            st.session_state.editor_template = saved
            st.session_state.editor_dirty = False
            st.session_state.editor_flash = 'Camada artística salva na matriz do módulo para todos os portfólios.'
            st.rerun()
