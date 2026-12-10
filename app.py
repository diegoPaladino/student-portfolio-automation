import sqlite3
import streamlit as st
import pandas as pd
from src import core, settings, observability as obs
import logging
import sys

st.set_page_config(page_title='Portfólios da turma · 2026',page_icon='🌱',layout='wide')
try:
    obs.startup()
    core.initialize()
except (sqlite3.Error, OSError, ValueError):
    st.error('Não foi possível iniciar os dados ou os registros locais. Consulte o diagnóstico técnico.')
    st.stop()
st.title('🌱 Portfólios da turma · 2026')
st.caption('Organize as memórias de cada criança. Somente fotos aprovadas contam para a conclusão.')
page=st.sidebar.radio('Navegação',['Visão geral','Alunos','Aluno em detalhe','Importar e classificar','Reconciliar fotografias','Revisar evidências','Relatório de pendências','Editor de Templates','Compor e exportar'])
try:
    students=core.rows('SELECT * FROM students ORDER BY name')
except (sqlite3.Error,OSError):
    st.error('Não foi possível consultar o banco local. Tente novamente ou consulte o diagnóstico.')
    st.stop()
by_id={s['id']:s for s in students}
def choose_student(key):
    return st.selectbox('Criança',list(by_id),format_func=lambda i:by_id[i]['name'],key=key) if students else None

def show_table(data):
    st.dataframe(pd.DataFrame(data),hide_index=True,width='stretch')

