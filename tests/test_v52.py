"""Synthetic V5.2 migration, abuse controls, typography and browser acceptance support."""
import hashlib
import json
import threading
from pathlib import Path
import pytest
from PIL import Image, ImageDraw
from test_core import local
from test_experience import experience, http
from src.experience_auth import AccessStore
from src.rendering import contrast,typography
from src import settings


def solve(challenge):
    return next(str(i) for i in range(1000000) if hashlib.sha256((challenge['nonce']+':'+str(i)).encode()).hexdigest().startswith('000'))


def enter(store,code,client,now):
    challenge=store.challenge(client,now=now)
    assert challenge
    return store.login_code(code,client,challenge['nonce'],solve(challenge),now=now)


def test_code_migration_leading_zero_and_lifecycle(tmp_path,monkeypatch):
    store=AccessStore(tmp_path);subject='a'*32;store.activate(subject,'b'*32)
    legacy=store.issue(subject,now=100)
    monkeypatch.setattr('src.experience_auth.secrets.randbelow',lambda n:123)
    code=store.issue_code(subject,now=100)
    assert code=='000123'
    session=enter(store,code,'synthetic',100)
    assert store.authorize(session,now=101)['subject']==subject
    assert store.login(legacy,'legacy',now=101)
    assert not store.login_code(code,'synthetic',now=102)  # Proof cannot be omitted.
    assert not enter(store,code,'expired',100+185*86400)
    with pytest.raises(ValueError):store.issue_code(subject,now=110)
    monkeypatch.setattr('src.experience_auth.secrets.randbelow',lambda n:456)
    fresh=store.issue_code(subject,renew=True,now=120)
    assert not store.authorize(session,now=121)
    assert not enter(store,code,'old',121)
    assert enter(store,fresh,'new',121)
    assert store.login(legacy,'legacy-2',now=121)  # Migration preserves old high-entropy credentials.
    store.revoke_subject(subject)
    assert not enter(store,fresh,'revoked',130)


def test_code_global_budget_survives_ip_rotation_and_restart(tmp_path):
    store=AccessStore(tmp_path);store.activate('a'*32,'b'*32);store.issue_code('a'*32,now=100)
    for i in range(60):
        now=100+i*61
        assert not enter(store,'9999999',str(i),now)
    store=AccessStore(tmp_path)
    assert not enter(store,'000000','rotated',4000)
    with store.connect() as db:
        assert db.execute("SELECT failures FROM code_limits WHERE bucket='global-day'").fetchone()[0]==60
        assert not any('000000' in str(row) for row in db.execute('SELECT * FROM code_limits'))


def test_code_proof_replay_and_progressive_delay(tmp_path):
    store=AccessStore(tmp_path);store.activate('a'*32,'b'*32);code=store.issue_code('a'*32,now=100)
    c=store.challenge('one',now=100);proof=solve(c)
    assert not store.login_code(code,'different',c['nonce'],proof,now=100)
    assert not store.login_code(code,'one',c['nonce'],proof,now=101)
    c=store.challenge('one',now=101)
    assert not store.login_code(code,'one',c['nonce'],solve(c),now=101)
    assert enter(store,code,'one',104)


def test_code_only_revocation_preserves_legacy(tmp_path):
    store=AccessStore(tmp_path);subject='a'*32;store.activate(subject,'b'*32)
    legacy=store.issue(subject,now=100);code=store.issue_code(subject,now=100)
    session=enter(store,code,'numeric',101)
    store.revoke_code(subject)
    assert not store.authorize(session,now=102)
    assert not enter(store,code,'revoked',103)
    assert store.login(legacy,'legacy',now=103)


def test_missing_pepper_fails_closed_without_silent_replacement(tmp_path):
    store=AccessStore(tmp_path);subject='a'*32;store.activate(subject,'b'*32)
    legacy=store.issue(subject,now=100);code=store.issue_code(subject,now=100)
    (tmp_path/'access-code.pepper').unlink()  # Synthetic temporary key only.
    assert not enter(store,code,'missing-key',101)
    assert not (tmp_path/'access-code.pepper').exists()
    with pytest.raises(ValueError):store.issue_code(subject,renew=True,now=102)
    assert store.login(legacy,'legacy',now=103)


def test_numeric_cli_skips_existing_codes_without_renewal(experience,monkeypatch):
    from src import portfolio_cli
    url,store,token,second,one,two,root=experience
    monkeypatch.setattr(portfolio_cli,'output_root',lambda:root)
    monkeypatch.setattr('sys.argv',['portfolio_cli','issue-codes','--validated-local'])
    assert portfolio_cli.main()==0
    files=list(root.glob('access-code-delivery-*.json'));assert len(files)==1
    values=json.loads(files[0].read_text());assert len(values)==2
    assert all(len(row['code'])==6 and row['code'].isascii() and row['code'].isdigit() for row in values.values())
    original=files[0].read_bytes()
    assert portfolio_cli.main()==0
    assert len(list(root.glob('access-code-delivery-*.json')))==1 and files[0].read_bytes()==original
    assert store.login(token,'legacy-still-valid')


