"""Build the event page's header code injection from the current page block, so the FAQ schema always matches the page."""
import re,html,json,shutil
import os
SRC=os.environ.get('SRC','2-event-page-code-block.txt')
b=open(SRC).read()
body=re.sub(r'<style[\s\S]*?</style>','',b); body=re.sub(r'<script[\s\S]*?</script>','',body)
faq=body[body.index('id="ev-faq"'):body.index('sdph-ev-close')]
clean=lambda s: html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s))).strip()
qa=[(clean(q),clean(a)) for q,a in re.findall(r'<summary><h3[^>]*>([\s\S]*?)</h3>[\s\S]*?</summary><p>([\s\S]*?)</p></details>',faq)]
assert len(qa)==faq.count('<details'), (len(qa),faq.count('<details'))
BASE='https://www.sandiegoprofessionalheadshots.com'; URL=BASE+'/event-headshots'
DESC="Event headshot booths in San Diego for conferences, trade shows, and corporate events. Half days from $2,999, with galleries delivered in minutes."
faqld={"@context":"https://schema.org","@type":"FAQPage","@id":URL+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]}
svc={"@context":"https://schema.org","@type":"Service","@id":URL+"#service","name":"Event Headshot Booths","alternateName":"Event headshot stations","serviceType":"Event headshot booth",
 "description":"An event headshot booth, sometimes called a headshot station, is a professional headshot studio set up on-site at conferences, trade shows, and corporate events in San Diego and across Southern California. A photographer and assistant photograph up to 30 attendees per hour per booth, and each attendee receives a private online gallery by email within minutes. Every booth includes QR code and kiosk check-in, branded galleries, and a participant list after the event.",
 "url":URL,"provider":{"@type":"LocalBusiness","@id":BASE+"/#business"},
 "areaServed":[{"@type":"AdministrativeArea","name":n} for n in ("San Diego County, CA","Los Angeles County, CA","Orange County, CA","Riverside County, CA","San Bernardino County, CA")]+[{"@type":"Country","name":"United States"}],
 "audience":{"@type":"Audience","audienceType":"Event planners, conference organizers, trade show exhibitors, corporate event coordinators"},
 "offers":[
  {"@type":"Offer","name":"Half Day","description":"Up to 4 hours of headshot booth coverage. Minimum booking.","price":"2999","priceCurrency":"USD","url":URL+"#ev-pricing"},
  {"@type":"Offer","name":"Full Day","description":"Up to 8 hours of headshot booth coverage.","price":"4999","priceCurrency":"USD","url":URL+"#ev-pricing"},
  {"@type":"Offer","name":"Each Additional Day","description":"Up to 8 hours per added day, when added to a full day.","price":"3999","priceCurrency":"USD","url":URL+"#ev-pricing"}]}
page={"@context":"https://schema.org","@type":"WebPage","@id":URL+"#webpage","url":URL,"name":"Event Headshot Booths for Conferences & Trade Shows","description":DESC,"inLanguage":"en-US",
 "isPartOf":{"@type":"WebSite","url":BASE,"name":"San Diego Professional Headshots"},"about":{"@id":URL+"#service"},"mainEntity":{"@id":URL+"#service"}}
blk=lambda o:'<script type="application/ld+json">\n'+json.dumps(o,indent=2,ensure_ascii=False)+'\n</script>'
out=f'''<!-- ============================================================
  SDPH Event Headshot Booths: PAGE HEADER CODE INJECTION
  Where: the event page's own settings (gear icon) > Advanced > Page Header Code Injection.
  Replace everything in that box with this file.
  Updated 2027-01-01 for the redesigned page.

  Removed on purpose from the old version:
    - Testimonials carousel script (the new page has its own carousel built in)
    - Event calculator script and calculator.js (the calculator is gone)
    - 30 high-priority logo preloads (they slowed the first screen)
  Kept: the header fade style.
  New: FAQ schema for the {len(qa)} questions on the new page, Service schema with prices,
  WebPage schema. The FAQ text below matches the page word for word. If an FAQ
  answer changes on the page, change it here too.
============================================================ -->

<!-- Header fade over the hero video -->
<style>
  .header-announcement-bar-wrapper, .header-background-solid {{
    background: linear-gradient(to bottom, rgba(0, 0, 0, 1.0) 0%, rgba(0, 0, 0, 0.0) 70%) !important;
    opacity: 1 !important;
  }}
</style>

<!-- FAQPage Schema: /event-headshots -->
{blk(faqld)}

<!-- Service Schema - Event Headshot Booths -->
{blk(svc)}

<!-- WebPage Schema - Event Headshots -->
{blk(page)}
'''
open('event-page-header-code-injection.txt','w').write(out)
if os.path.abspath(SRC)!=os.path.abspath('2-event-page-code-block.txt'): shutil.copy(SRC,'2-event-page-code-block.txt')
for m in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>',out):
    o=json.loads(m.group(1)); print('valid JSON:',o['@type'])
pt=clean(faq)
print('questions:',len(qa),'| every question and answer found on the page word for word:',all(q in pt and a in pt for q,a in qa))
print('unique question names:',len(set(q for q,_ in qa))==len(qa),'| live webhook in block:','hooks.zapier.com' in b,'| loader or test hook in block:','sdph-draft-loader' in b or 'example.test' in b)
print('header chars:',len(out),'| block chars:',len(b))
for q,_ in qa: print('  -',q)
