# Repository Maintenance Checklist — itsjagadee-web

Consolidated routine for the two public repositories and the automated systems
around them. Private repositories are checked by metadata only (visibility,
workflow status, tracked-artifact counts) — never by exposing their contents.

## Weekly (automated — verify, don't babysit)
- [ ] `Update Profile Metrics` (Mon 06:00 UTC): HEALTH table shows latest CI
      conclusion per public repo; ACTIVITY counts bot pushes excluded.
- [ ] `Generate 3D Contribution Graph` (Mon 06:30 UTC) and site
      `Update Site GitHub Activity` (Mon 06:15 UTC): no run failures.
- [ ] Snake runs daily; publishes to `output` only when the SVG changes.
- [ ] Dependabot version PRs: review/merge `actions/*` bumps; reject unknown packages.

## Monthly (automated + 2-minute human pass)
- [ ] `Benchmarks` (1st, 06:45 UTC): `BENCHMARKS.md` refreshed with measured values.
- [ ] Open any Dependabot alert emails; enable alerts if still off (Settings → Security).
- [ ] Skim Actions tab for cancelled/failed runs: profile `itsjagadee-web`,
      site `itsjagadee-web.github.io`, private `AudioFM` / `AudioFM-TTS` CI.

## On every push to a public repo
- [ ] `Validate SVGs and README Links` green (SVG XML + referenced assets exist).
- [ ] `Tests and Coverage` green for profile-script changes (gate: 90%).
- [ ] Link check: no new external URLs without an HTTP 200 check.
- [ ] No generated caches committed (`__pycache__`, `.coverage`, `*.pyc` —
      covered by `.gitignore` in both public repos; verify with `git status`).

## Quarterly
- [ ] Re-run the full link/asset audit of README.md + site (all URLs 200, all assets exist).
- [ ] Re-measure site performance timings and contrast ratios (palette changes break AA silently).
- [ ] Review workflow permissions blocks and third-party action pins (update SHAs deliberately).
- [ ] Review milestones/roadmap checkboxes against actual merged work.
- [ ] Confirm private repos still private and junk-free (`git ls-files` pattern counts = 0).

## When something fails
1. Read the failed run log before re-running; fix the cause, not the symptom.
2. Generated-asset workflows are idempotent — a re-dispatch is safe and
   commits only on real content change.
3. Never fix a red generated-asset run by hand-editing the generated SVG.
