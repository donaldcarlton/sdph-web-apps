"""Builds the redesigned /pricing page: the hero code block, the page-body code block, and the page header code.

Run from this folder:  python3 build.py
Writes:  ../../drafts/pricing/hero.txt     hero block, pasted into the hero section's code block
         ../../drafts/pricing/page.txt     page-body block, loaded by the draft page's loader
         ../../drafts/pricing/header.txt   page header code (schema), installed at launch

Set TEAM_PRICES=1 to print the two team figures that are on the live /pricing page today
($597 for a team of three in studio, $399 on-site travel and setup). Off by default: team
prices are unverified, so no team numbers are printed without Donald's say-so.
"""
import html, json, os, re, datetime
from zoneinfo import ZoneInfo

E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'drafts', 'pricing')
SHARED = os.path.join(HERE, '..', 'event-headshots', 'inputs')
TEAM_PRICES = os.environ.get('TEAM_PRICES') == '1'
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
    'express':  ('162588e8-3cfb-4623-b5dd-f0ed4a9b1536/Headshots_San_Diego-47.jpg', 1440, 1029, 'Professional headshot of a woman in a black blazer on a light gray backdrop by ' + SBS),
    'pro':      ('91073387-50b5-4478-a543-49710bd8b22e/Headshots_San_Diego-26.jpg', 1440, 1029, 'Professional headshot of a man in a gray plaid blazer on a dark gray backdrop by ' + SBS),
    'exec':     ('603512bb-f960-445f-b10e-95869b2a89ba/Headshots_San_Diego-17.jpg', 1440, 1029, 'Professional headshot of a woman in a blue blazer on a medium gray backdrop by ' + SBS),
    'mobile':   ('a8e4d10b-5830-4e02-b9d3-95c98ce9b8a9/Headshots_San_Diego-24.jpg', 1440, 1029, 'Headshot of a woman in a navy blazer on a gray backdrop'),
    'enviro':   ('1743490059386-KNI1LEPGVUP08F7H0WDD/0046_SDPH_%25282%2529.jpg', 1841, 1315, 'Environmental headshot of a woman in a black blazer in an office setting'),
    'eras':     ('1fe10cf8-f554-4418-bf49-5afc171c0c74/Headshots_San_Diego-61.jpg', 1440, 1029, 'Headshot of a physician in a white coat'),
    'military': ('77fe3816-6572-487f-8775-38b8c6881946/Headshots_San_Diego-20.jpg', 1029, 1440, 'Official portrait of a Navy officer in front of an American flag'),
    'hero':     ('f5b3ef84-d13d-4d46-ba5f-757c0af9ed22/Headshots_San_Diego-3.jpg', 1440, 1029, ''),
    'sheet':    ('184b0f74-8d25-473a-a2e2-0f8d9f6a0090/Team_Headshots_Contact_Sheet_6x6_1000px.jpg', 1000, 1000, 'Corporate team headshots in one consistent style by ' + SBS),
    'booth':    ('a87e3cff-53a9-4833-9adf-a668f816fd40/San_Diego_Event_Headshot_Booth-0001.jpg', 2500, 1406, 'Photographer photographing an attendee at a San Diego event headshot booth, with her image on a laptop for review'),
}
YELP = 'https://images.squarespace-cdn.com/content/54c6eb0ce4b0f6cdd67c1196/33903bf0-7f90-442e-bbed-26c705fa822b/Yelp+People+Love+Us+Award+Badge.png?format=300w'


def img(key, widths, sizes, cls='', lazy=True, style='', alt=None):
    path, w, h, a = IMG[key]
    a = a if alt is None else alt
    srcset = ', '.join(f'{PF}{path}?format={x}w {x}w' for x in widths)
    mid = widths[min(1, len(widths) - 1)]
    return (f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{PF}{path}?format={mid}w" srcset="{srcset}" sizes="{sizes}" '
            f'alt="{E(a)}" width="{w}" height="{h}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}'
            f'{" loading=" + chr(34) + "lazy" + chr(34) + " decoding=" + chr(34) + "async" + chr(34) if lazy else ""}>')


def thumb(key, px, cls='', lazy=True, alt=None, style=''):
    path, w, h, a = IMG[key]
    a = a if alt is None else alt
    return (f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{PF}{path}?format=300w" alt="{E(a)}" width="{px}" height="{px}"'
            f'{f" style={chr(34)}{style}{chr(34)}" if style else ""}{" loading=" + chr(34) + "lazy" + chr(34) + " decoding=" + chr(34) + "async" + chr(34) if lazy else ""}>')


