import importlib.util
import xml.etree.ElementTree as ET
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "update_metrics.py"
spec = importlib.util.spec_from_file_location("update_metrics", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_replace_between_swaps_body_and_keeps_markers():
    text = "a\n<!-- X:START -->\nold\n<!-- X:END -->\nb"
    out = mod.replace_between(text, "<!-- X:START -->", "<!-- X:END -->", "new")
    assert "new" in out and "old" not in out
    assert out.startswith("a\n<!-- X:START -->") and out.endswith("<!-- X:END -->\nb")


def test_replace_between_is_idempotent():
    text = "<!-- X:START -->\nold\n<!-- X:END -->"
    once = mod.replace_between(text, "<!-- X:START -->", "<!-- X:END -->", "body")
    twice = mod.replace_between(once, "<!-- X:START -->", "<!-- X:END -->", "body")
    assert once == twice


def test_replace_between_missing_marker_raises():
    try:
        mod.replace_between("no markers", "<!-- X:START -->", "<!-- X:END -->", "b")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_render_metrics_svg_is_valid_and_escapes():
    svg = mod.render_metrics_svg([("HTML", 75), ("CSS<x>", 25)], 100, 2, 0, 3)
    ET.fromstring(svg)  # must parse (escaping works)
    assert "HTML" in svg and "75.0%" in svg and "25.0%" in svg
    assert "CSS&lt;x&gt;" in svg
    assert "Public repos: 2" in svg and "Public pull requests: 3" in svg


def test_render_metrics_svg_empty_languages():
    svg = mod.render_metrics_svg([], 1, 0, 0, 0)
    ET.fromstring(svg)
    assert "Public repos: 0" in svg
