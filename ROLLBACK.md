# ROLLBACK — Structural Heart (TAVI/TEER) guide

Current known-good live state is tagged **`stable`** (also `stable-2026-10-14`). List tags: `git tag -l`.

Tags named `live-…` point at **gh-pages** commits (exactly what was live):
```bash
cd /workspace/structural-specs
git fetch origin --tags
git push -f origin live-stable^{commit}:refs/heads/gh-pages      # or live-pre-hardening-2026-10-14, etc.
```
Then fix `site/` on master (e.g. `git checkout stable -- site && git commit -m "Rollback site"`) so the next publish doesn't re-push the bad build. Version tags (`v1.x`, `preview-passNN`) are master commits; to go live from one: `git subtree split --prefix site <tag> -b rb && git push -f origin rb:gh-pages && git branch -D rb`.

Verify: open https://sh.cardiocrossreference.com (refresh once), check the version/pass label in the header. github.io may still serve a copy; do not use it in regenerated pages.

---

## v1.3.3 (2026-12-07, cross-guide layout, UI only) → previous v1.3.2 (5fd8258; gh-pages 9c4c64c)
```bash
cd /workspace/structural-specs && git pull -q --rebase --autostash
git checkout 5fd8258 -- site app/template.html && git commit -qm "Rollback to v1.3.2 layout" && git push -q origin master
git subtree split --prefix site -b g2 && git push -f origin g2:gh-pages && git branch -D g2
```
Fast path (exactly what was live before): `git push -f origin 9c4c64c:refs/heads/gh-pages`, then fix master as above.

---

## v1.3.4 (2026-12-07, Privacy wording softened) → previous v1.3.3 (78927c1; gh-pages 601b269)
```bash
cd /workspace/structural-specs && git pull -q --rebase --autostash
git checkout v1.3.3 -- site app/template.html && git commit -qm "Rollback to v1.3.3" && git push -q origin master
git subtree split --prefix site -b g2 && git push -f origin g2:gh-pages && git branch -D g2
```