# ---------------------------------------------------------------- icons
CHECK = '<svg class="sdph-pc-ck" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK_SM = CHECK.replace('width="20" height="20"', 'width="17" height="17"')
PLUS = '<svg class="sdph-pc-pm" aria-hidden="true" width="22" height="22" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
STAR16 = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"><path d="M12 2l3 6.6 7.2.8-5.4 4.9 1.5 7.1L12 17.8 5.7 21.4l1.5-7.1L1.8 9.4 9 8.6z"/></svg>'
FIGSTAR = '<svg class="sdph-pc-star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6.1 6.6.9-4.8 4.6 1.2 6.6L12 17.7l-5.9 3.1 1.2-6.6L2.5 9.6l6.6-.9z"/></svg>'
ARROW = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
GSPRITE = '<svg aria-hidden="true" width="0" height="0" style="position:absolute"><symbol id="sdph-pc-i-google" viewBox="0 0 24 24"><path d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" fill="#4285F4"/><path d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" fill="#34A853"/><path d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l3.66-2.84z" fill="#FBBC05"/><path d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z" fill="#EA4335"/></symbol></svg>'
GICON = '<svg aria-hidden="true" width="14" height="14"><use href="#sdph-pc-i-google"></use></svg>'
EXT = '<svg aria-hidden="true" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>'
STARS5 = '<span class="sdph-pc-stars" role="img" aria-label="5 out of 5 stars">★★★★★</span>'

# ---------------------------------------------------------------- content
# Individual sessions. Prices, times, looks, retouched images and descriptions are as on the live /pricing page (read 2027-01-01).
plans = [
    ('Express Studio Session', '$199', ['20 minute session', '1 look', '1 retouched image'],
     'One strong, polished headshot in a quick, streamlined session.', '/express-studio-session', 'express', False),
    ('Professional Studio Session', '$295', ['30 minute session', '2 looks', '2 retouched images'],
     'Multiple looks in an efficient session. The right fit for most professionals.', '/professional-studio-session', 'pro', True),
    ('Executive Studio Session', '$495', ['60 minute session', '3 looks', '3 retouched images'],
     'A relaxed, extended session with room to refine details and explore variety.', '/executive-studio-session', 'exec', False),
]
more = [
    ('On location', 'We come to your office, home, or a setting you choose.', [
        ('Mobile Studio Location Session', '$495', 'Up to 30 minutes, plus setup · Up to 2 looks · 2 retouched images',
         'Studio lighting and a backdrop set up at your office or residence.', '/mobile-studio-session', 'mobile'),
        ('Environmental Headshot Session', '$695', 'Up to 60 minutes · Up to 3 looks · 3 retouched images',
         'Photographed in your real environment, indoors or outdoors, after a pre-shoot consultation.', '/environmental-headshot-session', 'enviro'),
    ]),
    ('ERAS residency and military', 'Studio sessions built around application and official photo requirements.', [
        ('ERAS Residency Headshot Session', '$249', '20 minute session · 1 look · 1 retouched image',
         'Formatted and delivered to current ERAS specifications.', '/residency-headshots', 'eras'),
        ('Military & Civil Service Studio Session', '$249', '20 minute session · 1 look · 1 retouched image',
         'Photographed in front of an American flag for official applications.', '/military-civil-service', 'military'),
    ]),
]
studio_incl = ['Professional coaching and direction', 'Live image review during your session', 'Same-day online gallery',
               'Professional retouching for the images in your package',
               'High-resolution and web-optimized final images, ready for print, web, and social media',
               'Headshot preparation and style guide']
team_how = ['About 5 minutes per person, so the workday keeps moving', 'In our studio, or on-site at your office',
            'Scheduling, coordination, and delivery handled for you',
            'Per-person rate is based on volume, so it drops as your group grows', 'A $500 retainer reserves your date']
rates = [('Half Day', '$2,999', 'Up to 4 hours of coverage. Minimum booking.', ''),
         ('Full Day', '$4,999', 'Up to 8 hours of coverage.', 'Best hourly value'),
         ('Each Additional Day', '$3,999', 'Up to 8 hours per added day, when added to a full day.', '')]
ev_incl = ['On-site mobile studio with professional lighting and backdrop', 'Photographer and assistant for your full coverage window',
           'Guided posing and on-the-spot image review for every attendee', 'QR code and tablet kiosk check-in with your custom fields',
           '15 to 30 images per person in a branded private gallery, delivered within minutes', 'Participant list delivered after the event',
           'VIP time slots before, during, or after the event', 'Travel within San Diego County, setup, and breakdown', 'Ongoing gallery hosting']
