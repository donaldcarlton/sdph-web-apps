"""Phone action bar: hidden at the top, shown with the right text in each section, hidden at the closing band, and right after jumps."""
import os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = br.new_context(viewport={'width': 390, 'height': 844}).new_page()
    pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
    pg.goto('file://' + os.path.join(HERE, 'page.html')); pg.wait_for_timeout(500)
    def state(): return pg.evaluate("(() => { const b = document.querySelector('.sdph-pc-sticky'); return [b.classList.contains('sdph-pc-sticky-on'), b.querySelector('span').textContent, b.querySelector('a').textContent, b.querySelector('a').getAttribute('href')]; })()")
    def go(sel, off=300): pg.evaluate(f"(() => {{ const e = document.querySelector('{sel}'); window.scrollTo(0, e.getBoundingClientRect().top + scrollY + {off}); }})()"); pg.wait_for_timeout(500)
    ok = True
    def expect(name, got, on, text=None):
        global ok
        good = got[0] == on and (text is None or got[1] == text); ok = ok and good
        print('PASS' if good else 'FAIL', name, got)
    expect('top of page', state(), False)
    go('#pc-individual'); expect('individual', state(), True, 'Individual sessions from $229')
    go('#pc-teams'); expect('teams', state(), True, 'Team quote within 24 hours')
    go('#pc-events'); expect('events', state(), True, 'Half days from $2,999')
    go('#pc-faq'); expect('faq (default text)', state(), True, 'Individual sessions from $229')
    go('.sdph-pc-close', 0); expect('closing band', state(), False)
    pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(500); expect('jump back to top', state(), False)
    go('#pc-events'); expect('jump to events', state(), True, 'Half days from $2,999')
    print('ALL PASS' if ok else 'SOME FAILED'); br.close()
