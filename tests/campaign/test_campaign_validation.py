from typing import get_args

import pytest
from pydantic import ValidationError

from app.models import Campaign, CampaignState, Party, Treasure


def test_campaign_owns_membership_only_through_party():
    campaign = Campaign(name="The Ember Road")

    campaign.party.add_member(
        "character-kaelen",
        character_revision=3,
        character_snapshot={"name": "Kaelen", "level": 5},
    )

    payload = campaign.model_dump(mode="json")
    assert campaign.party.member_ids == ["character-kaelen"]
    assert campaign.party.marching_order == ["character-kaelen"]
    assert campaign.party.members[0].character_revision == 3
    assert campaign.party.members[0].character_snapshot["level"] == 5
    assert isinstance(campaign.party.treasure, Treasure)
    assert payload["party"]["members"] == [campaign.party.members[0].model_dump(mode="json")]
    assert payload["party"]["marching_order"] == ["character-kaelen"]
    assert payload["party"]["treasure"] == campaign.party.treasure.model_dump(mode="json")
    assert not {
        "members",
        "member_ids",
        "marching_order",
        "treasure",
        "character",
        "characters",
        "character_revision",
        "character_snapshot",
    } & set(Campaign.model_fields)


@pytest.mark.parametrize("field", ["id", "name"])
@pytest.mark.parametrize("value", ["", "   "])
def test_campaign_rejects_empty_identity_values(field: str, value: str):
    with pytest.raises(ValidationError):
        Campaign(**{field: value})

    campaign = Campaign()
    with pytest.raises(ValidationError):
        setattr(campaign, field, value)


@pytest.mark.parametrize(("field", "value"), [("id", "x" * 65), ("name", "x" * 121)])
def test_campaign_rejects_overlong_identity_values(field: str, value: str):
    with pytest.raises(ValidationError):
        Campaign(**{field: value})

    campaign = Campaign()
    with pytest.raises(ValidationError):
        setattr(campaign, field, value)


@pytest.mark.parametrize(
    "payload",
    [
        {"party": []},
        {"party": {"name": "   "}},
        {"party": {"members": [{"character_id": "   "}]}},
        {"state": []},
        {"state": {"extensions": []}},
    ],
)
def test_campaign_rejects_malformed_nested_values(payload: dict[str, object]):
    with pytest.raises(ValidationError):
        Campaign.model_validate(payload)


def test_campaign_validates_assignment_and_accepts_valid_boundaries():
    campaign = Campaign()

    campaign.id = "campaign-ember-road"
    campaign.name = "The Ember Road"
    campaign.party = {"name": "The Lanterns"}
    campaign.state = {"extensions": {"calendar": {"day": 27}}}

    assert campaign.id == "campaign-ember-road"
    assert campaign.name == "The Ember Road"
    assert isinstance(campaign.party, Party)
    assert campaign.party.name == "The Lanterns"
    assert isinstance(campaign.state, CampaignState)
    assert campaign.state.extensions == {"calendar": {"day": 27}}


@pytest.mark.parametrize("model", [Campaign, CampaignState])
def test_campaign_models_reject_unknown_fields(model: type[Campaign | CampaignState]):
    with pytest.raises(ValidationError):
        model.model_validate({"unknown": True})

    instance = model()
    unknown_field = "unknown"
    with pytest.raises(ValidationError):
        setattr(instance, unknown_field, True)


def test_campaign_state_extensions_accept_only_json_values():
    json_values = [
        None,
        True,
        4,
        2.5,
        "highsun",
        [1, "two", False, None],
        {"day": 27, "weather": ["hot", "dry"]},
    ]
    state = CampaignState(extensions={str(index): value for index, value in enumerate(json_values)})

    assert list(state.extensions.values()) == json_values

    for invalid in [object(), {1, 2}]:
        with pytest.raises(ValidationError):
            CampaignState(extensions={"invalid": invalid})
        with pytest.raises(ValidationError):
            state.extensions = {"invalid": invalid}


def test_campaign_annotations_are_canonical_nested_types_and_round_trip_extensions():
    assert Campaign.model_fields["party"].annotation is Party
    assert Campaign.model_fields["state"].annotation is CampaignState
    assert not {
        "member_ids",
        "character_id",
        "character_revision",
        "character_snapshot",
    } & set(Campaign.model_fields)
    assert get_args(Campaign.model_fields["party"].annotation) == ()
    assert get_args(Campaign.model_fields["state"].annotation) == ()

    campaign = Campaign.model_validate(
        {
            "name": "The Ember Road",
            "party": {"name": "The Lanterns"},
            "state": {
                "extensions": {
                    "calendar": {
                        "day": 27,
                        "season": "highsun",
                        "weather": ["hot", "dry"],
                        "paused": False,
                    },
                    "custom-array": [1, "two", {"enabled": True}],
                }
            },
        }
    )

    restored = Campaign.model_validate_json(campaign.model_dump_json())
    assert isinstance(restored.party, Party)
    assert isinstance(restored.state, CampaignState)
    assert restored.state.extensions == campaign.state.extensions
    assert restored.party.model_dump() == campaign.party.model_dump()
