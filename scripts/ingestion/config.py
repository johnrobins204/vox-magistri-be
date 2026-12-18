"""Repository configuration for build-time Open5e ingestion."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_DIR = ROOT / "dnd_data"
REFERENCE_DIR = ROOT / "app" / "reference"
OVERLAY_DIR = ROOT / "scripts" / "overlays"
OGL_LICENSE_SOURCE = ROOT / "scripts" / "licenses" / "OGL-1.0a.txt"
DOCUMENTS_FILE = "_documents.json"
ATTRIBUTION_FILE = "ATTRIBUTION.md"
OGL_COPY_FILE = "LICENSE-OGL.txt"

MAX_BYTES = 2_000_000
MAX_ENTRIES = 2_000

SRD_2014 = "srd-2014"
SRD_2024 = "srd-2024"
EDITION_BY_DOCUMENT = {SRD_2014: "5e", SRD_2024: "5.5e"}
DEFAULT_DOCUMENTS = [SRD_2014, SRD_2024]

DOCUMENT_ALLOWLIST: dict[str, list[str]] = {
    "armor": DEFAULT_DOCUMENTS,
    "backgrounds": [
        "a5e-ag",
        "a5e-ddg",
        "a5e-gpg",
        "open5e",
        SRD_2014,
        SRD_2024,
        "tdcs",
        "toh",
    ],
    "classes": [SRD_2024],
    "conditions": ["core"],
    "creatures": DEFAULT_DOCUMENTS,
    "feats": DEFAULT_DOCUMENTS,
    "magicitems": DEFAULT_DOCUMENTS,
    "rules": DEFAULT_DOCUMENTS,
    "sections": ["wotc-srd"],
    "spells": DEFAULT_DOCUMENTS,
    "weapons": DEFAULT_DOCUMENTS,
}
PROJECTION: dict[str, tuple[str, ...]] = {
    "creatures": (
        "id",
        "name",
        "edition",
        "source",
        "publisher",
        "third_party",
        "source_key",
        "size",
        "type",
        "alignment",
        "armor_class",
        "armor_detail",
        "hit_points",
        "hit_dice",
        "speed",
        "ability_scores",
        "saving_throws",
        "skill_bonuses",
        "damage_vulnerabilities",
        "damage_resistances",
        "damage_immunities",
        "condition_immunities",
        "passive_perception",
        "senses",
        "languages",
        "cr",
        "experience_points",
        "traits",
        "actions",
        "bonus_actions",
        "reactions",
        "legendary_actions",
    ),
}
CONSUMERS: dict[str, str] = {
    "armor": "GET /api/v1/reference/armor",
    "backgrounds": "GET /api/v1/reference/backgrounds",
    "classes": "GET /api/v1/reference/classes",
    "conditions": "GET /api/v1/reference/conditions",
    "creatures": "GET /api/v1/reference/creatures",
    "feats": "GET /api/v1/reference/feats",
    "magicitems": "GET /api/v1/reference/magicitems",
    "rules": "GET /api/v1/reference/rules",
    "sections": "GET /api/v1/reference/sections",
    "spells": "GET /api/v1/reference/spells",
    "weapons": "GET /api/v1/reference/weapons",
}
