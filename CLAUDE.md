# finaldimension.de

Corporate website of Final Dimension GmbH (Munich). Static HTML/CSS, no build step, published by GitHub Pages from `main`. **Every push to `main` goes live.**

## Structure

| Path | Page |
|---|---|
| `/` · `/de/` | Home (English · German) |
| `/legal-notice/` · `/de/impressum/` | Impressum (German version is legally binding) |
| `/privacy/` · `/de/datenschutz/` | Privacy policy |
| `/404.html` | Not found (bilingual) |
| `/assets/style.css` | All site styles |
| `/brand/` | Logo files (SVG/PNG), favicons, app icons |
| `/brand/source/make_logo.py` | Generates every logo file |

## Rules

- Keep English and German pages in sync. Every page links to the Impressum and privacy policy in its footer.
- Light mode only. System font stack. No cookies, analytics, external fonts, embeds or other third-party requests: the privacy policy states this, so update both privacy pages if that ever changes.
- Don't change DNS records at one.com that relate to email (MX, `_domainkey` CNAMEs, SPF, DMARC).
- Commits use the author's GitHub noreply email.

## Brand

- **Logo:** open ring (110° opening on the left) with a bordeaux 3:1 bar with slightly rounded corners, centred on the ring's path. Wordmark `FINAL DIMENSION` in Inter Medium, all caps, letter-spacing 0.42em, converted to outlines.
- **Never** move the bar to the centre of the ring.
- **Regenerating:** don't hand-edit logo SVGs. Change `brand/source/make_logo.py` and run it with fontTools and the Inter Medium TTF from Google Fonts: `python make_logo.py Inter-Medium.ttf brand/`.
- **Colours:** Ink `#1C1919`, Paper `#F7F6F5`, Bordeaux `#8E1B1F` (on dark `#C8373D`), Stone `#8A8381`, Mist `#E5E0DF`, White `#FFFFFF`.
- **Principles:** minimal and refined, with lots of space. Use bordeaux once per view and never for large areas. Prefer fine lines to boxes and shadows. Write short, plain sentences.
- **Logo use:** keep clear space of at least one cap height around the logo. Minimum width is 120 px / 30 mm; below that, use the mark alone.

## Search & AI visibility

- `robots.txt` allows every crawler, AI crawlers included. Keep it that way unless asked.
- `sitemap.xml` lists every page with its other-language version. Add new pages there and update `lastmod`.
- `llms.txt` is a plain summary for AI assistants. Keep the company facts in it current.
- The home pages carry Organization structured data (JSON-LD). Update it when company facts change, such as the VAT ID.
- IndexNow key file: `ff2fe2826f63779f5d33662a473bcf5d.txt`. After publishing changes, submit the changed URLs to https://api.indexnow.org/indexnow with this key.
