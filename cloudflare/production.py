"""Private preparation and gated, resumable publication. No real upload by default.

The prepare action is read-only on existing school/release data. Credentials and
manifests must be stored in an ignored workspace directory. Reports never print
names, links, codes, secrets, response bodies or external exception strings.
"""
import argparse
import concurrent.futures
import hashlib
import hmac
import http.client
from http.cookies import SimpleCookie
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import sqlite3
import subprocess
import sys
import threading
import time
import unicodedata
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
ALPHABET='ABCDEFGHJKMNPQRSTUVWXYZ23456789'


class UploadHTTPError(RuntimeError):
    def __init__(self,status):self.status=status


def sha(path):
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def atomic(path,value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_name(path.name+'.tmp')
    with temp.open('w',encoding='utf8') as stream:
        json.dump(value,stream,indent=2,ensure_ascii=False);stream.flush();os.fsync(stream.fileno())
    for attempt in range(8):
        try:os.replace(temp,path);break
        except PermissionError:
            if attempt==7:raise
            time.sleep(.05*(attempt+1))


def mac(key,value):return hmac.new(key.encode(),value.encode(),hashlib.sha256).hexdigest()


def code(used):
    while True:
        value=''.join(secrets.choice(ALPHABET) for _ in range(4))
        if value not in used and any(c.isdigit() for c in value) and any(c.isalpha() for c in value):
            used.add(value);return value


def sqltext(value):
    return "'"+str(value).replace("'","''")+"'"


def universal_seed(directory):
    """Prepare HMAC-only lookups from unchanged private credentials; no upload."""
    directory=Path(directory)
    registry=json.loads((directory/'access-private.json').read_text('utf8'))
    realm=registry['realm']
    if realm not in ('homologation','production'):raise ValueError('Invalid access realm')
    pepper=json.loads((directory/'secrets-private.json').read_text('utf8'))['ACCESS_PEPPER']
    used=set();subjects=set();statements=[]
    for entry in registry['credentials']:
        short=entry['code'];subject=entry['subject'];verifier=entry['invite_verifier']
        if entry['expires']<=int(time.time()) or entry.get('status')=='revoked':raise ValueError('Prepared credential is expired or revoked')
        if not re.fullmatch('['+ALPHABET+']{4}',short) or short in used or subject in subjects:raise ValueError('Credential correspondence is not unique')
        if not re.fullmatch('[a-f0-9]{32}',subject) or verifier!=mac(pepper,'link:'+entry['link_secret']):raise ValueError('Credential identity verification failed')
        used.add(short);subjects.add(subject)
        lookup=mac(pepper,'universal:'+realm+':'+short)
        statements.append('INSERT INTO universal_codes(realm,code_lookup,invite,subject) VALUES ('+','.join(map(sqltext,(realm,lookup,verifier,subject)))+') ON CONFLICT(realm,subject) DO UPDATE SET code_lookup=excluded.code_lookup,invite=excluded.invite;')
    path=directory/'universal-codes.sql'
    path.write_text('\n'.join(statements)+'\n',encoding='utf8')
    return path


def validate_real_identity(manifest,reader,student_id,school):
    normalize=lambda value:' '.join(unicodedata.normalize('NFKC',value).casefold().split())
    if normalize(manifest['name']) not in normalize(reader.pages[0].extract_text()):raise ValueError('PDF cover identity does not match manifest')
    count=0
    for chapter in manifest['modules']:
        for photo in chapter['photos']:
            expected=school.get((str(student_id),photo['requirement_id']))
            if expected is None or expected[0]!='Aprovada' or expected[1]!=photo.get('evidence_sha256'):raise ValueError('Published photograph does not match approved school evidence')
            count+=1
    return count


def require_approval(plan,path):
    if plan['kind']=='synthetic':return
    if not path:raise ValueError('Real publication requires the separate operator approval file')
    data=json.loads(Path(path).read_text('utf8'))
    # Confirmations may be declared by the responsible operator. No scanned
    # document or invented independent audit is required by this technical gate.
    for field in ('publication_authorized','institutional_processing_confirmed','international_transfer_confirmed'):
        if data.get(field) is not True:raise ValueError('Required real publication approval is absent')
    if data.get('plan_sha256')!=sha(plan['_path']):raise ValueError('Approval does not match this exact plan')


def build_pages(directory,database_id,realm,job=None):
    pages=directory/'pages';pages.mkdir(parents=True,exist_ok=True)
    names=subprocess.check_output(['git','-c','safe.directory='+ROOT.as_posix(),'ls-files','web'],cwd=ROOT).decode().splitlines()
    names=sorted(set(names+['web/access.js']))
    for name in names:
        dest=pages/Path(name).relative_to('web');dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,dest)
    index=pages/'index.html'
    text=index.read_text('utf8').replace('<html lang="pt-BR">','<html lang="pt-BR" data-access-mode="paired">')
    text=text.replace('<meta charset="utf-8">','<meta charset="utf-8"><script src="/access.js"></script>')
    # The initial HTML already has the final input, even before module loading.
    text=text.replace('Seu código de seis dígitos','Seu código de 4 caracteres')
    text=text.replace('type="password" autocomplete="off" autocapitalize="off"','type="text" autocomplete="off" autocapitalize="characters"')
    text=text.replace('maxlength="6" inputmode="numeric" pattern="[0-9]{6}"','maxlength="4" minlength="4" inputmode="text" pattern="['+ALPHABET+']{4}"')
    text=text.replace('<button type="submit">','<button type="submit" disabled>')
    text=text.replace('id="legacy" type="button"','id="legacy" type="button" hidden')
    text=re.sub(r'(<p class="privacy">).*?(</p>)',r'\1Digite o código que você recebeu da professora.\2',text)
    # Distinct cache keys bypass an older unversioned script already cached by a browser.
    # Source content and authentication remain unchanged.
    for name in ('app.js','access.js','app.css'):
        text=text.replace('"/'+name+'"','"/'+name+'?v='+sha(pages/name)[:16]+'"')
    index.write_text(text,encoding='utf8')
    worker=pages/'_worker.js';worker.mkdir(exist_ok=True)
    for name in ('worker.js','paired-worker.js','upload-worker.js','pages-entry.js'):
        shutil.copyfile(ROOT/'cloudflare'/name,worker/('index.js' if name=='pages-entry.js' else name))
    atomic(pages/'_routes.json',{'version':1,'include':['/*'],'exclude':[]})
    template=(ROOT/'cloudflare/pages.wrangler.toml.example').read_text('utf8').replace('REPLACE_WITH_EXISTING_D1_ID',database_id)
    if realm=='production':template=template.replace('dipe-2026-homolog','dipe-2026-production')
    template+='\n[vars]\nACCESS_MODE = "paired"\nACCESS_REALM = '+json.dumps(realm)+'\n'
    if job:template+='UPLOAD_JOB = '+json.dumps(job)+'\n'
    (directory/'wrangler.toml').write_text(template,encoding='utf8')
    dryrun=template.replace('pages_build_output_dir = "./pages"','main = "pages/_worker.js/index.js"\nworkers_dev = false\npreview_urls = false')
    (directory/'worker-dryrun.toml').write_text(dryrun,encoding='utf8')
    atomic(directory/'public-inventory.json',{p.relative_to(pages).as_posix():sha(p) for p in pages.rglob('*') if p.is_file()})


