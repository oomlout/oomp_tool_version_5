"""A4 tool reference drawing with one scale for all three projections."""
from helper.dimension.a4 import Sheet, fit_scale, ratio, GUIDE, DETAIL
from helper.dimension.projection import project
from oomp_labels import digest_for, printed_codes
from tool_model import solids


def view(**kwargs):
    sheet = kwargs["sheet"]
    seams = kwargs.get("seams", [])
    contours, low, high = kwargs["projection"]
    cx, cy = kwargs["centre"]
    scale = kwargs["scale"]
    width, height = (high - low) * scale
    for group in contours:
        for ring in group:
            points = (ring - (low + high) / 2) * [scale, -scale] + [cx, cy]
            path = " L".join(f"{x:.3f},{y:.3f}" for x, y in points)
            sheet.path(f"M{path} Z", weight=DETAIL)
    for line in seams:
        points = (line - (low + high) / 2) * [scale, -scale] + [cx, cy]
        path = " L".join(f"{x:.3f},{y:.3f}" for x, y in points)
        sheet.path(f"M{path}", weight=GUIDE, role="seam")
    return cx-width/2, cy-height/2, cx+width/2, cy+height/2


def draw(**kwargs):
    part = kwargs["part"]
    segments = kwargs["segments"]
    label = kwargs["label"]
    identifier = part["oomp_id"]
    pieces = solids(segments=segments)
    plan = project(pieces, rotation=[0, 0, -90])
    side = project([p.rotate([0, 0, -90]) for p in pieces], rotation=[90, 0, 0])
    end = project(pieces, rotation=[90, 0, 0])
    y, x = plan[2] - plan[1]
    z = (side[2] - side[1])[1]
    scale = min(fit_scale(y, x, 164, 58), fit_scale(x, z, 56, 34))
    sheet = Sheet()
    sheet.line(205, 6, 205, 170, GUIDE)
    sheet.line(6, 105, 291, 105, GUIDE)
    sheet.caption(12, 15, "01   Plan")
    sheet.caption(12, 114, "02   Side")
    sheet.caption(211, 15, "03   End")
    sheet.caption(211, 114, "Print check")
    left, top, right, bottom = view(sheet=sheet, projection=plan, scale=scale, centre=(98, 52))
    sheet.horizontal(left, right, bottom, bottom+12, f"{y:.2f}".rstrip("0").rstrip("."))
    sheet.vertical(top, bottom, right, right+12, f"{x:.2f}".rstrip("0").rstrip("."))
    _, top, right, bottom = view(sheet=sheet, projection=side, scale=scale, centre=(98, 140))
    sheet.vertical(top, bottom, right, right+12, f"{z:.2f}".rstrip("0").rstrip("."))
    view(sheet=sheet, projection=end, scale=scale, centre=(248, 52))
    sheet.text(211, 125, "Landscape A4 at 100% size", 3.6)
    sheet.line(223, 143, 273, 143, DETAIL)
    for step in range(51):
        tick = 5 if step % 10 == 0 else 3 if step % 5 == 0 else 1.5
        sheet.line(223+step, 143, 223+step, 143-tick, GUIDE)
    sheet.text(248, 152, "50 mm ON PAPER", 3.6, mono=True, anchor="middle")
    notes = [
        "Dimensions refer to the model envelope.",
        "All views use the same scale.",
        "Confirm physical fit before making a holder.",
    ]
    if part.get("model_kind") == "holder_envelope":
        notes[0] = "Pocket dimensions include holder clearance."
    elif part.get("model_kind") == "photo_reference":
        notes[0] = "Photo estimate in the pictured pose. Depth assumed."
    title = part.get("print_title", part["title"])
    svg = sheet.finish(
        brand="OOMP   /   Workshop tools",
        title=title,
        subtitle=f"{label}     {x:.2f} × {y:.2f} × {z:.2f} mm",
        scale=ratio(scale),
        code=digest_for(identifier)[:6],
        phrase=printed_codes(part)[1].replace("_", " "),
        notes=notes,
    )
    # Reserve the last 22 mm of the title cell for the OOML mark.
    if len(title) > 24:
        svg = svg.replace('x="121" y="182.4"', 'x="121" y="182.4" textLength="82" lengthAdjust="spacingAndGlyphs"')
    return svg
