import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); out={}
        for tag,w,h in (('d',1440,900),('m',390,800)):
            pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
            await pg.route('https://images.squarespace-cdn.com/**',lambda r:r.abort())
            await pg.goto('file://'+__import__('os').path.abspath('test/page.html')); await pg.wait_for_timeout(500)
            r={}
            r['order']=await pg.evaluate("[...document.querySelectorAll('.sdph-ev-page > section')].map(s=>s.id||s.className.split(' ').pop())")
            async def bar_at(sel):
                await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'start'}})"); await pg.wait_for_timeout(500)
                return await pg.evaluate("(()=>{const b=document.querySelector('.sdph-ev-sticky');return b?b.classList.contains('sdph-ev-sticky-on'):'no bar'})()")
            r['sticky at pricing']=await bar_at('#ev-pricing'); r['sticky at form']=await bar_at('#ev-quote .sdph-ev-form'); r['sticky at faq']=await bar_at('#ev-faq')
            await pg.evaluate("document.querySelectorAll('.sdph-ev-rv').forEach(e=>e.classList.add('sdph-ev-in'))")
            el=pg.locator('.sdph-ev-close'); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
            await el.screenshot(path=f'test/close_{tag}.png')
            r['close h2']=await pg.evaluate("(()=>{const h=document.querySelector('.sdph-ev-close h2');const s=getComputedStyle(h);return [s.textAlign,s.fontSize,s.color]})()")
            await pg.click('.sdph-ev-close .sdph-ev-btn'); await pg.wait_for_timeout(900)
            r['button jumps to form top']=await pg.evaluate("Math.round(document.querySelector('#ev-quote').getBoundingClientRect().top)")
            r['hscroll']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth"); r['errs']=errs; out[tag]=r; await pg.close()
        print(json.dumps(out,indent=1)); await b.close()
asyncio.run(main())