def prepare(directory,source,database_id,kind,origin):
    if (directory/'plan.json').exists():raise ValueError('Existing prepared plan preserved; use resume or a different directory')
    directory.mkdir(parents=True,exist_ok=True)
    realm='homologation' if kind=='synthetic' else 'production'
    pepper=secrets.token_urlsafe(48);upload_secret=secrets.token_urlsafe(48);job=secrets.token_hex(16);now=int(time.time())
    access=source/'access.sqlite3';mapping={};school={}
    if kind=='real':
        # Read existing publication identities; never issue local operational keys.
        from src import settings
        mapping=json.loads((settings.DATA/'publication-map.json').read_text('utf8'))
        with sqlite3.connect(settings.DB.as_uri()+'?mode=ro',uri=True) as db:
            students={str(row[0]):row[1] for row in db.execute('SELECT id,name FROM students')}
            school={(str(row[0]),row[1]):(row[2],row[3]) for row in db.execute('SELECT e.student_id,e.requirement_id,e.state,p.digest FROM evidence e JOIN photos p ON p.id=e.photo_id')}
    with sqlite3.connect(access.resolve().as_uri()+'?mode=ro',uri=True) as db:releases=db.execute('SELECT subject,active_release FROM subjects ORDER BY subject').fetchall()
    if kind=='real' and len(releases)!=26:raise ValueError('Expected exactly 26 current real releases')
    items=[];deliveries=[];used=set();sql=[];activations=[]
    sql.append('INSERT INTO publication_jobs VALUES ('+','.join(map(sqltext,(job,realm,kind)))+f',{now+7200},0,\'prepared\');')
    for position,(subject,release) in enumerate(releases):
        if not all(re.fullmatch('[a-f0-9]{32}',v or '') for v in (subject,release)):raise ValueError('Invalid release identity')
        folder=source/'releases'/subject/release
        manifest=json.loads((folder/'manifest.json').read_text('utf8'));complete=json.loads((folder/'complete.json').read_text('utf8'))
        if manifest['subject']!=subject or manifest['release']!=release or len(manifest['modules'])!=13:raise ValueError('Release identity or chapter count mismatch')
        student_id=next((key for key,value in mapping.items() if value==subject),str(position+1))
        if kind=='real' and students.get(student_id)!=manifest['name']:raise ValueError('School and manifest identity mismatch')
        from pypdf import PdfReader
        reader=PdfReader(folder/'portfolio.pdf',strict=True)
        if len(reader.pages)!=13:raise ValueError('PDF page count mismatch')
        if kind=='real':validate_real_identity(manifest,reader,student_id,school)
        prefix=f'{realm}/releases/{subject}/{release}/'
        for name,expected in complete['files'].items():
            if not re.fullmatch(r'(?:[a-f0-9]{64}\.webp|portfolio\.pdf|manifest\.json)',name):raise ValueError('Non-publication file in completion inventory')
            file=folder/name
            if sha(file)!=expected:raise ValueError('Release integrity mismatch')
            items.append(dict(key=prefix+name,source=str(file.resolve()),sha256=expected,bytes=file.stat().st_size,marker=False))
        marker=folder/'complete.json';items.append(dict(key=prefix+'complete.json',source=str(marker.resolve()),sha256=sha(marker),bytes=marker.stat().st_size,marker=True))
        link=secrets.token_urlsafe(32);short=code(used);verifier=mac(pepper,'link:'+link)
        code_verifier=mac(pepper,'code:'+verifier+':'+short)
        sql.extend([
            'INSERT INTO paired_releases VALUES ('+','.join(map(sqltext,(realm,subject)))+',NULL) ON CONFLICT(realm,subject) DO NOTHING;',
            'INSERT INTO paired_invites VALUES ('+','.join(map(sqltext,(verifier,realm,subject,code_verifier)))+f',{now+184*86400},0);',
            'INSERT INTO publication_activations VALUES ('+','.join(map(sqltext,(job,subject,release)))+',NULL);'])
        deliveries.append({'internal_student_id':student_id,'name':manifest['name'],'subject':subject,'link_secret':link,'link':origin.rstrip('/')+'/#invite='+link,'code':short,'invite_verifier':verifier,'expires':now+184*86400,'status':'prepared-not-sent','messages':{'link':f"Olá, família!\n\nPreparamos com muito carinho o portfólio de {manifest['name']}, com as memórias, descobertas e conquistas de 2026.\n\nAbra seu link para reviver esses momentos especiais:\n"+origin.rstrip('/')+'/#invite='+link,'code':'Seu código de acesso é: '+short+'\nDigite os quatro caracteres no seu link. Guarde este código com carinho.'}})
        activations.append({'subject':subject,'release':release,'previous_release':None})
    for item in items:
        sql.append('INSERT INTO publication_objects VALUES ('+','.join(map(sqltext,(job,item['key'],item['sha256'])))+f",{item['bytes']},{int(item['marker'])},0);")
    (directory/'seed.sql').write_text('\n'.join(sql),encoding='utf8')
    atomic(directory/'access-private.json',{'realm':realm,'credentials':deliveries,'reissue_policy':'Revoke old invite verifier before issuing a fresh link AND code; never reactivate old invite verifiers'})
    atomic(directory/'secrets-private.json',{'ACCESS_PEPPER':pepper,'UPLOAD_SECRET':upload_secret})
    universal_seed(directory)
    atomic(directory/'approval-required.json',{'plan_sha256':None,'publication_authorized':False,'institutional_processing_confirmed':False,'international_transfer_confirmed':False,'independent_security_approved':False,'human_portfolio_acceptance':False,'evidence_references':[]})
    plan={'schema':1,'job':job,'kind':kind,'realm':realm,'created':now,'upload_capability_expires':now+7200,'portfolios':len(releases),'objects':items,'bytes':sum(i['bytes'] for i in items),'activations':activations,'production_published':False,'database_id':database_id,'source_root':str(source.resolve())}
    atomic(directory/'plan.json',plan)
    approval=json.loads((directory/'approval-required.json').read_text('utf8'));approval['plan_sha256']=sha(directory/'plan.json');atomic(directory/'approval-required.json',approval)
    build_pages(directory,database_id,realm,job if kind=='synthetic' else None)
    plan['public_inventory_sha256']=sha(directory/'public-inventory.json')
    atomic(directory/'plan.json',plan)
    approval['plan_sha256']=sha(directory/'plan.json');atomic(directory/'approval-required.json',approval)
    statements=[]
    for row in activations:
        statements.append('UPDATE paired_releases SET active_release='+sqltext(row['release'])+' WHERE realm='+sqltext(realm)+' AND subject='+sqltext(row['subject'])+' AND NOT EXISTS (SELECT 1 FROM publication_objects WHERE job='+sqltext(job)+' AND verified=0);')
    statements.append('UPDATE publication_jobs SET state=\'activated\' WHERE id='+sqltext(job)+' AND NOT EXISTS (SELECT 1 FROM publication_objects WHERE job='+sqltext(job)+' AND verified=0);')
    (directory/'activate.sql').write_text('\n'.join(statements),encoding='utf8')
    (directory/'rollback.sql').write_text('\n'.join('UPDATE paired_releases SET active_release=NULL WHERE realm='+sqltext(realm)+' AND subject='+sqltext(row['subject'])+';' for row in activations),encoding='utf8')
    print(json.dumps({'prepared':len(releases),'objects':len(items),'bytes':plan['bytes'],'kind':kind,'uploaded':0}),flush=True)


