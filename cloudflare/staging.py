"""Synthetic-only Cloudflare homologation. Never reads school data or credentials.

Run prepare with an ignored output directory and an existing D1 ID. Wrangler
commands use the operator's existing OAuth; no credential files are read here.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import ssl
import subprocess
import time
from datetime import datetime, timezone
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
VERSION = '4.173.1'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding='utf8')


def run(directory, *args):
    env = dict(os.environ, npm_config_offline='true', WRANGLER_HIDE_BANNER='true',
               WRANGLER_SEND_METRICS='false', CI='true')
    start = time.time()
    result = subprocess.run(['npx.cmd', 'wrangler@'+VERSION, *map(str,args)],
                            cwd=ROOT, env=env, capture_output=True, text=True,
                            encoding='utf8', errors='replace', timeout=240)
    # Keep command evidence private, sanitized and free of raw credential values.
    output = (result.stdout + result.stderr).replace(str(ROOT), '[WORKSPACE]')
    output = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', '[EMAIL OMITTED]', output)
    record = dict(time=datetime.now(timezone.utc).isoformat(), command=['npx', 'wrangler@'+VERSION, *map(str,args)],
                  exit_code=result.returncode, elapsed=round(time.time()-start,2), output=output)
    record['command'] = [part.replace(str(ROOT), '[WORKSPACE]') for part in record['command']]
    with (directory/'commands.jsonl').open('a',encoding='utf8') as file:
        file.write(json.dumps(record, ensure_ascii=False)+'\n')
    print(json.dumps({k:record[k] for k in ('command','exit_code','elapsed')}), flush=True)
    if result.returncode:
        print(output[-3500:], flush=True)
        raise RuntimeError('Wrangler command failed; sanitized evidence retained')
    return output


def prepare(directory, database_id):
    from PIL import Image, ImageDraw
    directory.mkdir(parents=True, exist_ok=True)
    if (directory/'synthetic-access.json').exists():
        raise ValueError('Existing run preserved; reuse it or select a new ignored directory')
    # Source-controlled public assets only; never traverse private publication packages.
    files = subprocess.check_output(['git','-c','safe.directory='+ROOT.as_posix(),
                                     'ls-files','web'], cwd=ROOT).decode().splitlines()
    pages = directory/'pages'
    for name in files:
        source=ROOT/name
        target=pages/Path(name).relative_to('web')
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(source,target)
    index=pages/'index.html'
    index.write_text(index.read_text('utf8').replace('<html lang="pt-BR">', '<html lang="pt-BR" data-access-mode="key">'),encoding='utf8')
    # Pages bundles these modules on upload; the build step also performs dry-run.
    shutil.copyfile(ROOT/'cloudflare/pages-entry.js',pages/'_worker.js')
    shutil.copyfile(ROOT/'cloudflare/worker.js',pages/'worker.js')
    # worker.js is bundled server code, excluded from static upload via _worker.js directory.
    worker_dir=pages/'_worker.js'
    worker_dir.unlink()
    worker_dir.mkdir()
    shutil.copyfile(ROOT/'cloudflare/pages-entry.js',worker_dir/'index.js')
    shutil.move(str(pages/'worker.js'),str(worker_dir/'worker.js'))
    for name in ('paired-worker.js','upload-worker.js'):
        shutil.copyfile(ROOT/'cloudflare'/name,worker_dir/name)
    save(pages/'_routes.json',{'version':1,'include':['/*'],'exclude':[]})
    template=(ROOT/'cloudflare/pages.wrangler.toml.example').read_text('utf8')
    (directory/'wrangler.toml').write_text(template.replace('REPLACE_WITH_EXISTING_D1_ID',database_id),encoding='utf8')
    (directory/'dryrun.toml').write_text('name = "dipe-2026-homolog"\nmain = "pages/_worker.js/index.js"\ncompatibility_date = "2026-12-01"\nworkers_dev = false\npreview_urls = false\n',encoding='utf8')
    subjects=[]
    sql=['PRAGMA foreign_keys=ON;']
    now=int(time.time())
    for number,color in enumerate(('#197d91','#c56824'),1):
        subject=secrets.token_hex(16); release=secrets.token_hex(16)
        folder=directory/'objects'/'releases'/subject/release
        folder.mkdir(parents=True)
        image=Image.new('RGB',(600,800),color); draw=ImageDraw.Draw(image)
        draw.rectangle((90,150,510,550),fill='#f3ebdc')
        draw.text((130,210),f'SYNTHETIC PORTFOLIO {number}',fill='#172d39')
        draw.ellipse((220,320,380,480),fill=color)
        raw=io.BytesIO();image.save(raw,format='WEBP',quality=85)
        asset=digest(raw.getvalue())+'.webp';(folder/asset).write_bytes(raw.getvalue())
        pdf=io.BytesIO();image.save(pdf,format='PDF',title=f'Synthetic portfolio {number}')
        (folder/'portfolio.pdf').write_bytes(pdf.getvalue())
        manifest={'schema_version':1,'subject':subject,'release':release,'name':f'Portfolio Ficticio {number}',
                  'modules':[{'project':1,'title':f'Synthetic scene {number}','width':600,'height':800,'asset':asset,
                    'photos':[{'asset':asset,'label':'Synthetic geometric image','box':{'x':.1,'y':.2,'width':.8,'height':.5}}],
                    'text':[{'type':'title','text':'Synthetic homologation only'}]}]}
        save(folder/'manifest.json',manifest)
        inventory={file.name:digest(file.read_bytes()) for file in folder.iterdir()}
        save(folder/'complete.json',{'files':inventory})
        token=secrets.token_urlsafe(32)
        subjects.append({'subject':subject,'release':release,'token':token,'asset':asset,'files':inventory})
        sql.extend([f"INSERT INTO subjects VALUES ('{subject}','{release}') ON CONFLICT(subject) DO NOTHING;",
                    f"INSERT INTO tokens VALUES ('{digest(token.encode())}','{subject}',{now+184*86400},0) ON CONFLICT(verifier) DO NOTHING;"])
    expired=secrets.token_urlsafe(32); revoked=secrets.token_urlsafe(32)
    for token,expires,flag in ((expired,now-60,0),(revoked,now+86400,1)):
        sql.append(f"INSERT INTO tokens VALUES ('{digest(token.encode())}','{subjects[0]['subject']}',{expires},{flag}) ON CONFLICT(verifier) DO NOTHING;")
    (directory/'seed.sql').write_text('\n'.join(sql),encoding='utf8')
    save(directory/'synthetic-access.json',{'subjects':subjects,'expired_token':expired,'revoked_token':revoked})
    inventory={p.relative_to(pages).as_posix():digest(p.read_bytes()) for p in pages.rglob('*') if p.is_file()}
    save(directory/'public-inventory.json',inventory)
    print(json.dumps({'public_files':len(inventory),'objects':sum(p.is_file() for p in (directory/'objects').rglob('*')),
                      'private_bytes':sum(p.stat().st_size for p in (directory/'objects').rglob('*') if p.is_file())}))


def request(origin,path,token=None,cookie=None,method='GET',body=None,origin_header=True):
    # The Pages edge rejects Python's default agent before reaching the Worker.
    # Use a browser-compatible agent; all application authorization stays enforced.
    headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'}
    if cookie: headers['Cookie']=cookie
    if method=='POST':
        headers['Content-Type']='application/json'
        if origin_header: headers['Origin']=origin
        body=json.dumps(body if body is not None else {'token':token}).encode()
    req=urllib.request.Request(origin+path,data=body,headers=headers,method=method)
    # Wrangler's generated certificate is accepted only for explicit loopback tests.
    context=ssl._create_unverified_context() if origin in ('https://127.0.0.1:8806','https://localhost:8806') else None
    try: result=urllib.request.urlopen(req,timeout=30,context=context)
    except urllib.error.HTTPError as error: result=error
    # HTTPMessage lookups are case-insensitive, as HTTP requires (Pages and the
    # Worker may emit different casing). Preserve that behavior for all checks.
    return result.code,result.headers,result.read()


def verify(directory,origin,lifecycle=False):
    access=json.loads((directory/'synthetic-access.json').read_text('utf8'))
    checks=[]
    def check(name,ok,**evidence):
        checks.append(dict(test=name,status='APROVADO' if ok else 'REPROVADO',**evidence))
        filename='local-tests.json' if origin.startswith(('https://127.0.0.1:','https://localhost:')) else 'remote-tests.json'
        save(directory/filename,{'origin':origin,'timestamp':datetime.now(timezone.utc).isoformat(),'checks':checks})
        print(name,checks[-1]['status'],flush=True)
    def expect(name,path,status,cookie=None,method='GET',token=None,origin_header=True):
        code,headers,body=request(origin,path,token,cookie,method,origin_header=origin_header)
        check(name,code==status,http=code,expected=status)
        if path.startswith('/api/'):
            check(name+' cache',headers.get('Cache-Control')=='no-store',cache=headers.get('Cache-Control'))
        return code,headers,body
    _,headers,body=expect('public frontend','/',200)
    check('strong-key frontend',b'data-access-mode="key"' in body)
    check('frontend CSP',"default-src 'none'" in headers.get('Content-Security-Policy',''))
    for path in ('/api/manifest','/api/resource/'+access['subjects'][0]['asset'],'/api/resource/portfolio.pdf'):
        expect('anonymous '+path.split('/')[-1],path,401)
    for path in ('/portfolio.pdf','/private.html','/releases/'+access['subjects'][0]['subject']+'/manifest.json','/worker.js','/_worker.js'):
        expect('direct private '+path,path,404)
    expect('missing origin','/api/login',403,method='POST',token=access['subjects'][0]['token'],origin_header=False)
    for label,token in (('invalid','invalid'),('expired',access['expired_token']),('revoked',access['revoked_token'])):
        expect(label+' credential','/api/login',401,method='POST',token=token)
    sessions=[]
    for i,subject in enumerate(access['subjects']):
        code,headers,_=expect(f'login {i+1}','/api/login',200,method='POST',token=subject['token'])
        if code!=200 or 'Set-Cookie' not in headers:raise RuntimeError('Synthetic login failed; lifecycle mutations were not attempted')
        value=headers.get('Set-Cookie','');cookie=value.split(';')[0];sessions.append(cookie)
        check(f'cookie policy {i+1}',all(flag in value for flag in ('HttpOnly','Secure','SameSite=Strict','Path=/')))
        _,_,body=expect(f'manifest {i+1}','/api/manifest',200,cookie=cookie)
        try: own=json.loads(body).get('subject')==subject['subject']
        except ValueError: own=False
        check(f'identity {i+1}',own)
        for name,expected in subject['files'].items():
            path='/api/manifest' if name=='manifest.json' else '/api/resource/'+name
            _,headers,body=expect(f'own bytes {i+1} {name}',path,200,cookie=cookie)
            check(f'hash {i+1} {name}',digest(body)==expected)
        other=access['subjects'][1-i]
        expect(f'cross asset {i+1}','/api/resource/'+other['asset'],404,cookie=cookie)
        expect(f'cross subject {i+1}','/api/resource/'+other['subject']+'/'+other['asset'],404,cookie=cookie)
        expect(f'html denial {i+1}','/api/resource/private.html',404,cookie=cookie)
        expect(f'query denial {i+1}','/api/manifest?subject='+other['subject'],403,cookie=cookie)
    if lifecycle:
        verifier=digest(sessions[0].split('=',1)[1].encode())
        # Only the just-created synthetic session can be changed by this verifier.
        sql=directory/'expire-session.sql'
        sql.write_text(f"UPDATE sessions SET expires=0 WHERE verifier='{verifier}';",encoding='utf8')
        run(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',sql,'--config',directory/'wrangler.toml')
        expect('expired active session','/api/manifest',401,cookie=sessions[0])
        verifier=digest(access['subjects'][1]['token'].encode())
        sql=directory/'revoke-token.sql'
        sql.write_text(f"UPDATE tokens SET revoked=1 WHERE verifier='{verifier}';",encoding='utf8')
        run(directory,'d1','execute','portfolio-pedagogico-2026-db','--remote','--file',sql,'--config',directory/'wrangler.toml')
        expect('revoked token kills active session','/api/manifest',401,cookie=sessions[1])
        expect('revoked login','/api/login',401,method='POST',token=access['subjects'][1]['token'])
    expect('logout','/api/logout',200,cookie=sessions[0],method='POST')
    expect('logout session denied','/api/manifest',401,cookie=sessions[0])
    # Fill the remaining per-minute budget without disabling it.
    codes=[]
    for _ in range(11):codes.append(request(origin,'/api/login',token='invalid',method='POST')[0])
    check('atomic rate budget',429 in codes,http_codes=codes)
    if any(item['status']=='REPROVADO' for item in checks):raise RuntimeError('Security verification failed')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['prepare','dry-run','upload','verify'])
    parser.add_argument('--directory',type=Path,required=True)
    parser.add_argument('--database-id')
    parser.add_argument('--origin')
    parser.add_argument('--lifecycle',action='store_true')
    args=parser.parse_args(); directory=args.directory.resolve()
    if ROOT not in directory.parents or directory.relative_to(ROOT).parts[0] not in ('outputs','private_output'):
        parser.error('Use an ignored run directory inside this workspace')
    if args.action=='prepare':
        if not args.database_id:parser.error('--database-id is required')
        prepare(directory,args.database_id)
    elif args.action=='dry-run':
        run(directory,'deploy','--config',directory/'dryrun.toml','--dry-run','--outdir',directory/'dryrun')
    elif args.action=='upload':
        # Upload marker last for every synthetic release. No deletes or public settings.
        for folder in sorted((directory/'objects/releases').glob('*/*')):
            files=sorted(folder.iterdir(),key=lambda path:path.name=='complete.json')
            for file in files:
                key=file.relative_to(directory/'objects').as_posix()
                mime='application/json' if file.suffix=='.json' else 'application/pdf' if file.suffix=='.pdf' else 'image/webp'
                run(directory,'r2','object','put','portfolio-pedagogico-2026/'+key,'--remote','--file',file,'--content-type',mime)
    elif args.action=='verify':
        if not args.origin or not args.origin.startswith('https://'):parser.error('HTTPS --origin required')
        verify(directory,args.origin.rstrip('/'),args.lifecycle)


if __name__=='__main__':main()