def test_atce_textured_art_uses_outline_without_panels():
    art=Image.new('RGB',(1080,500),'black');draw=ImageDraw.Draw(art)
    for x in range(0,1080,8):draw.rectangle((x,0,x+3,499),fill='white')
    region=dict(type='body_text',x=.1,y=.1,text_style=dict(font_family='Nunito',font_size=32))
    metrics=typography.text_metrics('A\u00e7\u00e3o, mem\u00f3rias e descobertas.',region['text_style'],800)
    layer,report=contrast.render_text(art,region,metrics,800,100)
    assert report and all(r['outlined'] and r['outline_ratio']>=4.5 for r in report)
    assert layer.getpixel((0,0))[3]==0 and layer.getpixel((799,99))[3]==0
    assert contrast.ratio((0,0,0),(255,255,255))==21


def test_registry_png_svg_allowlist_without_directory_exposure(tmp_path,monkeypatch):
    from src.experience_server import create_server
    public=tmp_path/'web/art';public.mkdir(parents=True)
    Image.new('RGBA',(10,10),(20,80,100,50)).save(public/'layer.png')
    (public/'layer.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
    (public/'unlisted.png').write_bytes(b'private synthetic bytes')
    (public/'registry.json').write_text(json.dumps(dict(assets=[dict(src='/art/layer.png',parts=[dict(src='/art/layer.svg')])])))
    monkeypatch.setattr(settings,'ROOT',tmp_path)
    server=create_server(tmp_path/'access',port=0)
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    url=f'http://127.0.0.1:{server.server_port}'
    try:
        with http(url,'/art/layer.png') as r:assert r.status==200 and r.headers['Content-Type']=='image/png'
        with http(url,'/art/layer.svg') as r:assert r.status==200 and r.headers['Content-Type']=='image/svg+xml'
        assert http(url,'/art/unlisted.png').status==404
        assert http(url,'/art/../access/access.sqlite3').status==404
    finally:server.shutdown();server.server_close();thread.join(timeout=5)


def test_v52_numeric_browser_gallery_and_pdf(experience):
    pw=pytest.importorskip('playwright.sync_api')
    from pypdf import PdfReader
    url,store,token,second,one,two,root=experience
    code=store.issue_code(one['subject'])
    gallery=settings.ROOT/'outputs/v5-2-synthetic';gallery.mkdir(parents=True,exist_ok=True)
    with pw.sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        try:
            for width in (360,390,768,1440):
                page=browser.new_page(viewport=dict(width=width,height=900))
                errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
                page.goto(url);page.locator('.portal-art img').first.wait_for()
                assert page.locator('#token').get_attribute('inputmode')=='numeric'
                page.screenshot(path=str(gallery/f'portal-{width}.png'))
                page.locator('#token').fill(code);page.get_by_role('button',name='Abrir mem\u00f3rias').click()
                page.locator('#experience').wait_for(state='visible',timeout=60000)
                assert page.locator('.content-plane').count()==1
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                page.screenshot(path=str(gallery/f'story-{width}.png'))
                page.locator('.photo-hotspot').click();page.locator('#zoom-in').click()
                assert '1.5' in page.locator('#lightbox img').get_attribute('style')
                page.keyboard.press('ArrowRight');page.keyboard.press('Escape')
                pw.expect(page.locator('.photo-hotspot')).to_be_focused()
                assert not page.locator('html').evaluate('e=>e.classList.contains("photo-open")')
                page.locator('#reduce').check()
                assert page.locator('.portal-art img').first.evaluate('e=>getComputedStyle(e).animationName')=='none'
                with page.expect_download() as download:page.locator('#pdf').click()
                target=gallery/f'download-{width}.pdf';download.value.save_as(target)
                pdf=PdfReader(target,strict=True);assert len(pdf.pages)==1
                assert pdf.pages[0].extract_text().strip()
                fonts=pdf.pages[0]['/Resources']['/Font']
                assert any('/FontFile2' in obj.get_object()['/FontDescriptor'].get_object() for obj in fonts.values() if '/FontDescriptor' in obj.get_object())
                if width==1440:
                    registry=json.loads((settings.ROOT/'web/art/registry.json').read_text(encoding='utf-8'))
                    registry['assets'].append(dict(id='layered-demo',src='/art/book.webp',pivot=[.5,.5],dimensions=[100,100],motion='sway',duration=3,hideComposite=True,
                        parts=[dict(src='/art/book.webp',pivot=[.2,.5],box=[0,0,1,1],motion='spin',duration=2)]))
                    page.route('**/art/registry.json',lambda route:route.fulfill(json=registry))
                    page.evaluate('''async()=>{const m=await import('/decorations.js');await m.loadAssets();const node=m.ornament('layered-demo');node.id='layered-test';node.style.width='120px';node.style.left='20px';node.style.top='20px';document.body.append(node)}''')
                    pw.expect(page.locator('#layered-test .asset-part')).to_have_count(1)
                    assert page.locator('#layered-test').evaluate('e=>e.getBoundingClientRect().height')>0
                    assert page.locator('#layered-test .asset-part').evaluate('e=>e.style.transformOrigin')=='20% 50%'
                    assert page.locator('#layered-test img').first.get_attribute('hidden') is not None
                assert not errors
                page.close()
        finally:browser.close()
    (gallery/'index.html').write_text('<!doctype html><meta charset="utf-8"><title>V5.2 synthetic review</title><h1>Synthetic art-direction review: no student data</h1>'+''.join(f'<h2>{w}px</h2><img style="max-width:100%" src="portal-{w}.png"><img style="max-width:100%" src="story-{w}.png">' for w in (360,390,768,1440)),encoding='utf-8')
