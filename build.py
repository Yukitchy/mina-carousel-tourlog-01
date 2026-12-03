#!/usr/bin/env python3
"""TOUR LOG カルーセル操作UI 5案ビルダー。cards.json（本番から抜いた6枚）→ a/〜e/ と見比べボード index.html
usage: python3 build.py"""
import json, pathlib, html, re
R = pathlib.Path(__file__).parent
C = json.loads((R / 'cards.json').read_text())
E = html.escape
FONTS = 'https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&family=JetBrains+Mono:wght@500;700&display=swap'
ARR = lambda d: f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="{"M9 5l7 7-7 7" if d > 0 else "M15 5l-7 7 7 7"}" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
short = lambda c: re.sub(r'(さん)?[＋（(].*', '', c['tag']).replace('さんの甥っ子', 'さんの甥').strip()

def card(c):
    li = ''.join(f'<li>{x}</li>' for x in c['lis'])
    al = f'<a class="album-btn" href="{c["album"]}" target="_blank" rel="noopener">当日のアルバムを見る（Quest Memories）</a>' if c['album'] else ''
    return f'''<article class="seed cz-card" data-title="{E(c['when'])} {E(c['catch'])}">
<div class="tags"><span class="when">{c['when']}</span><span class="tag">{c['tag']}</span></div>
<p class="catch">{c['catch']}</p><figure class="tphoto"><img src="../{c['img']}" alt="{c['alt']}" loading="lazy"></figure>{al}<ul>{li}</ul></article>'''

CARDS = ''.join(card(c) for c in C)
N = len(C)

BASE = '''*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
:root{--bg:#F4F5F9;--ink:#15161C;--sub:#5A5E6B;--line:#DFE1E8;--red:#E0282F;--navy:#14273c;--acc:#d84a35;
--f-display:"Dela Gothic One","Hiragino Sans",sans-serif;--f-body:"Zen Kaku Gothic New","Hiragino Sans",sans-serif;--f-mono:"JetBrains Mono",ui-monospace,Menlo,monospace}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.8 var(--f-body);word-break:keep-all;overflow-wrap:anywhere;overflow-x:hidden}
.wrap{max-width:1120px;margin:0 auto;padding:28px 16px 56px}
.sec{display:flex;flex-direction:column;gap:16px}
.sec-h{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px}
.sec-h h2{margin:0;font:400 clamp(22px,3.6vw,32px)/1.2 var(--f-display)}
.kicker{font:700 12px/1 var(--f-mono);letter-spacing:.16em;color:var(--red)}
/* カード（本番 .karte .seed のまま） */
.seed{background:#fff;border:2px solid var(--navy);border-radius:10px;padding:0 0 14px;overflow:hidden;display:flex;flex-direction:column;min-width:0}
.seed .tags{display:flex;flex-wrap:wrap;gap:6px;align-items:center;background:var(--navy);padding:9px 14px}
.seed .when{font:700 11px/1 var(--f-mono);color:#fff;background:var(--acc);padding:5px 7px;border-radius:4px}
.seed .tag{font:700 11px/1.3 var(--f-body);color:#fff;letter-spacing:.04em}
.seed .catch{margin:0;font:800 17px/1.5 var(--f-body);padding:12px 16px 0;word-break:normal;line-break:strict}
.seed .tphoto{margin:10px 16px 0}.seed .tphoto img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:8px;border:1px solid var(--line);-webkit-user-drag:none;user-select:none}
.album-btn{display:block;margin:10px 16px 0;background:var(--acc);color:#fff;text-align:center;font-weight:800;font-size:14px;padding:11px;border-radius:8px;text-decoration:none}
.seed ul{margin:10px 16px 0;padding:0;border-top:1.5px solid var(--navy);font-size:14px}
.seed li{padding:9px 2px;border-bottom:1px dashed #c9d2dc;list-style:none}
/* エンジン共通 */
.cz-track{position:relative;display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;scrollbar-width:none;-webkit-overflow-scrolling:touch;outline:none}
.cz-track::-webkit-scrollbar{display:none}
.cz-card{flex:0 0 330px;max-width:86vw;scroll-snap-align:start}
.is-drag .cz-track{cursor:grabbing;user-select:none}.is-drag .cz-card{pointer-events:none}
@media (hover:hover) and (pointer:fine){.cz-track{cursor:grab}}
.cz-track:focus-visible{box-shadow:0 0 0 3px #1D6FE055;border-radius:12px}
button{font:inherit;color:inherit;cursor:pointer}button:disabled{cursor:default}
.mono{font-family:var(--f-mono)}
.hint{font:500 12px/1.4 var(--f-body);color:var(--sub);display:flex;gap:6px 14px;flex-wrap:wrap;align-items:center}
.k{display:inline-block;font:700 11px/1 var(--f-mono);border:1.5px solid #b9bfcb;border-bottom-width:3px;border-radius:5px;padding:3px 6px;color:var(--ink);background:#fff}
@media (hover:none){.pc-only{display:none!important}}
@media (hover:hover){.sp-only{display:none!important}}
'''

