# HANDOFF — Structural Heart (TAVI/TEER) guide
Live: https://sh.cardiocrossreference.com  (preview: https://sh.cardiocrossreference.com/preview/). GitHub Pages source is branch gh-pages, folder /. Cloudflare auto-deploys that branch. github.io remains up but must not be used in regenerated pages.
Written 2026-10-14; hosting note updated 2026-12-06.

## STANDING DEPLOYMENT RULE (Jeff, 2026-12-07)

> STANDING DEPLOYMENT RULE (ALL 5 REPOS: crm, ep, coronary, structural, endovascular):
> - Never push or merge changes directly to `main` (live) unless I explicitly say "push live" or "merge to main" in that turn.
> - Always stage code, rule, and data updates on a feature branch or `/preview/` first, summarize the exact changes and row counts, and wait for my explicit go-ahead before deploying to production.
> - Record this rule in `HANDOFF.md` across all five repositories.

- This rule wins over any older note in this file or in release scripts that allows going live without Jeff's explicit "push live" / "merge to main".

## How it's built
- **Source data:** this repo (`/workspace/structural-specs`): verified CSVs, `sources/`, `FILL_LOG.md`, `SOURCES.md`, `STANDING_DECISIONS.md`, `provenance.json`.
- **Build:** `python3 build_master.py && python3 app/build.py` writes the preview build to `site/preview/` (index.html, data/, sw.js, manifest.webmanifest).
- **Hosting:** GitHub Pages from branch `gh-pages`, which is a `git subtree split` of the `site/` folder on `master`. Root = live, `/preview/` = preview.
- **Offline:** `site/sw.js` (cache `sh-live-…`, network-first with cache fallback) + `site/manifest.webmanifest`.

## View modes (sh32)
One integrated table inside `.wrap`; `#view` = Table / Compact / Stacked (CRM order). Default Compact under 600px else Table; explicit choice goes in the hash as `&v=t|c|s`. Device selection is the dropdown in each column header (`#hd .dsel`); no selector grid. Tests: `tools/tview.py` (wired into `tui.py`), `tsticky.py` scrolls `.wrap`.

## Data rules
Verified sources only, naming the exact model/catalog number; every value links to its source; blanks stay blank; conflicts are logged, never overwritten. See STANDING_DECISIONS.md.

## How it's updated (deploy safety)
- `./publish.sh NN` — build preview, run `tools/site_gate.py site "" preview/` (headless Chrome smoke test of live + preview). Failure/crash => exit before commit/push.
- `./release.sh TAG` — promote preview to root (live), then the same gate; on failure do not push (`git checkout -- site`). After a pass: commit, tag, then `git subtree split --prefix site -b g2 && git push -f origin g2:gh-pages && git branch -D g2`.
- Root releases need Jeff's OK (preview first).

## How to roll back
See ROLLBACK.md. Tag `stable` = last known-good live state (2026-10-14).

## Backups
Off-box backup of working files (CSVs, scripts, logs, STANDING_DECISIONS, PDF manifest): private repo `jeffmcd83/device-guides-backup`, refreshed by `bash /workspace/backup_guides.sh`.

## If the bot is gone
The site keeps serving as-is from GitHub Pages. To maintain: clone this repo, restore working files from the backup repo into `/workspace/`, run the build + gate commands above (needs Python 3, openpyxl, playwright + Chrome).

## 2026-12-07 v1.3.3 — Cross-guide layout + legal footer (Jeff, UI only; data = pass sh32 unchanged, only the built date moved to 2026-12-07)
- **Shared block** `<!-- XG-SHARED:BEGIN v1 (2026-12-07) … XG-SHARED:END -->` is byte-identical in all five guides (CRM, EP, Coronary, Structural Heart, Endovascular). It holds: full-width layout CSS (`main` width/max-width 100%, page padding 14px, 6px at ≤700px; `body{overflow-x:hidden}`; table wrapper `.xg-tw` overflow-x auto; sticky first Attribute column; device columns min-width 240px), the legal footer ("Catalog Verified: December 2026", Terms of Use, Privacy Policy, © line, Disclaimer), and the Terms of Use / Privacy Policy `<dialog>` modals (Esc, Close button, focus returns to the link, `#terms` / `#privacy` deep links). Edit it in all five repos together (master copy: `/workspace/xguide-layout/shared/xg_shared.html`, re-inject with `/workspace/xguide-layout/reinject.py`).
- **`FEATURES.altViews:false`** = one full-width Table view only: the View dropdown is hidden and Compact/Stacked are not reachable (old `&v=c|s` links fall back to Table); all Compact/Stacked code is kept. Flip to `true` in the source template, rebuild, release to restore the dropdown and the old phone default (Compact <600px).
- No device data, dropdown options or filter logic changed.
- Structural: flag `const FEATURES={altViews:false};` at the top of the main script in `app/template.html` (line 173); it also sets `--dcw` (240px device columns; 165px when altViews is on) used by the Table min-width. Wrapper `.wrap.xg-tw#cmp`. `tools/tview.py` still exercises all three views; run it only with altViews on. Released straight to root on Jeff's cross-guide request (preview = root).
- Rollback: see ROLLBACK.md (v1.3.3 entry).

