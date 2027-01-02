import asyncio, json
from playwright.async_api import async_playwright
Y="(sel)=>{const e=document.querySelector(sel);if(!e)return null;const r=e.getBoundingClientRect();return Math.round(r.top+scrollY)}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); out={}
        for tag,w,h in (('m',393,852),('t',800,1000),('d',1440,900)):
            pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
            await pg.route('https://images.squarespace-cdn.com/**',lambda r:r.abort())
            await pg.goto('file://'+__import__('os').path.abspath('test/page.html')); await pg.wait_for_timeout(600)
            await pg.evaluate("document.querySelector('.sdph-ev-page').classList.remove('sdph-ev-anim')")
            async def ys(sels): return [await pg.evaluate(Y,s) for s in sels]
            r={}
            r['uses: h2, line, video, buttons, cards']=await ys(['#ev-uses h2','#ev-uses .sdph-ev-uses-top p','#ev-uses figure','#ev-uses .sdph-ev-cta-btns','#ev-uses .sdph-ev-uses'])
            r['why: h2, intro, portraits, benefits']=await ys(['#ev-why h2','#ev-why .sdph-ev-stack > p','#ev-why .sdph-ev-quad','#ev-why .sdph-ev-benefits'])
            r['how: head, strip, steps, cta']=await ys(['#ev-how .sdph-ev-split-head','#ev-how .sdph-ev-faces','#ev-how .sdph-ev-steps','#ev-how .sdph-ev-cta-row'])
            r['how widths: head, strip, steps, cta row']=await pg.evaluate("['#ev-how .sdph-ev-split-head','#ev-how .sdph-ev-faces','#ev-how .sdph-ev-steps','#ev-how .sdph-ev-cta-row'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return [Math.round(r.left),Math.round(r.width)]})")
            r['hscroll']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth"); r['errs']=errs
            r['blank class on dates']=await pg.evaluate("[...document.querySelectorAll('.sdph-qf input[type=date]')].map(d=>d.classList.contains('sdph-qf-blank'))")
            if tag=='m':
                for name,sel in (('uses','#ev-uses'),('why','#ev-why'),('how','#ev-how')):
                    await pg.locator(sel).screenshot(path=f'test/mob_{name}.png')
            out[tag]=r; await pg.close()
        print(json.dumps(out,indent=1)); await b.close()
asyncio.run(main())
