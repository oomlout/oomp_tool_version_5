"""Bare cordless bodies. CAD axes are -X up, +Y towards the bit and Z across."""
from math import cos, copysign, pi, sin

from helper.three_d.preview import preview as projected_preview
from helper.three_d.primitives import cylinder, outline


def preview(result):
    # The small gallery projection paints whole parts without a depth buffer.
    # Avoid mirrored text, through-pins and fine texture at thumbnail size.
    omit = (
        "Badge ", "Keyline ", "Plate ", "Voltage ", "Model number ", "Maker ",
        "Rear upper ", "Rear lower ", "Grip trim ", "Grip inlay -1", "Heel inlay -1",
        "Heel inset ", "Palm seam ", "Yellow piping -1", "Lower edge protector -1",
        "Shoulder rib ", "Grip rib ", "Cooling rim ", "Grip socket ", "Grip screw ",
        "Bridge screw", "Bridge socket", "Screw pocket ", "Motor bolt ", "Screw collar ",
        "Shoe pin", "Heel pin", "Heel hinge", "Clip hole marking", "Reversing switch",
        "Foot vent ", "Vent frame", "Trigger lip",
    )
    return projected_preview([item for item in result if not item["name"].startswith(omit)])


def loft(**kwargs):
    """Rounded grip and shoe sections specified as height, rear, front and width."""
    stations = kwargs["stations"]
    power = kwargs.get("power", 0.66)
    count = kwargs.get("facets", 32)
    vertices = []
    faces = []
    for index, (height, rear, front, width) in enumerate(stations):
        for n in range(count):
            angle = n * 2 * pi / count
            u, v = cos(angle), -sin(angle)
            y = (rear + front + (front - rear) * copysign(abs(u)**power, u)) / 2
            z = width * copysign(abs(v)**power, v) / 2
            vertices.append([-height, round(y, 5), round(z, 5)])
        if index:
            start = (index - 1) * count
            for n in range(count):
                a, b = start + n, start + (n + 1) % count
                faces.append([a, b, b + count])
                faces.append([a, b + count, a + count])
    last = len(vertices) - count
    for i in range(1, count - 1):
        faces.append([0, i + 1, i])
        faces.append([last, last + i, last + i + 1])
    return {
        "shape": "polyhedron",
        "vertices": vertices,
        "faces": faces,
        "pos": [0, 0, 0],
        "rot": [0, 0, 0],
    }


class Body:
    """Small builders shared by the keyless chuck and hex collet variants."""

    def __init__(self, **kwargs):
        self.parts = []
        self.axis = kwargs["axis"]
        self.case = kwargs["housing"]
        self.accent = kwargs["accent"]

    def add(self, name, material, shape):
        self.parts.append({
            "name": name,
            "material": material,
            **shape,
        })

    def barrel(self, name, material, start, end, diameter, taper=None, **kwargs):
        facets = kwargs.get("facets", 48)
        offset = kwargs.get("offset", [0, 0])
        self.add(name, material, cylinder(
            diameter_mm=diameter,
            end_diameter_mm=diameter if taper is None else taper,
            length_mm=end - start,
            pos=[-self.axis + offset[0], start, offset[1]],
            facets=facets,
        ))

    def panel(self, name, material, points, width, **kwargs):
        bevel = kwargs.get("bevel", 0)
        middle = kwargs.get("middle", 0)
        section = outline([[-h, y] for y, h in points], depth_mm=width, bottom_mm=middle - width / 2)
        if bevel:
            section["bevel_mm"] = bevel
        self.add(name, material, section)

    def button(self, name, material, y, h, diameter, width, **kwargs):
        facets = kwargs.get("facets", 24)
        self.add(name, material, cylinder(
            diameter_mm=diameter,
            length_mm=width,
            pos=[-h, y, -width / 2],
            rot=[0, 0, 0],
            facets=facets,
        ))


