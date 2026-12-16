from __future__ import annotations

from app.reference.creatures import Creature
from app.services.tool_service import ToolService
from tests.fixtures.creature_fixtures import make_creature


class RecordingRng:
    def __init__(self, selection: Creature) -> None:
        self.selection = selection
        self.candidates: list[Creature] | None = None

    def choice(self, candidates: list[Creature]) -> Creature:
        self.candidates = candidates
        return self.selection


def test_tool_service_discovers_and_invokes_encounter_with_server_catalog() -> None:
    server_goblin = make_creature(
        "Server Goblin",
        edition="5e",
        cr=0.5,
        traits=[{"name": "Habitat", "desc": "A forest creature."}],
    )
    client_goblin = make_creature("Client Goblin", edition="5e", cr=0.5)
    rng = RecordingRng(server_goblin)
    service = ToolService(
        default_context={"reference": {"creatures": [server_goblin]}, "rng": rng},
        discover_on_init=True,
    )

    assert service.list_tools()["encounter"] == "app.intelligence.tools.encounter"

    result = service.invoke(
        "encounter",
        "level=1 region=forest edition=2014",
        client_context={"reference": {"creatures": [client_goblin]}},
    )

    assert rng.candidates == [server_goblin]
    assert result["meta"]["monster_id"] == server_goblin.id
    assert result["meta"]["monster_name"] == "Server Goblin"
    assert result["meta"]["candidate_count"] == 1
