/* TOUR LOG カルーセル共通エンジン（5案共通・依存なし）
   スマホ: ネイティブの横スクロール＋scroll-snap のまま（タッチには一切触らない）
   PC   : マウスドラッグ / ホイール（縦→横変換、端に着いたらページへ返す）/ ←→キー / 矢印ボタン
   コントローラー: Gamepad API（十字キー左右・左スティック・LB/RB）。対象は画面内でいちばん見えているカルーセル
   使い方: <div class="cz" data-wheel="free|step|off"> の中に .cz-track（横スクロール本体）と .cz-card を置く。
   ボタン類は [data-cz="prev|next"] [data-cz-go="i"]、表示は [data-cz-now] [data-cz-total] [data-cz-bar]、range は [data-cz-range] */
(() => {
  const all = [];
  function setup(root) {
    const tr = root.querySelector('.cz-track'), cards = [...tr.querySelectorAll('.cz-card')];
    const wheel = root.dataset.wheel || 'free';
    const max = () => tr.scrollWidth - tr.clientWidth;
    const pad = () => parseFloat(getComputedStyle(tr).scrollPaddingLeft) || 0;
    const center = root.classList.contains('cz-center');
    // .cz-track は position:relative（offsetLeft の基準）
    const left = c => center ? c.offsetLeft - (tr.clientWidth - c.offsetWidth) / 2 : c.offsetLeft - pad();
    const idx = () => {
      let b = 0, d = 1e9;
      cards.forEach((c, i) => { const x = Math.abs(left(c) - tr.scrollLeft); if (x < d) { d = x; b = i } });
      return b;
    };
    const go = i => { i = Math.max(0, Math.min(cards.length - 1, i)); tr.scrollTo({ left: left(cards[i]), behavior: 'smooth' }); };
    const step = d => go(idx() + d);
    const api = { root, tr, cards, go, step, idx };

    // 表示更新
    root.querySelectorAll('[data-cz-total]').forEach(e => e.textContent = String(cards.length).padStart(2, '0'));
    const rng = root.querySelector('[data-cz-range]');
    // range は「何枚目か」の連続値（0〜枚数-1）。目盛りの日付とつまみの位置が一致する
    const L = i => Math.min(max(), Math.max(0, left(cards[i])));
    const toF = sl => { if (sl >= max() - 2) return cards.length - 1;
      for (let i = 0; i < cards.length - 1; i++) { const a = L(i), b = L(i + 1); if (sl < b) return i + (b > a ? (sl - a) / (b - a) : 0) } return cards.length - 1 };
    if (rng) { rng.max = (cards.length - 1) * 100;
      rng.addEventListener('input', () => { const f = rng.value / 100, i = Math.min(cards.length - 2, Math.floor(f));
        tr.style.scrollSnapType = 'none'; tr.scrollLeft = L(i) + (L(i + 1) - L(i)) * (f - i); });
      rng.addEventListener('change', () => { tr.style.scrollSnapType = ''; go(Math.round(rng.value / 100)) }); }
    let raf = 0;
    const paint = () => { raf = 0;
      const i = idx(), shown = tr.scrollLeft > max() - 4 ? cards.length - 1 : i, p = max() ? tr.scrollLeft / max() : 0;
      root.querySelectorAll('[data-cz-now]').forEach(e => e.textContent = String(shown + 1).padStart(2, '0'));
      root.querySelectorAll('[data-cz-go]').forEach(e => e.setAttribute('aria-current', +e.dataset.czGo === shown));
      cards.forEach((c, k) => c.classList.toggle('is-on', k === i));
      root.querySelectorAll('[data-cz-bar]').forEach(e => { e.style.setProperty('--p', p); e.style.setProperty('--w', tr.clientWidth / tr.scrollWidth) });
      root.querySelectorAll('[data-cz=prev]').forEach(b => b.disabled = tr.scrollLeft < 4);
      root.querySelectorAll('[data-cz=next]').forEach(b => b.disabled = tr.scrollLeft > max() - 4);
      root.classList.toggle('at-start', tr.scrollLeft < 4); root.classList.toggle('at-end', tr.scrollLeft > max() - 4);
      if (rng) { if (document.activeElement !== rng) rng.value = toF(tr.scrollLeft) * 100; rng.style.setProperty('--v', rng.value / rng.max * 100) }
      root.querySelectorAll('[data-cz-next-title]').forEach(e => { const n = cards[Math.min(i + 1, cards.length - 1)]; e.textContent = i + 1 < cards.length && shown < cards.length - 1 ? n.dataset.title : '最後の1枚です' });
    };
    tr.addEventListener('scroll', () => raf ||= requestAnimationFrame(paint), { passive: true });
    addEventListener('resize', paint); paint();

    // ボタン
    root.addEventListener('click', e => {
      const b = e.target.closest('[data-cz],[data-cz-go]'); if (!b) return;
      b.dataset.czGo != null ? go(+b.dataset.czGo) : step(b.dataset.cz === 'next' ? 1 : -1);
    });
    if (center) cards.forEach((c, k) => c.addEventListener('click', e => { if (k !== idx()) { e.preventDefault(); go(k) } }, true));

    // キーボード（トラック or カルーセル内にフォーカスがある時）
    root.addEventListener('keydown', e => {
      if (e.target.matches('input[type=range]')) return;
      const k = { ArrowRight: 1, ArrowLeft: -1, PageDown: 1, PageUp: -1 }[e.key];
      if (k) { e.preventDefault(); step(k) }
      if (e.key === 'Home') { e.preventDefault(); go(0) } if (e.key === 'End') { e.preventDefault(); go(cards.length - 1) }
    });

    // ホイール: 縦回転を横へ。端に着いたらページのスクロールに返す（閉じ込めない）
    let lock = 0;
    tr.addEventListener('wheel', e => {
      if (wheel === 'off' || e.ctrlKey) return;
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return; // トラックパッドの横スワイプはネイティブに任せる
      const d = e.deltaY;
      if ((d < 0 && tr.scrollLeft < 2) || (d > 0 && tr.scrollLeft > max() - 2)) return;
      e.preventDefault();
      if (wheel === 'step') { const now = performance.now(); if (now - lock > 420) { lock = now; step(d > 0 ? 1 : -1) } return; }
      tr.style.scrollSnapType = 'none'; tr.scrollLeft += d * (e.deltaMode ? 40 : 1);
      clearTimeout(tr._t); tr._t = setTimeout(() => { tr.style.scrollSnapType = ''; go(idx()) }, 140);
    }, { passive: false });

    // マウスドラッグ（タッチ/ペンはネイティブのまま）
    let si = 0, sx = 0, sl = 0, moved = 0, v = 0, lx = 0, lt = 0, down = false;
    tr.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'mouse' || e.button) return;
      down = true; moved = 0; si = idx(); sx = lx = e.clientX; sl = tr.scrollLeft; lt = performance.now(); v = 0;
      tr.style.scrollSnapType = 'none'; tr.style.scrollBehavior = 'auto'; root.classList.add('is-drag');
    });
    addEventListener('pointermove', e => {
      if (!down) return;
      const dx = e.clientX - sx; moved = Math.max(moved, Math.abs(dx));
      const t = performance.now(); v = (e.clientX - lx) / Math.max(1, t - lt); lx = e.clientX; lt = t;
      tr.scrollLeft = sl - dx;
    });
    addEventListener('pointerup', () => {
      if (!down) return; down = false; root.classList.remove('is-drag'); tr.style.scrollSnapType = ''; tr.style.scrollBehavior = '';
      // 速く払ったら1枚送る。ゆっくりなら近い方へ吸着
      if (Math.abs(v) > .5 && moved > 20) go(si + (v < 0 ? 1 : -1)); else go(idx());
    });
    tr.addEventListener('click', e => { if (moved > 6) { e.preventDefault(); e.stopPropagation() } }, true);
    tr.querySelectorAll('img,a').forEach(x => x.draggable = false);

    // 入場時に一度だけ「ちょっと動いて戻る」（data-nudge 指定時・動き控えめ設定では出さない）
    if (root.hasAttribute('data-nudge') && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      const io = new IntersectionObserver(([en]) => { if (!en.isIntersecting) return; io.disconnect();
        setTimeout(() => { tr.scrollTo({ left: 90, behavior: 'smooth' }); setTimeout(() => tr.scrollTo({ left: 0, behavior: 'smooth' }), 650) }, 500) }, { threshold: .6 });
      io.observe(tr);
    }
    all.push(api); return api;
  }

  // コントローラー: 十字キー左右 / 左スティック / LB・RB（RB/LBは3枚飛ばし）
  const target = () => {
    const f = all.find(a => a.root.contains(document.activeElement)); if (f) return f;
    let b = null, s = 0;
    all.forEach(a => { const r = a.tr.getBoundingClientRect(); const v = Math.max(0, Math.min(innerHeight, r.bottom) - Math.max(0, r.top)); if (v > s) { s = v; b = a } });
    return b;
  };
  const held = {};
  function poll() {
    const pads = navigator.getGamepads ? [...navigator.getGamepads()].filter(Boolean) : [];
    if (!pads.length) return; // 切断されたら止める
    const now = performance.now();
    pads.forEach(p => {
      const ax = p.axes[0] || 0;
      const dir = (p.buttons[15]?.pressed || ax > .55) ? 1 : (p.buttons[14]?.pressed || ax < -.55) ? -1 : 0;
      const jump = p.buttons[5]?.pressed ? 3 : p.buttons[4]?.pressed ? -3 : 0;
      const key = p.index, v = jump || dir, h = held[key];
      if (!v) { delete held[key]; return; }
      if (!h || h.v !== v || now - h.t > (h.rep ? 260 : 480)) {
        const t = target(); if (t) { t.step(v); t.root.classList.add('pad-on'); }
        held[key] = { v, t: now, rep: !!h && h.v === v };
      }
    });
    requestAnimationFrame(poll);
  }
  addEventListener('gamepadconnected', () => { document.documentElement.classList.add('has-pad'); requestAnimationFrame(poll) });

  document.querySelectorAll('.cz').forEach(setup);
})();