def lower_body(body, **kwargs):
    width = kwargs["width_mm"]
    height = kwargs["height_mm"]
    shift = kwargs["grip_shift_mm"]
    shoe = kwargs["shoe_length_mm"]
    profile = kwargs["grip_profile"]
    rear = shift - kwargs.get('rear_overhang_mm', 8)
    front = rear + shoe
    is_compact = kwargs.get("housing_profile") == "compact"
    single_light = kwargs.get("housing_profile") == "single_light"
    if single_light:
        from . import single_light as vented
        vented.base(body, **kwargs)
    elif is_compact:
        from . import compact
        compact.base(body, **kwargs)
    else:
        # Broad, rounded shoe without any claim to the mating rail or latch tolerances.
        body.add("Battery shoe", "dark inset", loft(power=0.36, stations=[
            (0, rear + 3, front - 10, width - 8),
            (3, rear, front - 6, width - 2),
            (13, rear + 1, front, width),
            (17, rear + 2, front, width),
            (19, rear + 3, front - 1, width - 3),
        ]))
        body.add("Foot surround", body.case, loft(power=0.42, stations=[
            (16, rear + 1, front, width),
            (25, rear + 2, front - 2, width - 1),
            (30, rear + 4, front - 4, width - 4),
            (33, rear + 9, front - 8, width - 10),
        ]))
        body.panel("Mode pad", "black oxide", [(shift+44, 31), (front-12, 31),
                   (front-13, 34), (shift+44, 34)], 24, bevel=1)
        body.panel("Mode selector", body.accent, [(shift+49, 33), (shift+59, 33),
                   (shift+58, 36), (shift+50, 36)], 15, bevel=0.8)
        for n in range(5):
            y = rear + 14 + 7*n
            body.panel(f"Foot vent {n}", "vent", [(y, 18), (y+5, 18), (y+6, 22), (y+1, 22)], width-0.3)
    # The same hand section is stretched vertically between shoe and trigger.
    def station(row):
        h, back, nose, thickness = row
        return (33 + (h-33)*(height-98-33)/69, back+shift, nose+shift, thickness)
    body.add("Overmould grip", "grip rubber", loft(stations=[station(row) for row in profile]))
    ribbed_front = is_compact or single_light
    for n in range(20 if ribbed_front else 14):
        low = 39 + (3 if ribbed_front else 4.05) * n
        a, b = next((a, b) for a, b in zip(profile, profile[1:]) if a[0] <= low < b[0])
        t = (low - a[0]) / (b[0] - a[0])
        h, back, nose, thickness = station([x + (y-x)*t for x, y in zip(a, b)])
        if ribbed_front:
            back += 0.34*(nose-back)
            thickness *= 1.015
        body.add(f"Grip rib {n}", "dark inset", loft(stations=[
            (h, back+1, nose-1, thickness-1),
            (h+0.7, back+0.3, nose+0.65, thickness+0.75),
            (h+1.45, back+1, nose-1, thickness-1),
        ]))
    if single_light:
        vented.shoulder(body, **kwargs)
        return
    if is_compact:
        compact.shoulder(body, **kwargs)
        return
    def upper(points):
        return [(y+shift, height-distance) for y, distance in points]
    body.panel("Handle shoulder", body.case, upper([
        (13, 107), (46, 108), (54, 100), (68, 96), (67, 76), (83, 72),
        (80, 52), (68, 39), (9, 40), (3, 64), (14, 83),
    ]), 39, bevel=3)
    body.panel("Thumb rest", "grip rubber", upper([
        (18, 101), (48, 101), (58, 89), (54, 80), (43, 75), (39, 61),
        (19, 61), (11, 69), (19, 82),
    ]), 40, bevel=1.3)
    body.panel("Trigger", "dark inset", upper([
        (61, 98), (79, 98), (77, 92), (76.5, 85), (79, 73), (62, 69),
    ]), 24, bevel=2)
    body.panel("Reversing switch", body.accent, upper([
        (51, 71), (63, 71), (65, 69), (65, 66), (63, 64), (51, 64), (49, 66), (49, 69),
    ]), 42, bevel=0.9)
    for i, (y, depth) in enumerate(((11, 66), (75, 66), (26, 88))):
        body.button(f"Recess {i}", "dark inset", y+shift, height-depth, 5.4, 40.6)
        body.button(f"Fastener {i}", "black oxide", y+shift, height-depth, 3.4, 41, facets=6)


