import json
import shutil
import pytest
from PIL import Image
from src import core,settings
from src import evidence_reconciliation as ere
from test_core import local


@pytest.fixture
def external(local,monkeypatch):
    monkeypatch.setenv('PORTFOLIO_PRIVATE_OUTPUT',str(local/'private'))
    source=local.parent/(local.name+'-external');source.mkdir()
    core.save_student('100','CRIANÇA SINTÉTICA ALFA')
    core.save_student('200','CRIANÇA SINTÉTICA BETA')
    folder=source/'crianca sintetica alfa';folder.mkdir()
    def photo(name,color='red',size=(240,120)):
        path=folder/name
        Image.new('RGB',size,color).save(path)
        return path
    photo('P01_F01.jpg')
    photo('P01_F02.jpg','blue')
    photo('IMG_123.jpg','green')
    photo('P11_F06.jpg','yellow')
    return source,folder,photo


def test_identity_catalog_and_unknowns(external):
    source,folder,_=external
    (source/'programa-classificador').mkdir()
    (source/'CRIANCA SINTETICA BET').mkdir()
    plan=ere.scan(source)
    assert ere.summary(plan)['unambiguous_folders']==1
    assert ere.summary(plan)['ambiguous_folders']==1
    assert len(plan['excluded'])==1
    assert ere.requirement_for('P11_F06.jpg',{'11-6'})=='11-6'
    assert ere.requirement_for('P11_F07.jpg',{'11-6'}) is None
    assert ere.requirement_for('CAPA_F01.JPG',{'00-1'})=='00-1'
    assert ere.requirement_for('P01_F01_copy.jpg',{'01-1'}) is None
    assert ere.summary(plan)['unclassified']==1
    assert not core.rows('SELECT * FROM evidence')


def test_metadata_orientation_and_no_upscale(external):
    _,folder,_=external
    path=folder/'exif.jpg'
    exif=Image.Exif();exif[274]=6;exif[315]='PRIVATE SYNTHETIC AUTHOR'
    Image.new('RGB',(320,160),'red').save(path,exif=exif)
    initial=path.read_bytes()
    content,stats=ere.optimize(path,max_side=1800)
    import io
    with Image.open(io.BytesIO(content)) as image:
        assert image.size==(160,320)
        assert not image.getexif()
        assert not image.info.get('icc_profile')
    assert path.read_bytes()==initial
    with pytest.raises(ValueError):ere.optimize(path,expected_hash='0'*64)


def test_idempotence_explicit_approval_and_previous_decisions(external):
    source,_,_=external
    plan=ere.scan(source);ere.pilot(plan,count=2,reserve_bytes=0)
    ere.pilot(plan,count=1,reserve_bytes=0)
    assert len(plan['pilot_history'])==1
    initial=ere.import_plan(plan)
    assert initial['optimized']==3
    assert initial['unique_derivatives']==3
    assert all(r['state']=='Recebida' for r in core.rows('SELECT state FROM evidence'))
    before=core.rows('SELECT * FROM evidence')
    ere.import_plan(plan)
    assert core.rows('SELECT * FROM evidence')==before
    keys=[i['key'] for i in plan['items'] if i['status']=='imported']
    with pytest.raises(ValueError):ere.approve_batch(plan,keys)
    assert ere.approve_batch(plan,keys,confirmed=True)==3
    assert ere.approve_batch(plan,keys,confirmed=True)==0
    eid=before[0]['id'];core.review(eid,'Rejeitada')
    new=ere.scan(source);ere.pilot(new,count=1,reserve_bytes=0);ere.import_plan(new)
    assert ere.approve_batch(new,[i['key'] for i in new['items']],confirmed=True)==0
    assert core.rows('SELECT state FROM evidence WHERE id=?',(eid,))[0]['state']=='Rejeitada'
    core.unassign(eid)
    again=ere.scan(source);ere.pilot(again,count=1,reserve_bytes=0);ere.import_plan(again)
    assert any(i['status']=='review_removed' for i in again['items'])
    assert len(core.rows('SELECT * FROM evidence'))==2
    assert not core.rows('SELECT * FROM audit_outbox WHERE delivered=0')


def test_storage_guard_and_corruption(external,monkeypatch):
    source,folder,_=external
    (folder/'P02_F01.jpg').write_bytes(b'corrupt')
    plan=ere.scan(source)
    actual=shutil.disk_usage(settings.DATA)
    monkeypatch.setattr(ere.shutil,'disk_usage',lambda path:actual._replace(free=10))
    with pytest.raises(OSError):ere.pilot(plan,reserve_bytes=20)
    assert not core.rows('SELECT * FROM photos')
    monkeypatch.setattr(ere.shutil,'disk_usage',lambda path:actual)
    ere.pilot(plan,count=4,reserve_bytes=0)
    result=ere.import_plan(plan)
    assert result['statuses']['failed']==1
    assert result['optimized']==3
    import sys
    monkeypatch.setattr(sys,'argv',['reconcile','import','--run',plan['run']])
    assert ere.main()==1


