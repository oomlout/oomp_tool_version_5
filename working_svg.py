"""Select independent drawing, label and photo helpers for each resolved part."""
from hashlib import sha256
import json

from helper._framework.discovery import registry
from tool_catalogue import cli_options, records, write_file


def drawing_outputs(**kwargs):
    part = kwargs["part"]
    kind = part["model_kind"]
    if kind == "catalogue":
        return {}
    outputs = {
        "standalone": True,
        "a4": False,
        "outline": False,
        "holder_profile": bool(part.get("holder_profile")) and kind != "holder_envelope",
        "label": False,
        "photo": kind == "photo_reference",
    }
    for key, enabled in part.get("drawing_outputs", {}).items():
        if key not in outputs or type(enabled) is not bool:
            raise ValueError(f"Invalid drawing output {key} for {part['oomp_id']}")
        outputs[key] = enabled
    return outputs


def select(category, part):
    helper, _ = registry().select(category, part)
    if helper is None:
        raise ValueError(f"No {category} helper for {part['oomp_id']}")
    return helper


def label_drawing(**kwargs):
    part = kwargs["part"]
    label = select("label", {"label_style": "generic", **part})
    title = part.get("print_title", part["title"])
    if label.key == "label/generic":
        svg = label.run(part_id=part["oomp_id"], text=title)
        return "label.svg", svg
    else:
        values = {
            "heading": part["taxonomy_1"].upper(),
            "package": part["taxonomy_2"].replace("_", " ").title(),
            "primary": title,
            "size": "3x2",
            "details": [],
            **part.get("label_details", {}),
        }
        svg = label.run(part_id=part["oomp_id"], **values)
        return "label_drawer.svg", svg


def publish_drawings(**kwargs):
    """Retire only unchanged outputs from a previous run of this generator."""
    folder = kwargs["folder"]
    drawings = kwargs["drawings"]
    state = folder.parents[1] / "build" / "drawings" / folder.name
    receipt = state / "published.json"
    previous = json.loads(receipt.read_text()) if receipt.is_file() else {}
    current = {}
    for name, text in drawings.items():
        write_file(folder / name, text)
        current[name] = sha256(text.encode("utf-8")).hexdigest()
    for name in previous.keys() - current.keys():
        if name not in ("working.svg", "working_a4.svg", "outline.svg", "holder_profile.svg",
                        "label.svg", "label_drawer.svg", "photo_overlay.svg", "measurements.md", "measurement.svg"):
            continue
        path = folder / name
        if path.is_file() and not path.is_symlink() and sha256(path.read_bytes()).hexdigest() == previous[name]:
            archive = state / "disabled" / name
            archive.parent.mkdir(exist_ok=True, parents=True)
            path.replace(archive)
    if current or previous:
        write_file(receipt, json.dumps(current, sort_keys=True))


def main(**kwargs):
    for folder, part in records(**kwargs):
        outputs = drawing_outputs(part=part)
        drawings = {}
        if part.get("helpers", {}).get("measurement"):
            drawings["measurement.svg"] = select("measurement", part).run(part=part)
        if not outputs:
            publish_drawings(folder=folder, drawings=drawings)
            continue
        label = "Holder clearance profile" if part["model_kind"] == "holder_envelope" else "External tool reference"
        for paper, filename in (("standalone", "working.svg"), ("a4", "working_a4.svg")):
            if outputs[paper]:
                svg = select("dimension", part).run(part=part, label=label, paper=paper)
                drawings[filename] = svg
        if outputs["outline"]:
            drawings["outline.svg"] = select("outline", part).run(part=part)
        if outputs["holder_profile"]:
            drawings["holder_profile.svg"] = select("clearance", part).run(part=part)
        if outputs["label"]:
            name, svg = label_drawing(part=part)
            drawings[name] = svg
        if outputs["photo"]:
            from working_photo_measurements import photo_drawings
            drawings.update(photo_drawings(folder=folder, part=part))
        publish_drawings(folder=folder, drawings=drawings)


if __name__ == "__main__":
    main(**cli_options())
