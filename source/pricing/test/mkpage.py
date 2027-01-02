"""Builds test/page.html: the hero and page blocks inside a rough stand-in for the Squarespace page frame."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.environ.get('PC_OUT') or os.path.join(HERE, '..', '..', '..', 'drafts', 'pricing')
hero = open(os.path.join(D, 'hero.txt')).read()
page = open(os.path.join(D, 'page.txt')).read()
doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pricing draft test</title>
<style>
@font-face {{ font-family: 'Barlow Condensed'; font-weight: 500; src: url(node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-500-normal.woff2) format('woff2'); }}
@font-face {{ font-family: 'Barlow Condensed'; font-weight: 600; src: url(node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-600-normal.woff2) format('woff2'); }}
@font-face {{ font-family: 'Oswald'; font-weight: 400; src: url(node_modules/@fontsource/oswald/files/oswald-latin-400-normal.woff2) format('woff2'); }}
@font-face {{ font-family: 'Oswald'; font-weight: 500; src: url(node_modules/@fontsource/oswald/files/oswald-latin-500-normal.woff2) format('woff2'); }}
/* stand-ins for the site-wide styles that can leak into custom blocks */
html, body {{ margin: 0; }} body {{ font-family: 'Open Sans', sans-serif; color: #111; }}
h1, h2 {{ font-family: 'Barlow Condensed', sans-serif; font-weight: 600; text-transform: uppercase; color: #c00; text-align: center; }}
h3 {{ font-family: 'Barlow Condensed', sans-serif; font-weight: 500 !important; letter-spacing: 0 !important; color: #c00; }}
h4 {{ font-family: 'Barlow Condensed', sans-serif; font-weight: 600; color: #c00; }}
p {{ color: #c00; text-align: center; }} a {{ color: #c00; }}
ul {{ list-style: disc; padding-left: 40px; }} li::before {{ content: "x"; }}
.hdr {{ position: absolute; top: 0; left: 0; right: 0; height: 201px; z-index: 5; color: #fff; font: 14px sans-serif; display: flex; align-items: center; padding: 0 4vw; }}
.page-section {{ position: relative; }}
.section-background {{ position: absolute; inset: 0; background: #000; }}
.content-wrapper {{ position: relative; z-index: 2; padding: 63px 4vw; box-sizing: border-box; }}
.first {{ padding-top: 201px; min-height: 33vh; }}
.fluid-engine {{ display: grid; grid-template-columns: minmax(0, 1fr); grid-template-rows: repeat(12, 60px); }}
.body-sec .content-wrapper {{ padding: 0; }}
footer {{ background: #000; color: #fff; padding: 60px 4vw; font: 14px sans-serif; }}
</style></head><body>
<div class="hdr">SITE HEADER (stand-in, 201px)</div>
<section class="page-section first"><div class="section-background"></div><div class="content-wrapper"><div class="fluid-engine"><div class="fe-block">
{hero}
</div></div></div></section>
<section class="page-section body-sec"><div class="content-wrapper"><div class="fluid-engine"><div class="fe-block">
{page}
</div></div></div></section>
<footer>SITE FOOTER (stand-in)</footer>
</body></html>'''
open(os.path.join(HERE, 'page.html'), 'w').write(doc)
print('wrote test/page.html', len(doc))
