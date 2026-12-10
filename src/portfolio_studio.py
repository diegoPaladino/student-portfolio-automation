"""Explicit administrative composition; generated artifacts remain private."""
import json
import streamlit as st
from src import core
from src.experience_auth import AccessStore
from src.portfolio_composition import output_root,select_templates,export_student,export_batch


def show():
    st.subheader('Compor e exportar portfólios')
    st.caption('A mesma composição alimenta a prévia, a experiência web e o PDF. Exportações são privadas e versionadas; não publicam conteúdo na internet.')
    students=core.rows('SELECT id,name FROM students ORDER BY name')
    if not students:
        st.info('Cadastre as crianças antes de compor.');return
    mapping={s['id']:s['name'] for s in students}
    sid=st.selectbox('Criança para composição',list(mapping),format_func=mapping.get)
    st.warning('Fotos ausentes serão omitidas. Completude visual não comprova participação nem aprovação pedagógica. Revise os textos e enquadramentos antes da entrega.')
    regenerate=st.multiselect('Gerar nova diagramação somente nesta exportação (templates salvos preservados)',
                             list(range(13)),format_func=lambda pid:f'Módulo {pid:02d}',
                             help='Use para corrigir módulos com composição incompleta ou vínculos duplicados. A alternativa exige revisão visual.')
    if st.button('Gerar prévia integral e PDF privado'):
        with st.spinner('Compondo as memórias…'):
            templates,notes=select_templates(regenerate)
            report=export_student(sid,templates)
            st.session_state['composition_report']=(sid,report)
    saved=st.session_state.get('composition_report')
    if saved and saved[0]==sid:
        report=saved[1]
        folder=output_root()/'releases'/report['subject']/report['release']
        manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
        st.success('Composição privada gravada. Homologação humana pendente.')
        st.write(f"{len(manifest['modules'])}/13 módulos · {len(report['warnings'])} avisos de composição")
        st.dataframe([dict(Projeto=r['project'],Disponíveis=r['approved'],Previstas=r['expected']) for r in report['evidence']],hide_index=True)
        if report['missing_modules']: st.warning('Módulos sem arte/template: '+', '.join(str(p) for p in report['missing_modules']))
        if report['warnings']: st.warning('Há avisos de texto ou sobreposição. Confira o relatório privado de cobertura antes de homologar.')
        st.download_button('Baixar PDF privado para revisão',(folder/'portfolio.pdf').read_bytes(),file_name='portfolio-revisao.pdf',mime='application/pdf')
        with st.expander('Prévia integral — somente local'):
            for module in manifest['modules']:
                st.image(str(folder/module['asset']),caption=module['title'],width='stretch')
        if st.button('Disponibilizar esta versão no servidor local'):
            AccessStore(output_root()).activate(report['subject'],report['release'])
            st.success('Versão disponível somente no servidor local. Emita a chave pelo comando administrativo documentado.')
    st.divider()
    st.caption('O lote preserva versões anteriores. Uma falha individual não apaga os itens concluídos. Retomada pelo comando administrativo documentado.')
    if st.button('Gerar lote privado da turma'):
        bar=st.progress(0,text='Iniciando composição')
        run,state=export_batch(regenerate_projects=regenerate,progress=lambda i,total,current:bar.progress(i/max(1,total),text=f'{i}/{total} composições processadas'))
        complete=sum(r['status']=='complete' for r in state['items'].values())
        st.success(f'{complete}/{len(state["items"])} exportações gravadas. Relatório privado em private_output/runs.')
