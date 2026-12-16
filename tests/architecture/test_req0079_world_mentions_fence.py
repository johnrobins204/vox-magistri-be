"""Bounded adversarial characterization for world-mention run scanning (REQ-0079)."""

import multiprocessing
from queue import Empty

import pytest

from app.intelligence.world_mentions import _runs

HARD_DEADLINE_SECONDS = 5.0
CLEANUP_JOIN_SECONDS = 1.0


def _scan_runs(text, result_queue):
    result_queue.put(_runs(text))


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        pytest.param(
            "lower words Alpha",
            [[("Alpha", 12, 17, "cap")]],
            id="mutant-10-leading-lowercase-loop",
        ),
        pytest.param(
            "lower words Alpha Beta",
            [[("Alpha", 12, 17, "cap"), ("Beta", 18, 22, "cap")]],
            id="mutant-11-leading-lowercase-regression",
        ),
        pytest.param(
            "Alpha Beta",
            [[("Alpha", 0, 5, "cap"), ("Beta", 6, 10, "cap")]],
            id="mutant-16-run-start",
        ),
        pytest.param(
            "Alpha of the Beta",
            [
                [
                    ("Alpha", 0, 5, "cap"),
                    ("of", 6, 8, "conn"),
                    ("the", 9, 12, "conn"),
                    ("Beta", 13, 17, "cap"),
                ]
            ],
            id="mutant-33-connector-advance",
        ),
        pytest.param(
            "Alpha of Beta of Gamma",
            [
                [
                    ("Alpha", 0, 5, "cap"),
                    ("of", 6, 8, "conn"),
                    ("Beta", 9, 13, "cap"),
                    ("of", 14, 16, "conn"),
                    ("Gamma", 17, 22, "cap"),
                ]
            ],
            id="mutant-34-repeated-connectors",
        ),
        pytest.param(
            "Alpha Beta, Delta of Epsilon  Zeta lowercase Eta",
            [
                [("Alpha", 0, 5, "cap"), ("Beta", 6, 10, "cap")],
                [
                    ("Delta", 12, 17, "cap"),
                    ("of", 18, 20, "conn"),
                    ("Epsilon", 21, 28, "cap"),
                ],
                [("Zeta", 30, 34, "cap")],
                [("Eta", 45, 48, "cap")],
            ],
            id="mutant-53-maximal-run-prefixes-and-separators",
        ),
    ],
)
def test_runs_adversarial_inputs_are_exact_and_bounded(text, expected):
    context = multiprocessing.get_context("spawn")
    result_queue = context.Queue()
    child = context.Process(target=_scan_runs, args=(text, result_queue))
    child.start()
    child.join(HARD_DEADLINE_SECONDS)

    try:
        if child.is_alive():
            child.terminate()
            child.join(CLEANUP_JOIN_SECONDS)
            assert not child.is_alive(), "terminated _runs child still alive after cleanup join"
            pytest.fail(f"_runs exceeded the {HARD_DEADLINE_SECONDS}-second fence for {text!r}")

        assert child.exitcode == 0, f"_runs child exited with {child.exitcode} for {text!r}"
        try:
            actual = result_queue.get(timeout=CLEANUP_JOIN_SECONDS)
        except Empty:
            pytest.fail(f"_runs child exited without returning a result for {text!r}")
        assert actual == expected
    finally:
        if child.is_alive():
            child.terminate()
            child.join()
        result_queue.close()
        result_queue.join_thread()
