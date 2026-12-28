"""Battery-free silhouette views using the tool projection and A4 helpers."""
from fnmatch import fnmatchcase
from html import escape

import manifold3d as mf
import numpy as np
from shapely import GeometryCollection, Polygon, get_parts, line_merge, make_valid, union_all

from helper.dimension.a4 import Sheet, GUIDE, fit_scale, ratio
from helper.dimension.projection import project
from helper.dimension.tool_orthographic.sheet import view
from helper.dimension.tool_orthographic.working import view_panel
from oomp_labels import digest_for, printed_codes
from tool_model import solids


def project_body(pieces, **kwargs):
    rotation = kwargs["rotation"]
    contours, low, high = project(pieces, rotation=rotation)
    # Merge every projected solid before measuring or drawing the outer edge.
    sections = [mf.CrossSection(group, mf.FillRule.EvenOdd) for group in contours if group]
    perimeter = mf.CrossSection.batch_boolean(sections, mf.OpType.Add)
    return [perimeter.to_polygons()], low, high


def surface(rings):
    # Even-odd fill preserves openings independent of ring orientation.
    result = GeometryCollection()
    for ring in rings:
        result = result.symmetric_difference(make_valid(Polygon(ring)))
    return result


def visible_seams(**kwargs):
    layers = kwargs["layers"]
    boundary = kwargs["boundary"]
    clearance = kwargs.get("clearance", 0.58)
    minimum = kwargs.get("minimum", 1.25)
    # Walk the named layers from nearest to farthest. Remove covered strokes
    # from the vectors themselves so the exported SVG has no buried paths.
    inside = boundary.buffer(-clearance)
    covered = GeometryCollection()
    seams = []
    for face in reversed(layers):
        exposed = face.boundary.intersection(inside).difference(covered)
        for line in get_parts(line_merge(exposed)):
            if line.length >= minimum:
                seams.append(np.asarray(line.simplify(0.035).coords))
        covered = covered.union(face.buffer(clearance))
    return seams


def side_layers(**kwargs):
    rotation = kwargs.get("rotation", [0, 0, -90])
    patterns = kwargs["patterns"]
    segments = kwargs["segments"]
    pieces = kwargs["pieces"]
    layers = []
    seen = set()
    if not isinstance(patterns, list):
        raise ValueError("side_detail_patterns must be a list in back-to-front order")
    for layer in patterns:
        # A nested list represents one continuous casting or moulding.
        faces = []
        for pattern in layer if isinstance(layer, list) else [layer]:
            matched = False
            for index, (component, piece) in enumerate(zip(segments, pieces, strict=True)):
                if fnmatchcase(component["name"], pattern):
                    matched = True
                    if index not in seen:
                        seen.add(index)
                        faces.append(surface(piece.rotate(rotation).project().to_polygons()))
            if not matched:
                raise ValueError(f"No components matched side_detail_patterns entry {pattern!r}")
        if faces:
            layers.append(union_all(faces))
    return layers


