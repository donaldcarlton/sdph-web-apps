"""Numbers for a design review: section heights, where the first price lands, contrast of every text color pair, and repeated actions."""
import os, json
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
JS = r'''() => {
  const lum = c => { const [r,g,b] = c.map(v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); }); return 0.2126*r+0.7152*g+0.0722*b; };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map(parseFloat); return p; };
  const bgOf = el => { let e = el; while (e) { const c = parse(getComputedStyle(e).backgroundColor); if (c && (c.length < 4 || c[3] > 0.5)) return c.slice(0,3); e = e.parentElement; } return [255,255,255]; };
  const pairs = {};
  document.querySelectorAll('.sdph-pc *, .sdph-pch *').forEach(el => {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
    const r = el.getBoundingClientRect(); if (!r.width) return;
    const cs = getComputedStyle(el); const fg = parse(cs.color).slice(0,3); const bg = bgOf(el);
    const L1 = lum(fg), L2 = lum(bg); const ratio = (Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const size = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight) >= 700; const large = size >= 24 || (size >= 18.66 && bold);
    if (ratio < (large ? 3 : 4.5)) { const k = fg.join(',')+' on '+bg.join(',')+' @'+size+'px'; (pairs[k] = pairs[k] || {ratio: ratio.toFixed(2), n: 0, eg: el.textContent.trim().slice(0,30)}).n++; }
  });
  const secs = [['header', document.querySelector('.first')], ...[...document.querySelectorAll('.sdph-pc-page > section')].map(s => [s.id || s.className.split(' ').pop(), s])].map(([n, s]) => [n, Math.round(s.getBoundingClientRect().height)]);
  const price = document.querySelector('.sdph-pc-price').getBoundingClientRect();
  const acts = {}; document.querySelectorAll('.sdph-pc a.sdph-pc-btn, .sdph-pch a').forEach(a => { const t = a.textContent.trim().replace(/\s+/g,' ').slice(0,26); acts[t] = (acts[t]||0)+1; });
  return { failingContrast: pairs, sections: secs, firstPriceBottom: Math.round(price.bottom + scrollY), viewportH: innerHeight, total: document.documentElement.scrollHeight, actions: acts,
           words: document.querySelector('.sdph-pc-page').innerText.split(/\s+/).length };
}'''
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for w, h in ((1440, 900), (390, 844)):
        pg = br.new_context(viewport={'width': w, 'height': h}).new_page()
        pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
        pg.goto('file://' + os.path.join(HERE, 'page.html')); pg.wait_for_timeout(600)
        pg.evaluate("document.querySelector('.sdph-pc-page').classList.remove('sdph-pc-anim')")
        print(w, json.dumps(pg.evaluate(JS)))
    br.close()
