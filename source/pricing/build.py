"""Builds the redesigned /pricing page: the page header code block, the page-body code block, and the page header code.

Run from this folder:  python3 build.py
Writes:  ../../drafts/pricing/hero.txt     page header block (holds the H1), pasted into the first section's code block
         ../../drafts/pricing/page.txt     page-body block, loaded by the draft page's loader
         ../../drafts/pricing/header.txt   page header code (schema), installed at launch

Team prices are the public figures Donald gave on 2027-01-01 (see claude/site-facts.md, section 5).
"""
import html, json, os, re, datetime
from zoneinfo import ZoneInfo

E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
# PC_OUT sends a trial build somewhere else (used for the sample tier picture), so the draft files are never touched by it.
OUT = os.environ.get('PC_OUT') or os.path.join(HERE, '..', '..', 'drafts', 'pricing')
PF = 'https://images.squarespace-cdn.com/content/v1/54c6eb0ce4b0f6cdd67c1196/'
BASE = 'https://www.sandiegoprofessionalheadshots.com'
SBS = 'San Diego Professional Headshots'

# ---------------------------------------------------------------- links (all verified on the live /pricing page, 2027-01-01)
L_BOOK = '/online-booking'
L_QUOTE = '/quote'
L_TEAM_QUOTE = '/team-headshots#team-headshot-pricing'
L_TEAM = '/team-headshots'
L_EVENT_QUOTE = '/event-headshots#ev-quote'
L_EVENT = '/event-headshots'
L_INDIVIDUAL = '/individual-headshots'

# ---------------------------------------------------------------- images (portfolio and event page images already on the site)
IMG = {
    # The seven session photos are the ones on the booking cards at /online-booking (Donald, 2027-01-02), so each session shows the same
    # face here and where it is booked. The last value is the crop position those cards use for a square frame.
    'express':  ('c4fce6dd-e028-454e-b625-4fb3ff0d85d9/Headshots_San_Diego-56.jpg', 1440, 1029, 'Professional headshot of a man in a black sweater on a white backdrop by ' + SBS, '75% 20%'),
    'pro':      ('9fa5bd22-59ab-44cd-a707-3710191d092c/Headshots_San_Diego-37.jpg', 1440, 1029, 'Professional headshot of a woman in a gray top on a dark gray backdrop by ' + SBS, '70% 20%'),
    'exec':     ('509b7e78-2d75-43b2-815c-9eb8f30722d9/Headshot_San_Diego-69.jpg', 1440, 1029, 'Professional headshot of a woman in a white blazer on a tan backdrop by ' + SBS, '65% 20%'),
    'mobile':   ('982c0415-cca6-4ef1-b6ca-bab73321da46/Headshots_San_Diego-31.jpg', 1440, 1029, 'Headshot of a man in a navy blazer on a dark gray backdrop', '40% 20%'),
    'enviro':   ('df56a20d-a80c-4b2b-9eb7-1746f5f8f3d5/Headshots_San_Diego-57.jpg', 1440, 1029, 'Environmental headshot of a woman in a black blazer in an office setting', '40% 20%'),
    'eras':     ('8397e891-dc45-4c22-902c-994b6ebe5356/Headshots_San_Diego-15.jpg', 1440, 1029, 'Headshot of a woman in glasses and a black blazer on a gray backdrop', '70% 20%'),
    'military': ('a9abf89a-1bdf-4c80-9145-c58073171e2e/Headshots_San_Diego-42.jpg', 1029, 1440, 'Official portrait of a Navy service member in dress uniform in front of an American flag', '50% 15%'),
    'booth':    ('a87e3cff-53a9-4833-9adf-a668f816fd40/San_Diego_Event_Headshot_Booth-0001.jpg', 2500, 1406, 'Photographer photographing an attendee at a San Diego event headshot booth, with her image on a laptop for review'),
    'sheet':    ('184b0f74-8d25-473a-a2e2-0f8d9f6a0090/Team_Headshots_Contact_Sheet_6x6_1000px.jpg', 1000, 1000, 'Corporate team headshots in one consistent style by ' + SBS),
}


def img(key, widths, sizes, cls='', lazy=True, style='', alt=None):
    path, w, h, a = IMG[key][:4]
    style = style or (f'object-position:{IMG[key][4]}' if len(IMG[key]) > 4 else '')
    a = a if alt is None else alt
    srcset = ', '.join(f'{PF}{path}?format={x}w {x}w' for x in widths)
    mid = widths[min(1, len(widths) - 1)]
    return (f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{PF}{path}?format={mid}w" srcset="{srcset}" sizes="{sizes}" '
            f'alt="{E(a)}" width="{w}" height="{h}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}'
            f'{" loading=" + chr(34) + "lazy" + chr(34) + " decoding=" + chr(34) + "async" + chr(34) if lazy else ""}>')