addons = [('Retouching for every attendee', 'Delivered in 3 to 5 business days.', '$750 half day<br>$1,500 full day'),
          ('Additional booths', 'Run several booths at once for larger events.', 'Same rate as<br>the first booth'),
          ('Hair and makeup artist', 'On-site touch-ups so attendees are camera-ready.', '$700 half day<br>$1,200 full day'),
          ('Custom backdrop or signage', 'Branded for your event or a sponsor.', 'From $500')]
figs = [('14,000+', 'Happy clients', 'data-pc-count="14000" data-pc-suffix="+"', ''), ('16', 'Years in business', 'data-pc-count="16"', ''),
        ('5.0', 'On Google and Yelp', 'data-pc-count="5" data-pc-dec="1"', FIGSTAR), ('4×', 'Yelp award winner', 'data-pc-count="4" data-pc-suffix="×"', ''),
        ('One', 'Specialty: headshots', '', '')]
team_price_cell = '<strong>From $597</strong> for a team of three in studio. Volume pricing for larger teams.' if TEAM_PRICES else '<strong>Per person, by quote.</strong> The rate drops as your group grows.'
glance = [
    ('Pricing', '<strong>$199 to $695</strong> per session', team_price_cell, '<strong>$2,999</strong> half day, <strong>$4,999</strong> full day'),
    ('How to book', 'Online. Pick a session and a time.', 'Request a quote. We reply within 24 hours.', 'Request a quote. We reply within 24 hours.'),
    ('To reserve', 'No deposit required', '$500 retainer', '$500 retainer per event day'),
    ('Where', 'Our Miramar studio or your location', 'Our studio or your office', 'Your venue'),
    ('Proof gallery', 'Same day', 'Within 24 hours, private to each person', 'Within minutes, private to each attendee'),
    ('Retouching', 'Included for 1 to 3 images, by session', "Each person's selected image", 'Optional add-on for every attendee'),
    ('Retouched images', '3 to 5 business days', '3 to 5 business days', '3 to 5 business days'),
]
GL = ('Individuals', 'Teams', 'Events')
faqs = [
    ('How much do headshots cost in San Diego?',
     "Professional headshot pricing in San Diego typically ranges from $100 to $500 or more for an individual session, depending on the photographer's experience, what is included, and the level of retouching. Some photographers charge a session fee that includes no images, then add a fee for each photo you keep. Our packages include the session and your retouched images. Individual sessions at San Diego Professional Headshots are $199 for the Express session, $295 for the Professional session, and $495 for the Executive session, with on-location sessions from $495."),
    ('Which individual session should I book?',
     'The Professional Studio Session is the right fit for most people. It is $295 for 30 minutes, two looks, and two retouched images. Choose the Express session at $199 if you need one polished headshot in a single look, or the Executive session at $495 if you want a full hour, three looks, and three retouched images.'),
    ('Is retouching included in the price?',
     'Yes, for individual sessions. Each session includes professional retouching for the number of images listed. Retouching for additional images can be purchased through your gallery.'),
    ('When will I receive my photos?',
     'For individual sessions, your proof gallery is delivered the same day. Once you choose your final images, standard retouching is completed within 3 to 5 business days. Expedited turnaround is available for an additional fee.'),
    ('Can I add more looks to my session?',
     'Additional looks can be added for an additional fee if time allows. We will help you decide what makes sense during your session.'),
    ('Do I need to pay a deposit to book?',
     'Individual sessions are booked online with no deposit required. Corporate team sessions are reserved with a $500 retainer. Event headshot booths are reserved with a signed photography agreement and a $500 retainer per event day.'),
    ('How much do corporate team headshots cost?',
     "Team headshots are priced per person, with tiered volume rates that decrease as your team size increases. Sessions take about 5 minutes per person and can be photographed in our studio or on-site at your office. Request a quote with your team size and location, and you'll receive pricing for your group within 24 hours."),
    ('Do you offer group or team discounts?',
     "Yes. Team headshots are priced per person, and the per-person rate drops as your group gets larger. Event headshot booths are priced by the half day or full day, with a lower rate for each additional full day. Request a quote from either page and we'll respond within 24 hours."),
    ('What does an event headshot booth cost?',
     'A half day of up to 4 hours is $2,999 and a full day of up to 8 hours is $4,999. Each additional full day is $3,999. Retouching for every attendee is an optional add-on at $750 per half day or $1,500 per full day.'),
    ('Is there a travel fee?',
     'Event headshot booths include travel within San Diego County. Outside the county a travel fee applies, and multi-day events require hotel accommodations. For team sessions at your office, travel and setup are part of your quote. We work across Southern California, including San Diego, Los Angeles, Orange, Riverside, and San Bernardino counties, and nationwide by request.'),
    ('Do you offer military discounts?',
     'Yes. As a veteran-owned business, we offer a 10 percent discount for active duty and prior military service members with valid ID. Use code MIL10 during online booking and upload a photo of your military or veteran ID on the booking form.'),
    ('How do I book a team or event session?',
     'Request a quote from the team or event page and you will receive a proposal for your group size, location, and dates. A $500 retainer reserves a team date, and event bookings are reserved with a $500 retainer per event day.'),
]
BAR_IND = 'Individual sessions from $199|Book Online|' + L_BOOK
BAR_TEAM = ('Teams from $597' if TEAM_PRICES else 'Teams of 3 to 300+') + '|Get a Team Quote|' + L_TEAM_QUOTE
BAR_EVENT = 'Half days from $2,999|Get an Event Quote|' + L_EVENT_QUOTE

