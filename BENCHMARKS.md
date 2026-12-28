# Benchmarks — itsjagadee-web profile repository

Measured locally by `.github/scripts/benchmark.py` (no network calls).
Re-run: `python3 .github/scripts/benchmark.py` or the monthly Benchmarks workflow.

| Measure | Value |
|---|---|
| SVG assets parsed | 30 |
| Total SVG XML parse time | 2.5 ms |
| Total SVG payload | 53373 B (52.1 KiB) |
| Largest SVG | tech-stack.svg (9327 B) |
| README size | 7183 chars / 142 lines |
| Metrics generator | update_metrics.py (5547 B, stdlib only) |

Workflow durations are measured separately from GitHub Actions run history
(see FINAL_GITHUB_EXCELLENCE_REPORT.md) — they are runner/queue dependent and
are not reproduced here.
