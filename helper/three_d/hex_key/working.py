"""L-shaped hex key geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import cylinder
from math import sqrt


def action(**kwargs):
    flats = kwargs.get("across_flats_mm", 2)
    long_arm = kwargs.get("long_arm_mm", 51)
    short_arm = kwargs.get("short_arm_mm", 18)
    radius = flats / sqrt(3)
    elbow = long_arm - flats / 2
    sections = []
    sections.append(cylinder(
            diameter_mm=2 * radius,
            length_mm=elbow,
            facets=6,
        ))
    sections.append(cylinder(
            diameter_mm=2 * radius,
            length_mm=short_arm - radius,
            pos=[0, elbow, 0],
            rot=[0, 90, 0],
            facets=6,
        ))
    return sections
