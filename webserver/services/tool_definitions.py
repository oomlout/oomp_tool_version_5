"""Form adapter for tool configuration. Keep generated outputs out of the edit path."""
from io import StringIO
from math import isfinite
from pathlib import Path

from filelock import FileLock
from ruamel.yaml import YAML
import yaml

from helper._framework.discovery import registry
from helper._framework.validation import Loader
from part_details import SOURCE, definition_id, manual_part
from tool_catalogue import write_file
from webserver.services.source_writer import ValidationError


def source_path(part_dir):
    folder = Path(part_dir)
    root = folder.parent.parent
    path = root / SOURCE / folder.name / "working.yaml"
    if folder.parent.name == "parts" and path.is_file() and path.resolve() == path.absolute():
        return path
    return None


def edit_source(path, changes):
    # Keep comments, quoted tokens, existing order and unrelated research.
    parser = YAML()
    parser.preserve_quotes = True
    parser.width = 104
    parser.indent(mapping=2, sequence=4, offset=2)
    root = path.parents[3]
    (root / "build").mkdir(exist_ok=True)
    with FileLock(root / "build/definition.lock"):
        original = path.read_text(encoding="utf-8-sig")
        document = parser.load(original)
        for key, value in changes.items():
            if key not in ("title", "model_note", "note", "drawing_outputs", "helpers", "label_details"):
                raise ValidationError("Edit identity and measurements in the source YAML.")
            if key == "title" and not value:
                raise ValidationError("Tool name is required.")
            if value == "":
                document.pop(key, None)
            else:
                document[key] = value
        result = StringIO()
        parser.dump(document, result)
        text = result.getvalue()
        verified = yaml.load(text, Loader=Loader)
        if definition_id(verified) != path.parent.name:
            raise ValidationError("Definition and folder disagree.")
        write_file(path, text)
        return {
            "document": verified,
            "file_exists": True,
        }


def model_choices():
    result = {}
    for helper in registry().groups["three_d"]:
        for kind in helper.data.get("match", {}).get("fields", {}).get("model_kind", []):
            if kind not in ("photo_reference", "holder_envelope"):
                result[kind] = helper
    return result


def drawing_options(submitted):
    label = submitted.get("label", "")
    if label and label not in ("label/generic", "label/drawer"):
        raise ValidationError("Choose a registered label.")
    outputs = {
        "standalone": "standalone" in submitted,
        "a4": "a4" in submitted,
        "outline": "outline" in submitted,
        "label": bool(label),
    }
    return outputs, label


def positive(value):
    if type(value) not in (int, float) or not isfinite(value) or value <= 0:
        raise ValidationError("Enter a positive rating.")
    return value


def prepare(family, values, submitted):
    part = manual_part(values)
    part["holder_required"] = False
    part["model_kind"] = "catalogue"
    if family == "battery":
        capacity = positive(part.pop("capacity_18v_ah"))
        high = part.pop("capacity_54v_ah")
        model = part["model_label"].upper()
        platform = "18_volt_dewalt_xr"
        platforms = [platform]
        series = part.get("taxonomy_7", "").upper()
        spec = {
            "chemistry": "lithium_ion",
            "capacity_18v_ah": capacity,
        }
        rating = f"{capacity} Ah at 18 V"
        if high != "":
            if positive(high) * 3 != capacity or series:
                raise ValidationError("Check the dual-voltage ratings and leave Series blank.")
            platform = "18_54_volt_dewalt_xr_flexvolt"
            platforms.append(platform)
            spec["capacity_54v_ah"] = high
            series = "FLEXVOLT"
            rating += f" / {high} Ah at 54 V"
        part["title"] = f"DeWalt {model} XR {series} battery, {rating}".replace("  ", " ")
        part["taxonomy_4"] = platform
        part["taxonomy_5"] = str(capacity).replace(".", "_") + "_amp_hour"
        part["taxonomy_15"] = model
        part["specifications"] = spec
        part["battery_platforms"] = platforms
    elif family == "charger":
        current = positive(part.pop("charge_current_a"))
        part["taxonomy_5"] = str(current).replace(".", "_") + "_amp"
        part["specifications"] = {
            "charge_current_a": current,
        }
    elif family == "tool":
        kind = submitted.get("model_kind", "catalogue")
        if not part.get("taxonomy_2"):
            raise ValidationError("Give the tool a family.")
        if kind != "catalogue":
            helper = model_choices().get(kind)
            if not helper:
                raise ValidationError("Choose a listed model.")
            params = yaml.load(submitted.get("parameters", ""), Loader=Loader)
            if not isinstance(params, dict):
                raise ValidationError("Supply a mapping of measured model inputs.")
            if helper.key == "three_d/coloured_disc":
                params["kind"] = kind
            helper.run(**params)
            params.pop("kind", None)
            outputs, label = drawing_options(submitted)
            part["model_kind"] = kind
            part["model_note"] = submitted.get("model_note") or "Model from the supplied tool measurements."
            part["parameters"] = params
            part["helpers"] = {
                "three_d": helper.key,
                "dimension": "dimension/tool_orthographic",
            }
            if label:
                part["helpers"]["label"] = label
            part["drawing_outputs"] = outputs
        elif submitted.get("parameters", "").strip():
            raise ValidationError("Choose a model to use those dimensions.")
    return manual_part(part)
