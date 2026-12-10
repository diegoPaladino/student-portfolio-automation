"""Synthetic composition, credential lifecycle, resource isolation and browser checks."""
import copy
import io
import json
import re
import threading
import urllib.error
import urllib.request
from pathlib import Path
import pytest
from PIL import Image
from test_core import local, student, picture
from test_templates import background
from src import core, settings, pedagogy
from src.experience_auth import AccessStore
from src.experience_server import create_server
from src.portfolio_composition import adapt, export_student, export_batch, verify_release, fit_export_text, input_fingerprint
from src.rendering.preview import layout_template
from src.rendering.smart_layout import generate, overlaps
from src.template_editor import model


def test_explicit_export_layout_regeneration_preserves_saved_template(local):
    from src.portfolio_composition import select_templates
    draft=scene(local)
    draft['regions'][1]['source']['requirement_id']='04-1'
    draft['regions'][2]['source']['requirement_id']='04-1'
    saved=model.save_template(draft)
    before={p:p.read_bytes() for p in (local/'templates').rglob('*.json')}
    templates,notes=select_templates(regenerate_projects=[4])
    assert templates[4]['derived_layout_regenerated']
    assert not notes[4]
    photos=[r for r in templates[4]['regions'] if r['type']=='photo']
    assert sorted(r['source']['requirement_id'] for r in photos)==['04-1','04-2']
    captions=[r for r in templates[4]['regions'] if r['type']=='caption']
    for photo in photos:
        number=photo['source']['requirement_id'].split('-')[1]
        caption=next(r for r in captions if r['source']['field_id'].endswith('.caption_'+number))
        assert caption['y']>=photo['y']+photo['height']
        assert abs(caption['x']-photo['x'])<.05
    assert all(p.read_bytes()==content for p,content in before.items())


def test_export_storage_reserve_blocks_before_release(local,tmp_path,monkeypatch):
    from src import portfolio_composition as composition
    sid=student(local)
    usage=composition.shutil.disk_usage(local)
    monkeypatch.setattr(composition.shutil,'disk_usage',lambda path:usage._replace(free=1024))
    with pytest.raises(OSError):export_student(sid,{4:scene(local)},tmp_path/'private')
    assert not (tmp_path/'private/releases').exists()


def test_contrast_aware_draft_protects_body_and_captions_without_mutation(local):
    raw=io.BytesIO();Image.new('RGB',(400,1200),'#233040').save(raw,format='PNG')
    draft=model.new_template(model.import_background(raw.getvalue()),4,'SYNTHETIC DARK ART')
    original=copy.deepcopy(draft)
    generated,notes=generate(draft,contrast_aware=True)
    assert draft==original and not notes
    text=[r for r in generated['regions'] if r['type'] in ('body_text','caption')]
    assert text and all(r['text_style'].get('background','transparent')!='transparent' for r in text)
    from src.rendering.preview import region_layers
    resolved,layers,warnings=region_layers(generated)
    for region in text:
        pixel=layers[region['id']].getpixel((0,0))
        assert min(pixel[:3])>200 and pixel[3]==255  # Actual opaque light backing on dark art.
    assert len([r for r in generated['regions'] if r['type']=='photo'])==2


def test_private_webp_mime_is_independent_of_windows_registry(experience,monkeypatch):
    import mimetypes
    url,store,token,second,one,two,root=experience
    monkeypatch.setattr(mimetypes,'guess_type',lambda name:(None,None))
    with http(url,'/api/login',token) as response:cookie=response.headers['Set-Cookie'].split(';')[0]
    with http(url,'/api/manifest',cookie=cookie) as response:manifest=json.load(response)
    asset=next(p['asset'] for module in manifest['modules'] for p in module['photos'])
    with http(url,'/api/resource/'+asset,cookie=cookie) as response:
        assert response.status==200 and response.headers['Content-Type']=='image/webp'
        body=response.read()
        assert body[:4]==b'RIFF' and body[8:12]==b'WEBP'