HEAD = '<div class="sec-h"><span class="kicker">TOUR LOG</span><h2>直近1ヶ月のツアー実話（11/4〜12/1・6組）</h2></div>'

def page(key, name, css, body, theme='#F4F5F9'):
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer"><meta name="theme-color" content="{theme}">
<title>案{key.upper()} {name} | TOUR LOG カルーセル</title><link rel="icon" href="../favicon.svg">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{FONTS}">
<style>{BASE}{css}</style></head><body><main class="wrap"><section class="sec">{body}</section></main>
<script src="../carousel.js"></script></body></html>'''

V = {}

# ── A: 両端の丸ボタン＋右端フェード ──
V['a'] = dict(name='両端ボタン＋右端フェード', css='''
.a{position:relative}
.a .top{display:flex;justify-content:space-between;align-items:flex-end;gap:12px}
.a .count{font:700 14px/1 var(--f-mono);letter-spacing:.06em;color:var(--sub)}.a .count b{color:var(--ink);font-size:22px}
.a .cz-track{padding:4px 0 6px;-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 110px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 110px),transparent);transition:-webkit-mask-image .2s}
.a.at-end .cz-track{-webkit-mask-image:none;mask-image:none}
.a:not(.at-start) .cz-track{-webkit-mask-image:linear-gradient(90deg,transparent,#000 70px,#000 calc(100% - 110px),transparent);mask-image:linear-gradient(90deg,transparent,#000 70px,#000 calc(100% - 110px),transparent)}
.a.at-end:not(.at-start) .cz-track{-webkit-mask-image:linear-gradient(90deg,transparent,#000 70px);mask-image:linear-gradient(90deg,transparent,#000 70px)}
.a .nav{position:absolute;top:168px;width:56px;height:56px;border-radius:50%;border:2px solid var(--navy);background:#fff;color:var(--navy);display:grid;place-items:center;box-shadow:0 6px 18px #14273c33;transition:opacity .2s,transform .15s;z-index:2}
.a .nav:hover{transform:scale(1.08);background:var(--navy);color:#fff}
.a .nav:disabled{opacity:0;pointer-events:none}
.a .prev{left:-22px}.a .next{right:-22px}
@media (max-width:1180px){.a .prev{left:4px}.a .next{right:4px}}
@media (max-width:700px){.a .cz-card{flex-basis:80vw}.a .cz-track,.a:not(.at-start) .cz-track{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent)}}
''', body=f'''<div class="a cz" data-wheel="free"><div class="top">{HEAD}<span class="count"><b data-cz-now>01</b> / <span data-cz-total></span></span></div>
<div style="position:relative;margin-top:16px"><div class="cz-track" tabindex="0" aria-label="ツアー実話 横スクロール">{CARDS}</div>
<button class="nav prev pc-only" data-cz="prev" aria-label="前へ">{ARR(-1)}</button><button class="nav next pc-only" data-cz="next" aria-label="次へ">{ARR(1)}</button></div></div>''',
aim='いちばん素直な形。カードの上に大きな丸ボタンを重ね、右端を白くぼかして「この先がある」と見せる。',
ops=['左右の丸ボタン（端に着いたら消える）', 'ホイールの縦回転で横に流れる（端に着いたらページのスクロールに戻る）', 'ドラッグ／トラックパッドの横スワイプ', 'クリックで選んで ←→・Home/End', 'コントローラーの十字キー・左スティック・LB/RB'],
aff=['右端110pxをフェードさせて、見切れたカードの先が続いていると伝える', '右上に「01 / 06」の件数を出す', '戻れる位置になると左端もフェードし、左ボタンが出てくる'])

# ── B: スクラバー ──
ticks = ''.join(f'<button data-cz-go="{i}" style="--x:{i/(N-1)}"><span class="mono">{c["when"]}</span></button>' for i, c in enumerate(C))
V['b'] = dict(name='日付つきスクラバー', css='''
.b .cz-card{flex-basis:330px}
.b .cz-track{padding:4px 0 6px}
.b .scrub{margin-top:8px;padding:14px 18px 6px;background:#fff;border:2px solid var(--navy);border-radius:12px}
.b .row{display:flex;align-items:flex-start;gap:14px}.b .row>.mono{padding-top:5px}
.b .row .mono{font-weight:700;font-size:13px;color:var(--navy);white-space:nowrap}
.b input[type=range]{flex:1;-webkit-appearance:none;appearance:none;height:28px;background:transparent;margin:0}
.b input[type=range]::-webkit-slider-runnable-track{height:8px;border-radius:8px;background:linear-gradient(var(--acc),var(--acc)) 0/calc(var(--v,0)*1%) 100% no-repeat,#e3e7ee}
.b input[type=range]::-moz-range-track{height:8px;border-radius:8px;background:#e3e7ee}.b input[type=range]::-moz-range-progress{height:8px;border-radius:8px;background:var(--acc)}
.b input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:64px;height:28px;margin-top:-10px;border-radius:14px;background:var(--navy);border:3px solid #fff;box-shadow:0 2px 8px #14273c55;cursor:grab}
.b input[type=range]::-moz-range-thumb{width:58px;height:22px;border-radius:14px;background:var(--navy);border:3px solid #fff;box-shadow:0 2px 8px #14273c55;cursor:grab}
.b input[type=range]:focus-visible::-webkit-slider-thumb{box-shadow:0 0 0 4px #1D6FE066}
.b .rw{flex:1;min-width:0}.b .rw input{width:100%}.b .ticks{position:relative;height:30px}
.b .ticks button{position:absolute;left:calc(var(--x)*(100% - 64px) + 32px);transform:translateX(-50%);background:none;border:0;padding:6px 4px;font-size:12px;color:var(--sub)}
.b .ticks button::before{content:"";display:block;width:2px;height:6px;margin:0 auto 3px;background:#b9bfcb}
.b .ticks button[aria-current=true]{color:var(--acc);font-weight:700}
.b .hint{margin-top:2px}
@media (max-width:700px){.b .cz-card{flex-basis:80vw}.b .row .lab{display:none}.b .ticks button span{font-size:11px}}
''', body=f'''<div class="b cz" data-wheel="free">{HEAD}<div class="cz-track" tabindex="0" aria-label="ツアー実話 横スクロール">{CARDS}</div>
<div class="scrub"><div class="row"><span class="mono lab">TOUR</span><span class="mono"><span data-cz-now>01</span>/<span data-cz-total></span></span>
<div class="rw"><input type="range" min="0" value="0" data-cz-range aria-label="ツアー実話をスクロール"><div class="ticks">{ticks}</div></div></div></div>
<p class="hint pc-only"><span>つまみを引く</span><span><span class="k">ホイール</span> でも横に流れます</span><span><span class="k">←</span> <span class="k">→</span></span></p></div>''',
aim='動画の再生バーと同じ構造。カードの下にいつも全体の長さとつまみが見えているので、横に長いことが一目で分かる。',
ops=['つまみをドラッグ（動画のシークと同じ）', '日付の目盛りをクリックするとその回へ飛ぶ', 'つまみにフォーカスして ←→（ブラウザ標準のスライダー操作）', 'ホイール・ドラッグ・コントローラーは全案共通'],
aff=['バーの長さが「全体でどれだけあるか」を示す', '目盛りの日付6つで、何回分あるかが最初から見える', 'つまみは横長の形にして「つかめる」と分かるようにした'])

# ── C: 日付タブ（目次） ──
tabs = ''.join(f'<button data-cz-go="{i}"><b class="mono">{c["when"]}</b><span>{E(short(c))}</span></button>' for i, c in enumerate(C))
V['c'] = dict(name='日付タブの目次', css='''
.c .bar{display:flex;align-items:stretch;gap:0;border:2px solid var(--navy);border-radius:10px;background:#fff;overflow:hidden}
.c .tabs{flex:1;display:flex;overflow-x:auto;scrollbar-width:none}.c .tabs::-webkit-scrollbar{display:none}
.c .tabs button{flex:1 0 auto;min-width:120px;background:none;border:0;border-right:1px solid var(--line);padding:9px 12px 8px;text-align:left;display:flex;flex-direction:column;gap:1px;position:relative}
.c .tabs button b{font-size:13px;color:var(--navy)}.c .tabs button span{font-size:12px;color:var(--sub);white-space:nowrap}
.c .tabs button::after{content:"";position:absolute;left:0;right:0;bottom:0;height:4px;background:var(--acc);transform:scaleX(0);transition:transform .2s}
.c .tabs button[aria-current=true]{background:#fff4f1}.c .tabs button[aria-current=true]::after{transform:none}.c .tabs button[aria-current=true] b{color:var(--acc)}
.c .tabs button:hover{background:#f4f6fa}
.c .arrows{display:flex}.c .arrows button{width:52px;border:0;border-left:2px solid var(--navy);background:var(--navy);color:#fff;display:grid;place-items:center}
.c .arrows button:disabled{background:#e8ebf0;color:#9aa1ad}
.c .cz-track{padding:4px 0 6px}
@media (max-width:700px){.c .cz-card{flex-basis:84vw}.c .tabs button{min-width:96px}}
''', body=f'''<div class="c cz" data-wheel="step">{HEAD}<div class="bar"><nav class="tabs" aria-label="ツアーの回">{tabs}</nav>
<div class="arrows pc-only"><button data-cz="prev" aria-label="前へ">{ARR(-1)}</button><button data-cz="next" aria-label="次へ">{ARR(1)}</button></div></div>
<div class="cz-track" tabindex="0" aria-label="ツアー実話 横スクロール">{CARDS}</div></div>''',
aim='ページ内の目次と同じ考え方。6回分の日付と名前を最初から横一列に並べ、「6つある」「いまはこれ」を本文より先に読ませる。',
ops=['タブをクリックでその回へ移動', '右端の ‹ › で1枚ずつ', 'ホイールは1目盛り＝1枚（勢いで飛びすぎない）', 'コントローラーのLB/RBは3枚とばし', 'タブはTabキーで順に選べる'],
aff=['全6回の日付と名前が並んでいるので、横に続くことを見た瞬間に読める', '選んでいる回は赤の下線と色で示す', '目次とカードが連動するので、迷ったら上を見ればいい'])

# ── D: センター寄せの棚 ──
dots = ''.join(f'<button data-cz-go="{i}" aria-label="{i+1}枚目"></button>' for i in range(N))
V['d'] = dict(name='センター寄せの棚', theme='#14273c', css='''
.d{background:var(--navy);margin:0 calc(50% - 50vw);padding:28px 0 26px;color:#fff}
.d .sec-h{max-width:1120px;margin:0 auto;padding:0 16px}.d .sec-h h2{color:#fff}.d .kicker{color:#ff8a7a}
.d .stage{position:relative;margin-top:18px}
.d .cz-track{padding:10px calc(50% - 190px) 14px;scroll-padding:0}
.d .cz-card{color:var(--ink);flex-basis:380px;align-self:flex-start;scroll-snap-align:center;transition:transform .3s,opacity .3s;opacity:.45;transform:scale(.92);border-color:#fff}
.d .cz-card.is-on{opacity:1;transform:none}
.d .cz-card:not(.is-on){cursor:pointer}
.d .nav{position:absolute;top:140px;width:60px;height:60px;border-radius:50%;border:2px solid #fff;background:#ffffff14;color:#fff;display:grid;place-items:center;backdrop-filter:blur(6px)}
.d .nav:hover{background:#fff;color:var(--navy)}.d .nav:disabled{opacity:.25}
.d .prev{left:calc(50% - 280px)}.d .next{right:calc(50% - 280px)}
.d .foot{display:flex;justify-content:center;align-items:center;gap:22px;margin-top:6px;flex-wrap:wrap}
.d .dots{display:flex;gap:8px}.d .dots button{width:10px;height:10px;border-radius:5px;border:0;background:#ffffff55;padding:0;transition:width .25s}
.d .dots button[aria-current=true]{width:30px;background:#ff8a7a}
.d .hint{color:#c9d2dc}.d .k{background:transparent;color:#fff;border-color:#ffffff66}
html.has-pad .d .pad{display:inline-flex}.d .pad{display:none}
@media (max-width:700px){.d .cz-track{padding-inline:11vw}.d .cz-card{flex-basis:78vw}}
''', body=f'''<div class="d cz cz-center" data-wheel="step">{HEAD}<div class="stage"><div class="cz-track" tabindex="0" aria-label="ツアー実話 横スクロール">{CARDS}</div>
<button class="nav prev pc-only" data-cz="prev" aria-label="前へ">{ARR(-1)}</button><button class="nav next pc-only" data-cz="next" aria-label="次へ">{ARR(1)}</button></div>
<div class="foot"><div class="dots">{dots}</div><p class="hint pc-only"><span><span class="k">←</span> <span class="k">→</span> キー</span><span>両隣のカードをクリック</span><span class="pad"><span class="k">LB</span> <span class="k">RB</span> コントローラー</span></p></div></div>''',
aim='ゲーム機のタイトル選択画面と同じ構造。真ん中に1枚、両隣を暗く小さく見せる。コントローラーで触ったときにいちばん自然に感じる形。',
ops=['両隣の暗いカードをクリックするとそれが真ん中に来る', '中央寄りの大きな ‹ ›', 'ホイール・十字キーは1回＝1枚', 'コントローラーをつなぐと下に LB/RB の案内が出る'],
aff=['左右両方にカードが見えているので、両方向に動かせると分かる', '下の点6つのうち、いまの位置だけ横に伸ばす', '背景を紺の帯にして、ここだけ操作できる場所だと区切る'])

# ── E: ドラッグカーソル＋次の回の予告 ──
V['e'] = dict(name='ドラッグカーソル＋次の回の予告', css='''
.e .cz-track{padding:4px 0 6px;margin-right:calc(50% - 50vw)}
.e .cz-card{flex-basis:340px}
.e .cz-card:last-child{margin-right:16px}
.e .dcur{position:fixed;left:0;top:0;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;background:var(--acc);color:#fff;display:grid;place-items:center;font:700 12px/1.2 var(--f-mono);letter-spacing:.08em;text-align:center;pointer-events:none;z-index:9;transform:scale(0);transition:transform .18s;box-shadow:0 8px 22px #d84a3555}
.e.cur-on .dcur{transform:scale(1)}.e.is-drag .dcur{transform:scale(.72)}
@media (hover:hover) and (pointer:fine){.e.cur-on .cz-track{cursor:none}}
.e .foot{display:flex;align-items:center;gap:16px;margin-top:4px}
.e .line{flex:1;height:4px;background:#dde1e8;border-radius:4px;position:relative;overflow:hidden}
.e .line i{position:absolute;top:0;bottom:0;left:calc(var(--p,0)*(1 - var(--w,.3))*100%);width:calc(var(--w,.3)*100%);background:var(--navy);border-radius:4px}
.e .nx{display:flex;align-items:center;gap:10px;max-width:440px;background:#fff;border:2px solid var(--navy);border-radius:999px;padding:8px 8px 8px 18px;text-align:left}
.e .nx small{display:block;font:700 10px/1 var(--f-mono);letter-spacing:.14em;color:var(--acc)}
.e .nx [data-cz-next-title]{font-size:13px;font-weight:700;line-height:1.35;display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.e .nx i{flex:0 0 38px;height:38px;border-radius:50%;background:var(--navy);color:#fff;display:grid;place-items:center}
.e .nx:hover i{background:var(--acc)}.e .nx:disabled{opacity:.5}
.e .pv{width:40px;height:40px;border-radius:50%;border:2px solid var(--navy);background:#fff;color:var(--navy);display:grid;place-items:center;flex:0 0 auto}.e .pv:disabled{opacity:.3}
@media (max-width:700px){.e .cz-card{flex-basis:80vw}.e .foot{flex-wrap:wrap}.e .nx{max-width:none;flex:1 1 100%}}
''', body=f'''<div class="e cz" data-wheel="free" data-nudge><div class="dcur" aria-hidden="true">DRAG<br>⟷</div>{HEAD}<div class="cz-track" tabindex="0" aria-label="ツアー実話 横スクロール">{CARDS}</div>
<div class="foot"><div class="line" data-cz-bar><i></i></div><button class="pv pc-only" data-cz="prev" aria-label="前へ">{ARR(-1)}</button>
<button class="nx" data-cz="next"><span style="flex:1"><small>NEXT</small><span data-cz-next-title></span></span><i>{ARR(1)}</i></button></div></div>
<script>document.querySelectorAll('.e').forEach(r=>{{const c=r.querySelector('.dcur'),t=r.querySelector('.cz-track');if(!matchMedia('(hover:hover) and (pointer:fine)').matches)return;
t.addEventListener('pointermove',e=>{{if(e.pointerType!=='mouse')return;const ov=e.target.closest('a,button');r.classList.toggle('cur-on',!ov);c.style.translate=e.clientX+'px '+e.clientY+'px'}});addEventListener('pointermove',e=>{{if(r.classList.contains('is-drag'))c.style.translate=e.clientX+'px '+e.clientY+'px'}});t.addEventListener('pointerleave',()=>r.classList.remove('cur-on'))}})</script>''',
aim='Awwwards系サイトでよく使われる「DRAG」カーソル。マウスを乗せた瞬間にカーソルそのものが操作方法を表示する。カードは画面の右端まではみ出させる。',
ops=['カードの上でつかんで引く（離したときの勢いで1枚送る）', '下の「NEXT」ボタンに次の回の見出しが出るので、押す前に行き先が分かる', 'ホイール・キー・コントローラーは全案共通'],
aff=['マウスを乗せると赤い丸の「DRAG ⟷」カーソルに変わる', '画面に入ったとき、一度だけカードが少し左に動いて戻る（動きを減らす設定の人には出さない）', 'カードを画面右端まで伸ばし、途中で切れたカードを続きのサインにする', '下の細い線が全体のどこを見ているかを示す'])

for k, v in V.items():
    (R / k).mkdir(exist_ok=True)
    (R / k / 'index.html').write_text(page(k, v['name'], v['css'], v['body'], v.get('theme', '#F4F5F9')))

# ── 見比べボード ──
blocks = ''
for i, (k, v) in enumerate(V.items(), 1):
    ul = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    blocks += f'''<section class="v" id="{k}"><div class="vh"><b>{i}</b><div><h2>{v['name']}</h2><p>{v['aim']}</p></div><a class="open" href="{k}/" target="_blank" rel="noopener">単独で開く ↗</a></div>
<div class="notes"><div><h3>操作</h3><ul>{ul(v['ops'])}</ul></div><div><h3>動かせると分かる工夫</h3><ul>{ul(v['aff'])}</ul></div></div>
<div class="frames"><figure class="pc"><figcaption>PC（この枠の中で操作できます。実寸は「単独で開く」）</figcaption><iframe src="{k}/" loading="lazy" title="案{i} PC"></iframe></figure>
<figure class="sp"><figcaption>スマホ幅 390px</figcaption><iframe src="{k}/" loading="lazy" title="案{i} スマホ"></iframe></figure></div></section>'''

(R / 'index.html').write_text(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">
<title>TOUR LOG カルーセル操作UI 5案 | 見比べボード</title><link rel="icon" href="favicon.svg">
<meta property="og:title" content="TOUR LOG カルーセル操作UI 5案 見比べボード"><meta property="og:image" content="shots/board.jpg">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{FONTS}">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F1EFEA;color:#121212;font:15px/1.7 "Zen Kaku Gothic New",sans-serif}}
header,.v{{max-width:1500px;margin:0 auto;padding:0 20px}}header{{padding-top:30px;padding-bottom:18px;border-bottom:4px solid #121212}}
h1{{font:900 clamp(21px,5.4vw,42px)/1.2 "Zen Kaku Gothic New";margin:0 0 10px}}header p{{margin:0 0 6px;max-width:820px}}
.toc{{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}}.toc a{{font-weight:700;text-decoration:none;color:#121212;border:2px solid #121212;border-radius:999px;padding:4px 14px 4px 6px;background:#fff}}.toc a b{{display:inline-block;width:24px;height:24px;border-radius:50%;background:#d84a35;color:#fff;text-align:center;line-height:24px;margin-right:6px;font-family:"JetBrains Mono"}}
.v{{padding-top:40px;padding-bottom:20px;border-bottom:2px solid #121212}}
.vh{{display:flex;gap:16px;align-items:flex-start}}.vh>b{{font:700 56px/.9 "JetBrains Mono";color:#d84a35}}.vh h2{{margin:0;font:900 22px/1.35 "Zen Kaku Gothic New"}}.vh p{{margin:4px 0 0;max-width:820px}}.vh>div{{flex:1}}
.open{{white-space:nowrap;font-weight:700;color:#121212;border-bottom:2px solid #d84a35;text-decoration:none;margin-top:4px}}
.notes{{display:grid;grid-template-columns:1fr 1fr;gap:12px 28px;margin:16px 0 16px 58px;max-width:1100px}}.notes h3{{margin:0 0 4px;font:700 12px/1.4 "JetBrains Mono","Zen Kaku Gothic New";letter-spacing:.08em;color:#5D5A54}}.notes ul{{margin:0;padding-left:1.1em;font-size:14px}}
.frames{{display:grid;grid-template-columns:1fr 390px;gap:18px;align-items:start}}figure{{margin:0}}figcaption{{font:700 12px/1.4 "Zen Kaku Gothic New";color:#5D5A54;margin-bottom:6px}}
iframe{{display:block;width:100%;height:760px;border:3px solid #121212;border-radius:14px;background:#F4F5F9}}.sp iframe{{width:390px}}
footer{{max-width:1500px;margin:0 auto;padding:24px 20px 60px;color:#5D5A54;font-size:13px}}
@media (max-width:700px){{.vh{{flex-wrap:wrap}}.vh>b{{font-size:44px}}.open{{order:3;margin-left:58px}}}}
@media (max-width:1000px){{.frames{{grid-template-columns:1fr}}.pc{{display:none}}.sp iframe{{width:100%;max-width:430px}}.notes{{grid-template-columns:1fr;margin-left:0}}}}
</style></head><body><header><h1>TOUR LOG カルーセル操作UI 5案</h1>
<p>アキバなう #36 ネタ帳の「直近1ヶ月のツアー実話」を、PC（マウス・ホイール・キーボード）とゲームコントローラーでも横に動かせるようにする5案です。カード6枚は本番から取ってきた写真と本文そのままです。</p>
<p>どの案にも共通で入れた操作：ホイールの縦回転を横に変換（端に着いたらページのスクロールに戻る）／マウスドラッグ／カードをクリックしてから ←→・Home/End／コントローラーの十字キー・左スティック・LB/RB（3枚とばし）。スマホのスワイプはブラウザ標準のまま触っていません。</p>
<p><b>番号で選んでください。</b>下の枠はそのまま操作できます。</p>
<nav class="toc">{''.join(f'<a href="#{k}"><b>{i}</b>{v["name"]}</a>' for i, (k, v) in enumerate(V.items(), 1))}</nav></header>
{blocks}<footer>このボードは検索に出ない設定です。選ばれた案はカエデさんが本番（an-47f7fb0354）へ入れます。共通の操作部分は carousel.js の1本だけ（依存なし・約130行）です。</footer></body></html>''')
print('ok', list(V))