try:
    if page=='Visão geral':
        data=core.progress()
        a,b,c=st.columns(3)
        a.metric('Crianças',len(data))
        b.metric('Turma concluída',f"{sum(x['aprovadas'] for x in data)/sum(x['necessarias'] for x in data):.0%}" if data else '0%')
        c.metric('Evidências completas',sum(x['aprovadas']==x['necessarias'] for x in data))
        st.caption('Os indicadores medem completude documental. Prontidão visual e homologação pedagógica exigem revisão separada.')
        from src.template_editor.dashboard import show_dashboard
        show_dashboard({p['id']:p['title'] for p in core.rows('SELECT * FROM projects ORDER BY id')})
        show_table([{k:v for k,v in r.items() if k!='student_id'} for r in data])
        if not students: st.info('Abra Alunos e importe a lista para começar.')
    elif page=='Alunos':
        if st.button('Importar lista original de alunos'):
            st.success(f"{core.import_students(settings.ROOT / 'Lista_Alunos.txt')} novos cadastros.")
            st.rerun()
        query=st.text_input('Localizar pelo nome')
        show_table([{'Nome':s['name']} for s in students if query.casefold() in s['name'].casefold()])
        selected=st.selectbox('Cadastrar ou editar',[None]+list(by_id),format_func=lambda i:'Novo cadastro' if i is None else by_id[i]['name'])
        current=by_id.get(selected,{})
        with st.form('student'):
            name=st.text_input('Nome original',value=current.get('name',''))
            registration=st.text_input('Matrícula (uso administrativo)',value=current.get('registration',''),type='password')
            if st.form_submit_button('Salvar cadastro'):
                core.save_student(registration,name,selected)
                st.rerun()
    elif page=='Aluno em detalhe':
        sid=choose_student('detail')
        if sid:
            p=core.progress(sid)[0]
            st.progress(p['progresso'],text=f"{p['aprovadas']} de {p['necessarias']} fotos obrigatórias aprovadas")
            for project in core.rows('SELECT * FROM projects ORDER BY id'):
                subset=[r for r in core.detail(sid) if r['project_id']==project['id']]
                approved=sum(r['estado']=='Aprovada' for r in subset)
                with st.expander(f"{project['title']} · {approved}/{project['minimum']} aprovadas"):
                    show_table([{'Campo':r['requisito'],'O que fotografar':r['descricao'],'Estado':r['estado'],'Obrigatória':bool(r['obrigatoria'])} for r in subset])
                    for r in subset:
                        if r['photo_id']:
                            photo=core.rows('SELECT * FROM photos WHERE id=?',(r['photo_id'],))[0]
                            st.image(core.preview(photo['path']),caption=f"{r['requisito']} · {r['estado']}",width=250)
    elif page=='Importar e classificar':
        st.subheader('1. Trazer fotografias')
        uploads=st.file_uploader('Selecione fotos JPEG, PNG ou WEBP (até 30 MB cada)',type=['jpg','jpeg','png','webp'],accept_multiple_files=True)
        if st.button('Importar arquivos selecionados'):
            new=duplicate=failed=0
            for f in uploads:
                try:
                    _,created=core.import_photo(f.getvalue(),f.name)
                    new+=created; duplicate+=not created
                except ValueError: failed+=1
            st.success(f'{new} novas · {duplicate} duplicadas · {failed} inválidas')
        folder=st.text_input('Ou informe o caminho de uma pasta neste computador')
        if st.button('Importar pasta e subpastas'):
            st.write(core.import_folder(folder))
        st.subheader('2. Classificar manualmente')
        if notice:=st.session_state.pop('assign_notice',None): st.success(notice)
        st.caption('Nenhuma identidade é deduzida pelo nome do arquivo ou pelo rosto. Confira a criança e a atividade.')
        photos=core.rows('SELECT p.*,COUNT(e.id) associations FROM photos p LEFT JOIN evidence e ON e.photo_id=p.id GROUP BY p.id ORDER BY p.id DESC')
        only=st.checkbox('Mostrar apenas fotos sem associação',value=True)
        photos=[p for p in photos if not only or p['associations']==0]
        photo_map={p['id']:p for p in photos}
        pid=st.selectbox('Fotografia',list(photo_map),format_func=lambda i:f"Foto {i} · {photo_map[i]['original_name']}") if photos else None
        sid=choose_student('assign')
        if pid:
            st.image(core.preview(photo_map[pid]['path']),width=450)
        if sid and pid:
            detail=core.detail(sid)
            available=[r for r in detail if not r['evidence_id']]
            st.caption(f'{len(available)} campos disponíveis · {len(detail)-len(available)} ocupados')
            if not available:
                st.info('Todos os campos estão ocupados. Para substituir uma foto, desvincule-a em Revisar evidências.')
            projects=list(dict.fromkeys(r['projeto'] for r in available))
            selected_project=st.selectbox('Projeto para classificar',projects) if projects else None
            for project in [selected_project] if selected_project else []:
                subset=[r for r in available if r['projeto']==project]
                with st.expander(f'{project} · {len(subset)} disponíveis'):
                    for r in subset:
                        if st.button(f"{r['requisito']} · {r['descricao']}",key=f"assign_{sid}_{pid}_{r['requisito']}"):
                            core.associate(pid,sid,r['requisito'])
                            st.session_state['assign_notice']='Foto associada. Abra Revisar evidências para aprovar.'
                            st.rerun()
    elif page=='Revisar evidências':
        notice=st.session_state.pop('review_saved_notice',None)
        if notice is not None:
            st.success(f'Revisão salva com sucesso. Situação: {notice}.')
        sid=choose_student('review')
        if sid:
            evidence=[r for r in core.detail(sid) if r['evidence_id']]
            mode=st.radio('Fila de revisão',['Para revisar','Aprovadas','Rejeitadas','Todas'],horizontal=True)
            filtered=[r for r in evidence if mode=='Todas' or (mode=='Para revisar' and r['estado'] not in ('Aprovada','Rejeitada')) or (mode=='Aprovadas' and r['estado']=='Aprovada') or (mode=='Rejeitadas' and r['estado']=='Rejeitada')]
            project_filter=st.selectbox('Projeto da revisão',['Todos']+list(dict.fromkeys(r['projeto'] for r in filtered)))
            if project_filter!='Todos': filtered=[r for r in filtered if r['projeto']==project_filter]
            st.caption(f'{len(filtered)} evidências nesta fila')
            if not filtered: st.info('Nenhuma evidência nesta fila.')
            for r in filtered:
                eid=r['evidence_id']
                with st.expander(f"{r['projeto']} · {r['requisito']} · {r['estado']}",expanded=len(filtered)==1):
                    st.write(r['descricao'])
                    photo=core.rows('SELECT * FROM photos WHERE id=?',(r['photo_id'],))[0]
                    st.image(core.preview(photo['path']),width=450)
                    a,b=st.columns(2)
                    for col,state,label in [(a,'Aprovada','Aprovar'),(b,'Rejeitada','Rejeitar')]:
                        if col.button(label,key=f'review_{eid}_{state}',disabled=r['estado']==state):
                            core.review(eid,state)
                            st.session_state['review_saved_notice']=state
                            st.rerun()
                    if st.button('Desvincular para corrigir a classificação',key=f'unassign_{eid}'):
                        core.unassign(eid);st.rerun()
    elif page=='Reconciliar fotografias':
        from src.reconciliation_studio import show
        show()
    elif page=='Editor de Templates':
        from src.template_editor.ui import show
        show()
    elif page=='Compor e exportar':
        from src.portfolio_studio import show
        show()
    else:
        data=core.detail()
        show_table([{'Criança':r['aluno'],'Projeto':r['projeto'],'Campo':r['requisito'],'Requisito':r['descricao'],'Situação':r['estado']} for r in data if r['obrigatoria'] and r['estado']!='Aprovada'])
        if st.button('Gerar relatório Excel atualizado'):
            st.session_state['report_bytes']=core.report()
        if 'report_bytes' in st.session_state:
            st.download_button('Baixar relatório Excel (dados pessoais: mantenha em local protegido)',st.session_state['report_bytes'],file_name='pendencias_portfolios.xlsx',mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
except sqlite3.IntegrityError:
    obs.emit('operation_failed','ui',logging.ERROR,sys.exc_info())
    st.error('Cadastro ou associação duplicada ou inválida. Desvincule a foto anterior para substituí-la; matrículas devem ser únicas.')
except sqlite3.Error:
    obs.emit('database_failed','ui',logging.ERROR,sys.exc_info())
    st.error('Não foi possível acessar o banco local. Tente novamente ou consulte o diagnóstico.')
except (ValueError,OSError):
    obs.emit('operation_failed','ui',logging.ERROR,sys.exc_info())
    st.error('Não foi possível concluir. Confira os dados, o formato da imagem e as permissões da pasta.')
except Exception:
    # Fronteira final: registra exceções inesperadas e interrompe a ação com mensagem segura.
    # Sinais de controle do Streamlit derivam de BaseException e não são capturados.
    obs.emit('operation_failed','ui',logging.ERROR,sys.exc_info())
    st.error('Ocorreu uma falha inesperada. Consulte o diagnóstico técnico antes de tentar novamente.')
