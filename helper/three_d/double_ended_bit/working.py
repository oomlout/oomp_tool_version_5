"""Double-ended bit geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import cylinder
from math import sqrt


def action(**kwargs):
    length = kwargs.get("length_mm", 60)
    flats = kwargs.get("across_flats_mm", 6.35)
    tip_length = kwargs.get("tip_length_mm", 8)
    tip_diameter = kwargs.get("tip_diameter_mm", 3.2)
    diameter = 2 * flats / sqrt(3)
    sections = [
        {
            "name": "Lower tip",
            "material": "ground steel",
            "diameter_mm": tip_diameter,
            "end_diameter_mm": diameter,
            "length_mm": tip_length,
            "pos": [0, 0, 0],
        },
        {
            "name": "Hexagonal shank",
            "material": "bright steel",
            "diameter_mm": diameter,
            "length_mm": length - 2 * tip_length,
            "pos": [0, tip_length, 0],
        },
        {
            "name": "Upper tip",
            "material": "ground steel",
            "diameter_mm": diameter,
            "end_diameter_mm": tip_diameter,
            "length_mm": tip_length,
            "pos": [0, length - tip_length, 0],
        },
    ]
    result = []
    for section in sections:
        name = section.pop("name")
        material = section.pop("material")
        geometry = cylinder(facets=6, **section)
        geometry["name"] = name
        geometry["material"] = material
        result.append(geometry)
    return result