# ---------------------------------------------------------------- client logos and reviews (same source files as the event page)
_logo_src = open(os.path.join(SHARED, 'logo-carousel.txt')).read()
_logos = re.findall(r'<img src="([^"]+)" alt="([^"]*)" class="sdph-logo-img" style="([^"]*)"', _logo_src)[:30]
assert len(_logos) == 30, len(_logos)


def logo_track(hidden):
    cells = ''.join(f'<div class="sdph-pc-logo-cell"><img class="sdph-pc-logo-img" src="{s}?format=300w" alt="{"" if hidden else a}" style="{st}" loading="lazy" decoding="async"></div>' for s, a, st in _logos)
    return f'<div class="sdph-pc-logo-track"{" aria-hidden=" + chr(34) + "true" + chr(34) if hidden else ""}>{cells}</div>'


_rev_src = open(os.path.join(SHARED, 'reviews-carousel.txt')).read()
_cards = re.findall(r'<p class="sdph-review-card-title">(.*?)</p>\s*<blockquote class="sdph-card-quote">\s*(.*?)\s*</blockquote>.*?<span class="sdph-author-name">(.*?)</span>\s*<span class="sdph-author-context">(.*?)</span>', _rev_src, re.S)
assert len(_cards) == 18, len(_cards)
FEAT = [c for c in _cards if c[0] == 'Worth Every Penny']
assert len(FEAT) == 1
FEAT = FEAT[0]
REVIEWS = [c for c in _cards if c is not FEAT]
GOOGLE_COUNT, YELP_COUNT = 87, 63  # as shown on the live event and individual pages, 2027-01-01. Re-check before launch.


def rcard(t, q, n, c):
    return (f'<li class="sdph-pc-rc-card">{STARS5}<p class="sdph-pc-rc-title">{t}</p><blockquote class="sdph-pc-rc-quote">{q}</blockquote>'
            f'<div class="sdph-pc-rc-by"><div><strong>{n}</strong><span>{c}</span></div><div class="sdph-pc-rc-src">{GICON}<span>Google Review</span></div></div></li>')


# ---------------------------------------------------------------- hero block
HERO_CSS = open(os.path.join(HERE, 'hero.css')).read()
team_path_price = 'From $597' if TEAM_PRICES else 'Custom quote'
hero = f'''<!-- ============================================================
     SDPH Pricing (v2) : HERO
     Where: Squarespace Code Block in the first section of the page.
            The section has a plain dark background (no video or image).
     Notes: - This block holds the page H1.
            - Stretch the code block across the full width of the grid.
            - The three links jump to #pc-individual, #pc-teams and #pc-events,
              which live in the page-body code block in the section below.
     ============================================================ -->
<style>
{HERO_CSS}</style>

<div class="sdph-pch">
  <div class="sdph-pch-copy">
    <p class="sdph-pch-eyebrow">Individuals · Teams · Events</p>
    <h1 class="sdph-pch-h1">Headshot Pricing in <span>San Diego</span></h1>
    <p class="sdph-pch-lead">Clear rates for individual sessions, corporate teams, and event headshot booths. Individual sessions can be booked online today.</p>
  </div>
  <nav class="sdph-pch-paths" aria-label="Pricing by service">
    <a class="sdph-pch-path" href="#pc-individual">
      <span class="sdph-pch-thumb">{thumb('hero', 104, lazy=False, alt='', style='object-position:50% 20%')}</span>
      <span class="sdph-pch-path-txt"><span class="sdph-pch-path-label">Individuals</span><span class="sdph-pch-path-price">From $199</span><span class="sdph-pch-path-line">Studio and on-location sessions. Book online.</span></span>
      <span class="sdph-pch-arrow">{ARROW}</span>
    </a>
    <a class="sdph-pch-path" href="#pc-teams">
      <span class="sdph-pch-thumb sdph-pch-thumb-sheet"><img src="{PF}{IMG['sheet'][0]}?format=500w" alt="" width="104" height="104"></span>
      <span class="sdph-pch-path-txt"><span class="sdph-pch-path-label">Teams</span><span class="sdph-pch-path-price">{team_path_price}</span><span class="sdph-pch-path-line">Teams of 3 to 300+, in our studio or at your offices.</span></span>
      <span class="sdph-pch-arrow">{ARROW}</span>
    </a>
    <a class="sdph-pch-path" href="#pc-events">
      <span class="sdph-pch-thumb">{thumb('booth', 104, lazy=False, alt='', style='object-position:66% 50%')}</span>
      <span class="sdph-pch-path-txt"><span class="sdph-pch-path-label">Events</span><span class="sdph-pch-path-price">From $2,999</span><span class="sdph-pch-path-line">Headshot booths by the half day or full day.</span></span>
      <span class="sdph-pch-arrow">{ARROW}</span>
    </a>
  </nav>
  <ul class="sdph-pch-trust">
    <li>{STAR16}<strong>5.0</strong> on Google</li>
    <li>{STAR16}<strong>5.0</strong> on Yelp</li>
    <li>BBB Accredited</li>
    <li>PPA Member</li>
    <li>Since 2010</li>
  </ul>
</div>
'''

