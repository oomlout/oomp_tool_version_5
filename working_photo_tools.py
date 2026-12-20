"""Editable landmarks in the four individual workshop photographs.

Coordinates are (image column, image row), on a 1:8 view of each original. Sleeve stations use
(column, row, apparent width in pixels). Z dimensions are independent in mm.
"""
from math import cos, dist, hypot, pi, sin

import manifold3d as manifold
import numpy as np

from helper.three_d.primitives import cylinder, outline


MATERIALS = {
    "red vinyl": ([175, 27, 40], 0.0, 0.34),
    "blue vinyl": ([26, 55, 156], 0.0, 0.34),
    "bright steel": ([183, 184, 180], 0.78, 0.33),
    "ground steel": ([150, 151, 147], 0.80, 0.43),
    "black oxide": ([55, 55, 58], 0.67, 0.42),
    "brass": ([197, 161, 96], 0.68, 0.36),
    "charcoal": ([47, 46, 50], 0.0, 0.47),
    "dark inset": ([27, 26, 31], 0.0, 0.55),
    "yellow": ([249, 191, 12], 0.0, 0.33),
}


def calibration(**kwargs):
    landmarks = kwargs["scale_path_px"]
    axis = kwargs["axis_px"]
    overall = kwargs["reference_length_mm"]
    origin = landmarks[0]
    scale = overall / sum(dist(a, b) for a, b in zip(landmarks, landmarks[1:]))
    dx, dy = (value / hypot(*axis) for value in axis)

    def convert(point):
        u = point[0] - origin[0]
        v = point[1] - origin[1]
        return [round((v * dx - u * dy) * scale, 4), round((u * dx + v * dy) * scale, 4)]

    return convert, scale


def sheet(**kwargs):
    convert = kwargs["convert"]
    points = kwargs["points"]
    holes = kwargs.get("holes", [])
    bottom = kwargs.get("bottom_mm", 0)
    depth = kwargs.get("depth_mm", 3)
    section = outline([convert(p) for p in points], bottom_mm=bottom, depth_mm=depth)
    if "bevel_mm" in kwargs:
        section["bevel_mm"] = kwargs["bevel_mm"]
    if holes:
        section["holes"] = [[convert(p) for p in loop] for loop in holes]
    return section


def bevel_panel(**kwargs):
    points = np.asarray(kwargs["points"], dtype=float)
    radius = kwargs["bevel_mm"]
    height = kwargs["h"]
    following = np.roll(points, -1, axis=0)
    if sum(points[:, 0] * following[:, 1] - points[:, 1] * following[:, 0]) < 0:
        points = points[::-1]
    edges = np.roll(points, -1, axis=0) - points
    normals = np.column_stack((-edges[:, 1], edges[:, 0])) / np.linalg.norm(edges, axis=1)[:, None]
    previous = np.roll(normals, 1, axis=0)
    inset = (previous + normals) / (1 + (previous * normals).sum(axis=1))[:, None]
    levels = [(radius, 0), (0.3*radius, 0.3*radius), (0, radius),
              (0, height-radius), (0.3*radius, height-0.3*radius), (radius, height)]
    count = len(points)
    vertices, faces = [], []
    for index, (offset, z) in enumerate(levels):
        ring = points + inset * offset
        vertices.extend([[round(x, 5), round(y, 5), z] for x, y in ring])
        if index == 0:
            faces.extend(manifold.triangulate([ring])[:, ::-1].tolist())
        else:
            for i in range(count):
                a = (index-1)*count + i
                b = (index-1)*count + (i+1) % count
                faces.extend([[a, b, b+count], [a, b+count, a+count]])
        if index == len(levels)-1:
            faces.extend((manifold.triangulate([ring]) + index*count).tolist())
    return {
        **kwargs,
        "shape": "polyhedron",
        "vertices": vertices,
        "faces": faces,
    }


def pin(**kwargs):
    convert = kwargs["convert"]
    centre = kwargs["centre"]
    diameter = kwargs.get("diameter_mm", 4)
    depth = kwargs.get("depth_mm", 1)
    bottom = kwargs.get("bottom_mm", 4)
    return cylinder(
        diameter_mm=diameter,
        length_mm=depth,
        pos=[*convert(centre), bottom],
        rot=[0, 0, 0],
    )


