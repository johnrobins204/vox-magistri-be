from __future__ import annotations

from typing import Self
from uuid import uuid4

from pydantic import Field, JsonValue, model_validator

from app.models.base import MutableDomainModel
from app.models.campaign.campaign_npc import CampaignNpc
from app.models.party import Party


class CampaignState(MutableDomainModel):
    extensions: dict[str, JsonValue] = Field(default_factory=dict)


class Campaign(MutableDomainModel):
    id: str = Field(default_factory=lambda: str(uuid4()), min_length=1, max_length=64)
    name: str = Field(default="New Campaign", min_length=1, max_length=120)
    party: Party = Field(default_factory=Party)
    state: CampaignState = Field(default_factory=CampaignState)
    npcs: list[CampaignNpc] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate_campaign_npcs(self) -> Self:
        npc_ids = [npc.id for npc in self.npcs]
        if len(npc_ids) != len(set(npc_ids)):
            raise ValueError("campaign npc ids must be unique")

        source_ids = [npc.source_npc_id for npc in self.npcs]
        if len(source_ids) != len(set(source_ids)):
            raise ValueError("campaign source_npc_id associations must be unique")

        party_ids = set(self.party.member_ids)
        unknown_party_ids = {
            member_id
            for npc in self.npcs
            for member_id in npc.known_by_party
            if member_id not in party_ids
        }
        if unknown_party_ids:
            raise ValueError("Campaign NPC known_by_party values must identify party members")
        return self
