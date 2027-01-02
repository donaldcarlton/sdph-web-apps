import html
CDN='https://images.squarespace-cdn.com/content/54c6eb0ce4b0f6cdd67c1196/'
CDN1='https://images.squarespace-cdn.com/content/v1/54c6eb0ce4b0f6cdd67c1196/'
SHEET=CDN1+'c78f6634-7c79-404d-b18c-3e2d0dc08724/Event_Headshots_CS_San_Diego_Professional_Headshots_6000px.jpg?format=2500w'
BOOTH=CDN1+'d7e36d4a-ab43-4cb6-9cb8-7681a30242f8/Event_Headshot_Booth_San-Diego-Professional-Headshots_Web.jpg?format=1000w'
logos='''d572d2fa-0295-443e-a4d9-88ed847c063a/Dell+Logo.png|Dell
e07c71d6-dead-46b1-b884-862d2dbf1f31/Union+Bank+Logo.png|Union Bank
566c5692-7528-4eff-8f62-b7ef01cdf560/JP+Morgan+Logo.png|J.P. Morgan
db9922a2-e0b5-450e-b715-76cc19031f3f/PwC+Logo.png|PwC
ad3ef100-5dc9-4b2d-b14c-46a35459c73a/Qualcomm+Logo.png|Qualcomm
79f6122b-69c6-4e4e-9f4b-d198fdf7c142/Petco+Logo.png|Petco
c067d27f-a421-4d7c-a493-8093ac88d8db/Merrill+Lynch+Logo.png|Merrill Lynch
7e7ad105-901f-4fb4-ad5d-2ab3ebe1e3c7/Sony+Logo.png|Sony
894db8e4-f8b5-4ccc-95f4-6a97ac70ea50/Illumina+Logo.png|Illumina
596e69d8-45ef-4daf-8a44-642abb2d0ab3/Wells+Fargo+Advisors+Logo.png|Wells Fargo Advisors
de30bd6b-3ba5-4503-9b0e-0a1bf1e0cfc5/Raytheon+Logo.png|Raytheon
e578de96-7361-4632-9c39-ba6147826624/Cushman+%26+Wakefield+Logo.png|Cushman & Wakefield
9a2c61a6-b2f5-4b39-acf3-fc7a33973c3e/Service+Now+Logo.png|ServiceNow
8ecfe521-dbcd-4db6-a674-63242083cf41/Morgan+Stanley+Logo.png|Morgan Stanley
19a2e277-9c0b-43c9-89ea-70ea521b6401/Ameriprise+Logo.png|Ameriprise Financial
66e9ff45-3d23-41d8-853d-2b6e20ea990f/LPL+Financial+Logo.png|LPL Financial
c97cbf79-7575-491e-853d-f9604f74b015/Intuit+Logo.png|Intuit
180185f9-d973-41a3-9fdb-7b3152e8b5dd/Solar+Turbines+Logo.png|Solar Turbines
62ceed16-beee-4aaa-a0fe-d7ceeb583bf7/Sinerton+Logo.png|Swinerton
a17de8d7-cb33-4779-93da-f7aa492c0486/USD+Logo.png|University of San Diego
cd4a0b43-3902-4788-af40-6a4aeb71d4bc/Berkshire+Hathaway+Home+Services+Logo.png|Berkshire Hathaway HomeServices
179ddf7a-0758-4065-8f1a-7fcb1a10cc32/Pacific+Sothebys+Logo.png|Pacific Sotheby's International Realty
9c89df39-b210-4563-9bfb-61205e9a0457/UCSD+Logo.png|UC San Diego
2b4cd925-2698-4680-be35-1fa0242c7b8a/Keller+Williams+Logo.png|Keller Williams
7eb7e801-3735-40de-a220-5c29683b2b85/Dentons+Logo.png|Dentons
167ab3b6-8f4d-4af1-b516-2dcbd3557f33/Dinsmore+Logo.png|Dinsmore
66de24e8-e0d9-4747-8b58-a97fa9ca193b/AFP+Logo.png|AFP
f42d98b3-44f0-4557-9d36-1166c902c196/Crinetics+Logo.png|Crinetics Pharmaceuticals
ddaebde5-5fde-48bb-8cc2-f87bc3760dd3/Commonwealth+Financial+Logo.png|Commonwealth Financial Network
53147907-9a8e-41d8-b4e8-769275ba22cd/Duane+Morris+Logo.png|Duane Morris'''.split('\n')
def track(hidden):
    cells=''.join(f'<div class="sdph-ev-logo-cell"><img class="sdph-ev-logo-img" src="{CDN}{p}" alt="{"" if hidden else html.escape(n)+" logo"}" loading="lazy" decoding="async"></div>' for p,n in (l.split('|') for l in logos))
    return f'<div class="sdph-ev-logo-track"{" aria-hidden=\"true\"" if hidden else ""}>{cells}</div>'
E=html.escape
uses=[('Conferences','Set up near registration or in a lounge as a perk for every attendee. People stop by between sessions and leave with a new headshot.','<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M6 16c.6-1.6 1.7-2.4 3-2.4s2.4.8 3 2.4M14.5 9.5H18M14.5 13H18"/>'),
('Trade shows','Draw foot traffic into your booth and capture a lead with every session. Each sign-up gives you a name, an email, and any fields you choose.','<path d="M3 9l1.6-5h14.8L21 9M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0M5 12.5V20h14v-7.5M10 20v-4.5h4V20"/>'),
('Sponsor activations',"Put a sponsor's logo on the sign-up kiosk and on every gallery. It gives them a presence at the event that attendees seek out.",'<path d="M3 11v2a1 1 0 0 0 1 1h3l8 4V6l-8 4H4a1 1 0 0 0-1 1zM18.5 9a4.2 4.2 0 0 1 0 6M8 14v4a1 1 0 0 0 1 1h1.5"/>'),
('Company meetings and kickoffs','Update headshots for the whole team while everyone is in one place. Everyone leaves with a current photo in a consistent style.','<circle cx="9" cy="7.5" r="3.5"/><path d="M2 20v-1.5a4.5 4.5 0 0 1 4.5-4.5h5a4.5 4.5 0 0 1 4.5 4.5V20M16.5 4.3a3.5 3.5 0 0 1 0 6.5M22 20v-1.5a4.5 4.5 0 0 0-3.2-4.3"/>')]
# Optional event photos (Squarespace image URLs). Left empty, the sections fall back to layouts without a photo.
import os
BUILT_IMG=os.environ.get('BUILT_IMG','a87e3cff-53a9-4833-9adf-a668f816fd40/San_Diego_Event_Headshot_Booth-0001.jpg')
PLAN_IMG=os.environ.get('PLAN_IMG','8be56bf2-406e-4317-8139-f230e42377e2/San_Diego_Event_Headshot_Booth-0004.JPG')
_CDN='https://images.squarespace-cdn.com/content/v1/54c6eb0ce4b0f6cdd67c1196/'
def photo(path,widths,sizes,alt,w,h,pos=''):
    pos=f' style="object-position:{pos}"' if pos else ''
    if '/' not in path: return f'<img src="{path}" alt="{html.escape(alt)}" width="{w}" height="{h}"{pos}>'  # local preview file
    srcset=', '.join(f'{_CDN}{path}?format={x}w {x}w' for x in widths)
    return f'<img src="{_CDN}{path}?format={widths[-1]}w" srcset="{srcset}" sizes="{sizes}" alt="{html.escape(alt)}" width="{w}" height="{h}"{pos} loading="lazy" decoding="async">'
