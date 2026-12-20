"""Glue stick geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import cylinder


def action(**kwargs):
    diameter = kwargs.get("diameter_mm", 26)
    length = kwargs.get("length_mm", 95)
    base_length = kwargs.get("base_length_mm", 6)
    cap_length = kwargs.get("cap_length_mm", 28)
    sections = [
        {
            "name": "Twist base",
            "material": "charcoal",
            "diameter_mm": diameter * 0.94,
            "length_mm": base_length,
            "pos": [0, 0, 0],
        },
        {
            "name": "Glue stick body",
            "material": "red vinyl",
            "diameter_mm": diameter * 0.96,
            "length_mm": length - base_length - cap_length,
            "pos": [0, base_length, 0],
        },
        {
            "name": "Closed cap",
            "material": "red vinyl",
            "diameter_mm": diameter,
            "length_mm": cap_length,
            "pos": [0, length - cap_length, 0],
        },
    ]
    result = []
    for section in sections:
        name = section.pop("name")
        material = section.pop("material")
        geometry = cylinder(**section)
        geometry["name"] = name
        geometry["material"] = material
        result.append(geometry)
    return result
