"""Read the same source definitions for populate and the reference importer."""
from pathlib import Path

from part_details import build_part_id, load_definitions
from tool_catalogue import ROOT


def definition_root(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    default = root if (root / "config/part_details").is_dir() else ROOT
    return Path(kwargs.get("definition_root", default)).resolve()


def get_tools(**kwargs):
    root = definition_root(**kwargs)
    tools = load_definitions(root)
    for tool in tools:
        identifier = build_part_id(tool)
        tool.setdefault("key", identifier)
        tool.setdefault("title", identifier.replace("_", " ").capitalize())
        tool.setdefault("holder_required", False)
        tool.setdefault("model_kind", "catalogue")
        if tool["model_kind"] == "catalogue":
            tool.setdefault("model_note", "Dimensions and holder fit have yet to be measured.")
    return tools
