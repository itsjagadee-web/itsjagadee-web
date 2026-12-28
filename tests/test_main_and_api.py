"""Tests for api() and main() with the GitHub API mocked at the function boundary.

These cover the network-shaped code paths (query assembly, private-repo
filtering, event windowing, health-table rendering) without any real network.
"""
import importlib.util
import io
import json
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "update_metrics.py"
spec = importlib.util.spec_from_file_location("update_metrics", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()


def test_api_parses_json_and_sends_auth(monkeypatch):
    seen = {}

    def fake_urlopen(req, timeout=None):
        seen["url"] = req.full_url
        seen["auth"] = req.get_header("Authorization")
        seen["accept"] = req.get_header("Accept")
        return FakeResponse(json.dumps({"ok": True}).encode())

    monkeypatch.setattr(mod.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(mod, "TOKEN", "test-token-123")
    assert mod.api("/users/x") == {"ok": True}
    assert seen["url"].startswith("https://api.github.com/users/x")
    assert seen["auth"] == "Bearer test-token-123"
    assert "vnd.github+json" in seen["accept"]


def test_api_without_token_sends_no_auth(monkeypatch):
    seen = {}

    def fake_urlopen(req, timeout=None):
        seen["auth"] = req.get_header("Authorization")
        return FakeResponse(b"{}")

    monkeypatch.setattr(mod.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(mod, "TOKEN", "")
    assert mod.api("/users/x") == {}
    assert seen["auth"] is None


def _repo(name, private=False):
    return {
        "name": name, "private": private, "html_url": f"https://github.com/u/{name}",
        "pushed_at": "2026-12-27T00:00:00Z", "open_issues_count": 0, "license": {"spdx_id": "MIT"},
    }


def test_main_generates_outputs_and_excludes_private(tmp_path, monkeypatch):
    now = datetime.now(timezone.utc)
    recent = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    old = (now - timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ")

    def fake_api(path):
        if path.startswith("/users/") and path.endswith("/repos?type=owner&per_page=100"):
            return [_repo("public-one"), _repo("secret-private-one", private=True)]
        if path == "/users/itsjagadee-web":
            return {"followers": 7}
        if path.endswith("/languages"):
            if "public-one" in path:
                return {"HTML": 75, "CSS": 25}
            raise RuntimeError("should not be called for private repos")
        if path.startswith("/users/") and path.endswith("/events/public?per_page=100"):
            return [
                {"type": "PushEvent", "created_at": recent, "actor": {"login": "itsjagadee-web"}},
                {"type": "PushEvent", "created_at": recent, "actor": {"login": "github-actions[bot]"}},
                {"type": "IssuesEvent", "created_at": old, "actor": {"login": "itsjagadee-web"}},
            ]
        if path.startswith("/search/issues"):
            assert "is%3Apublic" in path or "is:public" in path
            return {"total_count": 3}
        if path.endswith("/actions/runs?per_page=1"):
            return {"workflow_runs": [{"conclusion": "success", "status": "completed"}]}
        raise AssertionError(f"unexpected api path {path}")

    (tmp_path / "assets").mkdir()
    markers = "".join(f"<!-- {n}:START -->\nold\n<!-- {n}:END -->\n"
                      for n in ["METRICS", "ACTIVITY", "HEALTH"])
    (tmp_path / "README.md").write_text(markers, encoding="utf-8")
    monkeypatch.setattr(mod, "api", fake_api)
    monkeypatch.setattr(mod, "ROOT", tmp_path)
    mod.main()

    readme = (tmp_path / "README.md").read_text(encoding="utf-8")
    assert "HTML 75.0%" in readme and "Public PRs: 3" in readme
    assert "Push: 1" in readme                 # bot push excluded
    assert "Issues" not in readme              # 30-day-old event outside the week window
    assert "public-one" in readme and "success" in readme
    assert "secret-private-one" not in readme  # private repo never surfaces
    svg = (tmp_path / "assets" / "metrics.svg").read_text(encoding="utf-8")
    assert "Followers: 7" in svg and "HTML" in svg


def test_main_tolerates_languages_and_ci_failures(tmp_path, monkeypatch):
    def fake_api(path):
        if path.endswith("/repos?type=owner&per_page=100"):
            return [_repo("public-one")]
        if path == "/users/itsjagadee-web":
            return {"followers": 0}
        if path.endswith("/languages"):
            raise RuntimeError("boom")
        if path.endswith("/events/public?per_page=100"):
            return []
        if path.startswith("/search/issues"):
            return {"total_count": 0}
        if path.endswith("/actions/runs?per_page=1"):
            raise RuntimeError("boom")
        raise AssertionError(path)

    (tmp_path / "assets").mkdir()
    markers = "".join(f"<!-- {n}:START -->\nold\n<!-- {n}:END -->\n"
                      for n in ["METRICS", "ACTIVITY", "HEALTH"])
    (tmp_path / "README.md").write_text(markers, encoding="utf-8")
    monkeypatch.setattr(mod, "api", fake_api)
    monkeypatch.setattr(mod, "ROOT", tmp_path)
    mod.main()  # must not raise
    readme = (tmp_path / "README.md").read_text(encoding="utf-8")
    assert "no public events recorded" in readme
    assert "| none |" in readme
