# Pricing page: source files

Working files behind the redesigned `/pricing` page (draft started 2027-01-01). It uses the same
design system as the event page, with its own class prefix: `sdph-pc-` for the page body and
`sdph-pch` for the page header.

Pricing is an information page, not a landing page, so it has a compact page header and no client
logo carousel, numbers band or review section. Its only proof is one rating line beside the
booking buttons.

| File | What it is |
|---|---|
| `build.py` | Builds the page header block (`hero.txt`), the page-body block and the page header code. All copy, prices, links and image choices live in it. |
| `page.css` | Styles for the page body. Root `.sdph-pc.sdph-pc-page`. |
| `hero.css` | Styles for the compact page header block. Root `.sdph-pch`. |
| `page.js` | Phone action bar and scroll reveal. |
| `test/mkpage.py`, `test/check.py`, `test/bar_test.py`, `test/crop.py` | Local render checks (Playwright with the system Chrome). |

## Rebuild

```
cd source/pricing
python3 build.py            # writes ../../drafts/pricing/hero.txt, page.txt, header.txt, loader.html
python3 test/mkpage.py      # builds test/page.html
python3 test/check.py       # checks 390, 820, 1280, 1440, 1920 and 2400px wide, saves screenshots in test/shots
```

`TEAM_PRICES=1 python3 build.py` prints the two team figures that are on the live `/pricing` page
today ($597 for a team of three in studio, $399 on-site travel and setup). It is off by default:
team prices are unverified, so no team numbers are printed until Donald confirms them.

For the test fonts: `cd test && npm i @fontsource/barlow-condensed @fontsource/oswald @fontsource/open-sans`.

## Rules

- `drafts/pricing/page.txt` starts with a `draft build` comment. The launch copy is the same file without that line.
- `drafts/pricing/header.txt` is the page header code for launch. Its FAQ schema is generated from the page, so it matches word for word.
- Review counts (87 Google, 63 Yelp) are set in `build.py`. Re-check them before launch.
