"""Ring and open spanner geometry in millimetres."""
from helper.three_d.preview import preview as preview
from math import cos, pi, sin, sqrt


def action(**kwargs):
    """Ring end at Y=0, open jaw at +Y. All three pieces share the midplane."""
    flats = kwargs["across_flats_mm"]
    length = kwargs["length_mm"]
    ring_width = kwargs["ring_width_mm"]
    jaw_width = kwargs["jaw_width_mm"]
    ring_depth = kwargs["ring_thickness_mm"]
    jaw_depth = kwargs["jaw_thickness_mm"]
    shank_width = kwargs.get("shank_width_mm", flats * 0.85)
    ring_radius = ring_width / 2
    hole_radius = flats / sqrt(3)
    jaw = jaw_width / 2
    half = shank_width / 2
    # The polygon hole has a true across-flats opening. The ring is seated first.
    ring = {
        "name": "Ring end",
        "material": "bright steel",
        "shape": "polygon",
        "points": [
            [ring_radius * cos(i*pi/32), ring_radius * (1 + sin(i*pi/32))]
            for i in range(64)
        ],
        "holes": [[
            [hole_radius * cos(-i*pi/3), ring_radius + hole_radius * sin(-i*pi/3)]
            for i in range(6)
        ]],
        "h": ring_depth,
        "pos": [0, 0, -ring_depth / 2],
        "rot": [0, 0, 0],
    }
    shank_depth = jaw_depth * 0.8
    shank = {
        "name": "Shank",
        "material": "ground steel",
        "shape": "polygon",
        "points": [
            [-half, ring_width * 0.91], [half, ring_width * 0.91],
            [half * 0.88, length * 0.53], [half, length - jaw * 1.7],
            [-half, length - jaw * 1.7], [-half * 0.88, length * 0.53],
        ],
        "h": shank_depth,
        "pos": [0, 0, -shank_depth / 2],
        "rot": [0, 0, 0],
    }
    open_end = {
        "name": "Open jaw",
        "material": "bright steel",
        "shape": "polygon",
        "points": [
            [-half, -jaw * 1.85], [half, -jaw * 1.85],
            [jaw * 0.84, -jaw * 1.47], [jaw, -jaw * 0.95],
            [jaw * 0.94, -jaw * 0.38], [flats / 2, 0],
            [flats / 2, -jaw * 0.86], [0, -jaw * 1.12],
            [-flats / 2, -jaw * 0.86], [-flats / 2, 0],
            [-jaw * 0.94, -jaw * 0.38], [-jaw, -jaw * 0.95],
            [-jaw * 0.84, -jaw * 1.47],
        ],
        "h": jaw_depth,
        "pos": [0, length, -jaw_depth / 2],
        "rot": [0, 0, 0],
    }
    return [ring, shank, open_end]
