# Architecture — public profile & portfolio systems

![Public profile and portfolio architecture](../assets/architecture.svg)

## Data flow

1. **Sources (public only):** the GitHub REST API for this account's *public*
   repositories and *public* events, plus locally generated SVG assets.
   Private repositories are filtered out (`private` flag) before any output
   is written; no private names, counts, or code reach public pages.
2. **Generation (GitHub Actions, Python standard library only):**
   - `profile-metrics.yml` (weekly) → `assets/metrics.svg` + README
     METRICS / ACTIVITY / HEALTH sections.
   - `snake.yml` (daily) and `contribution-3d.yml` (weekly) → SVG files on
     the `output` branch, published only when content changes.
   - `github-activity.yml` in the site repo (weekly) →
     `data/github-activity.json` consumed by `script.js` (graceful fallback).
3. **Serving:** GitHub renders the profile README from this repo; GitHub
   Pages serves the static portfolio. The only runtime third-party image is
   the streak widget; every other visual is generated in-repo.

## Reliability rules

- Every scheduled workflow commits **only when generated content changes**
  (`git diff --cached --quiet` guard), and bot-actor events are excluded
  from activity counts so automation never counts itself.
- `Validate SVGs and README Links` gates every README/asset push.
- Tests with coverage gate changes to the metrics generator
  (`.github/workflows/tests.yml`).

## Security posture

- Workflows run with least-privilege `permissions:` blocks; write access is
  granted only to workflows that commit generated assets.
- Third-party actions are pinned to immutable commit SHAs
  (Platane/snk, github-profile-3d-contrib); first-party `actions/*` track
  major versions and receive Dependabot update PRs.
- See the supply-chain audit in `FINAL_GITHUB_EXCELLENCE_REPORT.md`
  (repo root of the owner's records) for the full inventory.
