"""Bounding box geometry in millimetres."""
from helper.three_d.preview import preview as preview


def action(**kwargs):
    dimensions = kwargs["dimensions_mm"]
    material = kwargs.get("material", "yellow")
    if len(dimensions) != 3 or any(type(value) not in (float, int) or value <= 0 for value in dimensions):
        raise ValueError("Provide three positive dimensions in millimetres")
    sections = []
    sections.append({
        "name": "Overall dimensions",
        "shape": "cube",
        "size": list(dimensions),
        "material": material,
        "pos": [0, 0, 0],
        "rot": [0, 0, 0],
    })
    return sections
