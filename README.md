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

## Live Class pages (rapads.co/replay, /call and their thank-you pages)
Each GHL Custom Code element has one line: `<script src="https://cdn.jsdelivr.net/gh/keepshiningmedia/rapads-pages@main/load.js" data-page="NAME"></script>`
- `/replay`: `replay` above the order form, `replay-proof` below it
- `/call`: `call` above the order form, `call-proof` below it
- `/replay-confirmed`: `replay-confirmed`
- `/call-confirmed`: `call-confirmed` (embeds the Book With Carson Calendly)
The pages are generated from `sales-page.html` sections by `tools/make_class_pages.py` so proof stays in sync.

## /booked (post-booking page)
- `booked.html` is the full /booked page. GHL holds only the loader:
  `<script src="https://cdn.jsdelivr.net/gh/keepshiningmedia/rapads-pages@main/load.js" data-page="booked"></script>`
- Video chapters: search `CHAPTERS` in booked.html. Thumbnail: `booked-poster.jpg`.
