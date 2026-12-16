from datetime import datetime
from uuid import UUID

from app.models import Campaign as RootCampaign
from app.models import CampaignState as RootCampaignState
from app.models.campaign import Campaign, CampaignState
from app.models.party import Party


def test_campaign_defaults_are_typed_bounded_and_independent():
    first = Campaign()
    second = Campaign()

    assert UUID(first.id)
    assert len(first.id) <= 64
    assert 1 <= len(first.name) <= 120
    assert isinstance(first.party, Party)
    assert isinstance(first.state, CampaignState)
    assert isinstance(first.updated_at, datetime)
    assert isinstance(first.party.updated_at, datetime)
    assert isinstance(first.state.updated_at, datetime)
    assert first.party is not second.party
    assert first.state is not second.state
    assert first.state.extensions is not second.state.extensions

    first.name = "  The Ember Road  "
    first.party = Party(name="The Lanterns")
    first.state.extensions = {"active": True}
    assert first.name == "The Ember Road"
    assert first.party.name == "The Lanterns"
    assert first.state.extensions == {"active": True}


def test_campaign_json_round_trip_preserves_aggregate_values():
    campaign = Campaign(
        id="campaign-the-ember-road",
        name="The Ember Road",
        party={
            "id": "party-the-lanterns",
            "name": "The Lanterns",
            "notes": "Keep the road lit.",
            "members": [
                {
                    "character_id": "character-kaelen",
                    "character_revision": 3,
                    "character_snapshot": {"name": "Kaelen", "level": 5},
                }
            ],
            "marching_order": ["character-kaelen"],
        },
        state={
            "extensions": {
                "calendar": {
                    "day": 27,
                    "season": "highsun",
                    "weather": ["hot", "dry"],
                    "paused": False,
                }
            }
        },
    )

    payload = campaign.model_dump(mode="json")
    restored = Campaign.model_validate(payload)

    assert restored.id == campaign.id
    assert restored.name == campaign.name
    assert isinstance(restored.party, Party)
    assert isinstance(restored.state, CampaignState)
    assert restored.party.model_dump() == campaign.party.model_dump()
    assert restored.state.extensions == campaign.state.extensions
    assert payload["party"]["id"] == "party-the-lanterns"
    assert payload["state"]["extensions"]["calendar"]["day"] == 27


def test_campaign_models_have_one_canonical_export_path():
    assert RootCampaign is Campaign
    assert RootCampaignState is CampaignState