OUT=os.environ.get('OUT','2-event-page-code-block.txt')
BUILT_VIDEO=os.environ.get('BUILT_VIDEO','/s/Event_Headshot_Booth_Promo_Captions.mp4')
VIDEO_FIG=(f'<figure class="sdph-ev-photo sdph-ev-video sdph-ev-rv">'
 f'<video muted loop playsinline controls preload="none" width="1280" height="720" poster="{_CDN}{BUILT_IMG}?format=1500w" aria-label="Video: a San Diego Professional Headshots event headshot booth from sign-up to gallery delivery">'
 f'<source src="{BUILT_VIDEO}" type="video/mp4"></video>'
 '<button type="button" class="sdph-ev-vbtn" aria-label="Pause video"><svg class="sdph-ev-vpause" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24"><rect x="5" y="4" width="5" height="16" rx="1" fill="currentColor"/><rect x="14" y="4" width="5" height="16" rx="1" fill="currentColor"/></svg><svg class="sdph-ev-vplay" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24"><path d="M7 4.5v15a1 1 0 0 0 1.5.86l12.5-7.5a1 1 0 0 0 0-1.72L8.5 3.64A1 1 0 0 0 7 4.5z" fill="currentColor"/></svg></button>'
 '</figure>')
def icon(paths): return f'<span class="sdph-ev-ico" aria-hidden="true"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{paths}</svg></span>'
steps=[('Request your quote','Send your date, venue, and expected attendance. Your quote arrives within 24 hours.'),
('Plan the experience','We set up your sign-up fields, gallery branding, booth location, and any VIP time slots before the event.'),
('Event day','We arrive 60 minutes early to set up. Attendees sign in by QR code or kiosk in under a minute, then step in for a guided session.'),
('Instant delivery','Each attendee gets a private gallery by email within minutes, with 15 to 30 images to download and share.'),
('Your participant list','After the event you receive a CSV of everyone who took part, with every field you asked us to collect.')]
cmp=[('Made for','Fun in the moment','LinkedIn, bios, and press'),('Run by','A self-serve kiosk','A photographer and assistant'),('Direction','Props and a countdown','Guided posing and live review'),('Attendees get','A print strip or GIF','15 to 30 images in a private gallery'),('You get','A few social posts','A participant list with names and emails')]
plans=[('Half Day','$2,999','Up to 4 hours of coverage','A good fit for receptions, networking events, and single-session meetings.','Minimum booking',0),
('Full Day','$4,999','Up to 8 hours of coverage','Covers a full conference day or exhibit hall hours from open to close.','',1),
('Each Additional Day','$3,999','Up to 8 hours per added day','For multi-day conferences and trade shows. The booth stays consistent from day to day, so every gallery matches.','Added to a full day',0)]
incl=['On-site mobile studio with professional lighting and backdrop','Photographer and assistant for your full coverage window','Guided posing and on-the-spot image review for every attendee','QR code and tablet kiosk check-in with your custom fields','15 to 30 images per person in a branded private gallery, delivered within minutes','Participant list delivered after the event','VIP time slots before, during, or after the event','Travel within San Diego County, setup, and breakdown','Ongoing gallery hosting']
addons=[('Basic retouching for every attendee','Delivered in 3 to 5 business days. Attendees can also buy retouching individually from their gallery.','$750 half day<br>$1,500 full day'),
('Additional booths','Run several booths at once with associate photographers for hundreds of attendees.','Same rate as<br>the first booth'),
('Hair and makeup artist','On-site touch-ups so attendees are camera-ready.','$700 half day<br>$1,200 full day'),
('Custom backdrop or signage','Branded for your event or a sponsor.','From $500')]
spec=[('Floor space','10 x 10 feet minimum per booth. A larger space is recommended.'),('Power','A standard 110V outlet'),('Wi-Fi','A reliable connection, needed for real-time image upload and instant gallery delivery. We bring a hotspot as a backup, but galleries can take longer to arrive on it.'),('Setup','We arrive 60 minutes before your start time'),('Capacity','Up to 30 attendees per hour per booth at a relaxed, unrushed pace. When demand is high, we can photograph up to 40 per hour.'),('Sign-up','QR code or on-site kiosk, under a minute per person'),('Photo delivery','Private gallery by email within minutes, 15 to 30 images each, unlimited downloads'),('Attendee data','Name, email, and your custom fields, delivered as a CSV'),('Booking lead time','3 to 4 weeks ahead is ideal. Shorter notice is often possible, so ask about your date.'),('Service area','Across Southern California, including San Diego, Los Angeles, Orange, Riverside, and San Bernardino counties, and nationwide by request'),('Travel','No travel fee within San Diego County. A travel fee applies elsewhere, and multi-day events outside San Diego require hotel accommodations.')]
faqs=[
('What is an event headshot booth?','An event headshot booth is a professional portrait studio set up on-site at a conference, trade show, or corporate event. A photographer and assistant guide each attendee through a short session with studio lighting and a clean backdrop, and every person receives a private online gallery by email within minutes. It is sometimes called a headshot station.'),
('How is a headshot booth different from a photo booth?','A photo booth is a self-serve novelty with props, a countdown, and a print strip. A headshot booth is run by a photographer and assistant with studio lighting and guided posing, and the images are made for LinkedIn profiles, company directories, and press.'),
('How many people can you photograph per hour?','Up to 30 attendees per hour per booth at a relaxed, unrushed pace with full coaching and direction. When demand is high, we can photograph up to 40 per hour. For larger events we run multiple booths with experienced associate photographers so lines stay short.'),
('What if we need multiple booths for a large conference?','We can run several booths at once with experienced associate photographers, which keeps lines short and lets us photograph hundreds of attendees over the course of your event. Each additional booth is the same rate as the first.'),
('How does the flow work during an event?','A photographer and assistant manage sign-up, pacing, and delivery, so the booth runs smoothly without disrupting your event. Each attendee is guided through a short session and knows exactly what to expect.'),
('How do attendees sign up for their headshot?',"Attendees sign up by scanning a QR code with their phone or using the tablet kiosk at the booth. It takes less than a minute and captures their contact information and any custom fields you've requested."),
('How do attendees receive their photos?','Each attendee receives a private online gallery by email within minutes of their session, with about 15 to 30 images to download and share right away. Galleries can carry your event logo and messaging.'),
("What if someone doesn't like their photo?","It's rare, because the process is built to prevent it. We coach each person through posing and expression, take several variations, and show them a quick preview before they leave the booth, so any adjustment happens on the spot. Every attendee also receives their full set of 15 to 30 images to download and use, not just one, so they always have options."),
('What does an event headshot booth cost?','A half day of up to 4 hours is $2,999 and a full day of up to 8 hours is $4,999. Each additional full day is $3,999. Basic retouching for every attendee is an optional add-on at $750 per half day or $1,500 per full day.'),
("What's included in the booth fee?",'Everything needed for a complete headshot experience: a photographer and assistant, studio lighting and backdrop, setup and breakdown, QR code and kiosk sign-up, 15 to 30 images per person in a private gallery delivered within minutes, the participant list after the event, VIP time slots, travel within San Diego County, and ongoing gallery hosting. Basic retouching for every attendee, a hair and makeup artist, and custom backdrops or signage are optional add-ons.'),
('Can attendees get retouched images?','Yes. You can add basic retouching for every attendee at $750 per half day or $1,500 per full day, or attendees can buy retouching individually from their private gallery. Retouched images are delivered in 3 to 5 business days.'),
('What is the difference between a team session and an event headshot booth?','A team session gives each person about 5 minutes of guided time, usually on a schedule your team signs up for, and includes one image per person retouched in detail by our retoucher. An event headshot booth is built for attendees dropping in: each person gets 2 to 3 minutes, and retouching is not included in the day rate. Basic retouching for every attendee is an optional add-on. For headshots on your company website or directory, a team session is the better fit.'),
('Do you offer hair and makeup services?','Yes. A professional hair and makeup artist is available as an add-on at $700 per half day or $1,200 per full day. It is especially popular for VIP sessions and when attendees want a polished, camera-ready look.'),
('Can you provide VIP sessions for speakers or executives?','Yes, and they are included. We can schedule dedicated VIP time slots before, during, or after the event for extended sessions with more poses, wardrobe changes, and personal attention.'),
('What space, power, and Wi-Fi do you need?','At least 10 x 10 feet per booth, a standard 110V outlet, and a reliable Wi-Fi connection. A larger space is recommended. The Wi-Fi lets us upload images in real time and deliver galleries within minutes. We bring a hotspot as a backup, but galleries can take longer to arrive on it. Lobbies, exhibit halls, and networking areas all work well. We coordinate placement with you or the venue ahead of time.'),
('Can you brand the booth for our event or a sponsor?','Yes. We brand galleries with your logo and messaging and can brand the sign-up kiosks as well. Custom backdrops and signage are available as add-ons starting at $500.'),
('What attendee data do we receive?','Sign-up captures name and email plus any custom fields you need, such as company, department, or phone. After the event you receive the complete participant list as a CSV.'),
('How far in advance should we book?','Three to four weeks ahead is ideal for conferences and large events, especially in spring and fall. We can often take bookings on shorter notice when the schedule allows, sometimes a week or two out, so ask about your date even if it is close.'),
('What if our event runs longer than planned?',"No problem. If you need us to stay beyond your booked hours, let us know during the event and we'll extend coverage. Extra time is billed in 1-hour increments."),
('Do you travel outside San Diego?','Yes. We work across Southern California, including San Diego, Los Angeles, Orange, Riverside, and San Bernardino counties, and we travel anywhere in the country for events. There is no travel fee within San Diego County. Outside the county a travel fee applies, and multi-day events require hotel accommodations.')]
# portraits cropped from the 5x5 sheet of event headshots (row, col). Each crop sits 3px inside its cell so the white grid lines never show.
P=[0.5,25.21,50,74.71,99.42]
def pos(i): return P[i]
# Black woman in brown sweater, bearded man in blue blazer, woman in blue top (row 1, col 4), man in navy suit and red tie,
# woman in green blazer, Black man in lavender shirt, blonde woman in beige blazer, young man in blue quarter-zip
faces=[(3,3),(1,1),(0,3),(4,1),(4,0),(2,3),(1,2),(3,4)]
mosaic=''.join(f'<div class="sdph-ev-face" style="background-position:{pos(c)}% {pos(r)}%"></div>' for r,c in [(0,2),(1,0),(2,2),(2,1)])
strip=''.join(f'<div class="sdph-ev-face sdph-ev-rv" style="background-position:{pos(c)}% {pos(r)}%"></div>' for r,c in faces)
vs=[('Photographer','A generalist who also shoots weddings, families, products, etc.','Experienced headshot specialists'),
('Posing','Little or no direction','Guided posing and coaching for every attendee'),
('Images per person','3 to 5 images, with limited downloads','15 to 30 images, with unlimited downloads'),
('Image quality','Small web-size files that only hold up on a screen','High-resolution files that work in print as well as online'),
('Delivery','Days or weeks of waiting','In their inbox within minutes'),
('Galleries','A shared Dropbox or Drive link','A branded private gallery for each attendee'),
('Lead capture','No attendee data, so the leads are lost','Names, emails, and custom fields delivered as a CSV'),
('Pricing','Extra fees for setup, galleries, or delivery','One flat rate with staff, setup, galleries, and your participant list included')]
benefits=[('A takeaway with real value','Most event swag ends up in a drawer. A professional headshot goes straight onto LinkedIn, company bios, and speaker pages, and stays there for years.'),
('A fun, engaging activation','Guided posing and live image review turn a quick photo into an experience people enjoy and talk about.'),
('Instant delivery','Every attendee gets a private gallery by email within minutes, while your event is still on their mind.'),
('A lead capture tool','Everyone signs in before their session, so you leave with names, emails, and any custom fields you choose.'),
('Your brand on every gallery',"Your logo and messaging appear on the sign-up kiosk and in each attendee's private gallery, so the booth feels like part of your event.")]
PF='https://images.squarespace-cdn.com/content/v1/54c6eb0ce4b0f6cdd67c1196/'
def pic(path,posx,alt,z=1):
    img=f'src="{PF}{path}?format=1000w" alt="{E(alt)}" style="object-position:{posx}% 50%" loading="lazy" decoding="async">'
    # z > 1 trims the bottom of the photo: the picture is drawn taller than its frame and the frame hides the overflow
    return f'<img class="sdph-ev-pic" {img}' if z==1 else f'<span class="sdph-ev-pic sdph-ev-pic-z" style="--z:{z}"><img {img}</span>'
