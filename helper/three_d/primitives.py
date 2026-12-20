"""Shared millimetre primitives for tool recipes."""


def cylinder(**kwargs):
    diameter = kwargs.get("diameter_mm", 10)
    end_diameter = kwargs.get("end_diameter_mm", diameter)
    length = kwargs.get("length_mm", 10)
    position = kwargs.get("pos", [0, 0, 0])
    rotation = kwargs.get("rot", [-90, 0, 0])
    facets = kwargs.get("facets", 64)
    return {
        "shape": "cylinder",
        "r": diameter / 2,
        "r2": end_diameter / 2,
        "h": length,
        "pos": position,
        "rot": rotation,
        "facets": facets,
    }


def outline(points, **kwargs):
    depth = kwargs.get("depth_mm", 3)
    bottom = kwargs.get("bottom_mm", 0)
    return {
        "shape": "polygon",
        "points": points,
        "h": depth,
        "pos": [0, 0, bottom],
        "rot": [0, 0, 0],
    }


def stepped_body(**kwargs):
    diameters = kwargs["diameters_mm"]
    lengths = kwargs["lengths_mm"]
    end_diameters = kwargs.get("end_diameters_mm", diameters)
    sections = []
    start = 0
    for diameter, end_diameter, length in zip(diameters, end_diameters, lengths, strict=True):
        sections.append(cylinder(
            diameter_mm=diameter,
            end_diameter_mm=end_diameter,
            length_mm=length,
            pos=[0, start, 0],
        ))
        start += length
    return sections
