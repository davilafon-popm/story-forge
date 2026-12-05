import importlib.util
import json
import subprocess
import sys

import pytest

from conftest import ROOT

AUDIT = ROOT / "plugins" / "story-audit"
SCORE = AUDIT / "scripts" / "score.py"


def _load_score():
    spec = importlib.util.spec_from_file_location("score", SCORE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


score = _load_score().score


def test_clean_story_scores_100_and_passes():
    r = score({"story": "ABC-1", "findings": []})
    assert r["score"] == 100 and r["passes"]


def test_weights_and_blocking():
    r = score({"findings": [
        {"id": "F1", "severity": "blocks", "confidence": "high"},
        {"id": "F2", "severity": "fix", "confidence": "medium"},
        {"id": "F3", "severity": "suggestion"},
    ]})
    assert r["score"] == 100 - 25 - 8 - 2
    assert not r["passes"]


def test_low_confidence_and_rejected_do_not_count():
    r = score({"findings": [
        {"id": "F1", "severity": "blocks", "confidence": "low"},
        {"id": "F2", "severity": "fix", "confidence": "high", "decision": "rejected"},
    ]})
    assert r["score"] == 100 and r["passes"]
    assert r["to_check"] == ["F1"] and r["rejected"] == 1


def test_custom_weights_and_floor_at_zero():
    r = score({"weights": {"fix": 60}, "findings": [
        {"id": "F1", "severity": "fix"}, {"id": "F2", "severity": "fix"}]})
    assert r["score"] == 0


def test_unknown_severity_is_an_error():
    with pytest.raises(ValueError):
        score({"findings": [{"id": "F1", "severity": "critical"}]})


def test_cli_prints_json(tmp_path):
    f = tmp_path / "f.json"
    f.write_text(json.dumps({"story": "ABC-2", "findings": [{"id": "F1", "severity": "fix"}]}))
    out = subprocess.run([sys.executable, "-I", str(SCORE), str(f)], capture_output=True, text=True, check=True)
    assert json.loads(out.stdout)["score"] == 92


def test_findings_format_is_identical_in_both_plugins():
    a = (ROOT / "plugins" / "story-forge" / "reference" / "findings-format.md").read_text(encoding="utf-8")
    b = (AUDIT / "reference" / "findings-format.md").read_text(encoding="utf-8")
    assert a == b, "reference/findings-format.md must be the same in story-forge and story-audit"
