# Benchmarks — itsjagadee-web profile repository

Measured locally by `.github/scripts/benchmark.py` (no network calls).
Re-run: `python3 .github/scripts/benchmark.py` or the monthly Benchmarks workflow.

| Measure | Value |
|---|---|
| SVG assets parsed | 30 |
| Total SVG XML parse time | 1.7 ms |
| Total SVG payload | 52713 B (51.5 KiB) |
| Largest SVG | tech-stack.svg (9297 B) |
| README size | 7183 chars / 142 lines |
| Metrics generator | update_metrics.py (5547 B, stdlib only) |

Workflow durations are measured separately from GitHub Actions run history
(see FINAL_GITHUB_EXCELLENCE_REPORT.md) — they are runner/queue dependent and
are not reproduced here.