# ---------------------------------------------------------------- page-body block
PAGE_CSS = open(os.path.join(HERE, 'page.css')).read()
PAGE_JS = open(os.path.join(HERE, 'page.js')).read()


def plan_card(n, p, specs, d, href, key, top):
    return (f'<div class="sdph-pc-plan sdph-pc-rv{" sdph-pc-plan-top" if top else ""}">'
            f'{"<span class=" + chr(34) + "sdph-pc-badge" + chr(34) + ">Most popular</span>" if top else ""}'
            f'<div class="sdph-pc-plan-pic">{img(key, (500, 750, 1000), "(max-width: 820px) 100vw, (max-width: 1400px) 33vw, 430px")}</div>'
            f'<div class="sdph-pc-plan-body"><h3 class="sdph-pc-h3">{E(n)}</h3><p class="sdph-pc-price">{p}</p>'
            f'<ul class="sdph-pc-specs">{"".join(f"<li>{CHECK_SM}{E(s)}</li>" for s in specs)}</ul><p>{E(d)}</p>'
            f'<a class="sdph-pc-btn{"" if top else " sdph-pc-btn-line"}" href="{href}" aria-label="Book the {E(n)} online">Book Online</a></div></div>')


def more_group(label, note, rows):
    items = ''.join(
        f'<li>{thumb(key, 84, cls="sdph-pc-more-pic", style="object-position:50% 12%" if key == "military" else "")}'
        f'<div class="sdph-pc-more-txt"><h3 class="sdph-pc-h4">{E(n)}</h3><p class="sdph-pc-more-specs">{E(specs)}</p><p>{E(d)}</p></div>'
        f'<div class="sdph-pc-more-buy"><span class="sdph-pc-more-price">{p}</span><a class="sdph-pc-btn sdph-pc-btn-line" href="{href}" aria-label="Book the {E(n)} online">Book Online</a></div></li>'
        for n, p, specs, d, href, key in rows)
    return f'<div class="sdph-pc-group"><p class="sdph-pc-label">{E(label)}</p><p>{E(note)}</p></div><ul class="sdph-pc-more">{items}</ul>'


if TEAM_PRICES:
    quotebox = (f'<div class="sdph-pc-quotebox sdph-pc-rv"><div><strong>From $597 for a team of three, in studio</strong>'
                f'<span>On-site travel and setup is $399. Larger teams get volume pricing, with a detailed quote within 24 hours.</span></div>'
                f'<a class="sdph-pc-btn" href="{L_TEAM_QUOTE}">Request a Team Quote</a></div>')
else:
    quotebox = (f'<div class="sdph-pc-quotebox sdph-pc-rv"><div><strong>Pricing for your team within 24 hours</strong>'
                f"<span>Send your team size and location, and we'll reply with a detailed quote.</span></div>"
                f'<a class="sdph-pc-btn" href="{L_TEAM_QUOTE}">Request a Team Quote</a></div>')