def sleeve(**kwargs):
    convert = kwargs["convert"]
    scale = kwargs["scale"]
    stations = kwargs["stations"]
    thickness = kwargs.get("thickness_mm", 10)
    centre_z = kwargs.get("centre_z_mm", thickness / 2)
    facets = kwargs.get("facets", 24)
    centres = [convert(p[:2]) for p in stations]
    return {
        "shape": "sleeve",
        "stations_mm": [[*centre, round(station[2] * scale, 4)] for centre, station in zip(centres, stations)],
        "thickness_mm": thickness,
        "centre_z_mm": centre_z,
        "facets": facets,
        "pos": [0, 0, 0],
        "rot": [0, 0, 0],
    }


def expand_sleeve(**kwargs):
    stations = kwargs["stations_mm"]
    centres = [p[:2] for p in stations]
    thickness = kwargs["thickness_mm"]
    centre_z = kwargs["centre_z_mm"]
    facets = kwargs.get("facets", 24)
    rings = []
    for index, ((x, y), station) in enumerate(zip(centres, stations)):
        before = centres[max(0, index - 1)]
        after = centres[min(len(centres) - 1, index + 1)]
        dx, dy = (b - a for a, b in zip(before, after))
        length = hypot(dx, dy)
        radius = station[2] / 2
        half_height = min(thickness / 2, radius * 1.1)
        for step in range(facets):
            angle = 2 * pi * step / facets
            width = radius * cos(angle)
            rings.append([
                round(x - dy / length * width, 4),
                round(y + dx / length * width, 4),
                round(centre_z + half_height * sin(angle), 4),
            ])
    faces = []
    for index in range(len(stations) - 1):
        for step in range(facets):
            a = index * facets + step
            b = index * facets + (step + 1) % facets
            faces.extend([[a, b, b + facets], [a, b + facets, a + facets]])
    for step in range(1, facets - 1):
        last = len(rings) - facets
        faces.extend([[0, step + 1, step], [last, last + step, last + step + 1]])
    return {
        **kwargs,
        "shape": "polyhedron",
        "vertices": rings,
        "faces": faces,
        "pos": [0, 0, 0],
        "rot": [0, 0, 0],
    }


def stroke(**kwargs):
    convert = kwargs["convert"]
    paths = kwargs.get("paths") or [kwargs["path"]]
    radius = kwargs.get("width_mm", 0.9) / 2
    depth = kwargs.get("depth_mm", 1)
    bottom = kwargs.get("bottom_mm", 4)
    tracks = [[convert(point) for point in path] for path in paths]
    return {
        "shape": "stroke",
        "paths_mm": tracks,
        "width_mm": radius * 2,
        "depth_mm": depth,
        "bottom_mm": bottom,
        "pos": [0, 0, 0],
        "rot": [0, 0, 0],
    }


def expand_stroke(**kwargs):
    tracks = kwargs["paths_mm"]
    radius = kwargs["width_mm"] / 2
    depth = kwargs["depth_mm"]
    bottom = kwargs["bottom_mm"]
    # Adjacent round-ended segments overlap even at the spring's tight bends.
    profile = manifold.CrossSection.circle(radius, 16)
    spans = []
    for centres in tracks:
        discs = [profile.translate(point) for point in centres]
        spans.extend((a + b).hull() for a, b in zip(discs, discs[1:]))
    section = manifold.CrossSection.batch_boolean(spans, manifold.OpType.Add)
    contours = sorted(section.to_polygons(), key=lambda p: abs(sum(
        a[0]*b[1] - a[1]*b[0] for a, b in zip(p, [*p[1:], p[0]])
    )), reverse=True)
    loops = [points.round(5).tolist() for points in contours]
    result = outline(loops[0], bottom_mm=bottom, depth_mm=depth)
    if len(loops) > 1:
        result["holes"] = loops[1:]
    return {
        **kwargs,
        **result,
    }
