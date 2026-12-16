import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT / "docs" / "playtests" / "REQ-0024-rules-smoke-2026-12-02.json"


def test_rules_live_smoke_record_has_ten_results():
    result = json.loads(RESULT.read_text(encoding="utf-8"))

    assert result["requirement"] == "REQ-0024"
    assert result["spec"] == "SPEC-0014"
    assert result["model"]
    assert result["sample_count"] == 10
    assert len(result["results"]) == 10
    assert [row["number"] for row in result["results"]] == list(range(1, 11))
    assert all(row["source"] in {"rules", "training"} for row in result["results"])
    assert all(isinstance(row["rule_ids"], list) for row in result["results"])