page_body = f'''<div class="sdph-pc sdph-pc-page" data-pc-bar-default="{BAR_IND}">

<!-- Client logo carousel (same logos and motion as the rest of the site) -->
<section class="sdph-pc-logos" aria-label="Clients">
<p class="sdph-pc-label sdph-pc-logos-label">Trusted by leading organizations</p>
<div class="sdph-pc-logo-carousel">{logo_track(False)}{logo_track(True)}</div>
</section>

<!-- Individual sessions -->
<section id="pc-individual" class="sdph-pc-sec sdph-pc-mist" data-pc-bar="{BAR_IND}"><div class="sdph-pc-wrap">
<div class="sdph-pc-stack sdph-pc-head sdph-pc-rv">
<h2 class="sdph-pc-h2">Individual headshot sessions</h2>
<p>One-on-one guided sessions with retouching included. Pick a session and book a time online. No deposit required.</p>
</div>
<div class="sdph-pc-group sdph-pc-rv"><p class="sdph-pc-label">Studio sessions</p><p>At our Miramar studio.</p></div>
<div class="sdph-pc-g3 sdph-pc-plans">{''.join(plan_card(*p) for p in plans)}</div>
<div class="sdph-pc-g2 sdph-pc-g2a sdph-pc-more-wrap">
<div class="sdph-pc-card sdph-pc-more-card sdph-pc-rv">{''.join(more_group(*g) for g in more)}</div>
<div class="sdph-pc-side sdph-pc-rv">
<div class="sdph-pc-card sdph-pc-card-dark"><h3 class="sdph-pc-h3">Every studio session includes</h3><ul class="sdph-pc-checks">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in studio_incl)}</ul></div>
<div class="sdph-pc-card sdph-pc-help"><h3 class="sdph-pc-h3">Not sure which session fits?</h3><p>The Professional session is the right fit for most professionals. <a class="sdph-pc-text-link" href="{L_INDIVIDUAL}">Compare everything included in each session</a>, or see every option on the booking page.</p><a class="sdph-pc-btn" href="{L_BOOK}">Book Online</a></div>
</div>
</div>
</div></section>

<!-- Figures band (business-wide figures, as on the event page) -->
<section class="sdph-pc-dark sdph-pc-figures" aria-label="San Diego Professional Headshots by the numbers"><div class="sdph-pc-wrap sdph-pc-g5">
{''.join(f'<div class="sdph-pc-rv"><b><em {a}>{n}</em>{st}</b><span>{E(l)}</span></div>' for n, l, a, st in figs)}
</div></section>

<!-- Corporate team headshots -->
<section id="pc-teams" class="sdph-pc-sec" data-pc-bar="{BAR_TEAM}"><div class="sdph-pc-wrap sdph-pc-g2 sdph-pc-gap-lg">
<div class="sdph-pc-stack sdph-pc-rv">
<h2 class="sdph-pc-h2">Corporate team headshots</h2>
<p>Fully managed sessions for teams of 3 to 300+, in our studio or at your offices, with consistent results across your whole team.</p>
<h3 class="sdph-pc-h3">How team pricing works</h3>
<ul class="sdph-pc-checks sdph-pc-team-list">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in team_how)}</ul>
<div class="sdph-pc-proof"><div class="sdph-pc-proof-num"><b>316</b><span>People across three offices, one consistent look</span></div>
<p>In 2026 we photographed 316 people for Swinerton in four sessions across their San Diego, Orange County, and Los Angeles offices, and every headshot matches no matter which office it was taken in.</p></div>
</div>
<div class="sdph-pc-team-side sdph-pc-rv">
{img('sheet', (500, 750, 1000), '(max-width: 820px) 100vw, 620px', cls='sdph-pc-sheet')}
{quotebox}
</div>
</div></section>

<!-- Event headshot booths -->
<section id="pc-events" class="sdph-pc-sec sdph-pc-dark" data-pc-bar="{BAR_EVENT}"><div class="sdph-pc-wrap">
<div class="sdph-pc-ev-top">
<div class="sdph-pc-stack sdph-pc-rv">
<h2 class="sdph-pc-h2">Event headshot booths</h2>
<p>A staffed headshot station for conferences, trade shows, and corporate events. Flat day rates per booth, with everything listed below included.</p>
<div class="sdph-pc-btns"><a class="sdph-pc-btn" href="{L_EVENT_QUOTE}">Request an Event Quote</a><a class="sdph-pc-btn sdph-pc-btn-line" href="{L_EVENT}">See How the Booth Works</a></div>
</div>
<figure class="sdph-pc-photo sdph-pc-rv">{img('booth', (750, 1000, 1500), '(max-width: 820px) 100vw, 640px')}</figure>
</div>
<div class="sdph-pc-rates">{''.join(f'<div class="sdph-pc-rate sdph-pc-rv"><div class="sdph-pc-rate-name"><h3 class="sdph-pc-h3">{E(n)}</h3>{f"<span class={chr(34)}sdph-pc-tag{chr(34)}>{E(tag)}</span>" if tag else ""}</div><b>{p}</b><p>{E(d)}</p></div>' for n, p, d, tag in rates)}</div>
<div class="sdph-pc-g2 sdph-pc-extras">
<div class="sdph-pc-card sdph-pc-card-line sdph-pc-rv"><h3 class="sdph-pc-h3">Included with every booth</h3><ul class="sdph-pc-checks">{''.join(f'<li>{CHECK}<span>{E(x)}</span></li>' for x in ev_incl)}</ul></div>
<div class="sdph-pc-card sdph-pc-rv"><h3 class="sdph-pc-h3">Optional add-ons</h3><div class="sdph-pc-addons">{''.join(f'<div><div><strong>{E(t)}</strong><span>{E(d)}</span></div><div class="sdph-pc-addon-price">{p}</div></div>' for t, d, p in addons)}</div></div>
</div>
<p class="sdph-pc-fine">Setup and teardown happen outside your coverage hours. Extra time on event day is billed in 1-hour increments. Travel is included within San Diego County. Outside the county a travel fee applies, and multi-day events require hotel accommodations. A signed photography agreement and a $500 per day non-refundable retainer are required to book.</p>
<div class="sdph-pc-cta-row sdph-pc-rv">
<p class="sdph-pc-cta-line">Have an event date in mind? <span>Send your date and venue, and you'll have a quote within 24 hours.</span></p>
<div class="sdph-pc-btns"><a class="sdph-pc-btn" href="{L_EVENT_QUOTE}">Request an Event Quote</a></div>
</div>
</div></section>

<!-- Reviews: one featured review, ratings, and the review carousel -->
<section id="pc-reviews" class="sdph-pc-sec"><div class="sdph-pc-wrap">
{GSPRITE}
<div class="sdph-pc-rev-head sdph-pc-rv">
<div class="sdph-pc-stack">
<h2 class="sdph-pc-h2">What clients say</h2>
<p>Every review here is from a real client.</p>
</div>
<div class="sdph-pc-ratings">
<a class="sdph-pc-rating" href="https://g.page/r/CewDRljhprsXEAg/review" target="_blank" rel="noopener noreferrer" aria-label="Rated 5.0 out of 5 from {GOOGLE_COUNT} Google reviews. Read them on Google (opens in a new tab)"><b>5.0</b><span class="sdph-pc-stars" aria-hidden="true">★★★★★</span><span class="sdph-pc-rating-label">{GOOGLE_COUNT} Google reviews {EXT}</span></a>
<a class="sdph-pc-rating" href="https://www.yelp.com/biz/san-diego-professional-headshots-san-diego" target="_blank" rel="noopener noreferrer" aria-label="Rated 5.0 out of 5 from {YELP_COUNT} Yelp reviews. Read them on Yelp (opens in a new tab)"><b>5.0</b><span class="sdph-pc-stars" aria-hidden="true">★★★★★</span><span class="sdph-pc-rating-label">{YELP_COUNT} Yelp reviews {EXT}</span></a>
<img class="sdph-pc-yelp" src="{YELP}" width="300" height="186" alt="People Love Us on Yelp award recipient: 2020, 2022, 2025, 2026" loading="lazy" decoding="async">
</div>
</div>
<figure class="sdph-pc-feature sdph-pc-rv">
<div class="sdph-pc-feature-lead">{STARS5}<p class="sdph-pc-feature-kicker">Featured review · Individual headshot session</p><p class="sdph-pc-feature-title">{FEAT[0]}</p></div>
<div><blockquote class="sdph-pc-feature-quote">{FEAT[1]}</blockquote>
<figcaption class="sdph-pc-rc-by"><div><strong>{FEAT[2]}</strong><span>{FEAT[3]}</span></div><div class="sdph-pc-rc-src">{GICON}<span>Google Review</span></div></figcaption></div>
</figure>
<div class="sdph-pc-rc sdph-pc-rv" data-pc-carousel>
<div class="sdph-pc-rc-view" role="region" aria-label="More client reviews" tabindex="0"><ul class="sdph-pc-rc-track">{''.join(rcard(*r) for r in REVIEWS)}</ul></div>
<div class="sdph-pc-rc-nav" role="group" aria-label="Review navigation"><button type="button" class="sdph-pc-rc-btn" data-pc-prev aria-label="Previous reviews"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg></button><span class="sdph-pc-rc-count" data-pc-count-label aria-live="polite">1 / {len(REVIEWS)}</span><button type="button" class="sdph-pc-rc-btn" data-pc-next aria-label="Next reviews"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg></button></div>
</div>
</div></section>

<!-- At a glance: how each service is booked, paid for and delivered -->
<section id="pc-glance" class="sdph-pc-sec sdph-pc-mist"><div class="sdph-pc-wrap">
<div class="sdph-pc-stack sdph-pc-head sdph-pc-rv">
<h2 class="sdph-pc-h2">Booking, payment, and delivery at a glance</h2>
<p>Each service is booked and delivered a little differently. Here is how they compare.</p>
</div>
<table class="sdph-pc-table sdph-pc-rv">
<thead><tr><th scope="col"><span style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)">Detail</span></th><th scope="col">Individual sessions</th><th scope="col">Corporate teams</th><th scope="col">Event booths</th></tr></thead>
<tbody>{''.join(f'<tr><th scope="row">{E(r[0])}</th>' + ''.join(f'<td data-l="{GL[i]}"><span>{c}</span></td>' for i, c in enumerate(r[1:])) + '</tr>' for r in glance)}</tbody>
<tfoot><tr><td></td><td><a href="{L_BOOK}">Book Online</a></td><td><a href="{L_TEAM_QUOTE}">Request a Team Quote</a></td><td><a href="{L_EVENT_QUOTE}">Request an Event Quote</a></td></tr></tfoot>
</table>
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
        '<!-- SDPH Pricing v2: PAGE BODY. Squarespace Code Block, full-width section with no padding, directly under the hero section. -->\n'
        f'<style>\n{PAGE_CSS}</style>\n{page_body}\n<script>\n{PAGE_JS}</script>\n')

# ---------------------------------------------------------------- page header code (schema). FAQ text is taken from the built page, so it always matches.
_body = re.sub(r'<style[\s\S]*?</style>|<script[\s\S]*?</script>', '', page)
_faq = _body[_body.index('id="pc-faq"'):_body.index('sdph-pc-close')]
_clean = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()
qa = [(_clean(q), _clean(a)) for q, a in re.findall(r'<summary><h3[^>]*>([\s\S]*?)</h3>[\s\S]*?</summary><p>([\s\S]*?)</p></details>', _faq)]
assert len(qa) == _faq.count('<details') == len(faqs)
URL = BASE + '/pricing'
DESC_LIVE = 'Headshot pricing in San Diego: individual sessions from $199 with online booking, corporate team headshots from $597, and event headshot booths from $2,999.'
offer = lambda n, p, u, d='': {'@type': 'Offer', 'name': n, 'price': p, 'priceCurrency': 'USD', 'url': BASE + u, **({'description': d} if d else {})}
num = lambda s: s.replace('$', '').replace(',', '') + '.00'
ind_offers = [offer(n, num(p), href, f'{specs[0]}, {specs[1]}, {specs[2]}.'.replace(' session,', ' studio session,')) for n, p, specs, d, href, k, t in plans]
ind_offers += [offer(n, num(p), href, specs.replace(' · ', ', ') + '.') for _, _, rows in more for n, p, specs, d, href, k in rows]
team_cat = {'@type': 'OfferCatalog', 'name': 'Corporate Team Headshots', 'url': BASE + L_TEAM,
            'description': 'Priced per person by quote, with volume rates that drop as the group grows. About 5 minutes per person, in studio or on-site, for teams of 3 to 300+. A $500 retainer reserves the date.'}
if TEAM_PRICES:
    team_cat['itemListElement'] = [offer('In-studio team session, 3 people', '597.00', L_TEAM, 'Starting price for a team of three in studio. Volume pricing for larger teams.'),
                                   offer('On-site travel and setup', '399.00', L_TEAM, 'Added for sessions at your office.')]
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
                                    offer('Retouching for every attendee, half day', '750.00', L_EVENT),
                                    offer('Retouching for every attendee, full day', '1500.00', L_EVENT)]}]}
webpage = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': URL + '#webpage', 'name': 'Headshot Pricing in San Diego', 'description': DESC_LIVE, 'url': URL,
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
  WebPage schema: name and description are the live page's current ones. The description still says
    "corporate team headshots from $597". Change it here only when Donald approves new wording.
  Rates schema: the seven individual sessions and the event rates. {"Team figures ($597 and $399) are included." if TEAM_PRICES else "No team prices, to match the page."}
  Dropped: the old "keep code block text visible" style, which targeted the old page block.
============================================================ -->

<!-- Header fade over the dark hero (same as the event page) -->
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
_loader = open(os.path.join(OUT, '..', 'loader.html')).read()
assert 'drafts/event-headshots/page.txt' in _loader
open(os.path.join(OUT, 'loader.html'), 'w').write(_loader.replace('drafts/event-headshots/page.txt', 'drafts/pricing/page.txt'))
for bad in ('\u2014', 'sdph-ev', '--ev-'):
    assert bad not in page + hero, bad
print('hero', len(hero), 'page', len(page), 'header', len(header), '| faq', len(qa), '| reviews', len(REVIEWS) + 1, '| team prices', TEAM_PRICES)
