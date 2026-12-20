"""Plain disc geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import cylinder


def action(**kwargs):
    diameter = kwargs["diameter_mm"]
    depth = kwargs["depth_mm"]
    sections = []
    sections.append(cylinder(
        diameter_mm=diameter,
        length_mm=depth,
        rot=[0, 0, 0],
    ))
    return sections
