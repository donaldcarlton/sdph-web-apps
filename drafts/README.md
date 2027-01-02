# Drafts

Work-in-progress page blocks for sandiegoprofessionalheadshots.com.

Each unlinked draft page on Squarespace holds a small loader (`loader.html`) in its page-body
code block. The loader fetches the matching `page.txt` from this folder through GitHub Pages
and inserts it into the page, so a pushed revision shows up on refresh with no re-pasting.

| Draft page on the site | File loaded |
|---|---|
| `/event-headshots-1` | `drafts/event-headshots/page.txt` |
| `/pricing-draft` | `drafts/pricing/page.txt` (hero block: `drafts/pricing/hero.txt`, header code for launch: `drafts/pricing/header.txt`) |

Rules:
- Files here are drafts. Live pages never load from this folder.
- At launch, the finished `page.txt` is pasted into the live page's code block in full, so the
  live page is self-contained and does not depend on GitHub.
- `hero.txt` is the hero code block for the same page, kept here for reference. It is pasted
  by hand because it rarely changes.
- Files are `.txt` so they are served as plain text and are not treated as web pages.
