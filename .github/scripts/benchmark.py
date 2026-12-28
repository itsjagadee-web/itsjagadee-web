"""Measure real, local performance characteristics of this profile repository.

No network, no synthetic claims: SVG XML parse time/sizes and README statistics
measured on the runner that executes this script. Writes BENCHMARKS.md.
"""
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    svgs = sorted((ROOT / "assets").rglob("*.svg"))
    t0 = time.perf_counter()
    for s in svgs:
        ET.parse(s)
    parse_ms = (time.perf_counter() - t0) * 1000
    total = sum(s.stat().st_size for s in svgs)
    largest = max(svgs, key=lambda s: s.stat().st_size)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    script = ROOT / ".github" / "scripts" / "update_metrics.py"

    out = f"""# Benchmarks — itsjagadee-web profile repository

Measured locally by `.github/scripts/benchmark.py` (no network calls).
Re-run: `python3 .github/scripts/benchmark.py` or the monthly Benchmarks workflow.

| Measure | Value |
|---|---|
| SVG assets parsed | {len(svgs)} |
| Total SVG XML parse time | {parse_ms:.1f} ms |
| Total SVG payload | {total} B ({total/1024:.1f} KiB) |
| Largest SVG | {largest.name} ({largest.stat().st_size} B) |
| README size | {len(readme)} chars / {len(readme.splitlines())} lines |
| Metrics generator | {script.name} ({script.stat().st_size} B, stdlib only) |

Workflow durations are measured separately from GitHub Actions run history
(see FINAL_GITHUB_EXCELLENCE_REPORT.md) — they are runner/queue dependent and
are not reproduced here.
"""
    (ROOT / "BENCHMARKS.md").write_text(out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