# order is row by row: inner column first, outer (page edge) column second. Outer portraits face in toward the page or straight on.
quad=[('392b346a-b0b9-464f-95b7-43f8b796d1e8/Headshots_San_Diego_0168.jpg',52,'Professional headshot of a woman on a light gray backdrop by San Diego Professional Headshots',1.10),
('0b02e4f0-fb3d-4fe8-8d12-bd3f0c49b596/Headshots_San_Diego_0157.jpg',64,'Professional headshot of a man on a light gray backdrop by San Diego Professional Headshots',1.08),
('219e0994-3574-480c-960f-52ad70079f53/Headshots_San_Diego_0174.jpg',42,'Professional headshot of a man on a dark gray backdrop by San Diego Professional Headshots',1.07),
('c3b082be-3743-44ea-8267-e4800b1fdecf/Headshots_San_Diego_0159.jpg',42,'Professional headshot of a woman on a dark gray backdrop by San Diego Professional Headshots',1.04)]
GRID=f'<img class="sdph-ev-pic sdph-ev-pic-sq" src="{PF}96f9b85c-e148-4240-a7e8-b2ed718e57ca/CNECT_Event_Headshots_Contact_Sheet_5x5_San_Diego_Professional_Headshots.jpg?format=1500w" width="1500" height="1500" alt="Twenty-five event headshots in a consistent style by San Diego Professional Headshots" loading="lazy" decoding="async">'
STAR='<svg class="sdph-ev-star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.6.9-4.8 4.6 1.2 6.6L12 17.7l-5.9 3.1 1.2-6.6L2.5 9.6l6.6-.9z"/></svg>'
figs=[('14,000+','Happy clients','data-ev-count="14000" data-ev-suffix="+"','',''),('16','Years in business','data-ev-count="16"','',''),('5.0','On Google and Yelp','data-ev-count="5" data-ev-dec="1"',STAR,''),('4×','Yelp award winner','data-ev-count="4" data-ev-suffix="×"','',''),('One','Specialty: headshots','','',' sdph-ev-fig-one')]
XMARK='<svg class="sdph-ev-xm" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
SCRIPT="\n<script>\n/* SDPH event page: scroll reveal and number count-up. Content stays visible if this script does not run. */\n(function () {\n  var all = document.querySelectorAll('.sdph-ev-page');\n  var root = all[all.length - 1];\n  if (!root || !('IntersectionObserver' in window)) return;\n  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;\n  root.classList.add('sdph-ev-anim');\n\n  var reveal = new IntersectionObserver(function (entries) {\n    entries.forEach(function (entry) {\n      if (!entry.isIntersecting) return;\n      var el = entry.target;\n      reveal.unobserve(el);\n      var group = [].filter.call(el.parentNode.children, function (c) { return c.classList.contains('sdph-ev-rv'); });\n      var delay = Math.min(group.indexOf(el), 7) * 80;\n      el.style.transitionDelay = delay + 'ms';\n      el.classList.add('sdph-ev-in');\n      setTimeout(function () { el.classList.remove('sdph-ev-rv', 'sdph-ev-in'); el.style.transitionDelay = ''; }, delay + 900);\n    });\n  }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });\n  [].forEach.call(root.querySelectorAll('.sdph-ev-rv'), function (el) { reveal.observe(el); });\n\n  function format(n, dec) { return n.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }); }\n  var count = new IntersectionObserver(function (entries) {\n    entries.forEach(function (entry) {\n      if (!entry.isIntersecting) return;\n      var el = entry.target;\n      count.unobserve(el);\n      var end = parseFloat(el.getAttribute('data-ev-count'));\n      var dec = parseInt(el.getAttribute('data-ev-dec') || '0', 10);\n      var suffix = el.getAttribute('data-ev-suffix') || '';\n      var start = null, duration = 1500;\n      function step(t) {\n        if (start === null) start = t;\n        var p = Math.min((t - start) / duration, 1);\n        el.textContent = format(p < 1 ? end * (1 - Math.pow(1 - p, 3)) : end, dec) + suffix;\n        if (p < 1) requestAnimationFrame(step);\n      }\n      el.textContent = format(0, dec) + suffix;\n      requestAnimationFrame(step);\n    });\n  }, { threshold: 0.6 });\n  [].forEach.call(root.querySelectorAll('[data-ev-count]'), function (el) { count.observe(el); });\n})();\n</script>\n"
_a = "  [].forEach.call(root.querySelectorAll('.sdph-ev-rv'), function (el) { reveal.observe(el); });"
assert _a in SCRIPT
SCRIPT = SCRIPT.replace(_a, """  [].forEach.call(root.querySelectorAll('.sdph-ev-rv'), function (el) {
    if (!el.parentNode.hasAttribute('data-ev-cascade')) reveal.observe(el);
  });

  /* Portrait row: bring the tiles in one after another once the row is in view */
  var cascade = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      cascade.unobserve(entry.target);
      [].forEach.call(entry.target.children, function (el, i) {
        el.style.transitionDelay = (i * 130) + 'ms';
        el.classList.add('sdph-ev-in');
        setTimeout(function () { el.classList.remove('sdph-ev-rv', 'sdph-ev-in'); el.style.transitionDelay = ''; }, i * 130 + 1000);
      });
    });
  }, { threshold: 0.3 });
  [].forEach.call(root.querySelectorAll('[data-ev-cascade]'), function (el) { cascade.observe(el); });""")

