import asyncio, json
from playwright.async_api import async_playwright
L="[...document.querySelectorAll('form.sdph-qf select[name^=day_]')].filter(e=>!e.disabled).map(e=>e.parentNode.querySelector('span').textContent)"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1440,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
        await pg.route('https://images.squarespace-cdn.com/**',lambda r:r.abort())
        await pg.goto('file://'+__import__('os').path.abspath('test/page.html'))
        out={}
        await pg.fill('[name=event_date]','2027-01-05'); await pg.select_option('[name=coverage]','Multiple days'); await pg.fill('[name=end_date]','2027-01-07')
        for d in ('2 days','3 days','4 days'):
            await pg.select_option('[name=days]',d); out[d]=await pg.evaluate(L)
        await pg.fill('[name=end_date]',''); out['no last day, 4 days']=await pg.evaluate(L)
        await pg.check('[name=date_tbd]'); out['date not set, 4 days']=await pg.evaluate(L)
        out['errs']=errs; print(json.dumps(out,indent=1)); await b.close()
asyncio.run(main())
