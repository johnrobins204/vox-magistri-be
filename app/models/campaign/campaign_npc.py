from enum import StrEnum
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.models.base import MutableDomainModel, new_domain_id
from app.type_defs import EntityKind


class CampaignNpcStatus(StrEnum):
    UNINTRODUCED = "unintroduced"
    ACTIVE = "active"
    MISSING = "missing"
    TRANSFORMED = "transformed"
    DEAD = "dead"
    RETIRED = "retired"


class CampaignAssetRef(BaseModel):
    model_config = ConfigDict(
        validate_assignment=True,
        extra="forbid",
        str_strip_whitespace=True,
        use_enum_values=False,
    )

    kind: EntityKind
    id: str = Field(min_length=1, max_length=64)


class CampaignNpc(MutableDomainModel):
    id: str = Field(
        default_factory=lambda: new_domain_id("campnpc"),
        min_length=1,
        max_length=64,
    )
    source_npc_id: str = Field(min_length=1, max_length=64)
    status: CampaignNpcStatus = CampaignNpcStatus.UNINTRODUCED

    role_in_campaign: str = Field(default="", max_length=240)
    disposition: int = Field(default=0, ge=-2, le=2)

    known_by_party: list[str] = Field(default_factory=list)
    relationships: list[CampaignAssetRef] = Field(default_factory=list)
    secrets: list[str] = Field(default_factory=list)

    campaign_notes: str = Field(default="", max_length=4000)
    player_notes: str = Field(default="", max_length=4000)

    @model_validator(mode="after")
    def _validate_campaign_references(self) -> Self:
        if len(self.known_by_party) != len(set(self.known_by_party)):
            raise ValueError("known_by_party must contain unique character ids")

        relationship_keys = [(ref.kind, ref.id) for ref in self.relationships]
        if len(relationship_keys) != len(set(relationship_keys)):
            raise ValueError("relationships must contain unique (kind, id) references")
        if any(
            ref.kind is EntityKind.NPC and ref.id == self.source_npc_id
            for ref in self.relationships
        ):
            raise ValueError("relationships cannot refer to the NPC's own source_npc_id")
        return self