_a = "  if (!root || !('IntersectionObserver' in window)) return;"
assert _a in SCRIPT
SCRIPT = SCRIPT.replace(_a, """  if (!root) return;

  /* Review carousel: arrows, swipe, slide counter, and "Read more" on long reviews */
  [].forEach.call(root.querySelectorAll('[data-ev-carousel]'), function (box) {
    var view = box.querySelector('.sdph-ev-rc-view');
    var track = box.querySelector('.sdph-ev-rc-track');
    var cards = track.children;
    var prev = box.querySelector('[data-ev-prev]');
    var next = box.querySelector('[data-ev-next]');
    var label = box.querySelector('[data-ev-count-label]');
    var index = 0;
    box.classList.add('sdph-ev-rc-on');
    function gap() { return parseFloat(getComputedStyle(track).columnGap) || 0; }
    function step() { return cards[0].getBoundingClientRect().width + gap(); }
    function last() { return Math.max(0, cards.length - Math.max(1, Math.round((view.clientWidth + gap()) / step()))); }
    function update() {
      index = Math.max(0, Math.min(index, last()));
      track.style.transform = 'translateX(' + (-index * step()) + 'px)';
      label.textContent = (index + 1) + ' / ' + (last() + 1);
      prev.disabled = index === 0;
      next.disabled = index === last();
    }
    prev.addEventListener('click', function () { index--; update(); });
    next.addEventListener('click', function () { index++; update(); });
    view.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { index--; update(); }
      if (e.key === 'ArrowRight') { index++; update(); }
    });
    var startX = null;
    view.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; }, { passive: true });
    view.addEventListener('touchend', function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX;
      startX = null;
      if (Math.abs(dx) > 40) { index += dx < 0 ? 1 : -1; update(); }
    });
    window.addEventListener('resize', update);
    [].forEach.call(box.querySelectorAll('.sdph-ev-rc-quote'), function (quote) {
      if (quote.scrollHeight <= quote.clientHeight + 4) return;
      var more = document.createElement('button');
      more.type = 'button';
      more.className = 'sdph-ev-rc-more';
      more.textContent = 'Read more';
      more.setAttribute('aria-expanded', 'false');
      more.addEventListener('click', function () {
        var open = quote.classList.toggle('sdph-ev-rc-open');
        more.textContent = open ? 'Show less' : 'Read more';
        more.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      quote.parentNode.insertBefore(more, quote.nextSibling);
    });
    update();
  });

  if (!('IntersectionObserver' in window)) return;""")


