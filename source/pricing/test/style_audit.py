"""Lists heading, card, price and small-text styles on test/page.html so inconsistencies stand out."""
import os, json
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
JS = r"""() => {
  const root = document.querySelector('.sdph-pc'); const cs = e => getComputedStyle(e); const out = {};
  const grp = (name, sel, fn) => { const m = {}; root.querySelectorAll(sel).forEach(e => { const k = fn(e); (m[k] = m[k] || []).push((e.textContent || '').trim().replace(/\s+/g,' ').slice(0, 28)); }); out[name] = Object.fromEntries(Object.entries(m).map(([k, v]) => [k, v.length + ': ' + v.slice(0, 4).join(' | ')])); };
  const f = e => { const c = cs(e); return [c.fontFamily.split(',')[0].replace(/"/g,''), c.fontSize, c.fontWeight, c.textTransform, c.letterSpacing].join(' '); };
  grp('h2', 'h2', f); grp('h3', 'h3', f); grp('h4', 'h4', f);
  grp('cards', '.sdph-pc-card, .sdph-pc-plan, .sdph-pc-team-price, .sdph-pc-quotebox', e => { const c = cs(e); return [c.borderRadius, 'pad ' + c.paddingTop + '/' + c.paddingLeft, c.backgroundColor, c.borderTopWidth + ' ' + c.borderTopColor, c.boxShadow === 'none' ? 'no shadow' : 'shadow'].join(' · '); });
  grp('prices', '.sdph-pc-price, .sdph-pc-more-price, .sdph-pc-tier-rate b, .sdph-pc-rate b, .sdph-pc-team-addons b, .sdph-pc-addon-price', e => { const c = cs(e); return [e.className.split(' ')[0] || e.parentNode.className.split(' ')[0], c.fontFamily.split(',')[0].replace(/"/g,''), c.fontSize, c.fontWeight, c.color].join(' '); });
  grp('buttons', '.sdph-pc-btn', e => { const c = cs(e); return [c.fontSize, c.paddingTop + '/' + c.paddingLeft, c.backgroundColor, c.borderRadius].join(' '); });
  grp('badges', '.sdph-pc-badge, .sdph-pc-rate-tag, [class*=tag]', e => { const c = cs(e); return [e.className, c.fontSize, c.backgroundColor, c.textTransform].join(' '); });
  grp('checks', '.sdph-pc-checks li', e => { const c = cs(e); return [c.fontSize, c.lineHeight].join(' '); });
  grp('notes', '.sdph-pc-note, .sdph-pc-fine, .sdph-pc-card-foot, .sdph-pc-team-space, .sdph-pc-after p, .sdph-pc-team-price > p, .sdph-pc-group p, .sdph-pc-opt-head p', e => { const c = cs(e); return [e.className.split(' ')[0] || e.parentNode.className.split(' ')[0], c.fontSize, c.color].join(' '); });
  return out; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
    pg.goto('file://' + os.path.join(HERE, 'page.html')); pg.wait_for_timeout(500)
    for k, v in pg.evaluate(JS).items():
        print('##', k)
        for kk, vv in v.items(): print('  ', kk, '=>', vv)
    b.close()
