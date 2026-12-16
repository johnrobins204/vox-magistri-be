import json
from pathlib import Path

import pydantic
import pytest

from app.config import AppSettings, Settings

ROOT = Path(__file__).resolve().parents[1]


def test_recap_budget_chars_default_and_bounds():
    assert AppSettings().recap_budget_chars == 1500
    assert AppSettings(recap_budget_chars=0).recap_budget_chars == 0
    with pytest.raises(pydantic.ValidationError):
        AppSettings(recap_budget_chars=-1)


def test_settings_json_has_recap_budget_chars():
    data = json.loads((ROOT / "settings.json").read_text(encoding="utf-8"))

    assert data["app"]["recap_budget_chars"] == 1500
    assert Settings(**data).app.recap_budget_chars == 1500
