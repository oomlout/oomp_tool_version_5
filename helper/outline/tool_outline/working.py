"""Top view at physical size. Keep holes and eliminate hidden internal lines."""
from html import escape

import manifold3d as manifold

from tool_model import solids


def action(**kwargs):
    part = kwargs["part"]
    margin = 2
    pieces = solids(segments=part["oobb_details"]["segments"])
    cross = manifold.CrossSection.batch_boolean([p.project() for p in pieces], manifold.OpType.Add)
    left, bottom, right, top = cross.bounds()
    width = right - left + 2 * margin
    height = top - bottom + 2 * margin
    paths = []
    for loop in cross.to_polygons():
        points = " L".join(f"{x-left+margin:.4f},{top-y+margin:.4f}" for x, y in loop)
        paths.append(f"M{points} Z")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}mm" height="{height:g}mm" '
        f'viewBox="0 0 {width:g} {height:g}"><title>{escape(part["title"])} · 1:1</title>'
        f'<path fill="none" stroke="#164f50" stroke-width="0.25" d="{" ".join(paths)}"/></svg>'
    )


def preview(result):
    return result
