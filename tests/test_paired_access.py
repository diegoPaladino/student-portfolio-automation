"""Directed actual-Worker SQLite tests and local real-publication approval gate."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import pytest
ROOT=Path(__file__).resolve().parents[1]


def test_paired_worker_transactional_lifecycle_and_distributed_limits():
    if not shutil.which('node'):pytest.skip('Node is required for the Worker runtime harness')
    result=subprocess.run(['node','--experimental-sqlite','tests/paired_access_harness.mjs'],cwd=ROOT,capture_output=True,text=True,timeout=45)
    assert result.returncode==0,result.stderr
    assert json.loads(result.stdout)['passed']>=30


def test_four_character_generator_unique_and_approval_bound_to_plan(tmp_path):
    spec=importlib.util.spec_from_file_location('production',ROOT/'cloudflare/production.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    used=set();values=[module.code(used) for _ in range(1000)]
    assert len(set(values))==1000
    assert all(len(v)==4 and all(c in module.ALPHABET for c in v) and any(c.isdigit() for c in v) and any(c.isalpha() for c in v) for v in values)
    path=tmp_path/'plan.json';path.write_text('{}',encoding='utf8');plan={'kind':'real','_path':path}
    with pytest.raises(ValueError):module.require_approval(plan,None)
    approval=tmp_path/'approval.json';approval.write_text(json.dumps({'publication_authorized':True}),encoding='utf8')
    with pytest.raises(ValueError):module.require_approval(plan,approval)
    data={k:True for k in ('publication_authorized','institutional_processing_confirmed','international_transfer_confirmed','independent_security_approved','human_portfolio_acceptance')}
    data.update(plan_sha256=module.sha(path),evidence_references=['synthetic test approval'])
    approval.write_text(json.dumps(data),encoding='utf8');module.require_approval(plan,approval)
    path.write_text('{"changed":true}',encoding='utf8')
    with pytest.raises(ValueError):module.require_approval(plan,approval)


def test_atomic_snapshot_recovers_from_transient_windows_share_violation(tmp_path,monkeypatch):
    spec=importlib.util.spec_from_file_location('production_atomic',ROOT/'cloudflare/production.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    path=tmp_path/'state.json';path.write_text('{"old":true}',encoding='utf8');original=module.os.replace;attempts=[]
    def replace(source,target):
        attempts.append(1)
        if len(attempts)<3:
            assert json.loads(path.read_text('utf8'))=={'old':True}
            raise PermissionError('Synthetic Windows sharing violation')
        return original(source,target)
    monkeypatch.setattr(module.os,'replace',replace);monkeypatch.setattr(module.time,'sleep',lambda _:None)
    module.atomic(path,{'recovered':True})
    assert len(attempts)==3 and json.loads(path.read_text('utf8'))=={'recovered':True}


def test_real_publish_stops_before_any_network_without_approval(tmp_path,monkeypatch):
    spec=importlib.util.spec_from_file_location('publication_gate',ROOT/'cloudflare/production.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    module.atomic(tmp_path/'plan.json',{'kind':'real'})
    def forbidden(*args,**kwargs):pytest.fail('Network must not run before approval')
    monkeypatch.setattr(module,'wrangler',forbidden);monkeypatch.setattr(module.http.client,'HTTPSConnection',forbidden)
    with pytest.raises(ValueError):module.publish(tmp_path,'https://synthetic.example',None)


def test_responsible_declaration_requires_institution_but_not_fabricated_audit(tmp_path):
    spec=importlib.util.spec_from_file_location('declared_approval',ROOT/'cloudflare/production.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    path=tmp_path/'plan.json';module.atomic(path,{'kind':'real'})
    plan={'kind':'real','_path':path}
    approval=tmp_path/'approval.json'
    data={'publication_authorized':True,'institutional_processing_confirmed':False,'international_transfer_confirmed':False,'independent_security_approved':False,'human_portfolio_acceptance':False,'evidence_references':[],'plan_sha256':module.sha(path)}
    module.atomic(approval,data)
    with pytest.raises(ValueError):module.require_approval(plan,approval)
    data.update(institutional_processing_confirmed=True,international_transfer_confirmed=True)
    module.atomic(approval,data);module.require_approval(plan,approval)
    assert not data['independent_security_approved'] and not data['human_portfolio_acceptance']
    path.write_text('{"kind":"real","changed":true}',encoding='utf8')
    with pytest.raises(ValueError):module.require_approval(plan,approval)


def test_universal_seed_reuses_private_codes_and_enforces_unique_lookup(tmp_path):
    import sqlite3
    import hashlib
    spec=importlib.util.spec_from_file_location('universal_seed',ROOT/'cloudflare/production.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    pepper='S'*64;link='A'*43;verifier=module.mac(pepper,'link:'+link)
    row={'code':'K7M4','subject':'a'*32,'invite_verifier':verifier,'link_secret':link,'expires':2000000000,'status':'prepared-not-sent'}
    module.atomic(tmp_path/'access-private.json',{'realm':'homologation','credentials':[row]})
    module.atomic(tmp_path/'secrets-private.json',{'ACCESS_PEPPER':pepper})
    before=hashlib.sha256((tmp_path/'access-private.json').read_bytes()).hexdigest()
    sql=module.universal_seed(tmp_path).read_text('utf8')
    assert 'K7M4' not in sql and link not in sql
    db=sqlite3.connect(':memory:');db.executescript((ROOT/'cloudflare/paired-schema.sql').read_text('utf8'))
    db.execute('INSERT INTO paired_releases VALUES (?,?,?)',('homologation',row['subject'],'b'*32))
    db.execute('INSERT INTO paired_invites VALUES (?,?,?,?,?,0)',(verifier,'homologation',row['subject'],module.mac(pepper,'code:'+verifier+':K7M4'),row['expires']))
    db.executescript(sql);db.executescript(sql)
    assert db.execute('SELECT COUNT(*) FROM universal_codes').fetchone()[0]==1
    assert db.execute('SELECT invite FROM universal_codes WHERE realm=? AND code_lookup=?',('homologation',module.mac(pepper,'universal:homologation:K7M4'))).fetchone()[0]==verifier
    assert hashlib.sha256((tmp_path/'access-private.json').read_bytes()).hexdigest()==before
    other={**row,'subject':'c'*32}
    module.atomic(tmp_path/'access-private.json',{'realm':'homologation','credentials':[row,other]})
    with pytest.raises(ValueError):module.universal_seed(tmp_path)
    db.close()


def test_universal_initial_html_and_existing_pages_branch(tmp_path,monkeypatch):
    import re
    spec=importlib.util.spec_from_file_location('universal_bundle',ROOT/'cloudflare/production.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    module.build_pages(tmp_path,'synthetic-database','homologation')
    html=(tmp_path/'pages/index.html').read_text('utf8')
    field=re.search(r'<input id="token"[^>]+>',html).group()
    assert 'maxlength="4"' in field and 'type="text"' in field and 'disabled' not in field
    assert 'autocapitalize="characters"' in field and 'inputmode="text"' in field
    assert '<button type="submit" disabled>' in html
    assert 'Digite o código que você recebeu da professora.' in html
    import hashlib
    for name in ['app.js','access.js','app.css']:
        digest=hashlib.sha256((tmp_path/'pages'/name).read_bytes()).hexdigest()[:16]
        assert '"/'+name+'?v='+digest+'"' in html
    monkeypatch.setattr(module,'wrangler',lambda *a:json.dumps([{'Environment':'Preview','Branch':'production'},{'Environment':'Production','Branch':'staging'}]))
    assert module.pages_branch(tmp_path,'synthetic-project')=='staging'
