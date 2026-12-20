"""Marker pen geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import stepped_body


def action(**kwargs):
    diameter = kwargs["diameter_mm"]
    length = kwargs["length_mm"]
    return stepped_body(
        diameters_mm=[diameter * .78, diameter * .86, diameter, diameter],
        end_diameters_mm=[diameter * .86, diameter * .86, diameter, diameter * .92],
        lengths_mm=[length * .04, length * .68, length * .24, length * .04],
    )