def scene(local, count=2):
    draft=model.new_template(model.import_background(background((400,1200))),4,'SYNTHETIC')
    draft['regions']=[dict(id='title',type='title',x=.1,y=.04,width=.8,height=.06,
                          source=dict(kind='pedagogical',field_id='P04.title'),auto_height=True,text_style={})]
    for index in range(count):
        draft['regions'].append(dict(id='photo'+str(index),type='photo',x=.1+index*.28,y=.25,width=.24,height=.18,
                                    source=dict(kind='approved_photo',requirement_id=f'04-{index+1}'),text_style={}))
    return draft


@pytest.mark.parametrize('available',[[],[0],[1],[0,1]])
def test_independent_evidence_and_clean_output(local,available,tmp_path):
    sid=student(local);draft=scene(local)
    for index in available:
        pid,_=core.import_photo(picture(index+12),'synthetic.png')
        core.associate(pid,sid,f'04-{index+1}')
        evidence=core.rows('SELECT id FROM evidence WHERE photo_id=?',(pid,))[0]['id']
        core.review(evidence,'Aprovada')
    original=copy.deepcopy(draft)
    adapted,coverage=adapt(draft,sid)
    assert draft==original
    assert len([r for r in adapted['regions'] if r['type']=='photo'])==len(available)
    assert coverage['approved']==len(available)
    result=export_student(sid,{4:draft},tmp_path/'private')
    folder=tmp_path/'private'/'releases'/result['subject']/result['release']
    manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
    assert len(manifest['modules'][0]['photos'])==len(available)
    assert manifest['modules'][0]['text'][0]['text'].isupper()
    assert verify_release(tmp_path/'private',result['subject'],result['release'])
    assert (folder/'portfolio.pdf').read_bytes().startswith(b'%PDF-')
    assert not result['human_approved'] and not result['publication_ready']
    assert not any(placeholder in json.dumps(manifest) for placeholder in ('AUSENTE','SEM VALOR','SINTÉTICA','registration','photo_id'))
    for file in folder.glob('*.webp'):
        with Image.open(file) as image: assert not image.getexif()


def test_pending_missing_file_and_three_photos(local,tmp_path):
    sid=student(local)
    with core.connection() as db: db.execute("INSERT INTO requirements VALUES ('04-3',4,'Synthetic third',0)")
    draft=scene(local,3)
    ids=[]
    for index in range(3):
        pid,_=core.import_photo(picture(index+30),'synthetic.png');core.associate(pid,sid,f'04-{index+1}')
        evidence=core.rows('SELECT id FROM evidence WHERE photo_id=?',(pid,))[0]['id']
        core.review(evidence,'Aprovada');ids.append((pid,evidence))
    assert len([r for r in adapt(draft,sid)[0]['regions'] if r['type']=='photo'])==3
    core.review(ids[0][1],'Em revisão')
    path=core.photo_path(core.rows('SELECT path FROM photos WHERE id=?',(ids[1][0],))[0]['path'])
    path.unlink()  # Synthetic tmp_path only.
    adapted,coverage=adapt(draft,sid)
    assert len([r for r in adapted['regions'] if r['type']=='photo'])==1
    assert coverage['states']['04-2']=='arquivo indisponível'


def test_individual_claims_and_captions_omitted_without_evidence(local):
    sid=student(local);draft=scene(local)
    for suffix,kind in [('caption_1','caption'),('individual_call','highlight')]:
        draft['regions'].append(dict(id=suffix,type=kind,x=.1,y=.5,width=.8,height=.05,
                                    source=dict(kind='pedagogical',field_id='P04.'+suffix),text_style={}))
    adapted,_=adapt(draft,sid)
    assert all(r['id'] not in ('caption_1','individual_call') for r in adapted['regions'])
    assert len(draft['regions'])==5


def test_smart_layout_preserves_manual_regions_and_order(local):
    draft=scene(local);draft['regions']=[]
    generated,notes=generate(draft)
    model.validate_template(generated)
    assert draft['regions']==[]
    headers=[next(r for r in generated['regions'] if r['source'].get('field_id')=='P04.'+suffix) for suffix in ('title','subtitle','introduction')]
    assert all(a['y']+a['height']<=b['y'] for a,b in zip(headers,headers[1:]))
    assert not any(overlaps(a,b,0) for i,a in enumerate(generated['regions']) for b in generated['regions'][i+1:])
    old=copy.deepcopy(generated)
    again,_=generate(generated)
    assert all(r in again['regions'] for r in old['regions'])


