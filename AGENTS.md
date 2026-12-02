# maxposch.com — Agent Instructions

Personal academic website of Max Posch (Quarto → GitHub Pages).
Read `README.md` first for structure, conventions, and the deploy mechanics; this file
covers only what an agent needs beyond that. The step-by-step procedure (working from the
GitHub head, the sweep, the publish script, reading the statistics) is in Max's hub skill
`website`; the rules in this file override it.

**Canonical path:** `~/Library/CloudStorage/OneDrive-UniversityofExeter/maxposch-site`
(`~/OneDrive - University of Exeter/…` is a symlink to the same folder. Use the canonical
path when starting a session — it is what every other cloud-backed project here uses, and
it keeps project history and auto-memory in one bucket instead of two.)
**Remote:** <https://github.com/mxwinkler/maxposch-site> (public)
**Live:** <https://maxposch.com>

## Definition of done

A change is not done when the file is edited. It is done when:

1. `quarto render` has run (Pages serves `docs/`, not the `.qmd` sources), **and**
2. the change is committed and pushed, **and**
3. it has been verified **on the live site**, not only in a local preview —
   e.g. `curl -s https://maxposch.com/ | grep ...`. Pages takes a minute or two;
   poll rather than assume.

Report what was verified. If a step was skipped, say so.

## Boundaries

- **The repository is public.** Everything committed is world-readable, permanently, including
  history. Never commit unpublished drafts, referee reports, student or personal data, or
  credentials. The only PDFs that belong in `files/` are ones already meant for the open web.
- **Never touch DNS, the domain, or Pages settings** without Max asking. The custom domain took
  manual DNS work at GoDaddy; a stray change takes the site offline.
- **Do not delete `CNAME`.**
- Editing site content is pre-authorised after a clear request. Cancelling services, changing
  billing, or anything requiring Max's account credentials is not — hand those back to him.

## Evidence rule for content

Every talk, date, publication status, and press mention must trace to a real source — a
conference programme, an invitation email, a journal page. Never infer a date, a seminar
series name, or an acceptance from context. If it cannot be evidenced, leave it out and say
why. Prefer day-precise dates from programme PDFs over month-level guesses.

## Who the site is for (Max, 2 December 2026)

In this order: hiring committees and seminar hosts; applicants for the Collective Brains
postdoctoral posts; press and policy readers. Students come after these. The first screen of
the home page serves the first group: position, research agenda, strongest papers, CV.

## Working arrangement (2 December 2026)

Max asked the agent to manage and update the site. In practice:

- **Publish directly:** technical fixes (metadata, links, accessibility, performance) and
  factual updates that meet the evidence rule below. Report what went live.
- **Show Max first:** design changes, new pages, and any new prose. Build them on a branch,
  show screenshots, publish after his yes.
- **Prose goes through the writer.** Reader-facing text longer than two sentences is drafted
  with the hub's `copywrite` skill from a locked brief and checked against its sources.
  Packets hold working material and stay out of this public repository.
- **No third-party service** (analytics, fonts, embeds, forms) without Max's explicit yes.
  Approved so far (Max, 2 December 2026): Google Search Console and GoatCounter, both.

## Settled decisions (do not re-litigate)

- **No display serif.** A serif heading font was tried in Aug 2026 and reverted; headings stay
  on the system sans stack.
- **Public repo is deliberate** — GitHub Pages requires it on a free account, and the site
  content is public anyway.
- **`docs/` is committed on purpose.** It is generated output, but Pages serves it directly.
- **No news archive page.** The home page's "Recent" block is the only news surface; a separate
  news page was removed as redundant.
- **Quarto stays** (2 December 2026). Max chose a redesign within Quarto over a rebuild on
  another stack, so he can still edit plain text files himself.
- **Collective Brains has its own page** (2 December 2026), not only a news row.

## Backlog (agreed with Max, not yet done)

- **Paper explainers.** Max would rather have a short video explaining each paper than a
  representative figure (2 December 2026). Left for a later iteration.
- **Visitor statistics.** Wired on 2 December 2026 with Max's approval. GoatCounter
  (`_stats.html`, site code `maxposch`) counts page views and each PDF download as an event
  named `download-<file>`. Google Search Console is verified by `google9656610ec11ab900.html`
  at the site root; deleting that file drops the verification. The sitemap was submitted there on
  2 December 2026 and read successfully (5 pages discovered). Both dashboards sit behind
  Max's accounts: read them in the built-in browser once he has signed in there, never by
  typing a credential.
  Max confirmed on 2 December 2026 that GoatCounter recorded a test visit. His own Firefox
  runs an ad blocker, so his visits from there are probably not counted.
- **Bio and photo for hosts and press, work-in-progress descriptions.** Deferred by Max on
  2 December 2026 to a later iteration.
- **Slava Savitskiy's link** on the research page: restore when his site's certificate is fixed.
- **Recruitment notice and positions list** come down after 30 April 2027; the Exeter and
  NYU rows change after 15 January 2027. Both dates carry `review-by` comments in `index.qmd`.

## Housekeeping

This directory lives in OneDrive. Git and a syncing folder are an uneasy pair: if `.git` ever
looks corrupted, the GitHub remote is the source of truth — re-clone rather than repair.
