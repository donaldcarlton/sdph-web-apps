"""Renders test/page.html at several widths, saves screenshots, and checks for sideways scroll, hidden content,
script errors, heading order and small touch targets. Images are replaced by local stand-ins (no network needed)."""
import os, sys, io, json
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, 'shots'); os.makedirs(OUTDIR, exist_ok=True)
WIDTHS = [int(a) for a in sys.argv[1:]] or [390, 820, 1280, 1440, 1920, 2400]

def fake(url):
    name = url.split('/')[-1].split('?')[0]
    if 'Contact_Sheet' in name: w, h, c = 600, 600, (205, 208, 214)
    elif 'Booth' in name: w, h, c = 800, 450, (60, 64, 72)
    elif 'Logo' in name or 'Badge' in name: w, h, c = 300, 299, (235, 235, 235)
    elif name.endswith('-20.jpg'): w, h, c = 429, 600, (70, 74, 84)
    else: w, h, c = 700, 500, (120, 126, 138)
    im = Image.new('RGB', (w, h), c); d = ImageDraw.Draw(im)
    if 'Contact_Sheet' in name:
        for i in range(1, 6): d.line([(i * w // 6, 0), (i * w // 6, h)], fill=(255, 255, 255), width=2); d.line([(0, i * h // 6), (w, i * h // 6)], fill=(255, 255, 255), width=2)
    elif 'Logo' not in name and 'Badge' not in name:
        d.ellipse([w * .38, h * .12, w * .62, h * .12 + w * .24], fill=(200, 170, 150)); d.rectangle([w * .25, h * .62, w * .75, h], fill=(30, 50, 90))
    d.text((8, 8), name[:28], fill=(255, 255, 0))
    b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()

problems = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for w in WIDTHS:
        ctx = br.new_context(viewport={'width': w, 'height': 900 if w > 820 else 844}, device_scale_factor=1, has_touch=w <= 820)
        pg = ctx.new_page(); errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.route('**/*', lambda r: r.fulfill(body=fake(r.request.url), content_type='image/png') if 'squarespace-cdn' in r.request.url else (r.continue_() if r.request.url.startswith('file:') else r.abort()))
        pg.goto('file://' + os.path.join(HERE, 'page.html')); pg.wait_for_timeout(400)
        height = pg.evaluate('document.documentElement.scrollHeight')
        y = 0
        while y < height: pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(120); y += 500
        pg.wait_for_timeout(2600); pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(200)
        info = pg.evaluate('''() => {
          const vw = document.documentElement.clientWidth, out = {};
          out.scrollW = document.documentElement.scrollWidth; out.vw = vw;
          out.wide = [...document.querySelectorAll('.sdph-pc *, .sdph-pch, .sdph-pch *')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.right > vw + 1 || r.left < -1) && !e.closest('.sdph-pc-logo-carousel, .sdph-pc-rc-view'); }).slice(0, 8).map(e => e.className + ' ' + Math.round(e.getBoundingClientRect().left) + '..' + Math.round(e.getBoundingClientRect().right));
          out.hidden = [...document.querySelectorAll('.sdph-pc *')].filter(e => getComputedStyle(e).opacity === '0' && e.getClientRects().length).slice(0, 8).map(e => e.className);
          out.heads = [...document.querySelectorAll('h1,h2,h3,h4')].map(h => h.tagName[1] + ' ' + h.textContent.trim().slice(0, 44));
          out.small = [...document.querySelectorAll('.sdph-pc a, .sdph-pc button, .sdph-pc summary, .sdph-pch a')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && (r.height < 43.5) && !e.closest('p, .sdph-pc-rc-quote'); }).slice(0, 10).map(e => (e.className || e.tagName) + ' ' + e.textContent.trim().slice(0, 22) + ' h' + Math.round(e.getBoundingClientRect().height));
          out.bad = [...document.querySelectorAll('.sdph-pc h2, .sdph-pc h3, .sdph-pc p, .sdph-pch h1, .sdph-pch p')].filter(e => getComputedStyle(e).color === 'rgb(204, 0, 0)').slice(0, 6).map(e => e.tagName + '.' + e.className + ' ' + e.textContent.trim().slice(0, 24));
          out.centered = [...document.querySelectorAll('.sdph-pc h2, .sdph-pc h3, .sdph-pc p')].filter(e => getComputedStyle(e).textAlign === 'center' && !e.closest('.sdph-pc-close, .sdph-pc-logos')).slice(0, 6).map(e => e.className);
          out.h3w = [...new Set([...document.querySelectorAll('.sdph-pc h3')].map(e => e.className + ':' + getComputedStyle(e).fontWeight))];
          out.hero = Math.round(document.querySelector('.first').getBoundingClientRect().height);
          out.gapUnder = Math.round(document.querySelector('footer').getBoundingClientRect().top - document.querySelector('.sdph-pc-page').getBoundingClientRect().bottom);
          out.total = document.documentElement.scrollHeight;
          return out; }''')
        pg.screenshot(path=os.path.join(OUTDIR, f'full-{w}.png'), full_page=True)
        pg.screenshot(path=os.path.join(OUTDIR, f'top-{w}.png'))
        if w == WIDTHS[0]: print('HEADINGS:\n  ' + '\n  '.join(info['heads']))
        del info['heads']
        print(w, json.dumps(info), 'ERRORS' if errs else 'no script errors', errs[:3])
        if info['scrollW'] > info['vw'] or info['hidden'] or errs or info['bad'] or info['gapUnder'] > 2: problems.append(w)
        ctx.close()
    br.close()
print('PROBLEM WIDTHS:', problems or 'none')
