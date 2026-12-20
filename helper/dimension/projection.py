"""Shared millimetre projections for the screen and paper views."""
import numpy as np


def project(pieces, **kwargs):
    rotation = kwargs.get("rotation", [0, 0, -90])
    contours = []
    for piece in pieces:
        contours.append(piece.rotate(rotation).project().to_polygons())
    points = np.concatenate([ring for group in contours for ring in group])
    return contours, points.min(axis=0), points.max(axis=0)


