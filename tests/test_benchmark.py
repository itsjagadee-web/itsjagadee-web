import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "benchmark.py"
spec = importlib.util.spec_from_file_location("benchmark", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_benchmark_writes_report(tmp_path, monkeypatch):
    (tmp_path / "assets").mkdir()
    (tmp_path / "assets" / "a.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg"></svg>', encoding="utf-8")
    (tmp_path / "README.md").write_text("# hi\nline2\n", encoding="utf-8")
    (tmp_path / ".github" / "scripts").mkdir(parents=True)
    (tmp_path / ".github" / "scripts" / "update_metrics.py").write_text("# x\n", encoding="utf-8")
    monkeypatch.setattr(mod, "ROOT", tmp_path)
    mod.main()
    out = (tmp_path / "BENCHMARKS.md").read_text(encoding="utf-8")
    assert "SVG assets parsed" in out and "| 1 |" in out
    assert "a.svg" in out
