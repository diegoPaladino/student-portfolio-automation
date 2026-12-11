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
