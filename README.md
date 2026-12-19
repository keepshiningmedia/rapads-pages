# rapads-pages

Shared sales page code for rapads.co (ig, yt, fb, ads, tt, li).
Each GHL page loads sales-page.html from this repo.

## Files
- `sales-page.html`: the full sales page (VSL, chapters, booking form). Edit this one.
- `loader.js`: loaded by the one line in each GHL page's Custom Code element:
  `<script src="https://cdn.jsdelivr.net/gh/keepshiningmedia/rapads-pages@main/loader.js"></script>`
  It fetches `sales-page.html` and runs it.
- `loader.html`: same loader as an inline snippet (backup).

Changes go live on all 6 pages within about 5 minutes of a push.
