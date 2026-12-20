"""Tape measure geometry in millimetres."""
from helper.three_d.preview import preview as preview


def action(**kwargs):
    width = kwargs.get("width_mm", 69)
    height = kwargs.get("height_mm", 72)
    depth = kwargs.get("depth_mm", 40)
    corner = kwargs.get("corner_mm", 12)
    face_depth = kwargs.get("face_depth_mm", 0.6)
    half = width / 2
    body = {
        "name": "Yellow case",
        "material": "yellow",
        "shape": "polygon",
        "points": [
            [-half + corner, 0], [half - corner, 0],
            [half, corner], [half, height - corner],
            [half - corner, height], [-half + corner, height],
            [-half, height - corner], [-half, corner],
        ],
        "h": depth - face_depth,
        "pos": [0, 0, 0],
        "rot": [0, 0, 0],
    }
    panel = {
        "name": "Dark front panel",
        "material": "charcoal",
        "shape": "polygon",
        "points": [
            [-half + 9, 10], [half - 9, 10],
            [half - 5, 17], [half - 5, height - 16],
            [half - 15, height - 7], [-half + 15, height - 7],
            [-half + 5, height - 16], [-half + 5, 17],
        ],
        "h": face_depth,
        "pos": [0, 0, depth - face_depth],
        "rot": [0, 0, 0],
    }
    return [body, panel]
