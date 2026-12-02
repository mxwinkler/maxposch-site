# maxposch.com

Source for [maxposch.com](https://maxposch.com) — a [Quarto](https://quarto.org) website
deployed via GitHub Pages.

## Quick start

Edit a `.qmd` file, then:

```bash
quarto render
git add -A && git commit -m "..." && git push
```

The live site updates within a minute or two of the push. Nothing else is required —
no build server, no deploy step.

## How it fits together

| Piece | Where |
| --- | --- |
| Source | this repository |
| Rendered site | `docs/` (committed — GitHub Pages serves it directly) |
| Hosting | GitHub Pages, from `main` branch, `/docs` folder |
| Repository | <https://github.com/mxwinkler/maxposch-site> (public — required for Pages on a free account) |
| Domain | `maxposch.com`, registered at GoDaddy (expires 2031) |

The domain points at GitHub via four `A` records at GoDaddy
(`185.199.108.153`, `.109.153`, `.110.153`, `.111.153`) plus a `www` `CNAME` to
`mxwinkler.github.io`. The `CNAME` file in this repo tells GitHub which domain to
answer for; Quarto copies it into `docs/` on render because it is listed under
`project: resources:` in `_quarto.yml`. **Do not delete `CNAME`** — losing it breaks
the custom domain on the next deploy.

## Files

| File | Purpose |
| --- | --- |
| `_quarto.yml` | Site config: navigation, light and dark theme, metadata for search and link previews |
| `index.qmd` | Home — name and position, research agenda, recruitment notice, selected papers, Recent, upcoming talks |
| `research.qmd` | Publications, working papers, work in progress, funding, press |
| `collective-brains.qmd` | The Collective Brains project and its postdoctoral positions |
| `teaching.qmd` | Courses and office hours |
| `talks.qmd` | Upcoming talks, then past talks by year |
| `_upcoming-talks.md` | The one list of upcoming talks, included by `index.qmd` and `talks.qmd` |
| `404.qmd` | Page shown for a missing address |
| `custom.scss` | All styling on top of the `cosmo` theme, and the light palette |
| `custom-dark.scss` | The dark palette only; it overrides the colour names defined in `custom.scss` |
| `_person-schema.html` | Structured data on the home page (name, former name, employer, profiles) |
| `robots.txt` | Points search engines at the sitemap, which Quarto generates |
| `_stats.html` | GoatCounter visitor statistics on every page, including PDF download counts |
| `google9656610ec11ab900.html` | Google Search Console ownership file; keep it |
| `scripts/` | Maintenance tools, not part of the site (`pdf_shrink_maps.py`) |
| `files/` | PDFs: papers, slides, CV |
| `images/` | Headshot (`max.jpg` for link previews, `max-440.jpg` on the page) and favicon |
| `docs/` | Rendered output — generated, but committed because Pages serves it |

## Conventions

- **Upcoming talks live in `_upcoming-talks.md`**, which both the home page and `talks.qmd`
  include, so each talk is entered once. When a talk passes, move its row to the year list in
  `talks.qmd`; keep that list newest-first within each year.
- **Dated content carries a review date** beside it, on one line:
  `<!-- review-by: YYYY-MM-DD what to do then -->`. The weekly sweep raises it when due. The
  comment shows in the public page source, so keep it neutral.
- **Every page has a `description`** in its front matter. It feeds search results and link
  previews and is hidden on the page itself.
- **Dates**: month + year (`Apr 2026`) for news; day-precise ranges
  (`17–18 Sep 2026`) for upcoming talks. Use en dashes in ranges.
- **News and talks rows** on the home page use the `.news` / `.news-date` /
  `.news-body` pattern — copy an existing row rather than writing a plain bullet,
  or the date column will not line up.
- **Seminars** are named by their actual series where known ("Political Economy
  Seminar, University of Oxford"), not just "Seminar".
- **Papers** on `research.qmd` follow: title → coauthors + venue → plain-language
  summary → links (PDF, journal, replication package, press) → abstract, copied verbatim
  from the linked PDF → a BibTeX entry once published. Each paper has an id
  (`#doux-commerce`) that the home page links to; keep the two in step.
- **The recruitment notice** on the home page and the positions list on
  `collective-brains.qmd` come down after the last deadline (30 April 2027).
- **Colours** are named once at the top of `custom.scss` and overridden in
  `custom-dark.scss`. Use the names, never a hex value, in a rule, or dark mode breaks.
- Talks and dates should be traceable to a real source (a programme, an invitation
  email). Do not add an entry that cannot be evidenced.

## Updating the CV or a paper

Replace the file in `files/` keeping the same filename, then `quarto render` and push.
Keeping the name stable means existing links elsewhere on the web keep working.

Watch PDF size. The JPE paper's weight is its appendix maps. They were first vector county
polygons (68 MB), then rasterised to PNG in the LaTeX source (16 MB). On 2 December 2026 the
34 map images were reduced to 256-colour palettes at unchanged resolution with
`scripts/pdf_shrink_maps.py` (8.4 MB): text, fonts, links and metadata are untouched, the
extracted text is byte-identical, and the rendered pages differ by under 0.1 on a 0–255
scale. The script needs `pikepdf`, `pillow` and poppler's `pdfimages`:

```bash
python scripts/pdf_shrink_maps.py IN.pdf OUT.pdf 100000   # 100000 = no resolution cap
```

Use it only on PDFs whose images are flat-colour maps or charts; a palette would damage
photographs. Lowering resolution does not help these maps: resampled edges compress worse
than the originals. If a PDF is heavy because of vector paths, the fix belongs in the figure
pipeline (rasterise or simplify geometry), not in PDF compression.

## Gotchas

- **GitHub sometimes commits to this repo itself** (`Create CNAME` / `Delete CNAME`)
  when the Pages custom domain is changed in its settings UI. If a push is rejected,
  `git pull --rebase` first.
- **Renders are not automatic.** Editing a `.qmd` and pushing without `quarto render`
  publishes nothing — Pages serves `docs/`, not the source.
- **The repo is public.** Never commit unpublished drafts, referee reports, data, or
  anything else not meant for the open web.

## Local preview

```bash
quarto preview
```

Or serve the built site exactly as Pages does:

```bash
python3 -m http.server 8741 -d docs
```