def action(**kwargs):
    part = kwargs["part"]
    paper = kwargs.get("paper", "standalone")
    detail_patterns = part.get("side_detail_patterns", [])
    view_patterns = part.get("detail_patterns", {})
    drawing_note = part.get("dimension_note")
    segments = kwargs.get("segments") or part.get("oobb_details", {}).get("segments")
    if not segments:
        from helper._framework.discovery import registry
        recipe = part.get("helpers", {}).get("three_d", "three_d/cordless_driver")
        segments = registry().require(recipe).run(**part["parameters"])
    parameters = part["parameters"]
    sloped = bool(parameters.get("slope_deg"))
    dimension_label = "Inlet to tip" if sloped else "Head length"
    length = parameters["body_length_mm"]
    rear = parameters["head_diameter_mm"]
    base = parameters["width_mm"]
    evidence = part.get("measurement_basis", {})
    measured = all(evidence.get(key) for key in ("head_diameter_mm", "width_mm"))
    title = part["print_title"]
    pieces = solids(segments=segments)
    side = project_body(pieces, rotation=[0, 0, -90])
    layers = side_layers(patterns=detail_patterns, segments=segments, pieces=pieces)
    seams = visible_seams(boundary=surface(side[0][0]), layers=layers)
    def elevation(name, rotation):
        projection = project_body(pieces, rotation=rotation)
        patterns = view_patterns.get(name)
        if not patterns:
            return projection, []
        layers = side_layers(patterns=patterns, segments=segments, pieces=pieces, rotation=rotation)
        return projection, visible_seams(boundary=surface(projection[0][0]), layers=layers)

    front, front_lines = elevation("front", [90, 0, -90])
    top, top_lines = elevation("top", [0, 90, -90])
    span, height = side[2] - side[1]
    overall = f"{span:.0f}" if sloped else f"{span:g}"
    dimension = f"{overall} mm"
    if paper == "standalone":
        panels = [
            view_panel(side, label="Side profile", box=(22, 94, 396, 378), seams=seams, dimension_text=dimension),
            view_panel(front, label="Front view" if front_lines else "Front silhouette",
                       box=(428, 94, 204, 378), seams=front_lines),
            view_panel(top, label="Top view" if top_lines else "Top silhouette",
                       box=(642, 94, 296, 196), seams=top_lines, dimension_text=dimension if sloped else None),
        ]
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="494" viewBox="0 0 960 494">
<title>{escape(title)} bare tool reference</title>
<style>text {{font: 16px Arial,sans-serif;fill:#123b3d}} .title {{font-size:26px;font-weight:bold}}
.label {{font-size:14px;font-weight:bold}} .panel {{fill:none;stroke:#bed4cd}}
.object {{stroke:#164f50;stroke-width:1.4;fill:#b9ded8;stroke-linejoin:round}}
.seam {{stroke:#286563;stroke-width:.85;stroke-linecap:round;stroke-linejoin:round;fill:none}}
.dim {{stroke:#587674;stroke-width:1}} .measure {{font-size:13px;text-anchor:middle}}</style>
<rect width="960" height="494" fill="white"/>
<text class="title" x="24" y="39">{escape(title)}</text>
<text x="24" y="69">Bare tool   /   Reference model   /   Independently scaled views</text>
{''.join(panels)}
<text x="654" y="330" class="label">{dimension_label}   {length:g} mm</text>
<text x="654" y="361">Model span   {overall} mm</text>
<text x="654" y="388">Height   {height:g} mm</text>
<text x="654" y="415">Rear   {rear:g} mm    ·    Base   {base:g} mm</text>
<text x="654" y="455" class="label">Verify fit on the physical tool.</text></svg>"""

    scale = fit_scale(span, height, 84, 108)
    sheet = Sheet()
    sheet.line(141, 6, 141, 170, GUIDE)
    sheet.line(202, 6, 202, 170, GUIDE)
    sheet.caption(12, 16, "01   Side profile")
    sheet.caption(146, 16, "02   Front outline")
    sheet.caption(207, 16, "03   Top outline")
    left, upper, right, lower = view(sheet=sheet, projection=side, scale=scale, centre=(67, 89),
                                     seams=seams)
    if not sloped:
        sheet.horizontal(right-length*scale, right, upper, upper-10, f"{length:g} HEAD")
    sheet.horizontal(left, right, lower, lower+12, f"{overall} OVERALL")
    sheet.vertical(upper, lower, right, right+11, f"{height:g}")
    left, upper, right, lower = view(sheet=sheet, projection=front, scale=scale, centre=(171, 89), seams=front_lines)
    mid = (left + right) / 2
    sheet.horizontal(mid-rear*scale/2, mid+rear*scale/2, upper+rear*scale/2,
                     upper-10, f"{rear:g} REAR")
    sheet.horizontal(mid-base*scale/2, mid+base*scale/2, lower-13*scale,
                     lower+12, f"{base:g} BASE")
    view(sheet=sheet, projection=top, scale=scale, centre=(246, 53), seams=top_lines)
    sheet.line(202, 92, 291, 92, GUIDE)
    sheet.caption(207, 102, "04   Measurement basis")
    length_basis = "Measured" if evidence.get("head") == "owner_measured" else "Published"
    length_title = dimension_label if sloped else f"{length_basis} length"
    sheet.text(207, 115, f"{length_title}     {length:g} mm", bold=True)
    if evidence.get("datums") and measured:
        sheet.text(207, 124, "Rear and foot measured on the tool.")
        sheet.text(207, 132, "Height approximate. Battery removed.")
    else:
        sheet.text(207, 124, "Rear and base measured with calipers." if measured else "Other dimensions are estimates.")
        sheet.text(207, 132, "Battery and belt clip excluded.")
    sheet.line(219, 149, 269, 149, GUIDE)
    for step in range(51):
        tick = 4 if step % 10 == 0 else 2 if step % 5 == 0 else 1
        sheet.line(219+step, 149, 219+step, 149-tick, GUIDE)
    sheet.text(244, 157, "50 mm AT 100%", mono=True, anchor="middle")
    return sheet.finish(
        brand="OOMP   /   Cordless tools",
        title=title,
        subtitle="Bare tool   /   Provisional reference",
        scale=ratio(scale),
        code=digest_for(part["oomp_id"])[:6],
        phrase=printed_codes(part)[1].replace("_", " "),
        notes=[
            "Inlet to tip follows the inclined feed axis." if sloped else "Head length is measured along the drive axis.",
            drawing_note or ("Height, rear overhang and grip are estimates." if measured else "Shoe, handle and controls are approximate."),
            "Confirm physical fit before making a holder.",
        ],
    )


def preview(result):
    return result
