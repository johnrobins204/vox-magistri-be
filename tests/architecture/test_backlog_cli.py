import importlib.util
import json
import shutil
from copy import deepcopy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def cli(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("backlog_cli", ROOT / "scripts" / "backlog.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    backlog = tmp_path / "BACKLOG.json"
    log = tmp_path / "LOG.md"
    shutil.copy(mod.BACKLOG, backlog)
    shutil.copy(mod.REQ_LOG, log)
    monkeypatch.setattr(mod, "BACKLOG", backlog)
    monkeypatch.setattr(mod, "REQ_LOG", log)
    return mod


def test_real_backlog_round_trips_byte_for_byte(cli):
    before = cli.BACKLOG.read_text()
    cli._save(cli._load())
    assert cli.BACKLOG.read_text() == before


def test_add_creates_item_and_log_row(cli, capsys):
    new_id = cli.next_id()
    cli.REQ_LOG.write_text("stale\n", encoding="utf-8")
    assert cli.add("Title", "The app MUST x | y.\nNow") == new_id
    item = cli._item(cli._load(), new_id)
    assert item["restatement"] == "The app MUST x / y. Now"
    assert item["status"] == "in_progress"
    assert item["tasks"] == cli.DEFAULT_TASKS
    assert item["adr_id"] is None
    assert item["spec_path"] is None
    assert item["follow_ups"] == []
    assert cli.REQ_LOG.read_text(encoding="utf-8") == cli.render_log(cli._load())
    assert cli.REQ_LOG.read_text().count(f"| {new_id} |") == 1
    assert cli.next_id() != new_id

    parsed_id = cli.next_id()
    assert (
        cli.main(
            [
                "add",
                "--title",
                "Parsed title",
                "--restatement",
                "The app SHOULD parse.",
                "--id",
                parsed_id,
            ]
        )
        == 0
    )
    assert capsys.readouterr().out == f"{parsed_id}\n"
    assert cli._item(cli._load(), parsed_id)["restatement"] == "The app SHOULD parse."


def test_set_syncs_log_row(cli, capsys):
    new_id = cli.add("T", "R")
    capsys.readouterr()
    cli.REQ_LOG.write_text("| incomplete |\n", encoding="utf-8")
    assert (
        cli.main(
            [
                "set",
                new_id,
                "--status",
                "completed",
                "--adr",
                "ADR-0099",
                "--spec",
                "docs/specs/TEMPLATE.md",
            ]
        )
        == 0
    )
    assert capsys.readouterr().out == "ok\n"
    item = cli._item(cli._load(), new_id)
    assert (item["status"], item["adr_id"], item["spec_path"]) == (
        "completed",
        "ADR-0099",
        "docs/specs/TEMPLATE.md",
    )
    row = next(
        line for line in cli.REQ_LOG.read_text().split("\n") if line.startswith(f"| {new_id} ")
    )
    assert row.endswith("| ADR-0099 | docs/specs/TEMPLATE.md | done |")
    assert cli.REQ_LOG.read_text(encoding="utf-8") == cli.render_log(cli._load())


def test_set_rejects_missing_spec_and_bad_status(cli):
    new_id = cli.add("T", "R")
    with pytest.raises(cli.BacklogError):
        cli.set_fields(new_id, spec="docs/specs/nope.md")
    with pytest.raises(cli.BacklogError):
        cli.set_fields(new_id, status="finished")


def test_task_needs_unique_match_and_keeps_text(cli):
    new_id = cli.add("T", "R")
    assert cli.set_task(new_id, "architecture", "COMPLETE") == "[COMPLETE] Architecture review"
    with pytest.raises(cli.BacklogError):
        cli.set_task(new_id, "e", "COMPLETE")
    with pytest.raises(cli.BacklogError):
        cli.set_task(new_id, "no such task", "COMPLETE")


def test_followup_and_add_task(cli):
    new_id = cli.add("T", "R")
    cli.add_followup(new_id, "later")
    cli.add_task(new_id, "do more")
    item = cli._item(cli._load(), new_id)
    assert item["follow_ups"] == ["later"]
    assert item["tasks"][-1] == "[PENDING] do more"


def test_main_reports_errors_with_exit_code(cli, capsys):
    assert cli.main(["show", "REQ-9999"]) == 1
    assert "unknown id" in capsys.readouterr().err
    assert cli.main(["list"]) == 0
    json.loads(cli.BACKLOG.read_text())


def test_existing_read_task_and_followup_commands_remain_compatible(cli, capsys):
    new_id = cli.add("Compatibility title", "A SECRET RESTATEMENT")
    capsys.readouterr()
    log_before = cli.REQ_LOG.read_bytes()

    assert cli.main(["next-id"]) == 0
    assert capsys.readouterr().out == f"{cli.next_id()}\n"
    assert cli.main(["list", "--status", "in_progress"]) == 0
    assert f"{new_id} in_progress Compatibility title" in capsys.readouterr().out
    assert cli.main(["show", new_id]) == 0
    shown = capsys.readouterr().out
    assert shown.startswith(f"{new_id} [in_progress] Compatibility title\n")
    assert "SECRET RESTATEMENT" not in shown

    assert cli.main(["task", new_id, "architecture", "COMPLETE"]) == 0
    assert capsys.readouterr().out == "[COMPLETE] Architecture review\n"
    assert cli.main(["add-task", new_id, "do more"]) == 0
    assert capsys.readouterr().out == "ok\n"
    assert cli.main(["followup", new_id, "later"]) == 0
    assert capsys.readouterr().out == "ok\n"

    item = cli._item(cli._load(), new_id)
    assert item["tasks"][-1] == "[PENDING] do more"
    assert item["follow_ups"] == ["later"]
    assert cli.REQ_LOG.read_bytes() == log_before


def test_validation_failures_preserve_both_aggregate_files(cli, capsys):
    new_id = cli.add("T", "R")
    capsys.readouterr()

    def assert_unchanged(argv, expected_error):
        before = (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes())
        assert cli.main(argv) == 1
        captured = capsys.readouterr()
        assert captured.out == ""
        assert captured.err == f"error: {expected_error}\n"
        assert (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes()) == before

    assert_unchanged(
        ["add", "--title", "duplicate", "--restatement", "R", "--id", new_id],
        f"{new_id} already exists",
    )
    assert_unchanged(
        ["set", new_id, "--spec", "docs/specs/nope.md"],
        "spec path not found: docs/specs/nope.md",
    )
    assert_unchanged(
        ["task", new_id, "e", "COMPLETE"],
        "'e' matches 4 tasks; need exactly 1",
    )

    before = (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes())
    with pytest.raises(SystemExit) as exc_info:
        cli.main(["set", new_id, "--status", "finished"])
    assert exc_info.value.code == 2
    assert "invalid choice: 'finished'" in capsys.readouterr().err
    assert (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes()) == before


def test_next_id_ignores_log_drift_and_mutations_replace_it(cli):
    expected = cli.next_id()
    cli.REQ_LOG.write_text("| REQ-9999 | stale |\n", encoding="utf-8")
    assert cli.next_id() == expected

    assert cli.add("T", "R", expected) == expected
    assert cli.REQ_LOG.read_text(encoding="utf-8") == cli.render_log(cli._load())

    cli.REQ_LOG.write_text("stale again\n", encoding="utf-8")
    cli.set_fields(expected, adr="ADR-0023")
    assert cli.REQ_LOG.read_text(encoding="utf-8") == cli.render_log(cli._load())


def test_render_is_deterministic_and_repository_log_is_current(cli, capsys):
    data = cli._load()
    first = cli.render_log(data)
    assert cli.render_log(data) == first
    assert first.startswith("<!-- Generated by scripts/backlog.py; read-only. -->\n")
    assert cli.REQ_LOG.read_text(encoding="utf-8") == first

    before = cli.REQ_LOG.read_bytes()
    assert cli.main(["sync"]) == 0
    assert capsys.readouterr().out == "ok\n"
    assert cli.REQ_LOG.read_bytes() == before


def test_sync_writes_full_log_and_check_never_writes(cli, capsys):
    cli.REQ_LOG.write_text("stale\n", encoding="utf-8")
    assert cli.main(["sync"]) == 0
    assert capsys.readouterr().out == "ok\n"
    assert cli.REQ_LOG.read_text(encoding="utf-8") == cli.render_log(cli._load())

    current = cli.REQ_LOG.read_bytes()
    assert cli.main(["sync", "--check"]) == 0
    assert capsys.readouterr().out == "ok\n"
    assert cli.REQ_LOG.read_bytes() == current

    cli.REQ_LOG.write_text("stale\n", encoding="utf-8")
    stale = cli.REQ_LOG.read_bytes()
    assert cli.main(["sync", "--check"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "error: requirements LOG is out of sync\n"
    assert cli.REQ_LOG.read_bytes() == stale


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("restatement", ""),
        ("restatement", "two\nlines"),
        ("restatement", "ambiguous | cell"),
        ("created_at", "2026-01-01\nextra"),
        ("adr_id", "ADR-0001|ADR-0002"),
    ],
)
def test_render_rejects_empty_or_ambiguous_cells_without_writing(cli, field, value):
    data = cli._load()
    data["items"][0][field] = value
    cli.BACKLOG.write_text(json.dumps(data), encoding="utf-8")
    cli.REQ_LOG.write_text("sentinel\n", encoding="utf-8")

    with pytest.raises(cli.BacklogError):
        cli.sync_log()
    assert cli.REQ_LOG.read_text(encoding="utf-8") == "sentinel\n"


def test_render_rejects_missing_restatement_and_duplicate_id(cli):
    missing = cli._load()
    missing["items"][0].pop("restatement")
    with pytest.raises(cli.BacklogError):
        cli.render_log(missing)

    duplicate = cli._load()
    duplicate["items"].append(deepcopy(duplicate["items"][0]))
    with pytest.raises(cli.BacklogError):
        cli.render_log(duplicate)


@pytest.mark.parametrize("separator", ["\r", "\r\n", "\u2028", "\u2029", "\v", "\f"])
def test_add_normalizes_cr_and_alternate_line_separators(cli, separator):
    cli.REQ_LOG.write_text("stale\n", encoding="utf-8")
    req_id = cli.add("Separator title", f"The app MUST one.{separator}Then MUST two.", "REQ-9999")

    item = cli._item(cli._load(), req_id)
    assert item["restatement"] == "The app MUST one. Then MUST two."
    assert cli.REQ_LOG.read_text(encoding="utf-8") == cli.render_log(cli._load())


@pytest.mark.parametrize("bad_json", ["{", "[]", "null", '{"items":"not-a-list"}'])
def test_malformed_or_top_level_invalid_json_is_backlog_error(cli, bad_json):
    cli.BACKLOG.write_text(bad_json, encoding="utf-8")
    with pytest.raises(cli.BacklogError):
        cli._load()


def test_invalid_add_and_set_preserve_both_aggregate_files(cli):
    before = (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes())

    with pytest.raises(cli.BacklogError):
        cli.add("Invalid", "")

    assert (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes()) == before

    req_id = cli.next_id()
    valid_id = cli.add("Valid", "Valid restatement", req_id)
    cap_before = (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes())

    with pytest.raises(cli.BacklogError):
        cli.set_fields(valid_id, adr="ADR-0001|ADR-0002")

    assert (cli.BACKLOG.read_bytes(), cli.REQ_LOG.read_bytes()) == cap_before
