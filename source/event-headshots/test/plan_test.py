import asyncio, json
from urllib.parse import parse_qs
from playwright.async_api import async_playwright
VIS="[...document.querySelectorAll('form.sdph-qf [data-qf-plan]')].filter(e=>!e.hidden).map(e=>e.matches('p')?'note':e.querySelector('span').textContent.replace(' *',''))"
async def run(w,h,tag):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:150])); sent=[]
        async def hook(r): sent.append(r.request.post_data); await r.fulfill(status=200,body='ok')
        await pg.route('https://hooks.example.test/**',hook)
        await pg.route('https://images.squarespace-cdn.com/**',lambda r:r.abort())
        await pg.goto('file://'+__import__('os').path.abspath('test/page.html'))
        await pg.evaluate("document.querySelector('.sdph-ev-page').classList.remove('sdph-ev-anim')")
        out={}
        out['start']=await pg.evaluate(VIS)
        await pg.fill('[name=event_date]','2027-01-05')
        await pg.select_option('[name=coverage]','Multiple days'); out['multi, no last day']=await pg.evaluate(VIS)
        for end,key in (('2027-01-06','2-day range'),('2027-01-07','3-day range'),('2027-01-08','4-day range'),('2027-01-11','7-day range'),('2027-01-14','10-day range')):
            await pg.fill('[name=end_date]',end); out[key]=await pg.evaluate(VIS)
        await pg.select_option('[name=days]','3 days'); out['10-day range, 3 days picked']=await pg.evaluate(VIS)
        out['skip option when undated']=await pg.evaluate("[...document.querySelector('[name=day_1]').options].map(o=>o.textContent)")
        await pg.fill('[name=end_date]','2027-01-05'); out['same day']=await pg.evaluate(VIS)
        await pg.wait_for_timeout(2600); await pg.click('.sdph-qf-btn'); await pg.wait_for_timeout(300)
        out['same day message']=await pg.evaluate("(document.querySelector('[name=end_date]').parentNode.querySelector('.sdph-qf-msg')||{}).textContent")
        await pg.check('[name=date_tbd]'); out['date not set']=await pg.evaluate(VIS)
        await pg.select_option('[name=days]','2 days'); out['date not set, 2 days']=await pg.evaluate(VIS)
        await pg.select_option('[name=days]','5 or more days'); out['date not set, 5+']=await pg.evaluate(VIS)
        await pg.uncheck('[name=date_tbd]'); await pg.fill('[name=event_date]','2027-01-05'); await pg.fill('[name=end_date]','2027-01-07')
        out['back to 3-day range']=await pg.evaluate(VIS)
        out['options when dated']=await pg.evaluate("[...document.querySelector('[name=day_1]').options].map(o=>o.textContent)")
        await pg.select_option('[name=day_1]','Half day (up to 4 hours)'); await pg.select_option('[name=day_2]','No coverage this day'); await pg.select_option('[name=day_3]','Full day (up to 8 hours)')
        await pg.fill('[name=name]','Jordan Avery'); await pg.fill('[name=email]','jordan@example.com'); await pg.fill('[name=company]','Acme Biotech'); await pg.fill('[name=venue]','Manchester Grand Hyatt, San Diego')
        await pg.locator('.sdph-ev-form').screenshot(path=f'test/plan2_{tag}.png')
        box=lambda n: pg.evaluate(f"(()=>{{const r=document.querySelector('[name={n}]').getBoundingClientRect();return [Math.round(r.left),Math.round(r.top)]}})()")
        out['positions end/day1/day2/day3']=[await box('end_date'),await box('day_1'),await box('day_2'),await box('day_3')]
        await pg.select_option('[name=coverage]','Full day (up to 8 hours)'); out['back to full day']=await pg.evaluate(VIS)
        await pg.select_option('[name=coverage]','Multiple days'); out['multi again']=await pg.evaluate(VIS)
        await pg.click('.sdph-qf-btn'); await pg.wait_for_timeout(500)
        q={k:v[0] for k,v in parse_qs(sent[0],keep_blank_values=True).items()} if sent else {}
        out['sent']={k:q.get(k) for k in ('date','event_date','end_date','days','day_1','day_2','day_3','day_4','subject')}
        out['summary']=q.get('summary','').split('\n')
        out['done shown']=await pg.evaluate("!document.querySelector('.sdph-qf-done').hidden")
        out['hscroll']=await pg.evaluate("document.documentElement.scrollWidth>innerWidth"); out['errs']=errs
        print(tag,json.dumps(out,indent=1)); await b.close()
asyncio.run(run(1440,900,'d')); asyncio.run(run(390,800,'m'))
