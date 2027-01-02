# Event headshot booths page: source files

These are the working files behind the live page at `/event-headshots`. They are kept here so any
new work session can rebuild the page, reuse the quote form on other pages, and rerun the tests.
The built, installed results are in `launch/event-headshots/` (`page.txt`, `header.txt`, `faq.json`).
The hero code block is in `drafts/event-headshots/hero.txt`.

## Files

| File | What it is |
|---|---|
| `build.py` | Builds the page-body code block (`2-event-page-code-block.txt`) from the files below. All page HTML and the page script live inside it. |
| `page.css` | Styles for the page body. Prefix `sdph-ev-`, root `.sdph-ev.sdph-ev-page`. |
| `form.css`, `form.js`, `form_event.html` | The shared quote form component (prefix `sdph-qf`). `form_event.html` holds the event fields. A team or general form is a new fields file using the same CSS and script. |
| `inputs/reviews-carousel.txt`, `inputs/logo-carousel.txt` | Review cards and client logo markup that `build.py` reads. |
| `gen_header.py` | Builds the page header code (FAQ, Service and WebPage schema) from the built block, so the FAQ schema always matches the page word for word. |
| `test/` | Headless browser checks (Playwright). `mkpage.py` rebuilds the local test page first. `flow_test.py` is the main form test. |

## Rebuild

```
cd source/event-headshots
HOOK="<webhook address>" python3 build.py      # writes 2-event-page-code-block.txt
python3 gen_header.py                           # writes event-page-header-code-injection.txt
```

The webhook address is not stored here. Read it from `launch/event-headshots/page.txt`
(search for `hooks.zapier.com`). Built with that address, the output is byte-for-byte identical
to `launch/event-headshots/page.txt` (checked 2027-01-01).

## Tests

```
pip install playwright && playwright install chromium
python3 test/mkpage.py       # builds test/page.html with a placeholder webhook, then rebuilds the real block
python3 test/flow_test.py
```

The test page expects the Barlow Condensed and Open Sans font files from the `@fontsource`
npm packages in `test/node_modules`. Without them the tests still run with fallback fonts.

## Rules

- Do not publish a block built with the placeholder webhook. `gen_header.py` prints a check line for this.
- Live pages hold the full block. Only unlinked draft pages use the loader in `drafts/`.
- The rest of this repository (dashboard, `sdph-config.json`, old calculator scripts) is separate work. Leave it alone.