@pytest.mark.parametrize('project,count',[(3,2),(7,2),(8,2),(11,6)])
def test_smart_layout_reserves_space_for_all_photos(local,project,count):
    draft=model.new_template(model.import_background(background((1080,1920))),project,'SYNTHETIC')
    result,notices=generate(draft)
    assert len([r for r in result['regions'] if r['type']=='photo'])==count
    assert not any('fotografia' in message for message in notices)
    model.validate_template(result)


def test_partial_saved_layout_receives_missing_photos_without_moving_text(local):
    draft=model.new_template(model.import_background(background((1080,1920))),4,'SYNTHETIC')
    draft,_=generate(draft)
    draft['regions']=[r for r in draft['regions'] if r['type']!='photo']
    original=copy.deepcopy(draft)
    result,notices=generate(draft)
    assert all(r in result['regions'] for r in original['regions'])
    assert len([r for r in result['regions'] if r['type']=='photo'])==2


def test_derived_typography_expands_without_overwriting_saved_geometry(local):
    sid=student(local);draft=scene(local)
    title=draft['regions'][0]
    title.update(height=.01,auto_height=False)
    title['source']=dict(kind='literal',text='LONG SYNTHETIC TITLE FOR MEASURED WRAPPING')
    title['text_style']=dict(font_size=48)
    original=copy.deepcopy(draft)
    fitted,changes=fit_export_text(draft,sid)
    assert changes and draft==original
    assert fitted['regions'][0]['height']>title['height']
    assert fitted['regions'][0]['text_style']['font_size']==48
    assert not any('texto excede' in warning for warning in layout_template(fitted,sid)[2])
    before=input_fingerprint(sid,{4:draft})
    core.save_student('100','CHANGED SYNTHETIC',sid)
    assert input_fingerprint(sid,{4:draft})!=before


def test_lifecycle_expiry_revocation_renewal_and_rate_limit(tmp_path):
    store=AccessStore(tmp_path/'access');subject='a'*32;store.activate(subject,'b'*32)
    token=store.issue(subject,now=100)
    assert len(token)>=43
    assert token.encode() not in store.path.read_bytes()
    assert store.login('invalid','client',now=100) is None
    session=store.login(token,'client',now=100)
    assert store.authorize(session,now=101)['subject']==subject
    assert store.authorize(session,now=3700) is None
    assert store.login(token,'other',now=100+184*86400) is None
    store.revoke(token)
    assert store.authorize(session,now=101) is None
    new=store.renew(subject)
    assert store.login(new,'new-client')
    for _ in range(10): store.login('invalid','limited')
    assert store.login(new,'limited') is None
    store.revoke_subject(subject)
    assert store.login(new,'new-client') is None


@pytest.fixture
def experience(local,tmp_path):
    sid=student(local);draft=scene(local)
    pid,_=core.import_photo(picture(78),'synthetic.png');core.associate(pid,sid,'04-2')
    core.review(core.rows('SELECT id FROM evidence')[0]['id'],'Aprovada')
    root=tmp_path/'publication'
    one=export_student(sid,{4:draft},root,activate=True)
    core.save_student('200','SECOND SYNTHETIC')
    other=core.rows("SELECT id FROM students WHERE registration='200'")[0]['id']
    two=export_student(other,{4:draft},root,activate=True)
    store=AccessStore(root);token=store.issue(one['subject']);second_token=store.issue(two['subject'])
    server=create_server(root,port=0);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    url=f'http://127.0.0.1:{server.server_port}'
    try: yield url,store,token,second_token,one,two,root
    finally: server.shutdown();server.server_close();thread.join(timeout=5)


def http(url,path,token=None,cookie=None,origin=True):
    headers={}
    data=None
    if token is not None:
        data=json.dumps(dict(token=token)).encode();headers={'Content-Type':'application/json'}
        if origin: headers['Origin']=url
    if cookie: headers['Cookie']=cookie
    request=urllib.request.Request(url+path,data=data,headers=headers)
    try: return urllib.request.urlopen(request,timeout=10)
    except urllib.error.HTTPError as error: return error