_a = "  if (!('IntersectionObserver' in window)) return;"
assert SCRIPT.count(_a) == 1
SCRIPT = SCRIPT.replace(_a, """  /* Phones: a quote bar that appears once the hero is out of view and steps aside at the quote form */
  var quoteSec = root.querySelector('#ev-quote');
  if (quoteSec && !document.querySelector('.sdph-ev-sticky')) {
    var bar = document.createElement('div');
    bar.className = 'sdph-ev-sticky';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Request a quote');
    bar.innerHTML = '<span>Half days from $2,999</span><a href="#ev-quote">Get a Quote</a>';
    document.body.appendChild(bar);
    /* Observers only: nothing runs while the page is scrolling */
    var firstSec = root.querySelector('.sdph-ev-logos') || root.firstElementChild;
    var past = false, atQuote = false;
    var place = function () { bar.classList.toggle('sdph-ev-sticky-on', past && !atQuote); };
    if ('IntersectionObserver' in window && firstSec) {
      new IntersectionObserver(function (es) { var e = es[es.length - 1]; past = !e.isIntersecting && e.boundingClientRect.top < 0; place(); }).observe(firstSec);
      new IntersectionObserver(function (es) { var e = es[es.length - 1]; atQuote = e.isIntersecting; place(); }).observe(quoteSec);
    }
  }

""" + _a)

_a = """      var start = null, duration = 1500;
      function step(t) {
        if (start === null) start = t;
        var p = Math.min((t - start) / duration, 1);
        el.textContent = format(p < 1 ? end * (1 - Math.pow(1 - p, 3)) : end, dec) + suffix;
        if (p < 1) requestAnimationFrame(step);
      }
      el.textContent = format(0, dec) + suffix;
      requestAnimationFrame(step);"""
assert SCRIPT.count(_a) == 1
SCRIPT = SCRIPT.replace(_a, """      if (document.hidden) return; /* tab in the background: leave the final number in place */
      var start = null, duration = 1500, done = false;
      function finish() { done = true; el.textContent = format(end, dec) + suffix; }
      function step(t) {
        if (done) return;
        if (start === null) start = t;
        var p = Math.min((t - start) / duration, 1);
        if (p >= 1) { finish(); return; }
        el.textContent = format(end * (1 - Math.pow(1 - p, 3)), dec) + suffix;
        requestAnimationFrame(step);
      }
      el.textContent = format(0, dec) + suffix;
      requestAnimationFrame(step);
      setTimeout(finish, duration + 400); /* failsafe: the number always lands, even if animation frames stall */""")

_a = "  if (!('IntersectionObserver' in window)) return;"
assert SCRIPT.count(_a) == 1
SCRIPT = SCRIPT.replace(_a, """  /* Promo video: plays muted while it is on screen, pauses when it leaves, with its own pause button */
  [].forEach.call(root.querySelectorAll('.sdph-ev-video'), function (box) {
    var v = box.querySelector('video'), btn = box.querySelector('.sdph-ev-vbtn');
    if (!v || !btn || !('IntersectionObserver' in window)) return;
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return; /* keeps the browser's own controls */
    var userPaused = false;
    v.removeAttribute('controls'); box.classList.add('sdph-ev-video-js');
    function sync() { btn.setAttribute('aria-label', v.paused ? 'Play video' : 'Pause video'); box.classList.toggle('sdph-ev-video-paused', v.paused); }
    function toggle() { if (v.paused) { userPaused = false; var p = v.play(); if (p && p.catch) p.catch(function () {}); } else { userPaused = true; v.pause(); } }
    btn.addEventListener('click', toggle); v.addEventListener('click', toggle);
    v.addEventListener('play', sync); v.addEventListener('pause', sync); sync();
    new IntersectionObserver(function (es) {
      var e = es[es.length - 1];
      if (e.isIntersecting) v.preload = 'auto';
      if (e.isIntersecting && e.intersectionRatio >= 0.5) { if (!userPaused && v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } }
      else if (!v.paused) v.pause();
    }, { threshold: [0, 0.5] }).observe(v);
  });

""" + _a)
_a = "var start = null, duration = 1500, done = false;"
assert SCRIPT.count(_a) == 1
SCRIPT = SCRIPT.replace(_a, "var order = [].indexOf.call(root.querySelectorAll('[data-ev-count]'), el);\n      var start = null, duration = 1100 + 280 * Math.max(order, 0), done = false; /* numbers land one after another, left to right */")