## 2026-12-07 — Privacy Policy wording softened (Jeff: "Yes soften.")
- Shared block (all five guides, identical) Privacy Policy updated to be accurate today: the sites currently have no accounts or logins and collect no personal data, set no cookies, and use only privacy-friendly, cookie-free performance analytics (Cloudflare Web Analytics). Future accounts/team access would collect only minimal account/subscription data (e.g. email). Unchanged: no patient PHI/HIPAA data; does not sell personal information. Terms of Use and footer text unchanged.
- Source of the block: `/workspace/xguide-layout/shared/xg_shared.html` → `python3 /workspace/xguide-layout/reinject.py`. Previous block backup: `/workspace/xguide-layout/shared/xg_shared.pre-softprivacy.html`.

## 2026-12-08 — LIVE: hide Cloudflare `wrangler.jsonc` and `.gitignore` from https://sh.cardiocrossreference.com (Jeff approved with "push live")
- **Status:** LIVE since 2026-12-08 (Jeff: "Push live the staged `ai/hide-wrangler` changes (`site/.assetsignore`) for Coronary and Structural Heart..."). master `bb4d8be` (fast-forward from the feature branch); gh-pages `55f7d8b` (subtree split of `site/`, fast-forward from `9f9fbc1`, no force, publish.sh not run).
- **Why these files are public:** Cloudflare Workers Builds generates `wrangler.jsonc` (`assets.directory = "."`) and a wrangler `.gitignore` into the assets directory at build time. Neither is in this repo. The live branch is **gh-pages**, which is the subtree of `site/` on master (`publish.sh`: `git subtree split --prefix site` -> gh-pages; force push). The master branch's Workers build reports "failure".
- **Mechanism:** new file `site/.assetsignore` (the served root). wrangler skips files matching it when it uploads assets, including the generated ones. Content: `wrangler.jsonc`, `wrangler.json`, `wrangler.toml`, `.gitignore`. No UI file is listed (index.html, data/, sw.js, manifest.webmanifest, favicon.svg, icons/, preview/).
- **`.gitignore`:** same mechanism (Cloudflare-generated, served at /.gitignore), so it is included. Harmless: it is not in the repo, and the UI does not fetch it.
- **Local test (wrangler 4.171, `wrangler dev`, served dir = site/ + the generated wrangler.jsonc/.gitignore):** without .assetsignore, /wrangler.jsonc and /.gitignore return 200. With it, both return 404, while /, data JSON, sw.js, manifest and /preview/ return 200. A headless Chrome render shows the table with no page errors.
- **No Cloudflare branch preview:** branch builds on these projects report "failure", and there is no preview URL.
- **To go live on "push live":** merge `ai/hide-wrangler` into master (no force), then publish `site/` to gh-pages with the normal subtree step (`git subtree split --prefix site -b g2; git push origin g2:gh-pages`), which must not use `publish.sh`'s force option or rebuild/refresh data. Then wait for the Workers build on gh-pages and verify /wrangler.jsonc and /.gitignore return 404 and the UI loads.
- **Rollback:** remove `site/.assetsignore` (and its copy on gh-pages via the same subtree step). The config files become public again on the next deploy.
- **Live verification (2026-12-08, after the Cloudflare Workers build on gh-pages succeeded):** /wrangler.jsonc 404, /.gitignore 404, /.assetsignore 404, /HANDOFF.md 404; / 200, /data/core.json 200, /sw.js 200, /manifest.webmanifest 200, /preview/ 200. Headless Chrome: table renders, no page errors.
