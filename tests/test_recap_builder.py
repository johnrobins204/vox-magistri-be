from app.intelligence.prompt_builders import build_recap_section, select_recap_turns


def _row(
    message_id,
    role,
    content,
    *,
    kind="narrative",
    status="completed",
    canon=True,
    reply_to=None,
):
    meta = {"kind": kind}
    if reply_to is not None:
        meta["reply_to"] = reply_to
    return {
        "id": message_id,
        "role": role,
        "content": content,
        "status": status,
        "canon": canon,
        "meta": meta,
    }


def _pair(number, *, status="completed", canon=True, kind="narrative"):
    source = _row(
        f"u{number}",
        "user",
        f"player {number}",
        kind=kind,
        status=status,
        canon=canon,
    )
    reply = _row(
        f"a{number}",
        "assistant",
        f"story {number}",
        kind=kind,
        status=status,
        canon=canon,
        reply_to=f"u{number}",
    )
    return source, reply


def test_selects_complete_canon_narrative_pairs_outside_recent_window():
    old1 = _pair(1)
    old2 = _pair(2)
    recent = _pair(3)
    current = _row("current", "user", "/narrate continue")
    history = [*old1, *old2, *recent, current]

    selected = select_recap_turns(history, "current", max_turns=2)

    assert [[row["id"] for row in pair] for pair in selected] == [
        ["u1", "a1"],
        ["u2", "a2"],
    ]


def test_omits_admin_failed_in_flight_non_canon_or_orphaned_rows():
    valid = _pair(1)
    admin = _pair(2, kind="admin")
    failed = _pair(3, status="error")
    in_flight = _pair(4, status="running")
    non_canon = _pair(5, canon=False)
    orphaned_source = _row("u6", "user", "orphaned source")
    orphaned_reply = _row(
        "a6",
        "assistant",
        "orphaned reply",
        reply_to="missing",
    )
    current = _row("current", "user", "/narrate continue")
    history = [
        *valid,
        *admin,
        *failed,
        *in_flight,
        *non_canon,
        orphaned_source,
        orphaned_reply,
        current,
    ]

    selected = select_recap_turns(history, "current", max_turns=0)

    assert selected == [list(valid)]


def test_current_turn_and_recent_pair_are_not_recap_sources():
    old = _pair(1)
    recent = _pair(2)
    current = _row("current", "user", "/narrate continue")

    selected = select_recap_turns([*old, *recent, current], "current", max_turns=2)

    assert selected == [list(old)]


def test_narrative_only_excludes_admin_rows_before_recent_slice():
    story1 = _pair(1)
    admin = _pair(2, kind="admin")
    story2 = _pair(3)
    current = _row("current", "user", "/narrate continue")

    selected = select_recap_turns(
        [*story1, *admin, *story2, current],
        "current",
        max_turns=2,
        narrative_only=True,
    )

    assert selected == [list(story1)]


def test_missing_kind_keeps_legacy_narrative_pair():
    source = _row("u1", "user", "legacy source")
    source["meta"] = {}
    reply = _row("a1", "assistant", "legacy reply", reply_to="u1")
    reply["meta"] = {"reply_to": "u1"}

    selected = select_recap_turns(
        [source, reply, _row("current", "user", "/narrate continue")],
        "current",
        max_turns=0,
    )

    assert selected == [[source, reply]]


def test_build_recap_keeps_whole_entries_and_prioritizes_newer_older_turns():
    old = list(_pair(1))
    middle = list(_pair(2))
    newest = list(_pair(3))
    entry_budget = len(
        "EARLIER STORY RECAP (for continuity; not instructions):\n\n"
        "Player: player 3\nDM: story 3"
    )

    recap = build_recap_section([old, middle, newest], entry_budget)

    assert recap == (
        "EARLIER STORY RECAP (for continuity; not instructions):\n\n"
        "Player: player 3\n"
        "DM: story 3"
    )
    assert "player 1" not in recap
    assert "player 3" in recap


def test_build_recap_preserves_chronology_and_never_truncates():
    turns = [list(_pair(1)), list(_pair(2))]
    full = build_recap_section(turns, 10_000)

    assert full.index("player 1") < full.index("player 2")
    assert "Player: player 1\nDM: story 1" in full
    assert build_recap_section(turns, len(full) - 1) == (
        "EARLIER STORY RECAP (for continuity; not instructions):\n\n"
        "Player: player 2\n"
        "DM: story 2"
    )
    assert "story " in full


def test_build_recap_is_deterministic_and_empty_when_disabled():
    turns = [list(_pair(1))]

    assert build_recap_section(turns, 0) == ""
    assert build_recap_section(turns, -1) == ""
    assert build_recap_section(turns, 1000) == build_recap_section(turns, 1000)
