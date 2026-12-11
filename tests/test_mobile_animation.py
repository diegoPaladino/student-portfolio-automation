"""Synthetic multi-phase regression of the shared artwork clipping boundary."""
import functools
import http.server
import json
import os
from pathlib import Path
import threading

import pytest

ROOT = Path(__file__).resolve().parents[1]
SIZES = [(320,568),(360,800),(375,812),(390,844),(414,896),(768,1024),(1440,900)]


@pytest.fixture(scope='module')
def static_web():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                          '.js':'application/javascript','.css':'text/css','.webp':'image/webp'}
        def log_message(self, *args): pass
    handler = functools.partial(Quiet, directory=str(ROOT/'web'))
    server = http.server.ThreadingHTTPServer(('127.0.0.1',0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
    yield 'http://127.0.0.1:'+str(server.server_port)
    server.shutdown(); server.server_close(); thread.join()


@pytest.mark.parametrize('engine', ['chromium','webkit'])
@pytest.mark.parametrize('size', SIZES, ids=lambda s: f'{s[0]}x{s[1]}')
def test_shared_artwork_multiphase(static_web, engine, size):
    sync_playwright = pytest.importorskip('playwright.sync_api').sync_playwright
    baseline = os.environ.get('HOTFIX_BASELINE') == '1'
    gallery = ROOT/'outputs/mobile-animation-DEV-2026-018'/('before' if baseline else 'after')
    gallery.mkdir(parents=True, exist_ok=True)
    # All themes, with protected chapters forcing the shared coda path as well.
    modules = [dict(project=i,title=f'SYNTHETIC {i}',width=1080,height=1800,
                    asset='synthetic.svg',photos=[],text=[dict(type='title',text='SYNTHETIC',
                    box=dict(x=0,y=0,width=1,height=1) if i%2 else dict(x=.2,y=.3,width=.6,height=.2))])
               for i in range(13)]
    manifest = dict(subject='a'*32,name='SYNTHETIC',modules=modules)
    index=(ROOT/'web/index.html').read_text('utf8').replace('<html lang="pt-BR">','<html lang="pt-BR" data-access-mode="paired">')
    with sync_playwright() as p:
        browser = getattr(p,engine).launch(headless=True)
        page=browser.new_page(viewport=dict(width=size[0],height=size[1]),device_scale_factor=1)
        errors=[];page.on('pageerror',lambda e:errors.append(e.name))
        page.route(static_web+'/',lambda r:r.fulfill(body=index,content_type='text/html'))
        logged_in={'value':False}
        page.route('**/api/manifest',lambda r:r.fulfill(json=manifest,status=200) if logged_in['value'] else r.fulfill(status=401,json={}))
        page.route('**/api/login',lambda r:r.fulfill(json={}))
        page.route('**/api/resource/**',lambda r:r.fulfill(body='<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1800"><path fill="#f7f2e6" d="M0 0h1080v1800H0z"/></svg>',content_type='image/svg+xml'))
        page.goto(static_web+'/')
        page.wait_for_function('document.querySelector("#message").textContent.length>0')
        logged_in['value']=True
        page.locator('#token').fill('ABC2');page.locator('#token').press('Enter')
        page.locator('#experience').wait_for(state='visible')
        page.wait_for_function('document.querySelectorAll(".dace").length===39')
        page.evaluate('''async()=>{for(const n of document.querySelectorAll('.decorations img,.celebration img')){n.loading='eager';await n.decode()}}''')
        page.wait_for_timeout(850)
        clipped=[];assets=set();frames=0;motion=False
        for i in range(13):
            chapter=page.locator('.chapter').nth(i);chapter.scroll_into_view_if_needed()
            page.wait_for_timeout(35)
            # Exercise the exact CSS keyframes deterministically, including descendants.
            for phase in range(16):
                result=chapter.evaluate('''(chapter,phase)=>{
                  const rect=n=>{const b=n.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]};
                  chapter.classList.add('visible');
                  for(const a of chapter.getAnimations({subtree:true})){
                    if(a.effect.target.classList.contains('chapter')||a.effect.target.classList.contains('scene'))continue;
                    a.pause(); const t=a.effect.getTiming();a.currentTime=Number(t.delay)+Number(t.duration)*phase/16;
                  }
                  const issues=[];
                  for(const image of chapter.querySelectorAll('.decorations .ornament>img:not([hidden]),.celebration-object>img')){
                    if(getComputedStyle(image).display==='none')continue;
                    const b=rect(image);
                    for(let ancestor=image.parentElement;ancestor&&ancestor.id!=='experience';ancestor=ancestor.parentElement){
                      const style=getComputedStyle(ancestor);
                      if(!['hidden','clip','scroll','auto'].includes(style.overflowX))continue;
                      const c=rect(ancestor);
                      // Only an internal boundary cutting an image inside the actual viewport.
                      if((c[2]>2&&c[2]<innerWidth-2&&b[2]>c[2]+1&&b[0]<c[2]-1)||
                         (c[0]>2&&c[0]<innerWidth-2&&b[0]<c[0]-1&&b[2]>c[0]+1))
                        issues.push({asset:image.parentElement.dataset.asset,ancestor:ancestor.className,phase});
                    }
                  }
                  return {issues,assets:[...chapter.querySelectorAll('.dace')].map(n=>n.dataset.asset),
                    transforms:[...chapter.querySelectorAll('.dace')].map(n=>getComputedStyle(n).transform),
                    horizontal:document.documentElement.scrollWidth>innerWidth};
                }''',phase)
                assert not result['horizontal']
                assets.update(result['assets']);clipped.extend(result['issues']);frames+=1
                if phase==0:first=result['transforms']
                elif result['transforms']!=first:motion=True
            if i in (10,12) and size[0] in (375,1440):
                page.screenshot(path=str(gallery/f'{engine}-{size[0]}-chapter-{i}.png'))
        assert len(assets)==21 and motion
        assert page.locator('.celebration-object').count()==18
        assert page.locator('.celebration.celebrating').count()==1
        # Sample celebration too, beyond the chapter loop and its staggered entrance.
        for seconds in (0,1,2.5,4,6,8,10):
            page.locator('.celebration').evaluate('''(n,t)=>{for(const a of n.getAnimations({subtree:true})){a.pause();a.currentTime=t*1000}}''',seconds)
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.locator('#reduce').check()
        assert page.locator('.dace').first.evaluate('n=>getComputedStyle(n).animationName')=='none'
        assert not page.locator('.celebration').is_visible()
        page.locator('#reduce').uncheck();page.emulate_media(reduced_motion='reduce')
        assert page.locator('.dace').first.evaluate('n=>getComputedStyle(n).animationName')=='none'
        page.emulate_media(reduced_motion='no-preference')
        page.locator('#reading').click()
        assert page.locator('.decorations:visible').count()==0
        assert page.locator('.scene:visible').count()==0
        assert page.locator('.reading-text:visible').count()==13
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors
        result=dict(engine=engine,size=size,chapter_frames=frames,assets=sorted(assets),
                    internal_clips=clipped,motion=True,reading=True,reduced=True,errors=errors)
        (gallery/f'{engine}-{size[0]}.json').write_text(json.dumps(result,indent=2),encoding='utf8')
        browser.close()
        if not baseline:assert not clipped, f'{len(clipped)} internal animation clips'
