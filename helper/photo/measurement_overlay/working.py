"""Publish a scale audit and photo overlay from the canonical part recipe."""
from html import escape
from math import dist, hypot


import manifold3d as manifold



from tool_model import solids
from working_photo_tools import calibration


def action(**kwargs):
    width, height = kwargs["image_size"]
    part = kwargs["part"]
    parameters = part["parameters"]
    photo = parameters["photo"]
    divisor = parameters["trace_divisor"]
    _, scale = calibration(**parameters)
    path = parameters["scale_path_px"]
    reference = parameters["reference_length_mm"]
    key = parameters["recipe"]
    pieces = solids(**part["oobb_details"])
    body = manifold.Manifold.batch_boolean(pieces, manifold.OpType.Add)
    low_x, low_y, low_z, high_x, high_y, high_z = body.bounding_box()
    outline = body.project().to_polygons()
    dx, dy = parameters["axis_px"]
    norm = hypot(dx, dy)
    dx, dy = dx/norm, dy/norm
    origin_x, origin_y = path[0]

    def photo_point(x, y):
        return (origin_x + (dx*y - dy*x)/scale, origin_y + (dy*y + dx*x)/scale)

    loops = [[photo_point(x, y) for x, y in ring] for ring in outline]
    svg_path = " ".join(
        "M " + " L ".join(f"{u:.3f},{v:.3f}" for u, v in ring) + " Z" for ring in loops
    )
    all_points = [p for ring in loops for p in ring]
    xmin = min(p[0] for p in all_points)-7
    ymin = min(p[1] for p in all_points)-7
    view_width = max(p[0] for p in all_points)+7-xmin
    view_height = max(p[1] for p in all_points)+7-ymin
    anchors = " ".join(f"{u},{v}" for u, v in path)
    circles = "".join(f'<circle cx="{u}" cy="{v}" r="1.3"/>' for u, v in path)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{xmin:.2f} {ymin:.2f} {view_width:.2f} {view_height:.2f}">
<title>{escape(part["title"])} — silhouette registration</title>
<desc>White and cyan follow the projected CAD outline. The dashed yellow line joins the scale landmarks on the original photo.</desc>
<image xlink:href="{photo}" width="{width/divisor}" height="{height/divisor}"/>
<path d="{svg_path}" fill="none" stroke="#102925" stroke-width="1.45"/>
<path d="{svg_path}" fill="none" stroke="#59ffe2" stroke-width=".75"/>
<polyline points="{anchors}" fill="none" stroke="#ffed87" stroke-dasharray="3 2" stroke-width=".75"/>
<g fill="#ffed87" stroke="#383218" stroke-width=".4">{circles}</g></svg>
'''
    pixels = sum(dist(a, b) for a, b in zip(path, path[1:])) * divisor
    lines = [
        f'# {part["title"]} — photo measurements', "",
        f'[Individual workshop photograph]({photo}) · [Photo with CAD outline](photo_overlay.svg) · [Identification and catalogue sources](research_2026-11-19.md)', "",
        f'The original is {width} × {height} pixels. The assumed reference length is {reference} mm. '
        f'The yellow scale path covers {pixels:.0f} original pixels, giving approximately {scale/divisor:.4f} mm per original pixel.', "",
        'The scale path runs from the nose to the heel.' if key == 'knife' else
        'The tool is open. The scale path adds jaw-tip-to-pivot and pivot-to-opposite-grip-end distances as an approximation to its closed overall length.',
        'The first coordinate in each pair is the image column. Multiply these one-eighth working coordinates by eight to locate them in the original.', "",
        'Scale landmarks in order: ' + ' → '.join(f'({u}, {v})' for u, v in path) + '.', "",
        '| Feature on the photograph | Working coordinates | Original pixels | Approximate mm |',
        '| --- | --- | ---: | ---: |',
    ]
    for feature, a, b in parameters["features"]:
        length = dist(a, b)
        lines.append(f'| {feature} | {tuple(a)} to {tuple(b)} | {length*divisor:.0f} | {length*scale:.1f} |')
    lines.extend(["", "## Model envelope", "",
        f'The pictured pose occupies **{high_y-low_y:.1f} mm along the tool × {high_x-low_x:.1f} mm across × {high_z-low_z:.1f} mm thick** in the CAD frame. '
        'The first two values depend on the scale assumption and pose. The third is an assigned model depth. A single face view supplies no independent thickness measurement.', "",
        parameters["checks"], "", '[Modelling and repeat-capture notes](../PHOTO_MODELS.md)', ""])
    return {
        "photo_overlay.svg": svg,
        "measurements.md": "\n".join(lines),
    }

