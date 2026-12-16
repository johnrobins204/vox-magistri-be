import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BACKLOG = ROOT / ".github" / "BACKLOG.json"
REQ_LOG = ROOT / "docs" / "requirements" / "LOG.md"
REQUIREMENTS_README = ROOT / "docs" / "requirements" / "README.md"
AGENT_GUIDANCE = (
    ROOT / ".github" / "copilot-instructions.md",
    ROOT / ".github" / "agents" / "coworking.agent.md",
    ROOT / ".github" / "agents" / "spec-writer.agent.md",
    ROOT / ".github" / "agents" / "session-cleanup.agent.md",
    ROOT / ".github" / "instructions" / "tests.instructions.md",
)
CANONICAL_INSTRUCTIONS = ROOT / ".github" / "copilot-instructions.md"
LINKED_AGENT_GUIDANCE = (
    ROOT / ".github" / "agents" / "coworking.agent.md",
    ROOT / ".github" / "agents" / "spec-writer.agent.md",
    ROOT / ".github" / "agents" / "session-cleanup.agent.md",
    ROOT / ".github" / "instructions" / "tests.instructions.md",
)

STATUSES = {"backlog", "in_progress", "completed", "blocked"}
TASK_PREFIX = re.compile(r"^\[(PENDING|IN_PROGRESS|COMPLETE)\] ")
ITEM_KEYS = {
    "id",
    "title",
    "restatement",
    "status",
    "created_at",
    "updated_at",
    "adr_id",
    "spec_path",
    "tasks",
    "follow_ups",
}
BACKFILLED_RESTATEMENTS = {
    "REQ-0007": (
        "The server MUST provide non-blocking, cancellable Ollama token streaming "
        "over one serialized REST/WebSocket path and MUST report inference health "
        "from a real probe with a documented WebSocket event protocol."
    ),
    "REQ-0009": (
        "When development authentication is enabled, the server MUST validate the "
        "configured local token for HTTP and WebSocket requests and MUST apply "
        "browser CORS settings without adding production hardening."
    ),
    "REQ-0011": (
        "Application startup MUST honor server, logging, seeding, and reload "
        "settings, use lifespan handling, and fail loudly on invalid configuration."
    ),
    "REQ-0012": (
        "The repository MUST remove or relocate dead runtime code and unintended "
        "tracked artifacts while preserving code selected by the persistence "
        "architecture."
    ),
    "REQ-0013": (
        "The test suite MUST provide a network-free fake-Ollama fixture and cover "
        "end-to-end message completion, WebSocket behavior, authentication, and "
        "prompt construction where gaps remain."
    ),
    "REQ-0014": (
        "The project MUST backfill reusable architecture and specification patterns "
        "as proposed and MUST refresh agent instructions without changing accepted "
        "patterns absent explicit sign-off."
    ),
    "REQ-0015": (
        "The DM MUST receive the smallest persisted campaign, party-character, "
        "active-quest, and scene context needed for grounded prompts, with matching "
        "CRUD and without adopting a broad campaign schema."
    ),
    "REQ-0016": (
        "The project MUST document a simple, kid-friendly frontend MVP design brief "
        "covering screens, user flows, message lifecycle states, and API gaps."
    ),
    "REQ-0017": (
        "The project MUST define and implement the frontend stack, repository "
        "layout, and development loop, including typed API and WebSocket clients."
    ),
}
HISTORICAL_RESTATEMENTS_SHA256 = "863ea24d6fad6d096ee634d724a3d0b05900bc0e753ca1b15fdf49c535b28e69"
HISTORICAL_LAST_ID = "REQ-0077"


def _items():
    data = json.loads(BACKLOG.read_text())
    assert data["version"] == "1.0"
    return data["items"]


def test_backlog_items_match_schema():
    items = _items()
    ids = [item["id"] for item in items]
    assert len(items) >= 77
    assert len(ids) == len(set(ids))
    assert ids == sorted(ids, key=lambda req_id: int(req_id[4:]))
    for item in items:
        assert set(item) == ITEM_KEYS, item.get("id")
        assert re.fullmatch(r"REQ-\d{4}", item["id"])
        assert isinstance(item["restatement"], str)
        assert item["restatement"].strip() == item["restatement"]
        assert item["restatement"]
        assert "\n" not in item["restatement"]
        assert "\r" not in item["restatement"]
        assert item["status"] in STATUSES
        assert all(TASK_PREFIX.match(t) for t in item["tasks"])
        if item["spec_path"]:
            assert (ROOT / item["spec_path"]).is_file()


