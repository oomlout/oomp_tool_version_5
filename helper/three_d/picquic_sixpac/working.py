"""Picquic multi-driver geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import cylinder
from math import sqrt


def action(**kwargs):
    length = kwargs.get("overall_length_mm", 200)
    handle = kwargs.get("handle_diameter_mm", 32)
    bit_length = kwargs.get("exposed_bit_length_mm", 57)
    bit_flats = kwargs.get("bit_across_flats_mm", 6.35)
    shank_diameter = kwargs.get("shank_diameter_mm", 10)
    shank_length = kwargs.get("shank_length_mm", 30)
    bolster_flats = kwargs.get("bolster_across_flats_mm", 11.1125)
    bolster_length = kwargs.get("bolster_length_mm", 17)
    handle_start = bit_length + shank_length + bolster_length
    sections = [
        {
            "name": "Exposed bit",
            "material": "ground steel",
            "diameter_mm": 2 * bit_flats / sqrt(3),
            "length_mm": bit_length,
            "facets": 6,
            "pos": [0, 0, 0],
        },
        {
            "name": "Shank",
            "material": "bright steel",
            "diameter_mm": shank_diameter,
            "length_mm": shank_length,
            "pos": [0, bit_length, 0],
        },
        {
            "name": "Hex bolster",
            "material": "bright steel",
            "diameter_mm": 2 * bolster_flats / sqrt(3),
            "length_mm": bolster_length,
            "facets": 6,
            "pos": [0, bit_length + shank_length, 0],
        },
        {
            "name": "Handle",
            "material": "charcoal",
            "diameter_mm": handle,
            "length_mm": length - handle_start,
            "pos": [0, handle_start, 0],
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