def upload(directory,origin,approval=None):
    path=directory/'plan.json';plan=json.loads(path.read_text('utf8'));plan['_path']=path
    require_approval(plan,approval)
    expires=plan['upload_capability_expires']
    if plan['kind']=='real':
        window=json.loads((directory/'authorization-window.json').read_text('utf8'))
        if window.get('plan_sha256')!=sha(path):raise ValueError('Upload authorization window does not match approved plan')
        expires=window['expires']
    if int(time.time())>=expires:raise ValueError('Upload capability expired; requires an authorized publication retry')
    public=json.loads((directory/'public-inventory.json').read_text('utf8'))
    if sha(directory/'public-inventory.json')!=plan.get('public_inventory_sha256'):raise ValueError('Public inventory no longer matches prepared plan')
    if any(sha(directory/'pages'/name)!=value for name,value in public.items()):raise ValueError('Prepared public bundle changed')
    target=urlsplit(origin)
    if target.scheme!='https' or target.path not in ('','/'):raise ValueError('HTTPS origin required')
    for item in plan['objects']:
        if sha(item['source'])!=item['sha256']:raise ValueError('Prepared source changed; no upload started')
    secret=json.loads((directory/'secrets-private.json').read_text('utf8'))['UPLOAD_SECRET']
    journal=directory/'upload-progress.json';previous=json.loads(journal.read_text('utf8')) if journal.exists() else {'verified':{},'failures':[]}
    lock=threading.Lock();local=threading.local();start=time.monotonic();sent=0
    def send(item):
        nonlocal sent
        signature=mac(secret,plan['job']+':'+item['key'])
        headers={'Authorization':'Upload '+signature,'X-Object-Key':item['key'],'User-Agent':'Mozilla/5.0','Content-Type':'application/octet-stream'}
        # Reuse one TLS connection per worker. Resumption checks existing SHA-256.
        method='HEAD' if item['key'] in previous['verified'] else 'PUT'
        for attempt in range(3):
            try:
                conn=getattr(local,'connection',None)
                if conn is None:conn=http.client.HTTPSConnection(target.netloc,timeout=120);local.connection=conn
                body=None if method=='HEAD' else Path(item['source']).read_bytes()
                conn.request(method,'/ops/upload',body=body,headers=headers)
                result=conn.getresponse();data=result.read()
                if method=='HEAD' and result.status==404:method='PUT';continue
                if result.status!=200:raise UploadHTTPError(result.status)
                if method=='PUT':
                    reply=json.loads(data)
                    if reply.get('sha256')!=item['sha256'] or reply.get('bytes')!=item['bytes']:raise RuntimeError('Upload integrity response mismatch')
                with lock:
                    previous['verified'][item['key']]=item['sha256'];sent+=item['bytes'];elapsed=time.monotonic()-start
                    previous.update(bytes_verified=sent,elapsed=round(elapsed,2),rate_bytes_second=round(sent/max(elapsed,.001)),eta_seconds=round((plan['bytes']-sent)/max(sent/max(elapsed,.001),1)))
                    atomic(journal,previous)
                    print(json.dumps({'verified':len(previous['verified']),'total':len(plan['objects']),'bytes_verified':sent,'eta_seconds':previous['eta_seconds']}),flush=True)
                return
            except Exception as error:
                conn=getattr(local,'connection',None)
                if conn:conn.close();local.connection=None
                if attempt==2:
                    with lock:previous['failures'].append({'key':item['key'],'error_type':type(error).__name__,'http':getattr(error,'status',None)});atomic(journal,previous)
                    raise RuntimeError('Upload failed; private journal retained') from None
                time.sleep(1+attempt)
    for marker in (False,True):
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(send,[i for i in plan['objects'] if i['marker']==marker]))
    atomic(directory/'upload-complete.json',{'job':plan['job'],'verified':len(previous['verified']),'bytes':plan['bytes'],'seconds':round(time.monotonic()-start,2),'all_checksums_verified':True})