def _log_rows():
    rows = []
    for line in REQ_LOG.read_text().splitlines():
        if line.startswith("| REQ-"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            assert len(cells) == 6, line
            rows.append(cells)
    return rows


def test_canonical_restatements_preserve_history_and_backfill_missing_items():
    items = {item["id"]: item for item in _items()}
    assert {
        req_id: items[req_id]["restatement"] for req_id in BACKFILLED_RESTATEMENTS
    } == BACKFILLED_RESTATEMENTS

    historical = [
        (req_id, restatement)
        for req_id, _date, restatement, _adr, _spec, _status in _log_rows()
        if req_id <= HISTORICAL_LAST_ID and req_id not in BACKFILLED_RESTATEMENTS
    ]
    digest = hashlib.sha256(json.dumps(historical, separators=(",", ":")).encode()).hexdigest()
    assert digest == HISTORICAL_RESTATEMENTS_SHA256


def test_generated_log_round_trips_every_canonical_item_in_order():
    expected = [
        [
            item["id"],
            item["created_at"],
            item["restatement"],
            item["adr_id"] or "",
            item["spec_path"] or "",
            {"completed": "done"}.get(item["status"], item["status"]),
        ]
        for item in _items()
    ]
    assert _log_rows() == expected


def _assert_canonical_workflow_guidance(text):
    lowered = text.lower()
    assert ".github/BACKLOG.json" in text
    assert "canonical" in lowered
    assert "docs/requirements/LOG.md" in text
    assert "generated" in lowered
    assert "read-only" in lowered
    assert "scripts/backlog.py" in text
    assert "sync --check" in text
    assert re.search(
        r"(?:only|must)[\s\S]{0,120}scripts/backlog\.py|"
        r"scripts/backlog\.py[\s\S]{0,120}(?:only|must)",
        text,
        re.I,
    )
    assert re.search(r"(?:do not|never)[\s\S]{0,120}(?:hand-edit|edit)", text, re.I)


def test_human_guidance_documents_canonical_generated_log_workflow():
    text = REQUIREMENTS_README.read_text()
    _assert_canonical_workflow_guidance(text)
    assert "scripts/backlog.py sync" in text
    assert "logged below" not in text.lower()


def test_agent_guidance_documents_canonical_workflow_and_retains_commands():
    _assert_canonical_workflow_guidance(CANONICAL_INSTRUCTIONS.read_text())
    for path in LINKED_AGENT_GUIDANCE:
        assert ".github/copilot-instructions.md" in path.read_text(), path

    command_responsibilities = {
        AGENT_GUIDANCE[0]: (
            "next-id",
            "list",
            "show",
            "add",
            "set",
            "task",
            "add-task",
            "followup",
            "scripts/gate.sh",
        ),
        AGENT_GUIDANCE[1]: (
            "next-id",
            "list",
            "show",
            "add",
            "set",
            "task",
            "add-task",
            "followup",
        ),
        AGENT_GUIDANCE[2]: ("scripts/spec_slice.py <SPEC-ID> --list",),
        AGENT_GUIDANCE[3]: (
            "scripts/gate.sh",
            "scripts/backlog.py",
            "scripts/spec_slice.py",
            "git diff/status/add",
        ),
        AGENT_GUIDANCE[4]: (
            "pytest -q",
            "ruff check app tests",
            "black --check app tests",
        ),
    }
    for path, snippets in command_responsibilities.items():
        text = path.read_text()
        assert all(snippet in text for snippet in snippets), path

    test_guidance = AGENT_GUIDANCE[4].read_text()
    targeted = (
        "./venv-dnd-server/bin/python -m pytest -q "
        "tests/architecture/test_backlog_cli.py tests/architecture/test_backlog_schema.py"
    )
    assert test_guidance.index(targeted) < test_guidance.index("scripts/gate.sh")