def thumb(key, px, cls='', lazy=True, alt=None, style=''):
    path, w, h, a = IMG[key][:4]
    style = style or (f'object-position:{IMG[key][4]}' if len(IMG[key]) > 4 else '')
    a = a if alt is None else alt
    return (f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{PF}{path}?format=300w" alt="{E(a)}" width="{px}" height="{px}"'
            f'{f" style={chr(34)}{style}{chr(34)}" if style else ""}{" loading=" + chr(34) + "lazy" + chr(34) + " decoding=" + chr(34) + "async" + chr(34) if lazy else ""}>')


# ---------------------------------------------------------------- icons
CHECK = '<svg class="sdph-pc-ck" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK_SM = CHECK.replace('width="20" height="20"', 'width="17" height="17"')
PLUS = '<svg class="sdph-pc-pm" aria-hidden="true" width="22" height="22" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
ARROW = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
STARS5 = '<span class="sdph-pc-stars" aria-hidden="true">★★★★★</span>'

# ---------------------------------------------------------------- content
# Individual sessions. Prices are Donald's 2027 rates (given 2027-01-01, in effect the week of launch). Times, looks and
# retouching levels are as on the live booking cards at /individual-headshots (read 2027-01-01).
plans = [
    ('Express Studio Session', '$229', ['20 minute session', '1 look', 'Standard retouching for 1 image'],
     'One strong, polished headshot in a quick, streamlined session.', '/express-studio-session', 'express', False),
    ('Professional Studio Session', '$295', ['30 minute session', '2 looks', 'Premium retouching for 2 images'],
     'Multiple looks in an efficient session. The right fit for most professionals.', '/professional-studio-session', 'pro', True),
    ('Executive Studio Session', '$495', ['60 minute session', '3 looks', 'Premium retouching for 3 images'],
     'A relaxed, extended session with room to refine details and explore variety.', '/executive-studio-session', 'exec', False),
]
more = [
    ('On location', 'We come to your office, home, or a setting you choose.', [
        ('Mobile Studio Location Session', '$595', 'Up to 30 minutes, plus setup · Up to 2 looks · Premium retouching for 2 images',
         'Studio lighting and a backdrop set up at your office or residence.', '/mobile-studio-session', 'mobile'),
        ('Environmental Headshot Session', '$695', 'Up to 60 minutes · Up to 3 looks · Premium retouching for 3 images',
         'Photographed in your real environment, indoors or outdoors, after a pre-shoot consultation.', '/environmental-headshot-session', 'enviro'),
    ]),
    ('ERAS residency and military', 'Studio sessions built around application and official photo requirements.', [
        ('ERAS Residency Headshot Session', '$249', '20 minute session · 1 look · Premium retouching for 1 image',
         'Formatted and delivered to current ERAS specifications.', '/residency-headshots', 'eras'),
        ('Military & Civil Service Studio Session', '$249', '20 minute session · 1 look · Premium retouching for 1 image',
         'Photographed in front of an American flag for official applications.', '/military-civil-service', 'military'),
    ]),
]
studio_incl = ['Professional coaching and direction', 'Live image review during your session', 'Same-day online gallery',
               'Professional retouching for the images in your package',
               'High-resolution and web-optimized final images, ready for print, web, and social media',
               'Headshot preparation and style guide']
# What every team session includes, in Donald's words (2027-01-01). The setup line applies to on-site sessions only, and says so.
# No full-body portraits here: those belong to team portrait composites, which are rare and quoted separately.
team_incl = ['Mobile studio setup with professional lighting and backdrop, for on-site sessions',
             'Guided posing and direction to help everyone look confident and natural',
             'Private online gallery delivered to each participant',
             'Centralized master gallery for your team to view and download all images',
             'One professionally retouched image per person',
             'High resolution and web resolution files',
             'Commercial and personal usage license for all delivered images']
TEAM_SPACE = 'On-site sessions need a minimum of 10 x 10 feet of cleared floor space to set up the mobile studio (backdrop and lighting).'
# Team rate card for 2027, recommended by Claude from his sent quotes, the jobs he won and published market rates, and put on the draft
# at his request on 2027-01-02. Two ways to book:
#   Per person, for teams under 40. Published as "from" rates. Behind them each band's rate applies only to the people in that band
#   ($180 each for 3 to 4, $160 for 5 to 6, $150 for 7 to 9, then $105 for each person from the 10th to the 24th and $65 from the 25th
#   to the 39th), so adding a person never lowers the job total. The top rate is a floor, never a ceiling.
#   By time, for 40 or more people and for open sign-up days: a half-day or full-day rate plus a per-person rate, setup included.
# Times are his estimate of 5 minutes per person, and 10 minutes each for teams under 5.
TEAM_TIERS = [('3 to 9 people', '$150', '30 to 45 minutes'), ('10 to 24 people', '$120', '1 to 2 hours'), ('25 to 39 people', '$100', '2 to 3 hours')]
TEAM_LOW, TEAM_HIGH = TEAM_TIERS[-1][1], TEAM_TIERS[0][1]
TEAM_RATES_TEXT = (f'from {TEAM_TIERS[0][1]} per person for {TEAM_TIERS[0][0]}, '
                   + ', '.join(f'{r} for {sz.replace(" people", "")}' for sz, r, t in TEAM_TIERS[1:-1]) + f', and {TEAM_TIERS[-1][1]} for {TEAM_TIERS[-1][0].replace(" people", "")}')
