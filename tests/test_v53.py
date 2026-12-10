"""Synthetic V5.3 behavior, collision safety, persistence and local DOB pilot."""
import copy
import hashlib
import json
from pathlib import Path
import pytest
from PIL import Image
from test_core import local
from test_experience import experience, scene
from src import artistic_layer, settings
from src.birthdate_codes import audit, code_for_birthdate, issue_local
from src.experience_auth import AccessStore
from src.template_editor import model
from test_v52 import enter


def test_dob_pilot_isolated_collision_and_legacy(tmp_path):
    root = tmp_path/'pilot'; root.mkdir()
    (root/'LOCAL_DOB_HOMOLOGATION').touch()
    store = AccessStore(root); subject = 'a'*32; store.activate(subject, 'b'*32)
    legacy = store.issue(subject, now=100)
    code = issue_local(root, subject, '03/04/2007', school_access_root=tmp_path/'operational', now=100)
    assert code == '030407'
    assert store.authorize(enter(store, code, 'synthetic', 101), now=102)['subject'] == subject
    assert store.login(legacy, 'legacy', now=102)
    with pytest.raises(ValueError):
        issue_local(root, subject, '03/04/2007', school_access_root=tmp_path/'operational', now=103)
    with pytest.raises(ValueError):
        issue_local(root, subject, '03/04/2007', school_access_root=root, now=103)
    assert code_for_birthdate('1987-07-24') == '240787'
    for invalid in (None, '', '31/02/2020', '2020', '01/01/2999'):
        with pytest.raises(ValueError): code_for_birthdate(invalid)
    result = audit(['03/04/2007', '2007-04-03', None])
    assert result == dict(total=3, valid=2, missing_or_invalid=1, collision_groups=1, colliding_records=2)
    assert '030407' not in json.dumps(result)


def test_artistic_template_versions_are_shared_without_data_changes(local):
    template = scene(local)
    layer = dict(mode='custom', objects=[dict(asset='book', x=.1, y=.6, width=.24, speed=1.5,
                 amplitude=55, delay=2, depth=2, rotation=15, opacity=.8, behavior='pages', trajectory='auto', variant='warm')])
    template['artistic_layer'] = layer
    first = model.save_template(template)
    assert model.load_template(first['id'])['artistic_layer'] == layer
    assert artistic_layer.shared_layers()[4] == layer
    second = copy.deepcopy(first); second['artistic_layer'] = dict(mode='auto', objects=[])
    saved = model.save_template(second)
    assert saved['version'] == first['version']+1
    with pytest.raises(ValueError): model.save_template(first)
    assert any(json.loads(p.read_text('utf-8')).get('artistic_layer') == layer for p in (local/'templates/versions').rglob('*.json'))
    for value in (float('nan'), -1, 999):
        invalid = copy.deepcopy(layer); invalid['objects'][0]['width'] = value
        with pytest.raises(ValueError): artistic_layer.validate(invalid)


def test_art_registry_hash_alpha_and_types():
    data = artistic_layer.registry(); assert len(data['assets']) >= 21
    assert len({a['id'] for a in data['assets']}) == len(data['assets'])
    for asset in data['assets']:
        path = settings.ROOT/'web'/asset['src'].lstrip('/')
        assert hashlib.sha256(path.read_bytes()).hexdigest() == asset['sha256']
        with Image.open(path) as image:
            assert image.mode == 'RGBA' and image.getchannel('A').getextrema() == (0, 255)
            assert list(image.size) == asset['dimensions']
        assert asset['transparent'] and asset['pedagogical_context']


