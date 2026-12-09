"""Acompanhamento local de templates; aprovação vinculada à revisão salva."""
import json
import os
import uuid
import streamlit as st
from src.template_editor import model, backgrounds


def approval_path():
    return model.template_dir() / 'approvals.json'


def approvals():
    path = approval_path()
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('Registro de aprovações inválido.')
    return data


def set_approval(template, approved):
    current = model.load_template(template['id'])
    if current['version'] != template['version']:
        raise ValueError('Revisão alterada; atualize o painel.')
    if approved and not current['regions']:
        raise ValueError('Template sem regiões.')
    data = approvals()
    if approved:
        data[current['id']] = current['version']
    else:
        data.pop(current['id'], None)
    path = approval_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.' + uuid.uuid4().hex + '.tmp')
    try:
        with temp.open('x', encoding='utf-8') as stream:
            json.dump(data, stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def summarize(project_map, arts, templates, approved):
    result = []
    for pid, label in sorted(project_map.items()):
        candidates = [t for t in templates if t['project_id'] == pid]
        named = [p.name for project, _, p in arts if project == pid]
        layout = any(t['regions'] for t in candidates)
        valid = any(t['regions'] and approved.get(t['id']) == t['version'] for t in candidates)
        result.append(dict(project=pid, label=label, arts=named, templates=candidates,
                           available=bool(named or candidates), layout=layout, valid=valid))
    return result


def show_dashboard(project_map):
    with st.expander('Central de produção dos templates', expanded=True):
        try:
            arts = backgrounds.discover(project_map)
            approved = approvals()
            templates = []
            for identifier in model.list_templates():
                try:
                    templates.append(model.load_template(identifier))
                except (ValueError, OSError):
                    st.warning('Um template salvo está indisponível. Consulte o diagnóstico local.')
            rows = summarize(project_map, arts, templates, approved)
        except (ValueError, OSError):
            st.warning('Não foi possível carregar a central de produção.')
            return
        projects = rows
        st.caption('Layout iniciado = ao menos uma região salva. Validação é revisão manual, não certificação de completude.')
        for col, key, label in zip(st.columns(3), ('available', 'layout', 'valid'), ('Artes disponíveis', 'Layouts iniciados', 'Validados')):
            count = sum(r[key] for r in projects)
            col.metric(label, f'{count}/{len(projects)}')
            col.progress(count / max(1, len(projects)))
        st.dataframe([{'Projeto': r['label'], 'Artes nomeadas': ', '.join(r['arts']) or '—',
                       'Templates salvos': len(r['templates']), 'Layout iniciado': r['layout'],
                       'Validado': r['valid']} for r in rows], hide_index=True)
        if not templates:
            return
        ids = {t['id']: t for t in templates}
        selected = st.selectbox('Template para revisão', list(ids), key='dashboard_template',
                                format_func=lambda i: f"{ids[i]['name']} · v{ids[i]['version']}")
        template = ids[selected]
        valid = approved.get(selected) == template['version'] and bool(template['regions'])
        st.caption('Revisão validada' if valid else 'Revisão ainda não validada')
        confirm = st.checkbox('Revisei visualmente esta versão salva.', key=f"dashboard_review_{selected}_{template['version']}")
        if st.button('Revogar validação' if valid else 'Validar versão salva', disabled=not valid and (not confirm or not template['regions'])):
            set_approval(template, not valid)
            st.rerun()
        active = st.session_state.get('editor_template')
        token = st.session_state.get('editor_token','')
        dirty = bool(active and (st.session_state.get('editor_dirty',False) or st.session_state.get('template_name_'+token,active['name']) != active['name']))
        discard = not dirty or st.checkbox('Descartar alterações não salvas.', key='dashboard_discard_'+token)
        if st.button('Abrir template no editor', disabled=not discard):
            st.session_state.editor_template = model.load_template(selected)
            st.session_state.editor_dirty = False
            st.session_state.editor_token = uuid.uuid4().hex
            st.session_state.pop('editor_preview', None)
            st.rerun()