# He confirmed this rate card as final on 2027-01-02. Additional days get no discount for teams: every day is the day rate.
HALF, HOUR, FULL, DAY_PP = 2399, 300, 3499, 50
money = lambda n: f'${n:,}'
# Add-ons for individual sessions, with the prices Donald gave on 2027-01-02. The live site already says additional retouching is bought
# through the gallery, additional looks depend on time, and expedited turnaround is for when timing is critical. It printed no prices.
# How they are added (Donald, 2027-01-02): all of them on the session's booking page or during the session. An additional retouched image
# can also be ordered through the gallery. A full-body portrait is head to toe and includes the feet.
# He dropped the $80 look-and-retouch bundle the same day: at the 2027 prices, booking the next session up costs less.
# Descriptions stay to a few words (his instruction). A look is a wardrobe, backdrop, or style change.
ind_addons = [('Additional retouched image', 'Also available from your gallery.', '$50 per image'),
              ('Additional look', 'A wardrobe, backdrop, or style change.', '$50 per look'),
              ('Full-body portrait', 'Head to toe, including your feet.', '$100'),
              ('Expedited retouching', 'Delivered within 24 hours.', '$50')]
# Most team sessions are on-site, so the setup fee and travel lead this list and are not called optional. Travel carries no number (Donald).
# Order set by Donald (2027-01-02). The setup fee is shown in the two pricing cards, so it is not repeated here.
team_addons = [('Group photos', 'Team and group portraits.', 'From $249'),
               ('Additional look', 'A wardrobe, backdrop, or style change.', '$50 per person'),
               ('Hair and makeup artist', 'On-site touch-ups for your team.', 'From $700'),
               ('Travel fee', 'No fee within San Diego County.', 'Quoted')]
rates = [('Half Day', '$2,999', 'Up to 4 hours of coverage. Minimum booking.', ''),
         ('Full Day', '$4,999', 'Up to 8 hours of coverage.', 'Best hourly value'),
         ('Each Additional Day', '$3,999', 'Up to 8 hours per added day, when added to a full day.', '')]
ev_incl = ['On-site mobile studio with professional lighting and backdrop', 'Photographer and assistant for your full coverage window',
           'Guided posing and on-the-spot image review for every attendee', 'QR code and tablet kiosk check-in with your custom fields',
           '15 to 30 images per person in a branded private gallery, delivered within minutes', 'Participant list delivered after the event',
           'VIP time slots before, during, or after the event', 'Travel within San Diego County, setup, and breakdown', 'Ongoing gallery hosting']
addons = [('Basic retouching for every attendee', 'Delivered in 3 to 5 business days.', '$750 half day<br>$1,500 full day'),
          ('Additional booths', 'Run several booths at once for larger events.', 'Same rate as<br>the first booth'),
          ('Hair and makeup artist', 'On-site touch-ups so attendees are camera-ready.', '$700 half day<br>$1,200 full day'),
          ('Custom backdrop or signage', 'Branded for your event or a sponsor.', 'From $500')]