import re as _re
_src=open('inputs/reviews-carousel.txt').read()
_cards=_re.findall(r'<p class="sdph-review-card-title">(.*?)</p>\s*<blockquote class="sdph-card-quote">\s*(.*?)\s*</blockquote>.*?<span class="sdph-author-name">(.*?)</span>\s*<span class="sdph-author-context">(.*?)</span>',_src,_re.S)
assert len(_cards)==18
_by={n:(t,q,n,c) for t,q,n,c in _cards}
FEAT=_by['Nicole Naviglia']
FEAT2=_by['Jaclyn']
_first=['Richard Araujo']
REVIEWS=[_by[n] for n in _first]+[x for x in _cards if x[2] not in _first+['Nicole Naviglia','Jaclyn']]
assert len(REVIEWS)==16
GICON='<svg class="sdph-ev-g" aria-hidden="true" width="14" height="14"><use href="#sdph-ev-i-google"></use></svg>'
GSPRITE='<svg aria-hidden="true" width="0" height="0" style="position:absolute"><symbol id="sdph-ev-i-google" viewBox="0 0 24 24"><path d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" fill="#4285F4"/><path d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" fill="#34A853"/><path d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l3.66-2.84z" fill="#FBBC05"/><path d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z" fill="#EA4335"/></symbol></svg>'
EXT='<svg aria-hidden="true" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>'
STARS5='<span class="sdph-ev-stars" role="img" aria-label="5 out of 5 stars">★★★★★</span>'
def rcard(t,q,n,c): return f'<li class="sdph-ev-rc-card">{STARS5}<p class="sdph-ev-rc-title">{t}</p><blockquote class="sdph-ev-rc-quote">{q}</blockquote><div class="sdph-ev-rc-by"><div><strong>{n}</strong><span>{c}</span></div><div class="sdph-ev-rc-src">{GICON}<span>Google Review</span></div></div></li>'

