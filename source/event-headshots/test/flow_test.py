import asyncio, json
from urllib.parse import parse_qs
from playwright.async_api import async_playwright
SHOW="[...document.querySelectorAll('form.sdph-qf [data-qf-show]')].filter(e=>!e.hidden).map(e=>(e.querySelector('select,input')||{name:'note'}).name)"
TOP="[...document.querySelectorAll('form.sdph-qf .sdph-qf-grid > *')].filter(e=>!e.hidden&&e.offsetParent).slice(1,9).map(e=>e.matches('p')?'note':(e.querySelector('span,legend')||e).textContent.trim().replace(/\\s+/g,' '))"
OPTS="[...document.querySelector('[name=coverage]').options].map(o=>o.textContent)"
DOPTS="[...document.querySelector('[name=day_1]').options].map(o=>o.textContent)"
async def page(b,w,h):
    pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:150])); sent=[]
    async def hook(r): sent.append(r.request.post_data); await r.fulfill(status=200,body='ok')
    await pg.route('https://hooks.example.test/**',hook)
    await pg.route('https://images.squarespace-cdn.com/**',lambda r:r.abort())
    await pg.goto('file://'+__import__('os').path.abspath('test/page.html'))
    await pg.evaluate("document.querySelector('.sdph-ev-page').classList.remove('sdph-ev-anim')")
    return pg,errs,sent