faqs = [
    ('How much do headshots cost in San Diego?',
     "Professional headshot pricing in San Diego typically ranges from $100 to $500 or more for an individual session, depending on the photographer's experience, what is included, and the level of retouching. Some photographers charge a session fee that includes no images, then add a fee for each photo you keep. Our packages include the session and your retouched images. Individual sessions at San Diego Professional Headshots are $229 for the Express session, $295 for the Professional session, and $495 for the Executive session, with on-location sessions from $595."),
    ('Which individual session should I book?',
     'The Professional Studio Session is the right fit for most people. It is $295 for 30 minutes, two looks, and two retouched images. Choose the Express session at $229 if you need one polished headshot in a single look, or the Executive session at $495 if you want a full hour, three looks, and three retouched images.'),
    ('Is retouching included in the price?',
     "Yes, for individual sessions. Each session includes professional retouching for the number of images listed. The Express session includes standard retouching, and every other session includes premium retouching. Retouching for additional images can be purchased through your gallery. For team sessions, each person's selected image is retouched. For event headshot booths, basic retouching is an optional add-on."),
    ('When will I receive my photos?',
     'For individual sessions, your proof gallery is delivered the same day. Once you choose your final images, standard retouching is completed within 3 to 5 business days. Expedited turnaround is available for an additional fee. For team sessions, each person receives a private proof gallery within 24 hours. At event headshot booths, attendees receive their gallery by email within minutes.'),
    ('Can I add more looks to my session?',
     'Additional looks can be added for an additional fee if time allows. We will help you decide what makes sense during your session.'),
    ('Do I need to pay a deposit to book?',
     'Individual sessions are booked online with no deposit required. Corporate team sessions are reserved with a $500 retainer. Event headshot booths are reserved with a signed photography agreement and a $500 retainer per event day.'),
    ('How much do corporate team headshots cost?',
     "Team headshots are priced two ways. Teams under 40 are priced per person: " + TEAM_RATES_TEXT + f", plus a $399 on-site setup fee. Teams of 40 or more, and open sign-up days, are priced by time: {money(HALF)} for a half day of up to 4 hours or {money(FULL)} for a full day of up to 8 hours, plus {money(DAY_PP)} per person, with setup included. There is no travel fee within San Diego County, and travel outside the county is quoted with your session. Group photos start at $249, and a hair and makeup artist starts at $700. Sessions take about 5 minutes per person. Request a quote with your team size and location, and you'll receive pricing for your group within 24 hours."),
    ('Do you offer group or team discounts?',
     "Yes. Team headshots are priced per person, and the per-person rate drops as your group gets larger. Event headshot booths are priced by the half day or full day, with a lower rate for each additional full day. Request a quote from either page and we'll respond within 24 hours."),
    ('What does an event headshot booth cost?',
     'A half day of up to 4 hours is $2,999 and a full day of up to 8 hours is $4,999. Each additional full day is $3,999. Basic retouching for every attendee is an optional add-on at $750 per half day or $1,500 per full day.'),
    ('What is the difference between a team session and an event headshot booth?',
     'A team session gives each person about 5 minutes of guided time, usually on a schedule your team signs up for, and includes one image per person retouched in detail by our retoucher. An event headshot booth is built for attendees dropping in: each person gets 2 to 3 minutes, and retouching is not included in the day rate. Basic retouching for every attendee is an optional add-on. For headshots on your company website or directory, a team session is the better fit.'),
    ('Is there a travel fee?',
     'There is no travel fee within San Diego County for team sessions or event headshot booths. Outside the county a travel fee applies and is quoted with your session, and multi-day events require hotel accommodations. Team sessions at your office or hotel have a $399 on-site setup fee. We work across Southern California, including San Diego, Los Angeles, Orange, Riverside, and San Bernardino counties, and nationwide by request.'),
    ('Do you offer military discounts?',
     'Yes. As a veteran-owned business, we offer a 10 percent discount for active duty and prior military service members with valid ID. Use code MIL10 during online booking and upload a photo of your military or veteran ID on the booking form.'),
    ('How do I book a team or event session?',
     'Request a quote from the team or event page and you will receive a proposal for your group size, location, and dates. A $500 retainer reserves a team date, and event bookings are reserved with a $500 retainer per event day.'),
]
BAR_IND = 'Individual sessions from $229|Book Online|' + L_BOOK
BAR_TEAM = 'Team quote within 24 hours|Get a Team Quote|' + L_TEAM_QUOTE
BAR_EVENT = 'Half days from $2,999|Get an Event Quote|' + L_EVENT_QUOTE

# ---------------------------------------------------------------- the one line of proof on the page
GOOGLE_COUNT, YELP_COUNT = 87, 63  # as shown on the live event and individual pages, 2027-01-01. Re-check before launch.
G_REVIEWS = 'https://g.page/r/CewDRljhprsXEAg/review'
Y_REVIEWS = 'https://www.yelp.com/biz/san-diego-professional-headshots-san-diego'

# ---------------------------------------------------------------- page header block
HERO_CSS = open(os.path.join(HERE, 'hero.css')).read()


def path(href, name, price):
    return (f'<a class="sdph-pch-path" href="{href}"><span class="sdph-pch-path-txt"><span class="sdph-pch-path-name">{name}</span>'
            f'<span class="sdph-pch-path-price">{price}</span></span><span class="sdph-pch-arrow">{ARROW}</span></a>')


hero = f'''<!-- ============================================================
     SDPH Pricing (v2) : PAGE HEADER
     Where: Squarespace Code Block in the first section of the page.
            The section has a plain dark background (no video or image).
     Notes: - Pricing is an information page, so this is a compact header, not a hero.
            - This block holds the page H1.
            - Stretch the code block across the full width of the grid.
            - The three links jump to #pc-individual, #pc-teams and #pc-events,
              which live in the page-body code block in the section below.
     ============================================================ -->
<style>
{HERO_CSS}</style>

<div class="sdph-pch">
  <div class="sdph-pch-copy">
    <h1 class="sdph-pch-h1">Headshot Pricing in <span>San Diego</span></h1>
    <p class="sdph-pch-lead">Clear rates for individual sessions, corporate teams, and event headshot booths. Individual sessions can be booked online today.</p>
  </div>
  <nav class="sdph-pch-paths" aria-label="Pricing by service">
    {path('#pc-individual', 'Individuals', 'Sessions from <b>$229</b>')}
    {path('#pc-teams', 'Teams', f'From <b>{TEAM_LOW}</b> per person, or by the day')}
    {path('#pc-events', 'Events', 'Booths from <b>$2,999</b> per half day')}
  </nav>
</div>
'''

# ---------------------------------------------------------------- page-body block
PAGE_CSS = open(os.path.join(HERE, 'page.css')).read()
PAGE_JS = open(os.path.join(HERE, 'page.js')).read()


