"""Repository configuration for complete, build-time Open5e ingestion."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_DIR = ROOT / "dnd_data"
REFERENCE_DIR = ROOT / "app" / "reference"
OGL_LICENSE_SOURCE = ROOT / "scripts" / "licenses" / "OGL-1.0a.txt"

DATASETS = (
    "armor",
    "backgrounds",
    "classes",
    "conditions",
    "creatures",
    "feats",
    "magicitems",
    "rules",
    "sections",
    "species",
    "spells",
    "weapons",
)

DOCUMENTS_FILE = "_documents.json"
SOURCE_MANIFEST_FILE = "_manifest.json"
CATALOG_MANIFEST_FILE = "_catalog-manifest.json"
REJECTIONS_FILE = "_rejections.json"
RECONCILIATION_FILE = "_reconciliation.json"
ATTRIBUTION_FILE = "ATTRIBUTION.md"
OGL_COPY_FILE = "LICENSE-OGL.txt"

SRD_2014 = "srd-2014"
SRD_2024 = "srd-2024"
EDITION_BY_DOCUMENT = {SRD_2014: "5e", SRD_2024: "5.5e"}