def q(sent,i=0): return {k:v[0] for k,v in parse_qs(sent[i],keep_blank_values=True).items()}
async def send(pg): await pg.wait_for_timeout(2600); await pg.click('.sdph-qf-btn'); await pg.wait_for_timeout(500)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        out={}
        # 1 start state and empty submit
        pg,errs,sent=await page(b,1440,900)
        out['start fields']=await pg.evaluate(TOP)
        await pg.click('.sdph-qf-btn'); await pg.wait_for_timeout(200)
        out['error msgs']=await pg.evaluate("[...document.querySelectorAll('.sdph-qf-msg')].map(e=>[e.textContent,getComputedStyle(e).color])")
        out['focus after error']=await pg.evaluate("document.activeElement.name")
        out['dl after error']=await pg.evaluate("(window.dataLayer||[]).filter(x=>x&&x.event).map(x=>x.event+(x.quote_form_fields?':'+x.quote_form_fields:''))")
        # 2 date not set
        await pg.check('[name=date_tbd]')
        out['tbd fields']=await pg.evaluate(TOP); out['tbd options']=await pg.evaluate(OPTS)
        r={}
        for v in ['80','300-400','not sure','1,200','about 250']:
            await pg.fill('[name=attendees]',v); r[v]='booths' in await pg.evaluate(SHOW)
        out['booths shown for']=r
        await pg.select_option('[name=coverage]','Multiple days'); out['tbd multi fields']=await pg.evaluate(TOP)
        out['count options']=await pg.evaluate("[...document.querySelector('[name=days]').options].map(o=>o.textContent)")
        await pg.select_option('[name=days]','More than 7 days'); out['tbd more than 7']=await pg.evaluate(TOP)
        await pg.select_option('[name=days]','Not sure yet'); out['tbd not sure']=await pg.evaluate(TOP)
        await pg.select_option('[name=days]','3 days'); out['tbd 3 days']=await pg.evaluate(TOP); out['tbd day options']=await pg.evaluate(DOPTS)
        await pg.select_option('[name=day_1]','Half day (up to 4 hours)'); await pg.select_option('[name=day_2]','Full day (up to 8 hours)')
        await pg.locator('.sdph-ev-form').screenshot(path='test/flow_tbd_d.png')
        await pg.fill('[name=name]','Lydia Park'); await pg.fill('[name=email]','lydia@example.com')
        await send(pg); d=q(sent)
        out['tbd payload']={k:d.get(k) for k in ('date','coverage','days','day_1','day_2','day_3','location','status','subject')}; out['tbd summary']=d['summary'].split('\n')
        out['errs1']=errs; await pg.close()
        # 3 single day
        pg,errs,sent=await page(b,1440,900)
        await pg.fill('[name=event_date]','2027-03-14'); out['single fields']=await pg.evaluate(TOP); out['single options']=await pg.evaluate(OPTS)
        await pg.fill('[name=end_date]','2027-03-14'); out['same day fields']=await pg.evaluate(TOP)
        await pg.fill('[name=end_date]','2027-03-10'); await pg.fill('[name=name]','A B'); await pg.fill('[name=email]','a@example.com'); await pg.select_option('[name=coverage]','Half day (up to 4 hours)')
        await pg.click('.sdph-qf-btn'); await pg.wait_for_timeout(200)
        out['end before start']=await pg.evaluate("[...document.querySelectorAll('.sdph-qf-msg')].map(e=>e.textContent)")
        await pg.fill('[name=end_date]',''); await pg.fill('[name=venue]','Client office, Sorrento Valley')
        await pg.locator('.sdph-ev-form').screenshot(path='test/flow_single_d.png')
        await send(pg); d=q(sent)
        out['single payload']={k:d.get(k) for k in ('date','coverage','day_1','days','end_date','location','subject')}; out['single summary']=d['summary'].split('\n')
        out['dl single']=await pg.evaluate("(window.dataLayer||[]).filter(x=>x&&x.event&&/quote/.test(x.event)).map(x=>x.event)")
        out['errs2']=errs; await pg.close()
        # 4 multi-day
        pg,errs,sent=await page(b,1440,900)
        await pg.fill('[name=event_date]','2027-03-14'); await pg.select_option('[name=coverage]','Half day (up to 4 hours)'); await pg.fill('[name=end_date]','2027-03-16')
        out['multi fields']=await pg.evaluate(TOP); out['multi options']=await pg.evaluate(DOPTS); out['day_1 carried']=await pg.evaluate("document.querySelector('[name=day_1]').value")
        await pg.select_option('[name=day_2]','No coverage this day'); await pg.select_option('[name=day_3]','Full day (up to 8 hours)')
        await pg.fill('[name=attendees]','400 to 500'); await pg.fill('[name=name]','Jordan Avery'); await pg.fill('[name=email]','jordan@example.com'); await pg.fill('[name=company]','Acme Biotech')
        await pg.locator('.sdph-ev-form').screenshot(path='test/flow_multi_d.png')
        await pg.fill('[name=end_date]','2027-03-25'); out['long fields']=await pg.evaluate(TOP)
        await pg.fill('[name=end_date]','2027-03-16'); out['back to 3 days, day_2']=await pg.evaluate("document.querySelector('[name=day_2]').value")
        await send(pg); d=q(sent)
        out['multi payload']={k:d.get(k) for k in ('date','coverage','days','day_1','day_2','day_3','booths','headcount','subject')}; out['multi summary']=d['summary'].split('\n')
        open('test/email_v4.html','w').write('<body style="margin:24px;font-family:Helvetica">'+d['summary_html']+'</body>')
        out['errs3']=errs; await pg.close()
        # 5 spam path
        pg,errs,sent=await page(b,1440,900)
        await pg.fill('[name=event_date]','2027-05-02'); await pg.select_option('[name=coverage]','Full day (up to 8 hours)'); await pg.fill('[name=name]','Sam Bot'); await pg.fill('[name=email]','sam@example.com')
        await pg.evaluate("document.querySelector('[name=qf_leave_blank]').value='http://spam.example'")
        await send(pg); d=q(sent) if sent else {}
        out['spam']=[d.get('status'),d.get('subject'),'qf_leave_blank' in d, await pg.evaluate("!document.querySelector('.sdph-qf-done').hidden"), await pg.evaluate("(window.dataLayer||[]).filter(x=>x&&x.event&&/quote/.test(x.event)).map(x=>x.event)")]
        out['errs4']=errs; await pg.close()
        # 6 phone
        pg,errs,sent=await page(b,390,800)
        await pg.fill('[name=event_date]','2027-03-14'); await pg.fill('[name=end_date]','2027-03-16')
        out['mobile']=await pg.evaluate("(()=>{const y=n=>Math.round(document.querySelector('[name='+n+']').getBoundingClientRect().top+scrollY);const o=['event_date','date_tbd','end_date','day_1','day_2','day_3','venue'].map(y);return {inOrder:o.every((v,i)=>!i||v>o[i-1]),hscroll:document.documentElement.scrollWidth>innerWidth,formH:Math.round(document.querySelector('.sdph-ev-form').getBoundingClientRect().height)}})()")
        await pg.locator('.sdph-ev-form').screenshot(path='test/flow_multi_m.png')
        out['errs5']=errs
        print(json.dumps(out,indent=1)); await b.close()
asyncio.run(main())
