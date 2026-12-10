"""Local consolidated review, identity exceptions and explicit batch approval."""
import json
import streamlit as st
from src import core
from src.evidence_reconciliation import (scan, pilot, import_plan, summary, approve_batch,
                                         confirm_identity, private_plan_path)
from src.portfolio_composition import output_root
from src.evidence_reconciliation import compare_plan, synchronize_plan


def show():
    st.subheader('Reconciliar fotografias externas')
    st.caption('Os originais são apenas lidos. Classificação da professora e aprovação formal são etapas distintas. Associações ambíguas ficam em revisão.')
    source = st.text_input('Pasta externa de origem',value='E:/')
    if st.button('Examinar alterações'):
        with st.spinner('Lendo inventário e hashes, sem copiar originais…'):
            plan = scan(source)
        st.session_state['reconciliation_run'] = plan['run']
    runs = sorted((output_root()/'reconciliation').glob('*.json'),key=lambda p:p.stat().st_mtime,reverse=True)
    if not runs:
        st.info('Examine a origem para preparar a revisão consolidada.');return
    current = st.session_state.get('reconciliation_run',runs[0].stem)
    chosen = st.selectbox('Lote de reconciliação',[p.stem for p in runs],index=next((i for i,p in enumerate(runs) if p.stem==current),0))
    plan = json.loads(private_plan_path(chosen).read_text(encoding='utf-8'))
    st.caption('Selecionar pasta → Examinar alterações → Validar associações → Sincronizar evidências → Atualizar portfólios')
    if st.button('Comparar com as evidências atuais'):
        compare_plan(plan);st.rerun()
    if plan.get('comparison'):
        comparison=plan['comparison']
        candidates=[r for r in comparison if r['status'] in ('new','replace_legacy')]
        students={r['id']:r['name'] for r in core.rows('SELECT id,name FROM students')}
        st.dataframe([dict(Criança=students[r['student_id']],Campo=r['requirement_id'],Situação=r['status']) for r in comparison],hide_index=True)
        st.caption('Novas associações e aprovações antigas sem proveniência podem ser sincronizadas após conferência. Remoções, decisões posteriores e ambiguidades exigem revisão individual.')
        valid=st.checkbox('Validei as associações e as substituições indicadas',key='sync_review_'+chosen)
        if st.button(f'Sincronizar {len(candidates)} evidências',disabled=not valid or not candidates):
            with st.spinner('Salvando derivados locais e histórico das substituições…'):
                changed=synchronize_plan(plan,[r['key'] for r in candidates],confirmed=valid)
            st.success(f'{changed} evidências recebidas. Confira e aprove formalmente abaixo.');st.rerun()
    counts = summary(plan)
    st.write(f"{counts['unambiguous_folders']} pastas associadas · {counts['ambiguous_folders']} identidades em revisão · {counts['recognized']} nomes reconhecidos · {counts['unclassified']} fotos sem classificação")
    st.dataframe([dict(Pasta=f['folder'],Situação=f['identity_status'],Aluno=f['student_id']) for f in plan['folders']],hide_index=True)
    exceptions = [f for f in plan['folders'] if f['student_id'] is None]
    if exceptions:
        with st.expander('Confirmar identidades excepcionais'):
            students = {r['id']:r['name'] for r in core.rows('SELECT id,name FROM students ORDER BY name')}
            folder = st.selectbox('Pasta em revisão',[f['folder'] for f in exceptions])
            sid = st.selectbox('Cadastro confirmado pela professora',[None,*students],format_func=lambda value:students.get(value,'Selecione após conferir a identidade'))
            if st.button('Confirmar esta identidade',disabled=sid is None):
                confirm_identity(plan,folder,sid);st.rerun()
    st.dataframe([dict(Situação=k,Quantidade=v) for k,v in counts['statuses'].items()],hide_index=True)
    a,b=st.columns(2)
    side=a.number_input('Lado maior do derivado (pixels)',min_value=160,max_value=4096,value=1800,step=100)
    quality=b.number_input('Qualidade JPEG',min_value=60,max_value=95,value=85)
    reserve=st.number_input('Reserva livre em GiB',min_value=0.0,value=2.0,step=.5)
    if st.button('Medir piloto e estimar armazenamento'):
        with st.spinner('Otimizando amostra privada…'):
            pilot(plan,max_side=side,quality=quality,reserve_bytes=int(reserve*1024**3))
        st.rerun()
    if plan.get('pilot'):
        measured=plan['pilot']
        st.write(f"Estimativa conservadora: {measured['estimated_bytes']/1024**2:.1f} MiB para {measured['candidate_count']} candidatos. Confira a nitidez da amostra antes do lote.")
        with st.expander('Amostras privadas do piloto'):
            for sample in measured['samples']:
                path=output_root()/'reconciliation'/'pilots'/plan['run']/(sample['key']+'.jpg')
                if path.is_file():st.image(str(path),width=360)
        if st.button('Importar derivados como Recebida'):
            bar=st.progress(0)
            with st.spinner('Importando sem alterar aprovações anteriores…'):
                import_plan(plan,progress=lambda done,total:bar.progress(done/max(1,total)))
            st.rerun()
    imported=[i for i in plan['items'] if i['status']=='imported']
    if imported:
        states={r['id']:r['state'] for r in core.rows('SELECT id,state FROM evidence')}
        students={r['id']:r['name'] for r in core.rows('SELECT id,name FROM students')}
        review=[i for i in imported if states.get(i['evidence_id'])=='Recebida']
        st.subheader('Revisão consolidada das associações')
        st.dataframe([dict(Criança=students[i['student_id']],Campo=i['requirement_id'],Origem=i['relative'],Situação=states.get(i['evidence_id'])) for i in imported],hide_index=True)
        with st.expander('Conferir fotografias por criança'):
            sid=st.selectbox('Criança para revisar',sorted({i['student_id'] for i in imported}),format_func=students.get)
            for item in imported:
                if item['student_id']==sid:
                    photo=core.rows('SELECT path FROM photos WHERE id=?',(item['photo_id'],))[0]
                    st.image(str(core.photo_path(photo['path'])),caption=item['requirement_id'],width=300)
        accepted=st.checkbox('Conferi as associações inequívocas e autorizo sua aprovação formal em lote',key='reconciliation_approval_'+plan['run'])
        if st.button(f'Aprovar {len(review)} evidências recebidas',disabled=not accepted or not review):
            changed=approve_batch(plan,[i['key'] for i in review],confirmed=accepted)
            st.success(f'{changed} aprovações registradas. Decisões anteriores foram preservadas.')
    with st.expander('Fila de exceções e fotografias não classificadas'):
        st.dataframe([dict(Origem=i['relative'],Campo=i['requirement_id'],Situação=i['status']) for i in plan['items'] if i['status']!='imported'],hide_index=True)
    st.info('Gerar os PDFs em Compor e exportar usa somente fotografias formalmente aprovadas. Um arquivo gerado continua pendente de homologação.')
    if st.button('Atualizar portfólios para homologação local'):
        from src.portfolio_composition import export_batch,verify_release
        from src.experience_auth import AccessStore
        with st.spinner('Compondo versões e PDFs com as evidências aprovadas…'):
            _,state=export_batch(regenerate_projects=[1,2,5])
            items=list(state['items'].values())
            if not items or not all(r['status']=='complete' and verify_release(output_root(),r['subject'],r['release']) for r in items):
                st.error('Atualização incompleta. Versões anteriores preservadas; consulte as pendências.');return
            store=AccessStore(output_root())
            with store.connect() as db:
                for row in items:
                    db.execute('UPDATE subjects SET active_release=? WHERE subject=?',(row['release'],row['subject']))
        st.success(f'{len(items)} portfólios atualizados localmente. Homologação humana e publicação continuam separadas.')
