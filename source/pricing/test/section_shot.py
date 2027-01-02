"""Screenshots one section of test/page.html at given widths.  python3 test/section_shot.py '#pc-teams' name 1440 390"""
import os, sys
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
sel, name, widths = sys.argv[1], sys.argv[2], [int(w) for w in sys.argv[3:]]
os.makedirs(os.path.join(HERE, 'shots'), exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in widths:
        pg = b.new_page(viewport={'width': w, 'height': 900})
        pg.goto('file://' + os.path.join(HERE, 'page.html'))
        pg.add_style_tag(content='.sdph-pc-rv{opacity:1!important;transform:none!important} .sdph-pc-bar{display:none!important}')
        pg.wait_for_timeout(600)
        pg.locator(sel).screenshot(path=os.path.join(HERE, 'shots', f'{name}-{w}.png'))
        print(name, w, pg.locator(sel).bounding_box()['height'])
    b.close()
