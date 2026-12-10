import copy
import pytest
from src import core
from src import evidence_reconciliation as ere
from src.rendering.preview import layout_template,is_cover_name
from test_reconciliation import external
from test_core import local


def test_sync_legacy_keeps_original_and_requires_separate_approval(external):
    source,_,photo=external
    old,_=core.import_photo(photo('legacy.jpg','purple').read_bytes(),'synthetic.jpg')
    sid=core.rows('SELECT id FROM students ORDER BY id')[0]['id']
    core.associate(old,sid,'01-1')
    eid=core.rows('SELECT id FROM evidence')[0]['id'];core.review(eid,'Aprovada')
    plan=ere.scan(source)
    # An independent field establishes the provenance-import boundary.
    other=copy.deepcopy(plan);other['items']=[i for i in other['items'] if i['requirement_id']=='01-2']
    ere.pilot(other,count=1,reserve_bytes=0);ere.import_plan(other)
    with core.connection() as db:
        db.execute("UPDATE history SET created='2000-01-01 00:00:00' WHERE entity=?",(str(eid),))
    plan['settings']['reserve_bytes']=0
    rows=ere.compare_plan(plan);target=next(r for r in rows if r['requirement_id']=='01-1')
    assert target['status']=='replace_legacy'
    with pytest.raises(ValueError):ere.synchronize_plan(plan,[target['key']])
    assert ere.synchronize_plan(plan,[target['key']],confirmed=True)==1
    current=core.rows('SELECT * FROM evidence WHERE id=?',(eid,))[0]
    assert current['photo_id']!=old and current['state']=='Recebida'
    assert core.rows('SELECT * FROM photos WHERE id=?',(old,))
    revision=core.rows('SELECT * FROM evidence_revisions')[0]
    assert revision['old_photo_id']==old and revision['old_state']=='Aprovada'
    assert not core.rows('SELECT * FROM audit_outbox WHERE delivered=0')
    assert ere.approve_batch(plan,[target['key']],confirmed=True)==1


def test_sync_never_overrides_removed_rejected_or_concurrent_change(external):
    source,_,_=external
    plan=ere.scan(source);plan['settings']['reserve_bytes']=0
    review=ere.compare_plan(plan);key=next(r['key'] for r in review if r['requirement_id']=='01-1')
    assert ere.synchronize_plan(plan,[key],confirmed=True)==1
    eid=next(i['evidence_id'] for i in plan['items'] if i['key']==key)
    core.review(eid,'Rejeitada')
    new=ere.scan(source);new['settings']['reserve_bytes']=0;ere.compare_plan(new)
    with pytest.raises(ValueError):ere.synchronize_plan(new,[key],confirmed=True)
    core.unassign(eid);ere.compare_plan(new)
    with pytest.raises(ValueError):ere.synchronize_plan(new,[key],confirmed=True)
    assert ere.synchronize_plan(new,[key],confirmed=True,authorized_removed=[key])==1
    again=ere.scan(source);again['settings']['reserve_bytes']=0;review=ere.compare_plan(again)
    other=next(r['key'] for r in review if r['requirement_id']=='01-2')
    pid=core.rows('SELECT photo_id FROM evidence')[0]['photo_id']
    # A manual association made after preview must invalidate the review.
    core.associate(pid,2,'01-2')
    item=next(i for i in again['items'] if i['key']==other)
    different,_=core.import_photo((source/'crianca sintetica alfa'/'IMG_123.jpg').read_bytes(),'synthetic.jpg')
    core.associate(different,item['student_id'],'01-2')
    with pytest.raises(ValueError,match='alterada'):ere.synchronize_plan(again,[other],confirmed=True)


def test_cover_full_name_center_and_two_lines(external):
    from src.template_editor import model
    from PIL import Image
    import io
    data=io.BytesIO();Image.new('RGB',(941,1671),'white').save(data,format='PNG')
    template=model.new_template(model.import_background(data.getvalue()),0,'Capa sintética')
    template['regions']=[dict(id='name',type='student_name',x=.2,y=.4,width=.45,height=.04,
        source=dict(kind='student_name'),text_style=dict(font_family='Arial',font_size=40,align='left'))]
    core.save_student('300','CRIANÇA SINTÉTICA COM NOME COMPLETO MUITO LONGO PARA A CAPA')
    sid=core.rows("SELECT id FROM students WHERE registration='300'")[0]['id']
    draft,metrics,warnings=layout_template(template,sid)
    region=draft['regions'][0];m=metrics['name']
    assert is_cover_name(draft,region) and region['x']+region['width']/2==pytest.approx(.5)
    assert region['text_style']['align']=='center' and region['text_style']['weight']=='bold'
    assert len(m['lines'])==2 and not m['horizontal_overflow'] and not warnings
    assert region['y']+region['height']<=.46+1e-9
    assert m['text']==core.rows('SELECT name FROM students WHERE id=?',(sid,))[0]['name']
    assert template['regions'][0]['x']==.2


def test_operator_identity_confirmation_survives_new_scan(external):
    source,_,photo=external
    folder=source/'PASTA CONFIRMADA';folder.mkdir()
    (folder/'CAPA_F01.jpg').write_bytes(photo('sample.jpg','orange').read_bytes())
    plan=ere.scan(source);ere.confirm_identity(plan,folder.name,2)
    again=ere.scan(source)
    owner=next(f for f in again['folders'] if f['folder']==folder.name)
    assert owner['student_id']==2 and owner['identity_status']=='operator_confirmed'


def test_reconciliation_studio_review_and_sync(external):
    from streamlit.testing.v1 import AppTest
    source,_,_=external
    plan=ere.scan(source);plan['settings']['reserve_bytes']=0
    ere.atomic_json(ere.private_plan_path(plan['run']),plan)
    app=AppTest.from_file('app.py',default_timeout=30).run()
    app.sidebar.radio[0].set_value('Reconciliar fotografias').run()
    next(b for b in app.button if b.label=='Comparar com as evidências atuais').click().run()
    assert not app.exception
    next(c for c in app.checkbox if c.label=='Validei as associações e as substituições indicadas').check().run()
    next(b for b in app.button if b.label.startswith('Sincronizar ')).click().run()
    assert not app.exception and len(core.rows('SELECT * FROM evidence'))==3
    assert all(r['state']=='Recebida' for r in core.rows('SELECT state FROM evidence'))


def test_export_fingerprint_rejects_changed_local_pixels(external):
    from src.portfolio_composition import input_fingerprint
    source,_,_=external
    plan=ere.scan(source);plan['settings']['reserve_bytes']=0
    key=next(r['key'] for r in ere.compare_plan(plan) if r['requirement_id']=='01-1')
    ere.synchronize_plan(plan,[key],confirmed=True)
    ere.approve_batch(plan,[key],confirmed=True)
    assert input_fingerprint(1,{})
    photo=core.rows('SELECT path FROM photos')[0]
    core.photo_path(photo['path']).write_bytes(b'corrupt synthetic pixels')
    with pytest.raises(ValueError,match='integridade'):input_fingerprint(1,{})