def test_conflicts_identity_and_resume_after_commit(external,monkeypatch):
    source,folder,photo=external
    shutil.copyfile(folder/'P01_F01.jpg',folder/'CAPA_F01.jpg')
    other=source/'BET';other.mkdir()
    Image.new('RGB',(20,30),'pink').save(other/'P02_F01.jpg')
    plan=ere.scan(source)
    assert sum(i['status']=='review_conflict' for i in plan['items'])==2
    beta=core.rows("SELECT id FROM students WHERE registration='200'")[0]['id']
    ere.confirm_identity(plan,'BET',beta)
    assert any(i['student_id']==beta and i['status']=='candidate' for i in plan['items'])
    ere.pilot(plan,count=2,reserve_bytes=0)
    real=ere.atomic_json
    def interrupted(path,data):
        if any(i.get('status')=='imported' for i in data.get('items',[])):
            raise KeyboardInterrupt()
        return real(path,data)
    monkeypatch.setattr(ere,'atomic_json',interrupted)
    with pytest.raises(KeyboardInterrupt):ere.import_plan(plan)
    monkeypatch.setattr(ere,'atomic_json',real)
    loaded=json.loads(ere.private_plan_path(plan['run']).read_text())
    ere.import_plan(loaded)
    assert len(core.rows('SELECT * FROM evidence'))==3
    assert len(core.rows('SELECT * FROM evidence_sources'))==3
    assert any(i.get('reused') for i in loaded['items'])


def test_preserve_existing_approval_and_source_changes(external):
    source,folder,_=external
    sid=core.rows("SELECT id FROM students WHERE registration='100'")[0]['id']
    pid,_=core.import_photo((folder/'P01_F01.jpg').read_bytes(),'existing.jpg')
    core.associate(pid,sid,'01-1')
    eid=core.rows('SELECT id FROM evidence')[0]['id'];core.review(eid,'Aprovada')
    plan=ere.scan(source);ere.pilot(plan,count=2,reserve_bytes=0)
    Image.new('RGB',(240,120),'black').save(folder/'P01_F02.jpg')
    result=ere.import_plan(plan)
    assert result['statuses']['review_existing']==1
    assert result['statuses']['failed']==1
    assert core.rows('SELECT * FROM evidence WHERE id=?',(eid,))[0]['state']=='Aprovada'


def test_source_escape_rejected(external):
    source,_,_=external
    plan=ere.scan(source)
    with pytest.raises(ValueError):ere._safe_source(plan,'../outside.jpg')


def test_different_optimization_settings_preserve_prior_derivative(external):
    source,_,_=external
    plan=ere.scan(source);ere.pilot(plan,count=1,reserve_bytes=0);ere.import_plan(plan)
    before=core.rows('SELECT * FROM photos')
    next_plan=ere.scan(source);ere.pilot(next_plan,count=1,quality=70,reserve_bytes=0);ere.import_plan(next_plan)
    assert core.rows('SELECT * FROM photos')==before
    for item in next_plan['items']:
        if item['status']=='imported':
            assert item['derivative']['derivative_sha256']==next(p['digest'] for p in before if p['id']==item['photo_id'])


def test_audit_failure_rolls_back_import(external,monkeypatch):
    source,_,_=external
    plan=ere.scan(source);ere.pilot(plan,count=1,reserve_bytes=0)
    original_audit=core.audit
    def fail(db,kind,entity):
        if kind=='associate':raise ValueError('synthetic rollback')
        return original_audit(db,kind,entity)
    monkeypatch.setattr(core,'audit',fail)
    ere.import_plan(plan)
    assert not core.rows('SELECT * FROM evidence')
    assert not core.rows('SELECT * FROM photos')
    assert not core.rows('SELECT * FROM evidence_sources')
    monkeypatch.setattr(core,'audit',original_audit)
    ere.import_plan(plan)
    assert len(core.rows('SELECT * FROM evidence'))==3


def test_consolidated_studio_approval_is_explicit(external):
    from streamlit.testing.v1 import AppTest
    source,_,_=external
    plan=ere.scan(source);ere.pilot(plan,count=1,reserve_bytes=0);ere.import_plan(plan)
    app=AppTest.from_file('app.py',default_timeout=30).run()
    app.sidebar.radio[0].set_value('Reconciliar fotografias').run()
    assert not app.exception
    approve=next(b for b in app.button if b.label=='Aprovar 3 evidências recebidas')
    assert approve.disabled
    next(c for c in app.checkbox if c.label.startswith('Conferi as associações')).check().run()
    next(b for b in app.button if b.label=='Aprovar 3 evidências recebidas').click().run()
    assert not app.exception
    assert all(r['state']=='Aprovada' for r in core.rows('SELECT state FROM evidence'))


def test_interrupted_inventory_preserves_hashes_and_can_resume(external,monkeypatch):
    source,_,_=external
    original_hash=ere.file_hash
    counter=[0]
    def disconnect(path):
        counter[0]+=1
        if counter[0]==2:
            error=OSError('synthetic changed volume');error.winerror=1006
            raise error
        return original_hash(path)
    monkeypatch.setattr(ere,'file_hash',disconnect)
    plan=ere.scan(source)
    assert plan['phase']=='interrupted'
    assert any(i.get('source_sha256') for i in plan['items'])
    with pytest.raises(ValueError):ere.pilot(plan,reserve_bytes=0)
    counter[0]=0
    def count(path):
        counter[0]+=1
        return original_hash(path)
    monkeypatch.setattr(ere,'file_hash',count)
    resumed=ere.scan(source,resume=plan['run'])
    assert resumed['run']==plan['run'] and resumed['phase']=='scanned'
    assert counter[0]==2  # First successful source hash reused; decode always rechecks it.
    assert len(resumed['items'])==4
