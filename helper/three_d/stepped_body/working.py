"""Stepped cylindrical body geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import stepped_body


def action(**kwargs):
    return stepped_body(**kwargs)