def plan_card(n, p, specs, d, href, key, top):
    return (f'<div class="sdph-pc-plan sdph-pc-rv{" sdph-pc-plan-top" if top else ""}">'
            f'{"<span class=" + chr(34) + "sdph-pc-badge" + chr(34) + ">Most popular</span>" if top else ""}'
            f'<div class="sdph-pc-plan-pic">{img(key, (300, 500), "112px")}</div>'
            f'<div class="sdph-pc-plan-body"><h4 class="sdph-pc-h3">{E(n)}</h4><p class="sdph-pc-price">{p}</p>'
            f'<ul class="sdph-pc-specs">{"".join(f"<li>{CHECK_SM}{E(s)}</li>" for s in specs)}</ul><p>{E(d)}</p>'
            f'<a class="sdph-pc-btn{"" if top else " sdph-pc-btn-line"}" href="{href}" aria-label="Book the {E(n)} online">Book Online</a></div></div>')


def more_group(label, note, rows):
    items = ''.join(
        f'<li>{thumb(key, 84, cls="sdph-pc-more-pic")}'
        f'<div class="sdph-pc-more-txt"><h4 class="sdph-pc-h4">{E(n)}</h4><p class="sdph-pc-more-specs">{E(specs)}</p><p>{E(d)}</p></div>'
        f'<div class="sdph-pc-more-buy"><span class="sdph-pc-more-price">{p}</span><a class="sdph-pc-btn sdph-pc-btn-line" href="{href}" aria-label="Book the {E(n)} online">Book Online</a></div></li>'
        for n, p, specs, d, href, key in rows)
    return (f'<div class="sdph-pc-card sdph-pc-more-card sdph-pc-rv"><div class="sdph-pc-group"><h3 class="sdph-pc-h3">{E(label)}</h3><p>{E(note)}</p></div>'
            f'<ul class="sdph-pc-more">{items}</ul></div>')


def team_options():
    """Two ways to book, side by side and built the same way: per person for teams under 40, and a day rate plus a
    per-person rate for larger teams. Every day-rate row shows the per-person rate next to it, so the sum is never in doubt."""
    row = lambda name, note, price, extra='', cls='': (f'<li{cls}><span class="sdph-pc-tier-size">{E(name)}</span><span class="sdph-pc-tier-rate">{price}'
                                                       + (f'<em>{E(extra)}</em>' if extra else '') + f'</span><span class="sdph-pc-tier-time">{E(note)}</span></li>')
    fee = ' class="sdph-pc-tier-fee"'
    per_rows = ''.join(row(size, f'About {t}', f'<i>from</i> <b>{rate}</b>') for size, rate, t in TEAM_TIERS)
    per_rows += row('On-site setup fee', 'Added to sessions at your office or hotel. None for studio sessions.', '<b>$399</b>', cls=fee)
    per = ('<div class="sdph-pc-team-price sdph-pc-rv"><span class="sdph-pc-badge">Best for teams under 40</span>'
           '<div class="sdph-pc-opt-head"><h3 class="sdph-pc-h3">Per person</h3><p>Efficient sessions on a set schedule, for small to mid-size teams.</p></div>'
           f'<ul>{per_rows}</ul>'
           '<p>Your rate steps down gradually as your team grows. Session times are estimates at about 5 minutes per person.</p></div>')
    plus = f'+ {money(DAY_PP)} per person'
    day_rows = row('Half day', 'Up to 4 hours on site, up to 48 people', f'<b>{money(HALF)}</b>', plus)
    day_rows += row('Full day', 'Up to 8 hours on site, up to 96 people', f'<b>{money(FULL)}</b>', plus)
    day_rows += row('Each extra hour', 'When your team needs a little more than a half day', f'<b>{money(HOUR)}</b>', cls=fee)
    day_rows += row('On-site setup', 'Part of the day rate', '<b>Included</b>', cls=fee)
    n = 45
    day = ('<div class="sdph-pc-team-price sdph-pc-rv"><span class="sdph-pc-badge">Best for 40 or more people</span>'
           '<div class="sdph-pc-opt-head"><h3 class="sdph-pc-h3">Day rate + per person</h3>'
           '<p>For larger teams, or when you need a more flexible schedule.</p></div>'
           f'<ul>{day_rows}</ul>'
           f'<p>Example: {n} people in a half day is {money(HALF)} plus {n} at {money(DAY_PP)} each, for {money(HALF + n * DAY_PP)}.</p></div>')
    return f'<div class="sdph-pc-team-opts">{per}{day}</div>'


def addon_cells(rows):
    return ''.join(f'<li><strong>{E(t)}</strong><b>{p}</b><span>{E(d)}</span></li>' for t, d, p in rows)


def addon_rows(rows):
    return ''.join(f'<div><div><strong>{E(t)}</strong><span>{E(d)}</span></div><div class="sdph-pc-addon-price">{p}</div></div>' for t, d, p in rows)