def wrangler(directory,*args,allow_exists=False):
    env=dict(os.environ,npm_config_offline='true',WRANGLER_HIDE_BANNER='true',WRANGLER_SEND_METRICS='false',CI='true')
    result=subprocess.run(['npx.cmd','wrangler@4.173.1',*map(str,args)],cwd=directory,env=env,capture_output=True,text=True,encoding='utf8',errors='replace',timeout=300)
    output=(result.stdout+result.stderr).replace(str(ROOT),'[WORKSPACE]')
    output=re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}','[EMAIL OMITTED]',output)
    with (directory/'operations.jsonl').open('a',encoding='utf8') as file:
        file.write(json.dumps({'time':int(time.time()),'command':[str(a).replace(str(ROOT),'[WORKSPACE]') for a in args],'exit_code':result.returncode,'output':output})+'\n')
    if result.returncode and not (allow_exists and 'already exists' in output.lower()):raise RuntimeError('Wrangler operation failed; sanitized private record retained')
    return output


def pages_branch(directory,project):
    """Use the existing Production branch; a guessed name creates only a preview."""
    rows=json.loads(wrangler(directory,'pages','deployment','list','--project-name',project,'--json'))
    branch=next((row.get('Branch') for row in rows if row.get('Environment')=='Production'),None)
    if not branch:raise ValueError('Existing production branch was not confirmed')
    return branch


