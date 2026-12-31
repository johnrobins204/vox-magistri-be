"""Voice shapes only: the choices and the carrier. Imports nothing from the app."""

import re
from enum import StrEnum

from pydantic.dataclasses import dataclass


class VoicePreset(StrEnum):
    COMPENDIUM_SUPPLEMENT = "compendium_supplement"
    DM_VOICE = "dm_voice"
    DM_ANALYSIS = "dm_analysis"
    TURN_INTERVIEWER = "turn_interviewer"
    PLAYER_VOICE = "player_voice"
    PLAYER_JOURNAL = "player_journal"
    CRYPT_NARRATOR = "crypt_narrator"
    STRANGE_HAPPENINGS = "strange_happenings"
    PULP_BRAWL = "pulp_brawl"
    EPIC_BATTLE = "epic_battle"
    WARM_INNKEEPER = "warm_innkeeper"
    SHADY_INFORMANT = "shady_informant"
    TAVERN_RUMORS = "tavern_rumors"
    ROYAL_SAGE = "royal_sage"
    OLD_LEGENDS = "old_legends"
    TOWN_CRIER = "town_crier"
    QUEST_BOARD = "quest_board"
    CURIO_DEALER = "curio_dealer"
    SEALED_LETTER = "sealed_letter"
    BARDS_RECAP = "bards_recap"
    NEW_PLAYER_HELP = "new_player_help"
    DM_CHEAT_SHEET = "dm_cheat_sheet"
    STORYBOOK_BESTIARY = "storybook_bestiary"
    GRIM_BESTIARY = "grim_bestiary"


class VoiceRole(StrEnum):
    FIELD_GUIDE = "field_guide"
    DM_NARRATION = "dm_narration"
    DM_NOTES = "dm_notes"
    DM_INTERVIEWER = "dm_interviewer"
    PLAYER_CHARACTER = "player_character"
    JOURNAL_KEEPER = "journal_keeper"
    COMBAT_NARRATOR = "combat_narrator"
    NPC = "npc"
    RUMORMONGER = "rumormonger"
    LOREMASTER = "loremaster"
    HERALD = "herald"
    QUEST_POSTER = "quest_poster"
    MERCHANT = "merchant"
    LETTER_WRITER = "letter_writer"
    RECAPPER = "recapper"
    RULES_TUTOR = "rules_tutor"


class VoiceStyle(StrEnum):
    GROUNDED = "grounded"
    PLAIN = "plain"
    STORYBOOK = "storybook"
    GRIM = "grim"
    HEROIC = "heroic"
    PULP = "pulp"
    COZY = "cozy"
    GOTHIC = "gothic"
    NOIR = "noir"
    WRY = "wry"
    SCHOLARLY = "scholarly"
    BARDIC = "bardic"
    MYTHIC = "mythic"
    UNCANNY = "uncanny"
    FOLKSY = "folksy"


class VoiceFormat(StrEnum):
    COMPENDIUM_ENTRY = "compendium_entry"
    TABLE_REPLY = "table_reply"
    RULING = "ruling"
    JOURNAL_ENTRY = "journal_entry"
    BEAT = "beat"
    SPEECH = "speech"
    RUMOR_LIST = "rumor_list"
    PROCLAMATION = "proclamation"
    NOTICE = "notice"
    ITEM_CARD = "item_card"
    ANSWER = "answer"
    LETTER = "letter"
    RECAP = "recap"
    QUICK_REFERENCE = "quick_reference"


@dataclass(frozen=True)
class VoiceParams:
    """The one voice carrier: app settings plus what the library says."""

    tone: str
    dm_persona: str
    verbosity: str
    sensory_focus: str
    consequence_level: str
    voice_prompt: str = ""
    role: VoiceRole | None = None
    style: VoiceStyle | None = None
    fmt: VoiceFormat | None = None
    forbidden: tuple[str, ...] = ()

    def audit(self, text: str) -> list[str]:
        """Return every phrase in text that breaks this voice."""
        return [m.group(0) for p in self.forbidden for m in re.finditer(p, text)]