def test_v53_browser_motion_adc_editor_and_celebration(experience):
    pw = pytest.importorskip('playwright.sync_api')
    from src.template_editor.artistic import component_spec
    url, store, token, second, one, two, root = experience
    gallery = settings.ROOT/'outputs/v5-3-synthetic'; gallery.mkdir(parents=True, exist_ok=True)
    base = json.loads((root/'releases'/one['subject']/one['release']/'manifest.json').read_text('utf-8'))
    original = base['modules'][0]
    base['modules'] = []
    for pid in range(13):
        module = copy.deepcopy(original); module['project'] = pid; module['title'] = f'SYNTHETIC MODULE {pid}'
        if pid % 3 == 0: module['photos'] = []
        if pid == 5: module['text'] = [dict(type='title', text='SYNTHETIC FULL CONTENT', box=dict(x=0,y=0,width=1,height=1))]
        base['modules'].append(module)
    with pw.sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for width in (390,1440):
                page = browser.new_page(viewport=dict(width=width,height=900)); errors=[]
                page.on('pageerror',lambda error:errors.append(str(error)))
                page.route('**/api/manifest', lambda route:route.fulfill(json=base))
                page.goto(url)
                page.evaluate('''async token=>{await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token})})}''',token)
                page.reload(); page.locator('#legacy').click(); page.locator('#token').fill(token)
                page.get_by_role('button',name='Abrir memórias').click(); page.locator('#experience').wait_for(state='visible')
                chapters = page.locator('.chapter'); assert chapters.count() == 13
                coverage=[]
                for pid in range(13):
                    chapter = chapters.nth(pid); chapter.scroll_into_view_if_needed(); page.wait_for_timeout(120)
                    objects = chapter.locator('.decorations .ornament'); assert objects.count() == 3
                    ids = objects.evaluate_all('(nodes)=>nodes.map(n=>n.dataset.asset)'); assert len(set(ids)) == 3
                    assert objects.evaluate_all('(nodes)=>nodes.every(n=>n.getBoundingClientRect().width>30)')
                    assert objects.evaluate_all('(nodes)=>nodes.every(n=>[n,...n.querySelectorAll("*")].some(p=>getComputedStyle(p).animationName!=="none"))')
                    broken = chapter.locator('.decorations img').evaluate_all('(nodes)=>nodes.some(n=>n.complete&&!n.naturalWidth)')
                    assert not broken
                    coverage.append(dict(project=pid,assets=ids))
                chapters.nth(5).scroll_into_view_if_needed()
                assert chapters.nth(5).locator('.artistic-coda .ornament').count() == 3
                page.screenshot(path=str(gallery/f'protected-content-{width}.png'))
                chapters.nth(4).scroll_into_view_if_needed(); page.wait_for_timeout(200)
                before = chapters.nth(4).locator('.dace').evaluate_all('(nodes)=>nodes.map(n=>getComputedStyle(n).transform)')
                page.wait_for_timeout(400)
                after = chapters.nth(4).locator('.dace').evaluate_all('(nodes)=>nodes.map(n=>getComputedStyle(n).transform)')
                assert before != after
                assert chapters.nth(0).locator('.dace').first.evaluate('n=>getComputedStyle(n).animationPlayState') == 'paused'
                chapters.last.scroll_into_view_if_needed(); page.wait_for_timeout(200)
                assert page.locator('.celebration.celebrating').count() == 1
                assert page.locator('.celebration-object').count() == 18
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                page.locator('#reduce').check()
                assert page.locator('.dace').first.evaluate('n=>getComputedStyle(n).animationName') == 'none'
                page.locator('#reduce').uncheck(); page.emulate_media(reduced_motion='reduce')
                assert page.locator('.dace').first.evaluate('n=>getComputedStyle(n).animationName') == 'none'
                page.emulate_media(reduced_motion='no-preference')
                assert not errors
                if width == 1440:
                    # Run the identical Streamlit component JS against synthetic host callbacks.
                    spec = component_spec()
                    reg = artistic_layer.registry()
                    page.evaluate('''spec=>{document.querySelector('#story').innerHTML='<div id="artistic-editor"></div>';const css=document.createElement('style');css.textContent=spec.css;document.head.append(css);window.savedArt=null;const run=new Function('return '+spec.js.replace('export default',''))();run({parentElement:document,data:{registry:spec.registry,module:spec.module,background:spec.background,behaviors:spec.behaviors,limits:spec.limits},setTriggerValue:(key,value)=>window.savedArt=value})}''',
                        dict(**spec,registry=reg,module=base['modules'][4],background=url+'/art/book.webp',behaviors=list(artistic_layer.BEHAVIORS),limits=artistic_layer.LIMITS))
                    page.get_by_role('button',name='Inserir objeto').click()
                    dragged=page.locator('#artistic-editor .ornament').last
                    dragged.scroll_into_view_if_needed(); box=dragged.bounding_box()
                    page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
                    page.mouse.down();page.mouse.move(box['x']+box['width']/2+30,box['y']+box['height']/2+15,steps=6);page.mouse.up()
                    page.get_by_role('spinbutton',name='Tamanho',exact=True).fill('.30')
                    page.get_by_role('spinbutton',name='Tamanho',exact=True).press('Tab')
                    page.get_by_role('spinbutton',name='Velocidade',exact=True).fill('2')
                    page.get_by_role('spinbutton',name='Velocidade',exact=True).press('Tab')
                    page.get_by_role('button',name='Salvar camada artística').click()
                    saved = page.evaluate('window.savedArt'); assert saved['mode']=='custom' and saved['objects'][-1]['speed']==2
                    assert saved['objects'][-1]['width']==.30 and saved['objects'][-1]['x']>.35
                    artistic_layer.validate(saved)
                    page.screenshot(path=str(gallery/'editor-desktop.png'))
                    page.get_by_role('button',name='Restaurar automático').click()
                    assert page.locator('#artistic-editor .dace').count()==3
                (gallery/f'coverage-{width}.json').write_text(json.dumps(coverage,indent=2))
                page.close()
        finally: browser.close()