def test_http_private_resources_and_cross_student_isolation(experience):
    url,store,token,second_token,one,two,root=experience
    with http(url,'/') as response:
        body=response.read();assert response.status==200 and b'SYNTHETIC' not in body
    assert http(url,'/api/manifest').status==401
    assert http(url,'/api/login',token,origin=False).status==403
    with http(url,'/api/login',token) as response:
        cookie=response.headers['Set-Cookie'].split(';')[0];assert 'HttpOnly' in response.headers['Set-Cookie']
    with http(url,'/api/manifest',cookie=cookie) as response:
        manifest=json.loads(response.read());assert manifest['subject']==one['subject'];assert response.headers['Cache-Control']=='no-store'
    with http(url,'/api/resource/portfolio.pdf',cookie=cookie) as response:
        assert response.status==200 and response.read().startswith(b'%PDF-')
    photo=manifest['modules'][0]['photos'][0]['asset']
    with http(url,'/api/login',second_token) as response: second_cookie=response.headers['Set-Cookie'].split(';')[0]
    assert http(url,'/api/resource/'+photo,cookie=second_cookie).status==404
    assert http(url,'/api/resource/'+photo).status==401
    assert http(url,'/api/resource/../../access.sqlite3',cookie=cookie).status==404
    assert http(url,'/private_output/access.sqlite3').status==404
    assert http(url,'/api/manifest?student='+two['subject'],cookie=cookie).status==404
    store.revoke(token)
    assert http(url,'/api/resource/'+photo,cookie=cookie).status==401


def test_pdf_version_integrity_and_resumable_batch(local,tmp_path):
    sid=student(local);model.save_template(scene(local))
    root=tmp_path/'batch'
    run,state=export_batch(root)
    first=state['items'][str(sid)]
    assert first['status']=='complete'
    _,second=export_batch(root,resume=run.stem)
    assert second['items'][str(sid)]['release']==first['release']
    folder=root/'releases'/first['subject']/first['release']
    (folder/'portfolio.pdf').write_bytes(b'corrupted synthetic file')
    assert not verify_release(root,first['subject'],first['release'])
    _,third=export_batch(root,resume=run.stem)
    assert third['items'][str(sid)]['release']!=first['release']
    assert folder.exists()  # Corrupt version preserved for diagnosis, never overwritten.


def test_experience_chromium(experience):
    playwright=pytest.importorskip('playwright.sync_api')
    url,store,token,second,one,two,root=experience
    with playwright.sync_playwright() as p:
        try: browser=p.chromium.launch(headless=True)
        except playwright.Error: pytest.skip('Chromium not installed')
        try:
            measurements=[]
            for viewport in ({'width':390,'height':844},{'width':1440,'height':1000}):
                page=browser.new_page(viewport=viewport,reduced_motion='reduce')
                errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
                page.goto(url)
                output=settings.ROOT/'outputs';output.mkdir(exist_ok=True)
                if viewport['width']==390: page.screenshot(path=str(output/'experience-portal-synthetic.png'))
                page.locator('#legacy').click();page.locator('#token').fill(token);page.get_by_role('button',name='Abrir memórias').click()
                page.locator('#experience').wait_for(state='visible')
                if viewport['width']==390: page.screenshot(path=str(output/'experience-mobile-synthetic.png'))
                measurements.append(dict(viewport=viewport,synthetic=True,resources=page.evaluate('performance.getEntriesByType("resource").length'),elapsed_ms=page.evaluate('performance.now()')))
                page.evaluate('scrollTo(0,document.documentElement.scrollHeight)')
                playwright.expect(page.locator('.progress')).to_have_attribute('aria-valuenow','100')
                page.locator('#index summary').click()
                page.locator('#index a').first.click()
                assert not page.locator('#index').evaluate('element=>element.open')
                page.locator('.photo-hotspot').click();assert page.locator('#lightbox').is_visible()
                page.keyboard.press('Escape');assert not page.locator('#lightbox').is_visible()
                page.locator('#reading').click();assert page.locator('.reading-text').is_visible()
                page.locator('#reduce').check();assert page.locator('body').get_attribute('class')=='reading reduced'
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                with page.expect_download() as download: page.locator('#pdf').click()
                assert download.value.suggested_filename=='portfolio-2026.pdf'
                page.locator('#logout').click();page.locator('#portal').wait_for(state='visible')
                assert not errors
                page.close()
            (settings.ROOT/'outputs/experience-synthetic-performance.json').write_text(json.dumps(measurements,indent=2),encoding='utf-8')
        finally: browser.close()


