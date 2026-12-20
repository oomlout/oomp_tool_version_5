"""Select helpers from the project's source definitions, even before a build."""
from pathlib import Path

from part_details import build_part_id, load_definitions

ROOT = Path(__file__).resolve().parents[1]


def catalogue():
    records = {build_part_id(part): part for part in load_definitions(ROOT)}
    return [dict(part, id=part_id) for part_id, part in records.items()]


def lookup(part_id):
    for part in catalogue():
        if part["id"] == part_id:
            return part
    raise ValueError(f"Unknown part {part_id}")
