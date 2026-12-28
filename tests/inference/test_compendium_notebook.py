import json
from pathlib import Path
from types import SimpleNamespace

from app.type_defs import InferenceRole

NOTEBOOK_PATH = Path(__file__).resolve().parents[2] / "compendium_prompts.ipynb"


def _cells() -> list[str]:
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    return [
        "".join(cell.get("source", [])) for cell in notebook["cells"] if cell["cell_type"] == "code"
    ]


def _execute_cell(cell: int, namespace: dict) -> None:
    exec(_cells()[cell], namespace)  # noqa: S102 - notebook source is the test subject




def _install_briefs_stub(monkeypatch, tmp_path: Path) -> None:
    briefs_path = NOTEBOOK_PATH.parent / "data" / "armor_briefs.json"
    exemplars_path = NOTEBOOK_PATH.parent / "data" / "exemplars.json"
    stub_briefs = [
        {
            "item": "Breastplate",
            "confidence": "high",
            "reviewed": True,
            "construction_note": "Fitted steel chest harness over padded lining.",
            "allowed_construction_terms": ["plate", "harness"],
            "forbidden_implications": [],
            "consequence_beats": [
                {"id": "burden", "text": "Its weight rests across the torso.", "cues": ["weight"]},
                {"id": "dex", "text": "Articulated seams leave room to pivot.", "cues": ["pivot"]},
            ],
        },
        {
            "item": "Leather Armor",
            "confidence": "high",
            "reviewed": True,
            "construction_note": "Stiffened hide panels laced over soft backing.",
            "allowed_construction_terms": ["hide", "lacing"],
            "forbidden_implications": [],
            "consequence_beats": [
                {"id": "burden", "text": "Light enough to forget on long marches.", "cues": ["light"]},
                {"id": "dex", "text": "Supple seams bend easily with the wearer.", "cues": ["bend"]},
            ],
        }
    ]
    orig_read_text = Path.read_text

    def _read_text(self: Path, *args, **kwargs):
        if self == briefs_path:
            return json.dumps(stub_briefs)
        if self == exemplars_path:
            return json.dumps([
                {
                    "item": "Leather Armor",
                    "entry": "Stiffened hide panels sit close across the torso, laced firm yet light enough for easy travel.",
                }
            ])
        return orig_read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", _read_text)


def _non_llm_namespace(monkeypatch, tmp_path: Path | None = None) -> dict:
    monkeypatch.setenv("COMPENDIUM_RUN_GENERATION", "false")
    monkeypatch.setenv("COMPENDIUM_RUN_EVALUATION", "false")
    monkeypatch.chdir(NOTEBOOK_PATH.parent)
    namespace = {"display": lambda *_args, **_kwargs: None}
    for cell in _cells():
        exec(cell, namespace)  # noqa: S102 - notebook source is the test subject
    return namespace


def test_llm_note_01_configuration_uses_resolved_central_profiles(monkeypatch):
    monkeypatch.chdir(NOTEBOOK_PATH.parent)
    namespace = {}
    _execute_cell(0, namespace)

    writer = namespace["INFERENCE_SERVICE"].resolve_profile(InferenceRole.NARRATION)
    verifier = namespace["INFERENCE_SERVICE"].resolve_profile(InferenceRole.ADJUDICATION)

    assert namespace["WRITER_PROFILE"] == writer
    assert namespace["VERIFIER_PROFILE"] == verifier
    assert namespace["GENERATION_CONFIG"]["writer"]["model"] == writer.model
    assert namespace["GENERATION_CONFIG"]["verifier"]["model"] == verifier.model


def test_llm_note_02_calls_use_service_roles_without_model_overrides(monkeypatch):
    monkeypatch.chdir(NOTEBOOK_PATH.parent)
    namespace = {}
    _execute_cell(0, namespace)

    calls = []

    class MockInferenceService:
        def submit_workflow(self, submission, **kwargs):
            calls.append((submission, kwargs))
            return SimpleNamespace(text="mock response")

    namespace["INFERENCE_SERVICE"] = MockInferenceService()
    messages = [{"role": "user", "content": "test"}]

    assert namespace["run_model"](messages, role="writer") == "mock response"
    assert namespace["run_model"](messages, role="verifier", json_mode=True) == "mock response"

    assert [call[1]["role"] for call in calls] == [
        InferenceRole.NARRATION,
        InferenceRole.ADJUDICATION,
    ]
    assert calls[0][1]["request_options"].format is None
    assert calls[0][1]["request_options"].options is None
    assert calls[1][1]["request_options"].format == "json"
    assert all("model" not in call[1] and "profile" not in call[1] for call in calls)


def test_llm_note_03_non_llm_cells_preserve_mocked_retries_and_metadata(monkeypatch, tmp_path):
    _install_briefs_stub(monkeypatch, tmp_path)
    namespace = _non_llm_namespace(monkeypatch, tmp_path)

    assert namespace["mock_result"]["model"] == namespace["WRITER_PROFILE"].model
    assert namespace["mock_result"]["verifier_model"] is None
    assert namespace["mock_verified_result"]["model"] == namespace["WRITER_PROFILE"].model
    assert (
        namespace["mock_verified_result"]["verifier_model"] == namespace["VERIFIER_PROFILE"].model
    )
    assert namespace["model_error_extraction"]["model_attempts"] == (
        namespace["GENERATION_CONFIG"]["verifier"]["model_retries"] + 1
    )
    assert namespace["empty_extraction"]["status"] == "empty"


def test_llm_note_04_notebook_has_no_legacy_model_profile_overrides():
    source = "\n".join(_cells())
    forbidden = [
        'os.getenv("COMPENDIUM_WRITER_MODEL"',
        'os.getenv("COMPENDIUM_VERIFIER_MODEL"',
        'os.getenv("COMPENDIUM_WRITER_TEMPERATURE"',
        'os.getenv("COMPENDIUM_VERIFIER_TEMPERATURE"',
        'os.getenv("COMPENDIUM_NUM_CTX"',
        'os.getenv("COMPENDIUM_VERIFIER_NUM_CTX"',
        'os.getenv("COMPENDIUM_WRITER_REPEAT_PENALTY"',
        'os.getenv("COMPENDIUM_VERIFIER_REPEAT_PENALTY"',
        "ModelOptions(",
        "EffectiveInferenceProfile(",
        "model=config[",
    ]

    assert all(token not in source for token in forbidden)

    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    assert all(not cell.get("outputs") for cell in notebook["cells"])