def publish(directory,origin,approval):
    path=directory/'plan.json';plan=json.loads(path.read_text('utf8'));plan['_path']=path
    require_approval(plan,approval) # Before any command, secret upload or network write.
    if plan['kind']!='real':raise ValueError('Use the explicit synthetic workflow for homologation')
    source=Path(plan['source_root'])
    with sqlite3.connect((source/'access.sqlite3').as_uri()+'?mode=ro',uri=True) as database:
        current=dict(database.execute('SELECT subject,active_release FROM subjects'))
    if current!={item['subject']:item['release'] for item in plan['activations']}:raise ValueError('Local active releases changed after preparation; reprepare and approve')
    # Public origin must already be associated manually; this avoids stranding a
    # real upload behind an absent canonical domain. No DNS permissions needed.
    target=urlsplit(origin)
    if target.scheme!='https' or target.hostname is None or target.path not in ('','/'):raise ValueError('Canonical HTTPS origin required')
    connection=http.client.HTTPSConnection(target.netloc,timeout=30)
    connection.request('GET','/',headers={'User-Agent':'Mozilla/5.0'})
    response=connection.getresponse();body=response.read();connection.close()
    if response.status!=200 or b'data-access-mode="paired"' not in body:raise ValueError('Canonical paired portal is not ready; no real upload started')
    for item in plan['objects']:
        if sha(item['source'])!=item['sha256']:raise ValueError('Private source changed; reprepare and approve')
    # Never silently import twice: resume checks the remote job first.
    status=wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--command',"SELECT id,state FROM publication_jobs WHERE id="+sqltext(plan['job'])+';','--json')
    if 'activated' in status:
        verify_remote(directory,origin,approval)
        return
    current=json.loads(wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--command',"SELECT COUNT(*) AS n FROM paired_releases WHERE realm='production' AND active_release IS NOT NULL;",'--json'))
    if current[0]['results'][0]['n']:
        raise ValueError('A different production activation exists; capture previous pointers and reapprove before any update')
    if plan['job'] not in status:
        wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',directory/'seed.sql')
    wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',universal_seed(directory))
    expires=int(time.time())+7200
    window=directory/'authorize-upload.sql'
    window.write_text('UPDATE publication_jobs SET approved=1,expires='+str(expires)+',state=\'uploading\' WHERE id='+sqltext(plan['job'])+';',encoding='utf8')
    wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',window)
    atomic(directory/'authorization-window.json',{'plan_sha256':sha(path),'expires':expires})
    # Enable only this expiring job in the otherwise-disabled operations handler.
    config=directory/'wrangler.toml';original=config.read_text('utf8')
    if 'UPLOAD_JOB' not in original:config.write_text(original+'UPLOAD_JOB = '+json.dumps(plan['job'])+'\n',encoding='utf8')
    wrangler(directory,'pages','secret','bulk',directory/'secrets-private.json','--project-name','dipe-2026-production')
    wrangler(directory,'pages','deploy','--project-name','dipe-2026-production','--branch',pages_branch(directory,'dipe-2026-production'),'--commit-dirty=true','--commit-message','Approved publication '+plan['job'])
    upload(directory,origin,approval)
    # D1 file import is transactional; no active release changes until every
    # object/marker is verified. Old R2 objects and activation history survive.
    wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',directory/'activate.sql')
    result=wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--command',"SELECT state FROM publication_jobs WHERE id="+sqltext(plan['job'])+';','--json')
    if 'activated' not in result:raise RuntimeError('Activation was not confirmed')
    atomic(directory/'publication-state.json',{'job':plan['job'],'state':'activated-awaiting-remote-family-verification','time':int(time.time()),'objects_verified':len(plan['objects']),'portfolios':plan['portfolios'],'real_data_uploaded':True})
    try:verify_remote(directory,origin,approval)
    except Exception:
        wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',directory/'rollback.sql')
        atomic(directory/'publication-state.json',{'job':plan['job'],'state':'rolled-back-after-remote-verification-failure','real_data_uploaded':True,'active_real_portfolios':0,'time':int(time.time())})
        raise RuntimeError('Remote acceptance failed; active pointers rolled back, objects preserved') from None


def verify_remote(directory,origin,approval=None):
    path=directory/'plan.json';plan=json.loads(path.read_text('utf8'));plan['_path']=path;require_approval(plan,approval)
    registry=json.loads((directory/'access-private.json').read_text('utf8'))['credentials']
    target=urlsplit(origin)
    if target.scheme!='https':raise ValueError('HTTPS verification required')
    results=[]
    for position,entry in enumerate(registry):
        connection=http.client.HTTPSConnection(target.netloc,timeout=90);jar={}
        def call(method,path,payload=None):
            body=None if payload is None else json.dumps(payload).encode()
            headers={'User-Agent':'Mozilla/5.0','Origin':origin,'Cache-Control':'no-store'}
            if body is not None:headers['Content-Type']='application/json'
            if jar:headers['Cookie']='; '.join(key+'='+value for key,value in jar.items())
            connection.request(method,path,body=body,headers=headers);response=connection.getresponse();data=response.read()
            for key,value in response.getheaders():
                if key.lower()=='set-cookie':
                    parsed=SimpleCookie();parsed.load(value)
                    for key,morsel in parsed.items():
                        if morsel['max-age']=='0':jar.pop(key,None)
                        else:jar[key]=morsel.value
            return response.status,{key.lower():value for key,value in response.getheaders()},data
        status,headers,_=call('POST','/api/login',{'code':entry['code']})
        if status==429:
            time.sleep(min(60,max(1,int(headers.get('retry-after','60')))))
            status,headers,_=call('POST','/api/login',{'code':entry['code']})
        if status!=200:raise RuntimeError('Universal login verification failed')
        status,headers,body=call('GET','/api/manifest')
        if status!=200 or json.loads(body)['subject']!=entry['subject']:raise RuntimeError('Remote identity mismatch')
        own=[item for item in plan['objects'] if '/'+entry['subject']+'/' in item['key'] and not item['marker']]
        for item in own:
            name=item['key'].rsplit('/',1)[1]
            status,headers,body=call('GET','/api/manifest' if name=='manifest.json' else '/api/resource/'+name)
            if status!=200 or headers.get('cache-control')!='no-store' or hashlib.sha256(body).hexdigest()!=item['sha256']:raise RuntimeError('Remote file integrity or authorization mismatch')
        other=registry[(position+1)%len(registry)]['subject'];own_names={item['key'].rsplit('/',1)[1] for item in own}
        other_asset=next((item['key'].rsplit('/',1)[1] for item in plan['objects'] if '/'+other+'/' in item['key'] and item['key'].endswith('.webp') and item['key'].rsplit('/',1)[1] not in own_names),None)
        if other_asset and call('GET','/api/resource/'+other_asset)[0]!=404:raise RuntimeError('Remote cross-subject authorization failed')
        if call('GET','/api/resource/'+other+'/portfolio.pdf')[0]!=404:raise RuntimeError('Remote subject manipulation failed')
        if call('POST','/api/logout',{})[0]!=200 or call('GET','/api/manifest')[0]!=401:raise RuntimeError('Remote logout verification failed')
        connection.close();results.append({'position':position+1,'identity':True,'objects':len(own),'sha256':True,'isolation':True,'logout':True})
        atomic(directory/'remote-acceptance.json',{'job':plan['job'],'results':results,'complete':len(results)==len(registry)})
        print(json.dumps({'verified_portfolios':len(results),'total':len(registry)}),flush=True)
        if position<len(registry)-1:time.sleep(7) # Preserve the shared per-client minute budget.
    atomic(directory/'publication-state.json',{'job':plan['job'],'state':'technically-verified-awaiting-authorized-distribution','time':int(time.time()),'portfolios':len(results),'real_data_uploaded':plan['kind']=='real','messages_sent':0})


def reissue(directory,subject,approval):
    path=directory/'plan.json';plan=json.loads(path.read_text('utf8'));plan['_path']=path;require_approval(plan,approval)
    registry=json.loads((directory/'access-private.json').read_text('utf8'))
    item=next((row for row in registry['credentials'] if row['subject']==subject),None)
    if item is None:raise ValueError('Unknown prepared subject')
    pepper=json.loads((directory/'secrets-private.json').read_text('utf8'))['ACCESS_PEPPER']
    link=secrets.token_urlsafe(32);short=code({row['code'] for row in registry['credentials']});verifier=mac(pepper,'link:'+link);expires=int(time.time())+184*86400
    script=directory/('reissue-'+secrets.token_hex(8)+'.sql')
    script.write_text('UPDATE paired_invites SET revoked=1 WHERE realm='+sqltext(plan['realm'])+' AND subject='+sqltext(subject)+';\nINSERT INTO paired_invites VALUES ('+','.join(map(sqltext,(verifier,plan['realm'],subject,mac(pepper,'code:'+verifier+':'+short))))+f',{expires},0);',encoding='utf8')
    wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',script)
    atomic(directory/('retired-delivery-'+secrets.token_hex(8)+'.json'),registry)
    base=item['link'].split('/#',1)[0];item.update(link_secret=link,link=base+'/#invite='+link,code=short,invite_verifier=verifier,expires=expires,status='reissued-not-sent')
    item['messages']={'link':'Acesse o endereço universal da escola e digite o código recebido.','code':'Seu novo código é: '+short}
    atomic(directory/'access-private.json',registry)
    wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',universal_seed(directory))
    with (directory/'credential-events.jsonl').open('a',encoding='utf8') as file:file.write(json.dumps({'time':int(time.time()),'event':'reissued','subject':subject,'previous_invites_revoked':True})+'\n')
    print('Credential reissued privately; previous links and sessions revoked. No message sent.')


def revoke(directory,subject,approval):
    path=directory/'plan.json';plan=json.loads(path.read_text('utf8'));plan['_path']=path;require_approval(plan,approval)
    registry=json.loads((directory/'access-private.json').read_text('utf8'))
    item=next((row for row in registry['credentials'] if row['subject']==subject),None)
    if item is None:raise ValueError('Unknown prepared subject')
    script=directory/('revoke-'+secrets.token_hex(8)+'.sql')
    script.write_text('UPDATE paired_invites SET revoked=1 WHERE realm='+sqltext(plan['realm'])+' AND subject='+sqltext(subject)+';',encoding='utf8')
    wrangler(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',script)
    item['status']='revoked';atomic(directory/'access-private.json',registry)
    with (directory/'credential-events.jsonl').open('a',encoding='utf8') as file:file.write(json.dumps({'time':int(time.time()),'event':'revoked','subject':subject})+'\n')
    print('All subject links and sessions revoked; no object deleted and no message sent.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['prepare','upload','publish','reissue','revoke','verify'])
    parser.add_argument('--directory',type=Path,required=True)
    parser.add_argument('--source',type=Path)
    parser.add_argument('--kind',choices=['real','synthetic'],default='real')
    parser.add_argument('--database-id')
    parser.add_argument('--origin')
    parser.add_argument('--subject')
    parser.add_argument('--approval-file',type=Path)
    args=parser.parse_args();directory=args.directory.resolve()
    if ROOT not in directory.parents or directory.relative_to(ROOT).parts[0] not in ('outputs','private_output'):parser.error('Use an ignored workspace directory')
    if args.action=='prepare':
        if not args.source or not args.database_id or not args.origin:parser.error('Source, origin and existing D1 ID required')
        prepare(directory,args.source.resolve(),args.database_id,args.kind,args.origin)
    elif args.action=='reissue':reissue(directory,args.subject,args.approval_file)
    elif args.action=='revoke':revoke(directory,args.subject,args.approval_file)
    elif args.action=='publish':publish(directory,args.origin,args.approval_file)
    elif args.action=='verify':verify_remote(directory,args.origin,args.approval_file)
    else:upload(directory,args.origin,args.approval_file)


if __name__=='__main__':
    try:main()
    except Exception as error:
        print(json.dumps({'status':'BLOCKED_OR_FAILED','error_type':type(error).__name__,'message':'Operation stopped; existing state preserved. Check approval requirements and private operation evidence.'}),flush=True)
        raise SystemExit(2)