def test_worker_adapter_with_local_d1_r2_emulation(experience):
    """Execute actual Worker module in Chromium; this is not a Cloudflare runtime test."""
    import base64
    playwright=pytest.importorskip('playwright.sync_api')
    url,store,token,second,one,two,root=experience
    manifest=json.loads((root/'releases'/one['subject']/one['release']/'manifest.json').read_text(encoding='utf-8'))
    photo=manifest['modules'][0]['photos'][0]['asset']
    def d1(sql,args,first):
        with store.connect() as db:
            cursor=db.execute(sql,args)
            row=cursor.fetchone() if first else None
            return dict(row) if row else None
    def r2(key):
        file=root/key
        if not file.resolve().is_relative_to(root.resolve()) or not file.is_file(): return None
        return base64.b64encode(file.read_bytes()).decode('ascii')
    with playwright.sync_playwright() as p:
        try: browser=p.chromium.launch(headless=True)
        except playwright.Error: pytest.skip('Chromium not installed')
        try:
            page=browser.new_page();page.goto(url)
            page.expose_function('localD1',d1);page.expose_function('localR2',r2)
            page.route('**/worker-under-test.js',lambda route:route.fulfill(status=200,content_type='text/javascript',body=(settings.ROOT/'cloudflare/worker.js').read_text(encoding='utf-8')))
            checks=page.evaluate('''async ({token,second,photo})=>{
              // A browser Response hides Set-Cookie; Workers expose it server-side.
              // Retain the Worker response shape when emulating that boundary.
              globalThis.Response=class {constructor(body,{status,headers}){this.body=body;this.status=status;this.headers=headers;}};
              const worker=(await import('/worker-under-test.js')).default;
              const env={ACCESS_DB:{prepare(sql){return {bind(...args){return {first(){return window.localD1(sql,args,true)},run(){return window.localD1(sql,args,false)}}}}}},
              PRIVATE_PORTFOLIOS:{async get(key){const raw=await window.localR2(key);if(raw===null)return null;const data=Uint8Array.from(atob(raw),c=>c.charCodeAt(0));return {body:data,json:async()=>JSON.parse(new TextDecoder().decode(data))}}}};
              // Use a Worker-shaped request: browser Request filters Origin/Cookie headers.
              const req=(path,body,cookie,origin='https://portfolio.test')=>({url:'https://portfolio.test'+path,method:body?'POST':'GET',headers:new Headers({...(body?{'Content-Type':'application/json','Origin':origin}:{}),...(cookie?{'Cookie':cookie}:{}),'CF-Connecting-IP':'worker-synthetic'}),body:body?new Blob([JSON.stringify(body)]).stream():null});
              const call=(path,body,cookie,origin)=>worker.fetch(req(path,body,cookie,origin),env);
              const statuses=[];
              statuses.push((await call('/api/manifest')).status);
              statuses.push((await call('/api/login',{token},null,'https://evil.test')).status);
              statuses.push((await call('/api/login',{token:'invalid'})).status);
              const login=await call('/api/login',{token});statuses.push(login.status);
              if(login.status!==200)return {statuses,security:false};
              const cookie=login.headers.get('Set-Cookie');
              const security=['Secure','HttpOnly','SameSite=Strict'].every(flag=>cookie.includes(flag));
              statuses.push((await call('/api/manifest',null,cookie)).status);
              statuses.push((await call('/api/resource/'+photo,null,cookie)).status);
              statuses.push((await call('/api/resource/portfolio.pdf',null,cookie)).status);
              const other=await call('/api/login',{token:second});
              statuses.push((await call('/api/resource/'+photo,null,other.headers.get('Set-Cookie'))).status);
              statuses.push((await call('/api/logout',{},cookie)).status);
              statuses.push((await call('/api/manifest',null,cookie)).status);
              return {statuses,security};
            }''',dict(token=token,second=second,photo=photo))
            assert checks==dict(statuses=[401,403,401,200,200,200,200,404,200,401],security=True)
        finally: browser.close()
