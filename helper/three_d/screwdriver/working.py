"""Precision hex screwdriver geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import stepped_body
from math import sqrt


def action(**kwargs):
    shaft = kwargs.get("shaft_diameter_mm", 3)
    blade = kwargs.get("shaft_length_mm", 60)
    handle = kwargs.get("handle_length_mm", 97)
    grip = kwargs.get("handle_diameter_mm", 18)
    flats = kwargs.get("across_flats_mm", 2)
    tip_length = kwargs.get("tip_length_mm", 5)
    # Fractions of the 97 mm handle allow the grip profile to be edited independently.
    options = {
        "diameters_mm": [2 * flats / sqrt(3), shaft, 9, grip, 12, 12, grip],
        "end_diameters_mm": [2 * flats / sqrt(3), shaft, grip, 12, 12, grip, grip],
        "lengths_mm": [tip_length, blade - tip_length, handle * .16, handle * .25,
                       handle * .39, handle * .12, handle * .08],
    }
    sections = stepped_body(**options)
    sections[0]["facets"] = 6
    return sections
