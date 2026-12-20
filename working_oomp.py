"""Materialize populated tools and their original documents as canonical OOMP parts."""
from copy import deepcopy
from pathlib import Path

import oomp
from oomp_labels import alpha_codes

from working_tool_geometry import model_segments
from working_tool_declarations import definition_root
from helper._framework.validation import local
from tool_catalogue import ROOT, cli_options, read_yaml, records, write_file, write_yaml


def merge(**kwargs):
    result = deepcopy(kwargs.get("original", {}))
    updates = kwargs.get("updates", {})
    for key, value in updates.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = merge(original=result[key], updates=value)
        else:
            result[key] = deepcopy(value)
    return result


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    reference_root = Path(kwargs.get("reference_root", root / "source_file" / "tool_references"))
    definitions = definition_root(**kwargs) / "config/part_details"
    options = {
        **kwargs,
        "stage": "parts_source",
    }
    count = 0
    for source_path, source in records(**options):
        folder = root / "parts" / source_path.name
        manual_file = folder / "working_manual.yaml"
        manual = (read_yaml(manual_file) or {}) if manual_file.exists() else {}
        for field in manual:
            if field in ("id", "directory", "oomp_id", "key", "legacy_id", "classification",
                         "type", "size", "color", "description_main", "description_extra",
                         "manufacturer", "part_number") or field.startswith("taxonomy_"):
                raise ValueError(f"Edit identity field {field} in populate: {source_path.name}")
        part = merge(original=source, updates=manual)
        if "model_kind" in manual and "run_scad" not in manual.get("oobb_details", {}):
            part["oobb_details"]["run_scad"] = part["model_kind"] != "catalogue"
        model_fields = {"model_kind", "parameters", "holder_profile"}
        if model_fields.intersection(manual) and "segments" not in manual.get("oobb_details", {}):
            part["oobb_details"]["segments"] = model_segments(**part)
        result = oomp.add_part(**part, make_files=False)
        if result["id"] != source_path.name:
            raise ValueError(f"OOMP ID differs from source directory {source_path.name}")
        for field in ("id", "directory", "md5", "md5_6", "md5_6_alpha"):
            part[field] = result[field]
        part["md5_6_alpha_legacy"], part["md5_6_alpha"] = alpha_codes(part["md5"])
        documents = {}
        for evidence in part["sources"]:
            for field in ("file", "image"):
                filename = evidence.get(field)
                if filename:
                    destination = evidence.get(f"part_{field}", filename)
                    if documents.setdefault(destination, filename) != filename:
                        raise ValueError(f"Two sources claim {destination} for {source_path.name}")
        for destination, filename in documents.items():
            write_file(local(folder, destination), local(reference_root, filename).read_bytes())
        for asset in (definitions / source_path.name).glob("*"):
            if asset.is_file() and asset.suffix.lower() in (".jpg", ".png", ".pdf", ".webp", ".md"):
                if asset.name in documents or asset.name.lower() == "readme.md" or asset.is_symlink():
                    raise ValueError(f"Conflicting source asset {asset}")
                write_file(folder / asset.name, asset.read_bytes())
        write_yaml(folder / "working.yaml", part)
        count += 1
    return count


load_parts = main


if __name__ == "__main__":
    main(**cli_options())

