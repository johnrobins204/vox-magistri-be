from __future__ import annotations

from typing import Any

from app.services.tool_service import ToolService


class RecordingRng:
    def __init__(self, selection: dict[str, Any]) -> None:
        self.selection = selection
        self.candidates: list[dict[str, Any]] | None = None

    def choice(self, candidates: list[dict[str, Any]]) -> dict[str, Any]:
        self.candidates = candidates
        return self.selection


def test_tool_service_discovers_and_invokes_encounter_with_server_catalog() -> None:
    server_goblin = {
        "id": "server-goblin",
        "name": "Server Goblin",
        "cr": "1/2",
        "regions": ["forest"],
        "edition": "5e",
    }
    rng = RecordingRng(server_goblin)
    service = ToolService(
        default_context={"reference": {"creatures": [server_goblin]}, "rng": rng},
        discover_on_init=True,
    )

    assert service.list_tools()["encounter"] == "app.intelligence.tools.encounter"

    result = service.invoke(
        "encounter",
        "level=1 region=forest edition=2014",
        client_context={"reference": {"creatures": []}},
    )

    assert rng.candidates == [server_goblin]
    assert result == {
        "text": (
            "Random Encounter\n\n"
            "Monster: Server Goblin\n"
            "CR: 0.5\n"
            "Region Filter: forest\n"
            "Edition Filter: 2014"
        ),
        "meta": {
            "tool": "encounter",
            "monster_id": "server-goblin",
            "monster_name": "Server Goblin",
            "cr": 0.5,
            "region": "forest",
            "edition": "2014",
            "candidate_count": 1,
            "selection_method": "random_filtered",
        },
    }