def motor(body, **kwargs):
    end = kwargs["motor_end_mm"]
    diameter = kwargs["head_diameter_mm"]
    axis = body.axis
    radius = diameter / 2
    body.barrel("Rear guard", "dark inset", 0, 5, diameter-15, diameter-3)
    body.barrel("Rear cap", "grip rubber", 4, 13, diameter)
    body.barrel("Motor shell", body.case, 12, end, diameter-1.9, diameter-1.6)
    body.barrel("End seam", "dark inset", 12, 13.5, diameter-0.8)
    # A flat identification panel, vent banks and raised fastener bosses sit on the motor.
    body.panel("Badge backing", "dark inset", [
        (11, axis-11), (end-4, axis-11), (end, axis-7), (end, axis+9),
        (end-4, axis+13), (10, axis+13), (8, axis+10), (8, axis-7),
    ], diameter-0.9, bevel=1.1)
    for n in range(3):
        for sign in (-1, 1):
            offset = sign * (14.5 + 3.9*n)
            reach = (radius**2 - offset**2)**0.5
            y = 16 + n
            body.panel(f"Cooling slot {sign} {n}", "vent", [
                (y, axis+offset-1.3), (y+6, axis+offset-1.3),
                (y+5, axis+offset+1.3), (y-1, axis+offset+1.3),
            ], 2*reach-0.2)
    for i, h in enumerate((axis-19, axis+19)):
        body.button(f"Cap screw {i}", "black oxide", 8, h, 4.5, diameter*0.76, facets=6)


def badge(body, **kwargs):
    """Raised block lettering on both faces of the motor plate."""
    depth = kwargs["head_diameter_mm"] / 2
    start = (kwargs["motor_end_mm"] + 8) / 2
    tone = kwargs.get("badge_finish", "lens")
    outlines = (
        [(0,0),(3.7,0),(5,1.4),(5,5.6),(3.7,7),(0,7)],
        [(0,0),(5,0),(5,1.4),(1.7,1.4),(1.7,2.9),(4.6,2.9),(4.6,4.2),(1.7,4.2),(1.7,5.6),(5,5.6),(5,7),(0,7)],
        [(0,7),(1.6,7),(2.1,2.6),(2.9,6),(4.1,6),(4.9,2.6),(5.4,7),(7,7),(5.9,0),(4.1,0),(3.5,3),(2.9,0),(1.1,0)],
        [(0,0),(1.8,0),(2.1,1.5),(3.9,1.5),(4.2,0),(6,0),(4,7),(2,7)],
        [(0,0),(5,0),(5,1.5),(1.8,1.5),(1.8,7),(0,7)],
        [(0,7),(5.6,7),(5.6,5.5),(3.7,5.5),(3.7,0),(1.9,0),(1.9,5.5),(0,5.5)],
    )
    for sign in kwargs.get("faces", (-1, 1)):
        for index, (offset, loop) in enumerate(zip((0, 5.6, 11.2, 18.6, 25.2, 30.3), outlines)):
            def convert(points):
                return [[-body.axis-h+1, start+sign*(offset+u-18)] for u, h in points]
            glyph = outline(convert(loop), bottom_mm=depth-0.85 if sign > 0 else -depth+0.15, depth_mm=0.7)
            if index == 0:
                glyph["holes"] = [convert([(1.7,1.4),(3.3,1.4),(3.3,5.6),(1.7,5.6)])]
            if index == 3:
                glyph["holes"] = [convert([(2.36,2.9),(3.64,2.9),(3,5.5)])]
            body.add(f"Badge {sign} {index}", tone, glyph)
        for i, h in enumerate((-3, 7)):
            body.panel(f"Keyline {sign} {i}", tone,
                       [(start-18, body.axis+h), (start+18, body.axis+h),
                        (start+18, body.axis+h+1), (start-18, body.axis+h+1)],
                       0.7, middle=sign*(depth-0.5))
        if kwargs.get("housing_profile") in ("compact", "single_light"):
            continue
        body.panel(f"Accent {sign}", body.accent,
                   [(start-8, body.axis-6.8), (start+6, body.axis-6.8),
                    (start+8, body.axis-5.3), (start-6, body.axis-5.3)],
                   0.7, middle=sign*(depth-0.5))


