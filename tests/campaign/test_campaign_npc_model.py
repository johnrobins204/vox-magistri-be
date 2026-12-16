import pytest
from pydantic import ValidationError

from app.models import (
    Campaign as RootCampaign,
)
from app.models import (
    CampaignAssetRef as RootCampaignAssetRef,
)
from app.models import (
    CampaignNpc as RootCampaignNpc,
)
from app.models import (
    CampaignNpcStatus as RootCampaignNpcStatus,
)
from app.models import (
    CampaignState as RootCampaignState,
)
from app.models.campaign import (
    Campaign,
    CampaignAssetRef,
    CampaignNpc,
    CampaignNpcStatus,
    CampaignState,
)
from app.type_defs import EntityKind


def test_campaign_npc_defaults_are_bounded_typed_and_independent():
    first = CampaignNpc(source_npc_id="npc-aldren")
    second = CampaignNpc(source_npc_id="npc-brin")

    assert 1 <= len(first.id) <= 64
    assert first.id != second.id
    assert first.status is CampaignNpcStatus.UNINTRODUCED
    assert first.known_by_party == []
    assert first.relationships == []
    assert first.secrets == []
    assert first.known_by_party is not second.known_by_party
    assert first.relationships is not second.relationships
    assert first.secrets is not second.secrets
    assert not {
        "name",
        "aliases",
        "description",
        "notes",
        "mechanics",
        "stats",
        "npc_profile",
    } & set(CampaignNpc.model_fields)


@pytest.mark.parametrize("status", list(CampaignNpcStatus))
def test_campaign_npc_accepts_every_defined_status(status: CampaignNpcStatus):
    npc = CampaignNpc(source_npc_id="npc-aldren", status=status)
    assert npc.status is status


@pytest.mark.parametrize("status", ["", "   ", "friendly", "UNKNOWN"])
def test_campaign_npc_rejects_invalid_status_on_construction_and_assignment(
    status: str,
):
    with pytest.raises(ValidationError):
        CampaignNpc(source_npc_id="npc-aldren", status=status)

    npc = CampaignNpc(source_npc_id="npc-aldren")
    with pytest.raises(ValidationError):
        npc.status = status


def test_campaign_npc_and_asset_ref_round_trip_without_embedded_source_data():
    npc = CampaignNpc(
        source_npc_id="npc-aldren",
        status=CampaignNpcStatus.ACTIVE,
        role_in_campaign="Harbor master",
        disposition=-1,
        known_by_party=["character-kaelen"],
        relationships=[
            CampaignAssetRef(kind=EntityKind.PLACE, id="place-blackwater"),
            CampaignAssetRef(kind=EntityKind.FACTION, id="faction-gilded-hand"),
        ],
        secrets=["Owes a favor to the duke."],
        campaign_notes="Introduced at the quay.",
        player_notes="Suspicious.",
    )

    restored = CampaignNpc.model_validate_json(npc.model_dump_json())

    assert restored == npc
    assert restored.status is CampaignNpcStatus.ACTIVE
    assert all(isinstance(ref, CampaignAssetRef) for ref in restored.relationships)
    assert all(
        restored.relationships[index].kind is ref.kind
        for index, ref in enumerate(npc.relationships)
    )
    assert "display_name" not in restored.model_dump()


@pytest.mark.parametrize("field", ["source_npc_id", "asset_id"])
@pytest.mark.parametrize("value", ["", "   ", "x" * 65])
def test_campaign_npc_source_and_asset_ids_are_bounded(field: str, value: str):
    if field == "source_npc_id":
        with pytest.raises(ValidationError):
            CampaignNpc(source_npc_id=value)
    else:
        with pytest.raises(ValidationError):
            CampaignAssetRef(kind=EntityKind.NPC, id=value)


def test_campaign_npc_strips_valid_source_and_asset_ids():
    npc = CampaignNpc(source_npc_id="  npc-aldren  ")
    reference = CampaignAssetRef(kind=EntityKind.PLACE, id="  place-blackwater  ")

    assert npc.source_npc_id == "npc-aldren"
    assert reference.id == "place-blackwater"


def test_campaign_npc_rejects_duplicate_party_knowledge_and_relationships():
    with pytest.raises(ValidationError, match="known_by_party"):
        CampaignNpc(
            source_npc_id="npc-aldren",
            known_by_party=["character-kaelen", " character-kaelen "],
        )

    with pytest.raises(ValidationError, match="relationships"):
        CampaignNpc(
            source_npc_id="npc-aldren",
            relationships=[
                {"kind": "place", "id": "place-blackwater"},
                {"kind": "place", "id": " place-blackwater "},
            ],
        )

    with pytest.raises(ValidationError, match="relationships"):
        CampaignNpc(
            source_npc_id="npc-aldren",
            relationships=[{"kind": "npc", "id": "npc-aldren"}],
        )


def test_campaign_npc_collection_validators_reject_only_local_association_duplicates():
    campaign = Campaign()
    duplicate_id = CampaignNpc(id="campaign-npc-one", source_npc_id="npc-aldren")
    duplicate_source = CampaignNpc(id="campaign-npc-two", source_npc_id="npc-aldren")

    with pytest.raises(ValidationError, match="npc ids"):
        Campaign(npcs=[duplicate_id, duplicate_id.model_copy()])
    with pytest.raises(ValidationError, match="source_npc_id"):
        Campaign(npcs=[duplicate_id, duplicate_source])
    with pytest.raises(ValidationError, match="npc ids"):
        campaign.npcs = [duplicate_id, duplicate_id.model_copy()]
    with pytest.raises(ValidationError, match="source_npc_id"):
        campaign.npcs = [duplicate_id, duplicate_source]

    campaign.npcs = [
        CampaignNpc(source_npc_id="npc-aldren"),
        CampaignNpc(source_npc_id="npc-brin"),
    ]
    assert len(campaign.npcs) == 2
    assert Campaign().npcs is not Campaign().npcs


def test_campaign_validates_party_knowledge_and_preserves_independent_relationships():
    npc_one = CampaignNpc(
        source_npc_id="npc-aldren",
        known_by_party=["character-kaelen"],
        relationships=[{"kind": "place", "id": "place-blackwater"}],
    )
    npc_two = CampaignNpc(
        source_npc_id="npc-brin",
        relationships=[{"kind": "place", "id": "place-blackwater"}],
    )

    with pytest.raises(ValidationError, match="known_by_party"):
        Campaign(npcs=[npc_one])

    campaign = Campaign(
        party={"members": [{"character_id": "character-kaelen"}]},
        npcs=[npc_one, npc_two],
    )
    assert campaign.npcs == [npc_one, npc_two]

    with pytest.raises(ValidationError, match="known_by_party"):
        campaign.party = {"members": []}


def test_campaign_models_have_one_canonical_export_path():
    assert RootCampaign is Campaign
    assert RootCampaignState is CampaignState
    assert RootCampaignNpc is CampaignNpc
    assert RootCampaignNpcStatus is CampaignNpcStatus
    assert RootCampaignAssetRef is CampaignAssetRef
