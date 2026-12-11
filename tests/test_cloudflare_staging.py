"""Synthetic packaging boundary and Worker access regression tests; no network."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess

import pytest

ROOT=Path(__file__).resolve().parents[1]


def test_staging_uses_only_tracked_public_assets_and_new_synthetic_objects(tmp_path):
    spec=importlib.util.spec_from_file_location('staging',ROOT/'cloudflare/staging.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    directory=tmp_path/'synthetic'
    module.prepare(directory,'synthetic-database-id')
    access=json.loads((directory/'synthetic-access.json').read_text('utf8'))
    inventory=json.loads((directory/'public-inventory.json').read_text('utf8'))
    assert len(access['subjects'])==2
    assert access['subjects'][0]['subject']!=access['subjects'][1]['subject']
    assert access['subjects'][0]['asset']!=access['subjects'][1]['asset']
    assert 'data-access-mode="key"' in (directory/'pages/index.html').read_text('utf8')
    for subject in access['subjects']:
        assert len(subject['token'])>=40
        assert subject['token'] not in (directory/'seed.sql').read_text('utf8')
        assert all(subject['token'] not in p.read_text('utf8',errors='replace') for p in (directory/'pages').rglob('*') if p.is_file())
    assert not any(name.endswith(('.pdf','.sqlite','.db','.sql')) for name in inventory)
    before=(directory/'synthetic-access.json').read_bytes()
    with pytest.raises(ValueError):module.prepare(directory,'synthetic-database-id')
    assert (directory/'synthetic-access.json').read_bytes()==before


def test_worker_authorizes_each_resource_and_denies_unlisted_or_revoked_access():
    if not shutil.which('node'):pytest.skip('Node required for Worker regression')
    script=r'''
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const source=readFileSync('cloudflare/worker.js','utf8');
const {default:api}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
const subject='a'.repeat(32),release='b'.repeat(32),own='c'.repeat(64)+'.webp',other='d'.repeat(64)+'.webp';
let active=true,calls=0,reads=[];
const env={ACCESS_DB:{prepare(sql){return {bind(...values){
 assert.match(sql,/s\.expires>\?.*t\.expires>\?.*t\.revoked=0/);
 assert.equal(values.length,3);assert.equal(values[1],values[2]);calls++;
 return {async first(){return active?{subject,active_release:release}:null;}};
}};}},PRIVATE_PORTFOLIOS:{async get(key){reads.push(key);if(key.endsWith('complete.json'))return {async json(){return {files:{[own]:'synthetic','portfolio.pdf':'synthetic','manifest.json':'synthetic'}};}};return {body:'SYNTHETIC'};}}};
function req(path,cookie=true){return new Request('https://synthetic.example'+path,{headers:cookie?{Cookie:'portfolio_session='+'e'.repeat(64)}:{}});}
assert.equal((await api.fetch(req('/api/resource/'+own,false),env)).status,401);assert.equal(calls,0);assert.equal(reads.length,0);
let result=await api.fetch(req('/api/resource/'+own),env);assert.equal(result.status,200);assert.equal(result.headers.get('Cache-Control'),'no-store');
assert.deepEqual(reads,['releases/'+subject+'/'+release+'/complete.json','releases/'+subject+'/'+release+'/'+own]);
reads=[];assert.equal((await api.fetch(req('/api/resource/'+other),env)).status,404);assert.equal(reads.length,1);
assert.equal((await api.fetch(req('/api/resource/private.html'),env)).status,404);
assert.equal((await api.fetch(req('/api/resource/portfolio.pdf?subject=other'),env)).status,403);
active=false;reads=[];assert.equal((await api.fetch(req('/api/manifest'),env)).status,401);assert.equal(reads.length,0);
assert.equal((await api.fetch(new Request('https://synthetic.example/api/login',{method:'POST',body:'{}',headers:{'Content-Type':'application/json'}}),env)).status,403);
console.log('Worker authorization regression passed');
'''
    result=subprocess.run(['node','--input-type=module'],input=script,text=True,capture_output=True,cwd=ROOT,timeout=40)
    assert result.returncode==0,result.stderr


def test_pages_wrapper_does_not_serve_private_fallbacks():
    if not shutil.which('node'):pytest.skip('Node required for Worker regression')
    script=r'''
import {readFileSync} from 'node:fs';import assert from 'node:assert/strict';
const source=readFileSync('cloudflare/pages-entry.js','utf8').replace("import api from './worker.js';","const api={fetch:()=>new Response(null,{status:401})};");
const isolated=source.replace("import paired from './paired-worker.js';","const paired=api;").replace("import upload from './upload-worker.js';","const upload={fetch:()=>new Response(null,{status:404})};");
const {default:pages}=await import('data:text/javascript;base64,'+Buffer.from(isolated).toString('base64'));
let assets=0;const env={ASSETS:{fetch:()=>{assets++;return new Response('PUBLIC');}}};
for(const path of ['/portfolio.pdf','/private.html','/releases/a/manifest.json','/worker.js','/_worker.js','/seed.sql'])assert.equal((await pages.fetch(new Request('https://synthetic.example'+path),env)).status,404);
assert.equal(assets,0);assert.equal((await pages.fetch(new Request('https://synthetic.example/'),env)).status,200);assert.equal(assets,1);
assert.equal((await pages.fetch(new Request('https://synthetic.example/api/manifest'),env)).status,401);
for(const path of ['/','/index.html','/app.js?v=synthetic','/access.js?v=synthetic','/app.css?v=synthetic']){
 const result=await pages.fetch(new Request('https://synthetic.example'+path),env);
 assert.equal(result.status,200);
 assert.equal(result.headers.get('Cache-Control'),'no-store, max-age=0');
 assert.equal(result.headers.get('CDN-Cache-Control'),'no-store');
 assert.equal(result.headers.get('Cloudflare-CDN-Cache-Control'),'no-store');
}
'''
    result=subprocess.run(['node','--input-type=module'],input=script,text=True,capture_output=True,cwd=ROOT,timeout=40)
    assert result.returncode==0,result.stderr