page_body = f'''<div class="sdph-pc sdph-pc-page" data-pc-bar-default="{BAR_IND}">

<!-- Individual sessions -->
<section id="pc-individual" class="sdph-pc-sec sdph-pc-mist" data-pc-bar="{BAR_IND}"><div class="sdph-pc-wrap">
<div class="sdph-pc-stack sdph-pc-head sdph-pc-rv">
<h2 class="sdph-pc-h2">Individual headshot sessions</h2>
<p>One-on-one guided sessions with retouching included. No deposit required.</p>
<p class="sdph-pc-rated">{STARS5}<span>Rated 5.0 on <a href="{G_REVIEWS}" target="_blank" rel="noopener noreferrer">Google ({GOOGLE_COUNT} reviews)</a> and <a href="{Y_REVIEWS}" target="_blank" rel="noopener noreferrer">Yelp ({YELP_COUNT} reviews)</a></span></p>
</div>
<div class="sdph-pc-group sdph-pc-rv"><h3 class="sdph-pc-h3">Studio sessions</h3><p>At our Miramar studio.</p></div>
<div class="sdph-pc-g3 sdph-pc-plans">{''.join(plan_card(*p) for p in plans)}</div>
<div class="sdph-pc-after sdph-pc-rv"><div><p>Book Online opens that session's booking page. Pick a date and time, fill in your details, and you're confirmed.</p><p>Not sure which session fits? <a class="sdph-pc-text-link" href="{L_INDIVIDUAL}">Compare everything included in each session</a>.</p></div>
<div><p><strong>Standard retouching</strong> is light hair, skin, and clothing cleanup for a polished, natural image.</p><p><strong>Premium retouching</strong> adds advanced cleanup, with subtle refinements such as acne and under-eye cleanup.</p></div></div>
<div class="sdph-pc-card sdph-pc-card-dark sdph-pc-incl sdph-pc-rv"><h3 class="sdph-pc-h3">Every studio session includes</h3><ul class="sdph-pc-checks">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in studio_incl)}</ul></div>
<div class="sdph-pc-g2 sdph-pc-more-wrap">{''.join(more_group(*g) for g in more)}</div>
<div class="sdph-pc-addstrip sdph-pc-ind-addons sdph-pc-rv"><div class="sdph-pc-group"><h3 class="sdph-pc-h3">Add-ons</h3><p>Add any of these when you book online or during your session.</p></div><ul>{addon_cells(ind_addons)}</ul></div>
</div></section>

<!-- Corporate team headshots -->
<section id="pc-teams" class="sdph-pc-sec" data-pc-bar="{BAR_TEAM}"><div class="sdph-pc-wrap">
<div class="sdph-pc-team-top">
<h2 class="sdph-pc-h2 sdph-pc-team-h2 sdph-pc-rv">Corporate team headshots</h2>
<div class="sdph-pc-team-body sdph-pc-rv">
<p class="sdph-pc-team-intro">Fully managed on-site sessions at your office or hotel for teams of 3 to 300+, with consistent results across your whole team. Studio sessions are also available.</p>
<div class="sdph-pc-team-cta"><a class="sdph-pc-btn" href="{L_TEAM_QUOTE}">Get a Team Quote</a><span>You&#39;ll have a quote within 24 hours.</span></div>
</div>
{img('sheet', (500, 750, 1000), '(max-width: 820px) 100vw, 580px', cls='sdph-pc-sheet sdph-pc-rv')}
</div>
{team_options()}
<div class="sdph-pc-card sdph-pc-card-dark sdph-pc-incl sdph-pc-team-inclstrip sdph-pc-rv"><h3 class="sdph-pc-h3">What&#39;s included</h3><ul class="sdph-pc-checks">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in team_incl)}</ul>
<p class="sdph-pc-team-space">{TEAM_SPACE}</p></div>
<div class="sdph-pc-addstrip sdph-pc-rv"><h3 class="sdph-pc-h3">Add-ons</h3><ul>{addon_cells(team_addons)}</ul></div>
<div class="sdph-pc-cta-row sdph-pc-cta-light sdph-pc-rv">
<p class="sdph-pc-cta-line">Pricing for your team within 24 hours <span>Send your team size and location, and we&#39;ll reply with a detailed quote. A $500 retainer reserves your date.</span></p>
<a class="sdph-pc-btn" href="{L_TEAM_QUOTE}">Get a Team Quote</a>
</div>
</div></section>

<!-- Event headshot booths -->
<section id="pc-events" class="sdph-pc-sec sdph-pc-dark" data-pc-bar="{BAR_EVENT}"><div class="sdph-pc-wrap">
<div class="sdph-pc-ev-top">
<div class="sdph-pc-stack sdph-pc-rv">
<h2 class="sdph-pc-h2">Event headshot booths</h2>
<p>A staffed headshot station for conferences, trade shows, and corporate events. Flat day rates per booth, with everything listed below included. <a class="sdph-pc-text-link" href="{L_EVENT}">See how the booth works</a>.</p>
</div>
<figure class="sdph-pc-photo sdph-pc-rv">{img('booth', (750, 1000, 1500), '(max-width: 820px) 100vw, 640px')}</figure>
</div>
<div class="sdph-pc-rates">{''.join(f'<div class="sdph-pc-rate sdph-pc-rv"><div class="sdph-pc-rate-name"><h3 class="sdph-pc-h3">{E(n)}</h3>{f"<span class={chr(34)}sdph-pc-tag{chr(34)}>{E(tag)}</span>" if tag else ""}</div><b>{p}</b><p>{E(d)}</p></div>' for n, p, d, tag in rates)}</div>
<div class="sdph-pc-g2 sdph-pc-extras">
<div class="sdph-pc-card sdph-pc-card-line sdph-pc-rv"><h3 class="sdph-pc-h3">Included with every booth</h3><ul class="sdph-pc-checks">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in ev_incl)}</ul></div>
<div class="sdph-pc-card sdph-pc-rv"><h3 class="sdph-pc-h3">Optional add-ons</h3><div class="sdph-pc-addons">{addon_rows(addons)}</div></div>
</div>
<p class="sdph-pc-fine">Setup and teardown happen outside your coverage hours. Extra time on event day is billed in 1-hour increments. Travel is included within San Diego County. Outside the county a travel fee applies, and multi-day events require hotel accommodations. A signed photography agreement and a $500 per day non-refundable retainer are required to book.</p>
<div class="sdph-pc-cta-row sdph-pc-rv">
<p class="sdph-pc-cta-line">Have an event date in mind? <span>Send your date and venue, and you'll have a quote within 24 hours.</span></p>
<a class="sdph-pc-btn" href="{L_EVENT_QUOTE}">Get an Event Quote</a>
</div>
</div></section>

<!-- FAQ -->
<section id="pc-faq" class="sdph-pc-sec"><div class="sdph-pc-wrap sdph-pc-narrow">
<h2 class="sdph-pc-h2">Headshot pricing FAQs</h2>
<div class="sdph-pc-faq sdph-pc-rv">{''.join(f'<details{" open" if i == 0 else ""}><summary><h3 class="sdph-pc-h4">{E(q)}</h3>{PLUS}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(faqs))}</div>
</div></section>

<!-- Closing band -->
<section class="sdph-pc-sec sdph-pc-mist sdph-pc-close" aria-label="Book or request a quote"><div class="sdph-pc-wrap sdph-pc-narrow">
<h2 class="sdph-pc-h2">Ready when you are</h2>
<p>Book an individual session online, or request a quote for your team or event.</p>
<div class="sdph-pc-btns"><a class="sdph-pc-btn" href="{L_BOOK}">Book Online</a><a class="sdph-pc-btn sdph-pc-btn-line" href="{L_QUOTE}">Request a Quote</a></div>
<p class="sdph-pc-contact">Questions? Call <a href="tel:+16196188003">(619) 618-8003</a> or email <a href="mailto:info@sandiegoprofessionalheadshots.com">info@sandiegoprofessionalheadshots.com</a></p>
</div></section>

</div>
'''

