"""Run python test_game.py after npm run build."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
import os

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

def test_round(page,url,width,height):
    page.set_viewport_size(dict(width=width,height=height))
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto(url)
    cards=page.locator('.card')
    cards.first.wait_for(timeout=4500)
    assert cards.count()==12 and page.locator('.revealed').count()==0
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth && [...document.images].every(im=>im.naturalWidth>0)')
    def pair_indices():
        flavors=page.locator('.face img').evaluate_all('els=>els.map(el=>el.src)')
        groups=[[i for i,x in enumerate(flavors) if x==name] for name in set(flavors)]
        assert len(groups)==6 and all(len(g)==2 for g in groups)
        return groups
    def flip(i):
        if width < 600:
            cards.nth(i).tap()
        else:
            cards.nth(i).press('Enter')
    a,b,c=pair_indices()[:3]
    flip(a[0]);cards.nth(a[0]).press('Enter')
    assert page.locator('.stats b').inner_text()=='0'
    flip(b[0]);flip(c[0])
    assert page.locator('.revealed').count()==2
    page.wait_for_function('!document.querySelector(".revealed")')
    flip(a[0]);flip(b[0]);page.locator('.stats button').click()
    for i,(x,y) in enumerate(pair_indices()):
        flip(x);flip(y)
        assert page.locator('.matched').count()==2*(i+1)
    page.wait_for_timeout(900)
    assert page.locator('strong').inner_text()=='You won!'
    assert page.locator('.stats b').inner_text()=='6'
    assert page.locator('.matched.revealed').count()==12
    page.locator('.stats button').click()
    assert page.locator('strong').inner_text()=='6 pairs left'
    assert page.locator('.stats b').inner_text()=='0'
    assert page.locator('.revealed').count()==0
    assert not errors,errors
    print('PASS',url,width)
    page.close()

if __name__=='__main__':
    with ThreadingHTTPServer(('127.0.0.1',0),Quiet) as server, sync_playwright() as p:
        Thread(target=server.serve_forever,daemon=True).start()
        browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'] if getattr(os,'getuid',lambda:1)()==0 else [])
        for path in ['/dist/']:
            for w,h in [(360,780),(1366,768)]:
                test_round(browser.new_page(has_touch=w<600, reduced_motion='reduce'),f'http://127.0.0.1:{server.server_port}'+path,w,h)
        browser.close()
        server.shutdown()