def impact(body, **kwargs):
    front = kwargs["body_length_mm"]
    end = kwargs["motor_end_mm"]
    diameter = kwargs["head_diameter_mm"]
    body.barrel("Hammer case", "satin alloy", end-1, front-21, diameter, 49)
    body.barrel("Nose bumper", "grip rubber", front-22, front-14, 50, 45)
    body.barrel("Worklight ring", "dark inset", front-15, front-13, 43)
    if kwargs.get("housing_profile") == "compact":
        from . import compact
        compact.lights(body, **kwargs)
    else:
        for n in range(3):
            a = 2*pi*n/3
            body.barrel(f"LED {n}", "lens", front-14, front-12.5, 6, offset=[-16*cos(a), 16*sin(a)])
    hex_drive(body, **kwargs)


def hex_drive(body, **kwargs):
    front = kwargs["body_length_mm"]
    reach = 15 if kwargs.get("housing_profile") == "single_light" else 14
    body.barrel("Hex drive spindle", "black oxide", front-reach, front-5, 18)
    body.barrel("Quick release collar", "dark inset", front-7, front-0.4, 22, 20, facets=32)
    for i in range(4):
        start = front-6+i*1.35
        body.barrel(f"Knurl band {i}", "black oxide", start, start+0.55, 22.5-i*0.4, facets=32)
    body.barrel("Collet face", "ground steel", front-0.6, front-0.15, 15)
    body.barrel("Hex recess marking", "vent", front-0.2, front,
                kwargs["drive_mm"] * 2 / 3**0.5, facets=6)


def drill(body, **kwargs):
    front = kwargs["body_length_mm"]
    end = kwargs["motor_end_mm"]
    diameter = kwargs["head_diameter_mm"]
    body.barrel("Gear case", body.case, end-1, front-94, diameter, 54)
    body.barrel("Torque collar", "dark inset", front-95, front-64, 56, 52, facets=32)
    body.barrel("Index band", "ground steel", front-68, front-64, 53)
    body.barrel("Chuck base", "black oxide", front-65, front-53, 49, 46)
    body.barrel("Keyless chuck", "grip rubber", front-54, front-14, 46, 37, facets=24)
    body.barrel("Chuck nose", "ground steel", front-15, front-0.2, 36, 27)
    body.barrel("Jaw opening marking", "vent", front-1, front, kwargs["drive_mm"])


def action(**kwargs):
    interface = kwargs["interface"]
    housing = kwargs.get("housing", "graphite")
    accent = kwargs.get("accent", "papaya")
    height = kwargs["height_mm"]
    diameter = kwargs["head_diameter_mm"]
    gap = kwargs["body_length_mm"] - kwargs["motor_end_mm"]
    profile = kwargs.get("housing_profile", "standard")
    if profile == "single_light" and (interface != "hex" or gap < 30):
        raise ValueError("The single-light profile needs a hex drive and at least 30 mm for the nose")
    if gap < (97 if interface == "chuck" else 24):
        raise ValueError("Insufficient length for nose")
    body = Body(axis=height-diameter/2, housing=housing, accent=accent)
    if profile == "one_plus":
        if interface != "chuck":
            raise ValueError("The ONE+ percussion profile needs a chuck")
        from . import percussion
        return percussion.build(body, **kwargs)
    if profile == "single_light":
        from . import single_light
        body.axis -= 2
        lower_body(body, **kwargs)
        single_light.motor(body, **kwargs)
        single_light.nose(body, **kwargs)
        hex_drive(body, **kwargs)
        if kwargs.get("badge", False):
            badge(body, faces=(-1,), **kwargs)
            single_light.markings(body, **kwargs)
        return body.parts
    lower_body(body, **kwargs)
    if kwargs.get("housing_profile") == "compact":
        from . import compact
        compact.motor(body, **kwargs)
    else:
        motor(body, **kwargs)
    if kwargs.get("badge", False):
        badge(body, **kwargs)
        if kwargs.get("housing_profile") == "compact":
            compact.markings(body, **kwargs)
    if interface == "chuck":
        drill(body, **kwargs)
    else:
        impact(body, **kwargs)
    return body.parts
