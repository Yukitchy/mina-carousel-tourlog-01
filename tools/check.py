"""5案の操作を実測: ホイール/ボタン/ドラッグ/キー/コントローラー(偽Gamepad)。PCはChromium 1440、スマホはWebKit iPhone。
usage: python3 tools/check.py  (リポジトリ直下で http.server :8765 を起動しておく)"""
import sys, json
from playwright.sync_api import sync_playwright
U = 'http://localhost:8765/'
PAD = """let P={index:0,axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))};
navigator.getGamepads=()=>[window.__padOn?P:null];window.__pad=P;"""
SL = "document.querySelector('.cz-track').scrollLeft"
ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1440, 'height': 900}); pg.add_init_script(PAD)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    for k in 'abcde':
        pg.goto(U + k + '/', wait_until='networkidle'); pg.wait_for_timeout(1800)
        tr = pg.locator('.cz-track'); bb = tr.bounding_box()
        pg.screenshot(path=f'shots/{k}-pc.png')
        r = {}
        pg.evaluate(f"{SL}=0"); pg.wait_for_timeout(500)
        pg.mouse.move(bb['x'] + 200, bb['y'] + 200); pg.mouse.wheel(0, 300); pg.wait_for_timeout(900); r['wheel'] = pg.evaluate(SL)
        pg.evaluate(f"{SL}=0"); pg.wait_for_timeout(500)
        nx = pg.locator('[data-cz=next]:visible, [data-cz-go="1"]:visible').first; nx.click(); pg.wait_for_timeout(900); r['button'] = pg.evaluate(SL)
        pg.evaluate(f"{SL}=0"); pg.wait_for_timeout(500)
        y = bb['y'] + 120; pg.mouse.move(bb['x'] + 600, y); pg.mouse.down()
        for i in range(12): pg.mouse.move(bb['x'] + 600 - i * 30, y); pg.wait_for_timeout(16)
        pg.mouse.up(); pg.wait_for_timeout(900); r['drag'] = pg.evaluate(SL)
        pg.evaluate(f"{SL}=0"); pg.wait_for_timeout(500)
        tr.focus(); pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(900); r['key'] = pg.evaluate(SL)
        pg.evaluate(f"{SL}=0;document.activeElement.blur()"); pg.wait_for_timeout(500)
        pg.evaluate("window.__padOn=true;window.dispatchEvent(new Event('gamepadconnected'));__pad.buttons[15].pressed=true")
        pg.wait_for_timeout(150); pg.evaluate("__pad.buttons[15].pressed=false"); pg.wait_for_timeout(900); r['pad'] = pg.evaluate(SL)
        # ページの縦スクロールを閉じ込めないか: 末尾まで送ってからホイール↓でページが動くこと
        pg.evaluate(f"(t=>t.scrollLeft=t.scrollWidth)(document.querySelector('.cz-track'))"); pg.wait_for_timeout(600)
        pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(300); y0 = pg.evaluate("scrollY"); pg.mouse.move(bb['x'] + 200, bb['y'] + 200); pg.mouse.wheel(0, 300); pg.wait_for_timeout(600); r['pageScrollAtEnd'] = pg.evaluate('scrollY') - y0
        pg.evaluate(f"{SL}=0;scrollTo(0,0)"); pg.wait_for_timeout(400)
        pg.mouse.move(bb['x'] + 500, bb['y'] + 200); pg.mouse.wheel(0, 300); pg.wait_for_timeout(1000)
        pg.screenshot(path=f'shots/{k}-pc-moved.png')
        bad = [n for n, v in r.items() if n != 'pageScrollAtEnd' and v < 50] + (['pageScroll'] if r['pageScrollAtEnd'] <= 0 and pg.evaluate('document.documentElement.scrollHeight>innerHeight') else [])
        ok &= not bad
        print(k, json.dumps({n: round(v) for n, v in r.items()}), 'NG:' + ','.join(bad) if bad else 'OK')
        pg.mouse.move(5, 5); pg.evaluate("window.__padOn=false")
    print('pageerrors', errs)
    w = p.webkit.launch(); ctx = w.new_context(**p.devices['iPhone 14'], locale='ja-JP'); m = ctx.new_page()
    for k in 'abcde':
        m.goto(U + k + '/', wait_until='networkidle'); m.wait_for_timeout(1500); m.screenshot(path=f'shots/{k}-sp.png')
        print(k, 'sp overflow', m.evaluate("(t=>[getComputedStyle(t).overflowX,getComputedStyle(t).scrollSnapType,t.scrollWidth>t.clientWidth])(document.querySelector('.cz-track'))"), 'docW', m.evaluate('document.documentElement.scrollWidth'))
    w.close(); b.close()
sys.exit(0 if ok else 1)
