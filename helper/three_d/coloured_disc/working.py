"""Disc with coloured face geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import cylinder


def action(**kwargs):
    diameter = kwargs.get("diameter_mm", 67)
    depth = kwargs.get("depth_mm", 24)
    kind = kwargs.get("kind", "olfa_can")
    label_depth = kwargs.get("label_depth_mm", 0.4)
    base_options = {
        "diameter_mm": diameter,
        "length_mm": depth - label_depth if kind == "olfa_can" else depth,
        "rot": [0, 0, 0],
    }
    body = cylinder(**base_options)
    body["name"] = "Body"
    body["material"] = "yellow" if kind == "olfa_can" else "charcoal"
    sections = []
    sections.append(body)
    if kind != "olfa_can":
        return sections
    label_options = {
        "diameter_mm": diameter - 3,
        "length_mm": label_depth,
        "pos": [0, 0, depth - label_depth],
        "rot": [0, 0, 0],
    }
    face = cylinder(**label_options)
    face["name"] = "Red face"
    face["material"] = "red vinyl"
    sections.append(face)
    return sections
