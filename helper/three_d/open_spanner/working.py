"""Open spanner geometry in millimetres."""
from helper.three_d.preview import preview as preview


def action(**kwargs):
    flats = kwargs.get("across_flats_mm", 7)
    length = kwargs.get("length_mm", 80)
    width = kwargs.get("head_width_mm", 15)
    thickness = kwargs.get("thickness_mm", 2.7)
    shank_width = kwargs.get("shank_width_mm", 6)
    half = width / 2
    shank = shank_width / 2
    opening = flats / 2
    neck = width * 1.25
    # Both jaws are shown square to the body as an editable simplified outline.
    points = [
        [-half, 0], [-opening, 0], [-opening, half],
        [opening, half], [opening, 0], [half, 0],
        [half, width * 0.55], [shank, neck],
        [shank, length - neck], [half, length - width * 0.55],
        [half, length], [opening, length], [opening, length - half],
        [-opening, length - half], [-opening, length], [-half, length],
        [-half, length - width * 0.55], [-shank, length - neck],
        [-shank, neck], [-half, width * 0.55],
    ]
    return [{
        "name": "Open spanner",
        "material": "bright steel",
        "shape": "polygon",
        "points": points,
        "h": thickness,
        "pos": [0, 0, -thickness / 2],
        "rot": [0, 0, 0],
    }]