stamp = datetime.datetime.now(ZoneInfo('America/Los_Angeles')).strftime('%Y-%m-%d %H:%M %Z')
page = (f'<!-- draft build: {stamp} -->\n'
        '<!-- SDPH Pricing v2: PAGE BODY. Squarespace Code Block, full-width section with no padding, directly under the page header section. -->\n'
        f'<style>\n{PAGE_CSS}</style>\n{page_body}\n<script>\n{PAGE_JS}</script>\n')

# ---------------------------------------------------------------- page header code (schema). FAQ text is taken from the built page, so it always matches.
_body = re.sub(r'<style[\s\S]*?</style>|<script[\s\S]*?</script>', '', page)
_faq = _body[_body.index('id="pc-faq"'):_body.index('sdph-pc-close')]
_clean = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()
qa = [(_clean(q), _clean(a)) for q, a in re.findall(r'<summary><h3[^>]*>([\s\S]*?)</h3>[\s\S]*?</summary><p>([\s\S]*?)</p></details>', _faq)]
assert len(qa) == _faq.count('<details') == len(faqs)
URL = BASE + '/pricing'
# Meta description. Donald's standing instruction (2027-01-01): keep it in step with the prices printed on the page, and update it
# whenever a price changes. The same text goes in the page's SEO description field in Squarespace.
DESC = f'Headshot pricing in San Diego: individual sessions from {plans[0][1]} with online booking, team headshots from {TEAM_LOW} per person, and event headshot booths from {rates[0][1]}.'
offer = lambda n, p, u, d='': {'@type': 'Offer', 'name': n, 'price': p, 'priceCurrency': 'USD', 'url': BASE + u, **({'description': d} if d else {})}
num = lambda s: s.replace('$', '').replace(',', '') + '.00'
ind_offers = [offer(n, num(p), href, f'{specs[0]}, {specs[1]}, {specs[2]}.'.replace(' session,', ' studio session,')) for n, p, specs, d, href, k, t in plans]
ind_offers += [offer(n, num(p), href, specs.replace(' · ', ', ') + '.') for _, _, rows in more for n, p, specs, d, href, k in rows]
team_cat = {'@type': 'OfferCatalog', 'name': 'Corporate Team Headshots', 'url': BASE + L_TEAM,
            'description': f'Teams under 40 are priced per person, from {TEAM_HIGH} per person for 3 to 9 people to {TEAM_LOW} for 25 to 39. Teams of 40 or more are priced by the half day ({money(HALF)}) or full day ({money(FULL)}) plus {money(DAY_PP)} per person. On-site at your office or hotel, or in studio, for teams of 3 to 300+. A $500 retainer reserves the date.',
            'itemListElement': [
                {'@type': 'AggregateOffer', 'name': 'Team headshots, per person', 'lowPrice': num(TEAM_LOW), 'priceCurrency': 'USD', 'url': BASE + L_TEAM,
                 'description': 'Per-person rate by team size: ' + ', '.join(f'{size} from {rate}' for size, rate, t in TEAM_TIERS) + '.'},
                offer('Team headshots, half day', f'{HALF}.00', L_TEAM, f'Up to 4 hours on site, plus {money(DAY_PP)} per person. Setup included.'),
                offer('Team headshots, full day', f'{FULL}.00', L_TEAM, f'Up to 8 hours on site, plus {money(DAY_PP)} per person. Setup included.'),
                offer('On-site setup fee', '399.00', L_TEAM, 'For per-person sessions at your office or hotel. Studio sessions have no setup fee.'),
                offer('Group photos', '249.00', L_TEAM, 'From $249.'),
                offer('Hair and makeup artist', '700.00', L_TEAM, 'From $700.')]}
