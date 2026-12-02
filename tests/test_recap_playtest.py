import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT / "docs" / "playtests" / "REQ-0030-recap-2026-12-02.json"


def test_recap_playtest_record_has_required_measurements():
    result = json.loads(RESULT.read_text(encoding="utf-8"))

    assert result["requirement"] == "REQ-0030"
    assert result["spec"] == "SPEC-0025"
    assert result["environment"]["model"]
    assert result["environment"]["host"]
    assert result["method"]
    assert result["baseline"]["sample_count"] > 0
    assert result["recap"]["sample_count"] > 0
    assert result["baseline"]["median_duration_seconds"] >= 0
    assert result["recap"]["median_duration_seconds"] >= 0
    assert result["median_delta_seconds"] == pytest.approx(
        result["recap"]["median_duration_seconds"] - result["baseline"]["median_duration_seconds"]
    )


def test_recap_playtest_passes_recall_checkpoint():
    result = json.loads(RESULT.read_text(encoding="utf-8"))
    probes = result["probes"]

    assert len(probes) == 5
    assert all(probe["question"] and probe["expected"] for probe in probes)
    assert result["recap"]["correct_recall_count"] == sum(
        probe["recap_correct"] for probe in probes
    )
    assert result["recap"]["correct_recall_count"] >= 3
    assert result["status"] == "passed"