CHECK='<svg class="sdph-ev-ck" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS='<svg class="sdph-ev-pm" aria-hidden="true" width="22" height="22" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
STAR='<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="#f5b301"><path d="M12 2l3 6.6 7.2.8-5.4 4.9 1.5 7.1L12 17.8 5.7 21.4l1.5-7.1L1.8 9.4 9 8.6z"/></svg>'
LOGO_HTML=open('inputs/logo-carousel.txt').read().strip()
BASE_CSS=open('base.css').read()
PAGE_CSS=open('page.css').read()+open('form.css').read()
import os
HOOK=os.environ.get('HOOK') or (open('hook_url.txt').read().strip() if os.path.exists('hook_url.txt') else '')
FORM_EVENT=open('form_event.html').read()
FORM_JS=open('form.js').read().replace('__HOOK__',HOOK)
HERO_CSS=open('hero.css').read()
hero=f'''<!-- SDPH Event Headshot Booths v2: HERO. Squarespace Code Block in a section whose background is the booth video. -->
<style>
{BASE_CSS}{HERO_CSS}</style>
<div class="sdph-ev sdph-ev-hero">
<p class="sdph-ev-eyebrow">Conferences · Trade Shows · Corporate Events</p>
<h1 class="sdph-ev-h1">Event Headshot Booths in <span>San Diego</span></h1>
<p class="sdph-ev-lead">A professional headshot studio, set up at your event. Attendees get photos they'll use for years, delivered to their inbox within minutes. You get a branded activation and a list of everyone who took part.</p>
<div class="sdph-ev-cta-row"><a class="sdph-ev-btn" href="#ev-quote">Get a Quote</a><a class="sdph-ev-btn sdph-ev-btn-ghost" href="#ev-pricing">See Pricing</a></div>
<p class="sdph-ev-micro">Quotes within 24 hours. Half days from $2,999.</p>
<ul class="sdph-ev-trust"><li>{STAR}<strong>5.0</strong> on Google</li><li>{STAR}<strong>5.0</strong> on Yelp</li><li>BBB Accredited</li><li>PPA Member</li><li>Since 2010</li></ul>
</div>
'''
page=f'''<!-- SDPH Event Headshot Booths v2: PAGE BODY. Squarespace Code Block, full-width section with no padding, directly under the hero section. -->
<style>
{BASE_CSS}{PAGE_CSS}</style>
<div class="sdph-ev sdph-ev-page">

<!-- Client logo carousel (same logos and motion as the live site) -->
<section class="sdph-ev-logos" aria-label="Clients">
<p class="sdph-ev-logos-label">Trusted by leading organizations</p>
{LOGO_HTML}
</section>

<!-- Use cases -->
<section id="ev-uses" class="sdph-ev-sec sdph-ev-mist"><div class="sdph-ev-wrap">
<div class="sdph-ev-uses-top{" sdph-ev-uses-has-photo" if BUILT_IMG else ""}">
{VIDEO_FIG if BUILT_VIDEO else (f'<figure class="sdph-ev-photo sdph-ev-rv">{photo(BUILT_IMG,(750,1000,1500),"(max-width: 820px) 100vw, 760px","Photographer guiding an attendee through a session at a San Diego event headshot booth, with her image appearing on a laptop for review",1500,1000)}</figure>' if BUILT_IMG else "")}
<div class="sdph-ev-stack sdph-ev-rv"><h2 class="sdph-ev-h2">Built for conferences, trade shows, and company events</h2>
<p>Watch the booth in action, from sign-up to delivery.</p>
<div class="sdph-ev-cta-btns"><a class="sdph-ev-btn" href="#ev-quote">Get a Quote</a><a class="sdph-ev-btn sdph-ev-btn-line" href="#ev-pricing">See Pricing</a></div></div>
</div>
<div class="sdph-ev-uses sdph-ev-g4">{''.join(f'<div class="sdph-ev-use sdph-ev-rv"><h3 class="sdph-ev-h3">{E(t)}</h3><p>{E(d)}</p></div>' for t,d,ic in uses)}</div>
</div></section>

<!-- Figures band (same numbers as the homepage) -->
<section class="sdph-ev-dark sdph-ev-figures" aria-label="San Diego Professional Headshots by the numbers"><div class="sdph-ev-wrap sdph-ev-g5">
{''.join(f'<div class="sdph-ev-rv{c}"><b><em {a}>{n}</em>{st}</b><span>{E(l)}</span></div>' for n,l,a,st,c in figs)}
</div></section>

<!-- Why a headshot booth -->
<section id="ev-why" class="sdph-ev-sec"><div class="sdph-ev-wrap sdph-ev-g2 sdph-ev-gap-lg">
<div class="sdph-ev-stack sdph-ev-rv">
<h2 class="sdph-ev-h2">Why add a headshot booth to your event</h2>
<p>A headshot booth gives attendees something they will use long after the event ends. It also gives people a reason to stop, stay a few minutes, and share their details with you.</p>
<ul class="sdph-ev-benefits">{''.join(f'<li>{CHECK}<div><h3 class="sdph-ev-h3">{E(t)}</h3><p>{E(d)}</p></div></li>' for t,d in benefits)}</ul>
</div>
<div class="sdph-ev-quad sdph-ev-rv">{''.join(pic(*x) for x in quad)}</div>
</div></section>

<!-- How it works -->
<section id="ev-how" class="sdph-ev-sec sdph-ev-dark"><div class="sdph-ev-wrap">
<div class="sdph-ev-split-head sdph-ev-rv"><h2 class="sdph-ev-h2">How it works</h2><p>We handle sign-up, pacing, and delivery. Your team has nothing to manage on event day.</p></div>
<ol class="sdph-ev-g5 sdph-ev-steps">{''.join(f'<li class="sdph-ev-rv"><span class="sdph-ev-num">0{i}</span><h3 class="sdph-ev-h3">{E(t)}</h3><p>{E(d)}</p></li>' for i,(t,d) in enumerate(steps,1))}</ol>
</div>
<div class="sdph-ev-faces" data-ev-cascade role="img" aria-label="Eight professional headshots photographed at San Diego corporate events">{strip}</div>
<div class="sdph-ev-wrap"><div class="sdph-ev-cta-row sdph-ev-rv">
<p class="sdph-ev-cta-line">Have an event date in mind? <span>Tell us about it and get a quote within 24 hours.</span></p>
<div class="sdph-ev-cta-btns"><a class="sdph-ev-btn" href="#ev-quote">Get a Quote</a><a class="sdph-ev-btn sdph-ev-btn-line" href="#ev-pricing">See Pricing</a></div>
</div></div>
</section>

<!-- How we compare -->
<section id="ev-compare" class="sdph-ev-sec"><div class="sdph-ev-wrap sdph-ev-g2 sdph-ev-g2a sdph-ev-gap-lg">
<div class="sdph-ev-stack sdph-ev-rv">
<h2 class="sdph-ev-h2">How we compare with other event headshot services</h2>
<p>Most headshot booths look alike on a proposal. These are the differences your attendees and your team will notice.</p>
{GRID}
</div>
<div class="sdph-ev-rv">
<div class="sdph-ev-scroll"><table class="sdph-ev-table sdph-ev-vs">
<thead><tr><th scope="col"><br></th><th scope="col">Many event headshot services</th><th scope="col" class="sdph-ev-hl">San Diego Professional Headshots</th></tr></thead>
<tbody>{''.join(f'<tr><th scope="row">{E(a)}</th><td><span class="sdph-ev-vs-cell">{XMARK}<span>{E(o)}</span></span></td><td class="sdph-ev-hl"><span class="sdph-ev-vs-cell">{CHECK}<span>{E(u)}</span></span></td></tr>' for a,o,u in vs)}</tbody>
</table></div>
<p class="sdph-ev-fine">Based on our research into the event headshot market and on what clients have told us about booths they hired before. Practices vary by vendor, so ask anyone you are considering how they handle each of these.</p>
</div>
</div></section>

<!-- Pricing -->
<section id="ev-pricing" class="sdph-ev-sec sdph-ev-mist"><div class="sdph-ev-wrap">
<div class="sdph-ev-stack sdph-ev-head sdph-ev-rv">
<h2 class="sdph-ev-h2">Event headshot booth pricing</h2>
<p>Flat day rates per booth, with everything listed below included. A $500 retainer per event day reserves your dates.</p>
<p>Each booth photographs up to 30 attendees per hour when traffic is steady. Most events have sessions and breaks, so send us your agenda and we'll help you estimate your total.</p>
</div>
<div class="sdph-ev-g3 sdph-ev-plans">{''.join(f'<div class="sdph-ev-plan sdph-ev-rv{" sdph-ev-plan-top" if top else ""}">{"<span class=\"sdph-ev-badge\">Best hourly value</span>" if top else ""}<h3 class="sdph-ev-h3">{n}</h3><div class="sdph-ev-price">{p}</div><p class="sdph-ev-plan-hours">{h}</p><p>{d}</p>{f'<p class="sdph-ev-plan-note">{note}</p>' if note else ""}<a class="sdph-ev-btn{"" if top else " sdph-ev-btn-line"}" href="#ev-quote">Get a Quote</a></div>' for n,p,h,d,note,top in plans)}</div>
<div class="sdph-ev-g2 sdph-ev-extras">
<div class="sdph-ev-card sdph-ev-card-dark sdph-ev-rv"><h3 class="sdph-ev-h3">Included with every booth</h3><ul class="sdph-ev-checks">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in incl)}</ul></div>
<div class="sdph-ev-card sdph-ev-rv"><h3 class="sdph-ev-h3">Optional add-ons</h3><div class="sdph-ev-addons">{''.join(f'<div><div><strong>{E(t)}</strong><span>{E(d)}</span></div><div class="sdph-ev-addon-price">{p}</div></div>' for t,d,p in addons)}</div></div>
</div>
<p class="sdph-ev-fine">Setup and teardown happen outside your coverage hours. Extra time on event day is billed in 1-hour increments. Travel is included within San Diego County. Outside the county a travel fee applies, and multi-day events require hotel accommodations. A signed photography agreement and a $500 per day non-refundable retainer are required to book.</p>
</div></section>

<!-- Reviews: featured event review, ratings, and the full review carousel -->
<section id="ev-reviews" class="sdph-ev-sec"><div class="sdph-ev-wrap">
{GSPRITE}
<div class="sdph-ev-rev-head sdph-ev-rv">
<div class="sdph-ev-stack">
<h2 class="sdph-ev-h2">What clients say</h2>
<p>Every review here is from a real client. The first two are from event headshot sessions.</p>
</div>
<div class="sdph-ev-ratings">
<a class="sdph-ev-rating" href="https://g.page/r/CewDRljhprsXEAg/review" target="_blank" rel="noopener noreferrer" aria-label="Rated 5.0 out of 5 from 87 Google reviews. Read them on Google (opens in a new tab)"><b>5.0</b><span class="sdph-ev-stars" aria-hidden="true">★★★★★</span><span class="sdph-ev-rating-label">87 Google reviews {EXT}</span></a>
<a class="sdph-ev-rating" href="https://www.yelp.com/biz/san-diego-professional-headshots-san-diego" target="_blank" rel="noopener noreferrer" aria-label="Rated 5.0 out of 5 from 63 Yelp reviews. Read them on Yelp (opens in a new tab)"><b>5.0</b><span class="sdph-ev-stars" aria-hidden="true">★★★★★</span><span class="sdph-ev-rating-label">63 Yelp reviews {EXT}</span></a>
<img class="sdph-ev-yelp" src="https://images.squarespace-cdn.com/content/54c6eb0ce4b0f6cdd67c1196/33903bf0-7f90-442e-bbed-26c705fa822b/Yelp+People+Love+Us+Award+Badge.png?content-type=image%2Fpng" alt="People Love Us on Yelp award recipient: 2020, 2022, 2025, 2026" loading="lazy">
</div>
</div>
<div class="sdph-ev-g2 sdph-ev-features">
<figure class="sdph-ev-feature sdph-ev-rv">
<div class="sdph-ev-feature-kicker">Featured event · 2-day headshot booth for Petco</div>
{STARS5}
<h3 class="sdph-ev-feature-title">{FEAT[0]}</h3>
<blockquote class="sdph-ev-feature-quote">{FEAT[1]}</blockquote>
<div class="sdph-ev-feature-stats"><div><b>2</b><span>days on site</span></div><div><b>150+</b><span>employee headshots</span></div></div>
<figcaption class="sdph-ev-rc-by"><div><strong>{FEAT[2]}</strong><span>Director, Recruitment Marketing and Events · Petco</span></div><div class="sdph-ev-rc-src">{GICON}<span>Google Review</span></div></figcaption>
</figure>
<figure class="sdph-ev-feature sdph-ev-rv">
<div class="sdph-ev-feature-kicker">Featured event · All-staff retreat for CNECT</div>
{STARS5}
<h3 class="sdph-ev-feature-title">{FEAT2[0]}</h3>
<blockquote class="sdph-ev-feature-quote">{FEAT2[1]}</blockquote>
<div class="sdph-ev-feature-stats"><div><b>2</b><span>sessions in one day</span></div><div class="sdph-ev-feature-note"><p>&ldquo;The headshot sessions were genuinely a highlight of our retreat.&rdquo;</p><span>From her thank-you email</span></div></div>
<figcaption class="sdph-ev-rc-by"><div><strong>Jaclyn Jones</strong><span>Executive Assistant · CNECT</span></div><div class="sdph-ev-rc-src">{GICON}<span>Google Review</span></div></figcaption>
</figure>
</div>
<div class="sdph-ev-rc sdph-ev-rv" data-ev-carousel>
<div class="sdph-ev-rc-view" role="region" aria-label="More client reviews" tabindex="0"><ul class="sdph-ev-rc-track">{''.join(rcard(*r) for r in REVIEWS)}</ul></div>
<div class="sdph-ev-rc-nav" role="group" aria-label="Review navigation"><button type="button" class="sdph-ev-rc-btn" data-ev-prev aria-label="Previous reviews"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg></button><span class="sdph-ev-rc-count" data-ev-count-label aria-live="polite">1 / 16</span><button type="button" class="sdph-ev-rc-btn" data-ev-next aria-label="Next reviews"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg></button></div>
</div>
</div></section>

<!-- Quote request (self-built form) -->
<section id="ev-quote" class="sdph-ev-sec sdph-ev-dark"><div class="sdph-ev-wrap">
<div class="sdph-ev-quote-head sdph-ev-rv">
<div class="sdph-ev-stack"><h2 class="sdph-ev-h2 sdph-ev-h2-xl">Get a quote for your event</h2><p>Send your date, venue, and expected attendance. You'll have a quote within 24 hours.</p></div>
<div class="sdph-ev-contact"><span>Prefer to talk it through?</span><a class="sdph-ev-phone" href="tel:+16196188003">(619) 618-8003</a><a href="mailto:info@sandiegoprofessionalheadshots.com">info@sandiegoprofessionalheadshots.com</a></div>
</div>
<ol class="sdph-ev-g3 sdph-ev-next"><li><span class="sdph-ev-num">1</span><p>You send the details. It takes about a minute.</p></li><li><span class="sdph-ev-num">2</span><p>We reply with a quote and answer any venue questions.</p></li><li><span class="sdph-ev-num">3</span><p>A signed agreement and a $500 per day retainer reserve your date.</p></li></ol>
<div class="sdph-ev-form sdph-ev-rv">{FORM_EVENT}</div>
</div></section>

<!-- Planning details -->
<section id="ev-plan" class="sdph-ev-sec sdph-ev-mist"><div class="sdph-ev-wrap sdph-ev-g2 sdph-ev-g2a sdph-ev-gap-lg">
<div class="sdph-ev-stack sdph-ev-rv">
<h2 class="sdph-ev-h2">Planning details for your venue</h2>
<p>Everything your venue or event team will ask about, in one place. Forward this section to whoever is handling the floor plan.</p>
{f'<figure class="sdph-ev-photo sdph-ev-photo-tall">{photo(PLAN_IMG,(750,1000,1500),"(max-width: 820px) 100vw, 500px","Event headshot booth set up in a hotel ballroom foyer with studio lights, white backdrop, camera stand, and review laptop",1000,1250)}<figcaption>A full booth setup. It needs at least 10 x 10 feet.</figcaption></figure>' if PLAN_IMG else ""}
</div>
<div class="sdph-ev-scroll sdph-ev-rv"><table class="sdph-ev-table sdph-ev-spec">
<thead><tr><th scope="col">Detail</th><th scope="col">What to plan for</th></tr></thead>
<tbody>{''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in spec)}</tbody>
</table></div>
</div></section>

<!-- FAQ -->
<section id="ev-faq" class="sdph-ev-sec"><div class="sdph-ev-wrap sdph-ev-narrow">
<h2 class="sdph-ev-h2">Event headshot booth FAQs</h2>
<div class="sdph-ev-faq sdph-ev-rv">{''.join(f'<details{" open" if i==0 else ""}><summary><h3 class="sdph-ev-h4">{E(q)}</h3>{PLUS}</summary><p>{E(a)}</p></details>' for i,(q,a) in enumerate(faqs))}</div>
</div></section>

<!-- Closing call to action: the page no longer ends on the form -->
<section class="sdph-ev-sec sdph-ev-mist sdph-ev-close" aria-label="Request a quote"><div class="sdph-ev-wrap sdph-ev-narrow">
<h2 class="sdph-ev-h2">Ready to schedule your event headshot booth?</h2>
<p>Send your date and venue, and you'll have a quote within 24 hours.</p>
<a class="sdph-ev-btn" href="#ev-quote">Get a Quote</a>
</div></section>


</div>
'''+SCRIPT+FORM_JS
page=page.replace('__SHEET__',SHEET)
open(OUT,'w').write(page.replace('url(SHEET)','url('+SHEET+')'))
print(len(hero),len(page))