catalog = {'@context': 'https://schema.org', '@type': 'OfferCatalog', '@id': URL + '#rates', 'name': 'Headshot Pricing', 'url': URL,
           'provider': {'@type': 'LocalBusiness', '@id': BASE + '/#business'},
           'itemListElement': [
               {'@type': 'OfferCatalog', 'name': 'Individual Headshot Sessions', 'itemListElement': ind_offers},
               team_cat,
               {'@type': 'OfferCatalog', 'name': 'Event Headshot Booths',
                'description': 'Every booth includes ' + ', '.join(x[0].lower() + x[1:] for x in ev_incl[:-1]) + ', and ' + ev_incl[-1].lower() + '. A $500 retainer per event day reserves the dates.',
                'itemListElement': [offer('Event headshot booth, half day', '2999.00', L_EVENT, 'Up to 4 hours. Minimum booking.'),
                                    offer('Event headshot booth, full day', '4999.00', L_EVENT, 'Up to 8 hours.'),
                                    offer('Event headshot booth, additional full day', '3999.00', L_EVENT, 'Up to 8 hours per added day, when added to a full day.'),
                                    offer('Basic retouching for every attendee, half day', '750.00', L_EVENT),
                                    offer('Basic retouching for every attendee, full day', '1500.00', L_EVENT)]}]}
webpage = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': URL + '#webpage', 'name': 'Headshot Pricing in San Diego', 'description': DESC, 'url': URL,
           'speakable': {'@type': 'SpeakableSpecification', 'cssSelector': ['h1', 'h2']},
           'about': {'@type': 'LocalBusiness', '@id': BASE + '/#business'}, 'mainEntity': {'@id': URL + '#rates'}}
faqld = {'@context': 'https://schema.org', '@type': 'FAQPage', '@id': URL + '#faq',
         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}
blk = lambda o: '<script type="application/ld+json">\n' + json.dumps(o, indent=2, ensure_ascii=False) + '\n</script>'
header = f'''<!-- ============================================================
  SDPH Pricing: PAGE HEADER CODE INJECTION (for launch, not yet installed)
  Where: the pricing page's own settings (gear icon) > Advanced > Page Header Code Injection.
  Replace everything in that box with this file when the redesigned page launches.
  Built {stamp} from the draft page block.

  FAQ schema: the {len(qa)} questions on the new page, word for word.
  WebPage schema: the description matches the prices printed on the page (Donald's standing instruction). Put the same
    text in the page's SEO description field: "{DESC}"
  Rates schema: the seven individual sessions, the public team figures and the event rates.
  Dropped: the old "keep code block text visible" style, which targeted the old page block.
============================================================ -->

<!-- Header fade over the dark page header (same as the event page) -->
<style>
  .header-announcement-bar-wrapper, .header-background-solid {{
    background: linear-gradient(to bottom, rgba(0, 0, 0, 1.0) 0%, rgba(0, 0, 0, 0.0) 70%) !important;
    opacity: 1 !important;
  }}
</style>

<!-- WebPage Schema - Pricing -->
{blk(webpage)}

<!-- Pricing Rates Schema - Pricing -->
{blk(catalog)}

<!-- FAQPage Schema: /pricing -->
{blk(faqld)}
'''

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'hero.txt'), 'w').write(hero)
open(os.path.join(OUT, 'page.txt'), 'w').write(page)
open(os.path.join(OUT, 'header.txt'), 'w').write(header)
if not os.environ.get('PC_OUT'):
    _loader = open(os.path.join(OUT, '..', 'loader.html')).read()
    assert 'drafts/event-headshots/page.txt' in _loader
    open(os.path.join(OUT, 'loader.html'), 'w').write(_loader.replace('drafts/event-headshots/page.txt', 'drafts/pricing/page.txt'))
for bad in ('\u2014', 'sdph-ev', '--ev-'):
    assert bad not in page + hero, bad
print('hero', len(hero), 'page', len(page), 'header', len(header), '| faq', len(qa))
