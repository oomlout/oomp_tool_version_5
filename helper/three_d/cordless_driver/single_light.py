"""Round rear cover, lower lamp and open battery shoe for single-light impacts."""
from math import cos, pi, sin

from helper.three_d.primitives import outline
from .working import loft


def rounded(left, low, right, high, radius):
    """Outline in local panel coordinates, including tangent ends."""
    r = min(radius, (right-left)*0.49, (high-low)*0.49)
    points = []
    for index, (u, v) in enumerate(((right-r,high-r), (left+r,high-r),
                                      (left+r,low+r), (right-r,low+r))):
        for step in range(5):
            a = pi*(index/2 + step/8)
            points.append((u + r*cos(a), v + r*sin(a)))
    return points


def rear_panel(body, name, material, points, **kwargs):
    back = kwargs.get("back", 4)
    face = kwargs.get("face", 1)
    shape = outline([list(point) for point in points], depth_mm=back-face)
    shape["rot"] = [90,-90,0]
    shape["pos"] = [-body.axis,back,0]
    body.add(name, material, shape)


def base(body, **kwargs):
    rear = kwargs["grip_shift_mm"] - kwargs["rear_overhang_mm"]
    front = rear + kwargs["shoe_length_mm"]
    width = kwargs["width_mm"]
    yellow = body.case
    # The yellow bridge sits over an open recess. Separate lips leave the underside visible.
    body.add("Battery shoe", yellow, loft(power=0.35, stations=[
        (7, rear+6, front-4, width-6),
        (10, rear+5, front, width-2.4),
        (15, rear+6, front, width-2.3),
        (19, rear+7, front-2, width-4),
    ]))
    for sign in (-1,1):
        body.panel(f"Yellow edge {sign}", yellow, [
            (rear+7,13), (rear+8,3), (rear+14,0), (front-13,0),
            (front-9,1), (front-2,8), (front-2,13),
        ], 5.8, middle=sign*(width/2-4), bevel=1)
        body.panel(f"Rear lug {sign}", yellow,
                   rounded(rear,10,rear+12,20,4), 4.3, middle=sign*10, bevel=0.7)
    body.button("Heel hinge", yellow, rear+4.3, 14.8, 7, 22)
    body.button("Heel pin", "black oxide", rear+4.3, 14.8, 4.5, 24.6)
    body.add("Foot surround", "grip rubber", loft(power=0.42, stations=[
        (11, rear+6, front-1, width-0.7),
        (18, rear+6, front-1, width-0.45),
        (20, rear+6, front-1, width),
        (24, rear+6, front-2, width-2),
        (29, rear+8, front-4, width-7),
        (34, rear+11, front-7, width-13),
        (38, rear+14, front-12, width-23),
    ]))
    body.add("Upper shoe insert", yellow, loft(power=0.38, stations=[
        (31, front-29, front-4, width-19),
        (36, front-29, front-7, width-20),
        (39, front-27, front-10, width-26),
    ]))
    body.add("Rear heel", yellow, loft(power=0.38, stations=[
        (0.3, rear+12, rear+19, width-18), (2, rear+7, rear+23, width-12),
        (10, rear+5.5, rear+23, width-8), (15, rear+6, rear+22, width-6),
    ]))
    body.add("Heel flare", "grip rubber", loft(stations=[
        (26, rear+6, rear+60, 48), (36, rear+11, rear+53, 39),
        (43, rear+14, rear+48, 32),
    ]))
    for sign in (-1,1):
        body.panel(f"Lower edge protector {sign}", "grip rubber", [
            (rear+8,17),(rear+12,4),(rear+17,2),(front-13,2),
            (front-4,11),(front-3,17),
        ], 4, middle=sign*(width/2-2.7), bevel=1)
    body.panel("Vent frame", yellow, rounded(rear+18,14,rear+63,17.5,1.7), width-0.12)
    for i in range(5):
        start = rear+19+i*8.8
        body.panel(f"Foot vent {i}", "vent", rounded(start,14.7,start+7.4,16.8,0.5), width)
    body.button("Shoe pin", "dark inset", front-9, 14.3, 5.6, width-0.1)
    # The attachment boss is visible on the plate side, without a fitted belt hook.
    body.panel("Clip boss", "dark inset", rounded(rear+15,3,rear+51,13.7,4),
               4.5, middle=width/2-2.55, bevel=0.9)
    body.panel("Clip socket", yellow, rounded(rear+27,4.2,rear+39,11.6,1.2),
               1.3, middle=width/2-0.7)
    body.button("Clip hole marking", "black oxide", rear+33, 8, 3, width)


def shoulder(body, **kwargs):
    height = kwargs["height_mm"]
    yellow = body.case
    offset = height-197
    def section(name, finish, points, width, bevel=0):
        body.panel(name, finish, [(y,h+offset) for y,h in points], width, bevel=bevel)
    section("Grip surround", "grip rubber", [
        (12,145),(34,155),(76,151),(80,101),(76,97),
        (71,95),(67,90),(64,86),(55,84),(43,92),
        (37,96),(28,100),(28,119),(24,125),(14,130),
    ], 32, 2.2)
    body.add("Rear palm rest", "grip rubber", loft(power=0.78, stations=[
        (89+offset,26,66,30), (102+offset,28,67,31), (119+offset,27,62,31),
        (126+offset,22,63,33), (131+offset,12,64,36),
        (137+offset,9,65,39), (146+offset,10,66,43),
    ]))
    section("Yellow trigger bridge", yellow, [
        (44,158),(108,157),(109,140),(105,126),(103,124),(87,124),
        (82,122),(80,115),(81,103),(82,98),(79,98),(76,105),
        (60,106),(55,110),(55,140),(49,142),(40,143),
    ], 33, 1.6)
    section("Trigger lip", yellow, [
        (73,105),(78,98),(81,97),(82,99),(79,105),(78,120),(83,126),(72,126),
    ], 23, 1)
    section("Curved trigger", "dark inset", [
        (78,126),(99,126),(98,123),(94,120),(92,115),(92,108),
        (93.4,101),(92,99),(80,100),(78,104),
    ], 18.5, 1.8)
    section("Reversing switch", "vent", rounded(68,127,81,133.5,3), 38, 0.6)
    body.button("Bridge socket", "dark inset", 93, 130.5+offset, 5.7, 34)
    body.button("Bridge screw", "black oxide", 93, 130.5+offset, 3.3, 34.4, facets=6)
    for n in range(11):
        h = 109 + 1.55*n
        section(f"Shoulder rib {n}", yellow, [(59,h),(71,h),(71,h+0.7),(59,h+0.7)], 33.5)
    # A curved palm surface hides the inner edges of the narrow side inlays.
    body.add("Palm rubber", "grip rubber", loft(power=0.48, stations=[
        (33+offset, 17, 53, 34), (42+offset, 18.2, 51, 31.7),
        (56+offset, 18.5, 52, 31.7), (67+offset, 18.6, 55, 32.2),
        (78+offset, 20.1, 58, 32.1), (92+offset, 25, 62, 31.7),
        (102+offset, 27, 65, 31.4), (118+offset, 26, 59, 31.3),
        (124+offset, 25, 54, 32),
    ]))
    def inlay(name, finish, points, reach):
        for sign in (-1, 1):
            body.panel(f"{name} {sign}", finish, [(y,z+offset) for y,z in points],
                       5, middle=sign*(reach-2.5))
    # The thin yellow dividing line follows the rubber grip down from the switch.
    inlay("Yellow piping", yellow, [
        (39,144),(50,144),(51,143),(51,108),(49,105),(41,104),
        (36,102),(32,98),(27,80),(25,78),(23,80),(25,81),
        (30,99),(34,103),(40,106),(48,107),(49,109),(49,142),(39,142),
    ], 16.55)
    inlay("Grip inlay", yellow, [(33,64),(30,69),(40,96),(43,98),(49,98),(38,65),(36,62)], 16.85)
    inlay("Heel inlay", yellow, [
        (22,66),(27,63),(34,54),(34,40),(32,38),(26,38),(26,53),
        (30,55),(26,61),(22,64),
    ], 16.2)
    for n in range(3):
        inlay(f"Heel inset {n}", "brass", rounded(28,40+4*n,32,43+4*n,0.4), 16.35)
    for n, (position, z) in enumerate(((25,71),(54,66))):
        body.button(f"Grip socket {n}", "dark inset", position, z+offset, 5.7, 33.2)
        body.button(f"Grip screw {n}", "black oxide", position, z+offset, 3, 33.6, facets=6)
    for n, (h, back) in enumerate(((60,18.5),(73,19.1))):
        body.add(f"Palm seam {n}", yellow, loft(power=0.48, stations=[
            (h+offset,back+0.3,39,23), (h+offset+0.6,back-0.4,39,25),
            (h+offset+1.35,back-0.3,39,25), (h+offset+1.65,back+0.2,39,23),
        ]))


def motor(body, **kwargs):
    diameter = kwargs["head_diameter_mm"]
    end = kwargs["motor_end_mm"]
    a = body.axis
    yellow = body.case
    r = diameter/2
    body.barrel("Rear cap", "grip rubber", 1.6, 9, diameter-6, diameter)
    body.barrel("Cap perimeter", "dark inset", 8.5, 14.5, diameter-2.4, diameter-2.9)
    body.barrel("Motor shell", yellow, 12, end+1, diameter-1.9, diameter-1.6)
    body.barrel("Gear case joint", yellow, end-8, end-0.4, diameter-1.6, diameter-1)
    # Superelliptic cover face with upper and lower yellow air inlets.
    rear_panel(body, "Cap centre", "dark inset", rounded(-r+3,-14,r-3,14,6), back=11, face=1)
    rear_panel(body, "Rear yellow rim", yellow, rounded(-19.5,-8.8,19.5,8.8,2.6), face=0.65)
    rear_panel(body, "Rear black plate", "vent", rounded(-18,-7.1,18,7.1,2), face=0.3)
    for sign in (-1,1):
        rear_panel(body, f"Cap inlet {sign}", yellow,
                   [(u,v*sign) for u,v in [(-12,16),(12,16),(9,18.6),(4,20),(0,20.4),(-5,20),(-9,18.6)]],
                   face=1.3)
        for side in (-1,1):
            rear_panel(body, f"Inlet opening {sign} {side}", "vent",
                       [(u*side,v*sign) for u,v in [(2,16.7),(9.6,16.7),(6,18.2),(2,18.8)]],
                       face=1.1)
    body.panel("Top protection", "grip rubber", rounded(9,a+24,61,a+29.2,2.2), 22, bevel=1.5)
    body.panel("Crown stripe", yellow, rounded(19,a+28,51,a+29.6,0.7), 5)
    # Dark overmould covers the top and lower edges of the yellow motor housing.
    for sign in (-1,1):
        guard = [
            (a+sign*11, 6, 60, diameter*0.90),
            (a+sign*15, 5, 64, diameter*0.88),
            (a+sign*21, 5.5, 64, diameter*0.74),
            (a+sign*26, 8, 62, diameter*0.53),
            (a+sign*28, 10, 58, diameter*0.37),
        ]
        body.add(f"Motor guard {sign}", "grip rubber", loft(power=0.35, stations=sorted(guard)))
        for i, (u, v) in enumerate(((12,26),(57,25))):
            if sign == -1 and i == 1:
                continue
            h = a+sign*v
            body.button(f"Screw collar {sign} {i}", "grip rubber", u, h, 9.5, diameter*0.44)
            body.button(f"Screw pocket {sign} {i}", "vent", u, h, 5.5, diameter*0.485)
            body.button(f"Motor bolt {sign} {i}", "black oxide", u, h, 3.1, diameter*0.50, facets=6)
        for i, u in enumerate((14,38)):
            body.panel(f"Cooling rim {sign} {i}", yellow,
                       [(u,a+sign*17),(u+12,a+sign*17),(u+12,a+sign*21),
                        (u+2,a+sign*21)], diameter*0.818)
            body.panel(f"Cooling slot {sign} {i}", "vent",
                       [(u+1.8,a+sign*17.6),(u+11.4,a+sign*17.6),(u+11.4,a+sign*20.3),
                        (u+3,a+sign*20.3)], diameter*0.822)
    shield = [
        (a+sign*z, 8+z*0.19, end-7-z*0.08, diameter-shrink)
        for z, shrink in ((15.5,9),(13.6,3),(10,1.5)) for sign in (-1,1)
    ]
    body.add("Side shield", yellow, loft(power=0.21, stations=sorted(shield)))
    for i in range(6):
        h = a-12.6+i*4.5
        body.panel(f"Rear louvre {i}", "vent", rounded(10.8,h,17,h+2.8,0.75), diameter-1)
    body.panel("Face plate", yellow, rounded(18,a-13,end-11,a+13,2.5), diameter-0.64, bevel=0.7)


def nose(body, **kwargs):
    front = kwargs["body_length_mm"]
    end = kwargs["motor_end_mm"]
    axis = body.axis
    diameter = kwargs["head_diameter_mm"]
    body.barrel("Hammer case", "satin alloy", end-0.8, front-24, diameter-1.2, diameter-9)
    body.panel("Case skirt", "satin alloy", [
        (end,axis-10),(front-24,axis-8),(front-26,axis-30),
        (end+3,axis-30),(end,axis-27),
    ], 37, bevel=2)
    body.panel("Hammer case insert", "grip rubber", rounded(end-1,axis-15,end+10,axis+15,3), diameter-0.8, bevel=1)
    body.panel("Casting pad", "bright steel", rounded(end+13,axis-7,end+27,axis+7,1.5), diameter-4, bevel=0.8)
    body.barrel("Nose bumper", "grip rubber", front-25, front-17, diameter-8, 43)
    body.barrel("Bumper lip", "dark inset", front-18, front-16, 44, 41)
    body.barrel("Inner nose", "grip rubber", front-17, front-14.2, 37, 30)
    body.barrel("Bit holder seat", "ground steel", front-15, front-13.7, 26)
    body.panel("Lower worklight", "dark inset", [
        (front-32,axis-19),(front-15,axis-18),(front-18,axis-30),
        (front-22,axis-39),(front-33,axis-39),
    ], 14, bevel=1.4)
    body.barrel("Light bezel", "vent", front-28, front-19.5, 8, offset=[33,0])
    body.barrel("LED 0", "lens", front-20, front-19, 3.6, offset=[33,0])

def markings(body, **kwargs):
    from .lettering import letters
    diameter = kwargs["head_diameter_mm"]
    model = kwargs.get("plate_code", "")
    axis = body.axis
    yellow = body.case
    depth = diameter/2
    # Two-line rear legend, simplified ID plate, no fabricated regulatory or serial codes.
    def word(text, name, material, **options):
        size = options["size"]
        origin = options["origin"]
        rear = options.get("rear", False)
        slope = options.get("slope", 0)
        face = options.get("face", depth-0.08)
        sign = options.get("side", 1)
        for i, char in enumerate(text):
            def convert(points):
                loop = []
                for u, v in points:
                    along = (u + 5*i - (len(text)*5-1)/2)*size
                    rise = (v-2.5)*size
                    x = origin[0] + sign*(along*cos(slope) - rise*sin(slope))
                    y = origin[1] + along*sin(slope) + rise*cos(slope)
                    loop.append([x,y] if rear else [-y,x])
                return loop
            if char == " ":
                continue
            points = letters[char]
            if char == "R":
                points = [(0,0),(1,0),(1,2),(2,2),(3,0),(4,0),(3,2),(4,2),(4,5),(0,5)]
            bottom = face-0.48 if sign>0 else -face
            glyph = outline(convert(points), bottom_mm=0 if rear else bottom, depth_mm=0.48)
            holes = []
            if char in "OD0":
                holes.append(convert([(1,1),(3,1),(3,4),(1,4)]))
            if char in "B68":
                holes.append(convert([(1,0.9),(3,0.9),(3,2),(1,2)]))
            if char in "B89R":
                holes.append(convert([(1,3),(3,3),(3,4.1),(1,4.1)]))
            if holes:
                glyph["holes"] = holes
            if rear:
                glyph["rot"] = [90,-90,0]
                glyph["pos"] = [-axis,0.48,0]
            body.add(f"{name} {i}", material, glyph)
    word("BRUSHLESS", "Rear upper", yellow, size=0.67, origin=(0,2.1), rear=True)
    word("MOTOR", "Rear lower", "lens", size=0.7, origin=(0,-2.2), rear=True)
    word("DEWALT", "Maker", "dark inset", size=0.71, origin=(32,axis+7.9))
    word(model, "Model number", "dark inset", size=0.56, origin=(30,axis+2.4))
    word("18V", "Voltage", "dark inset", size=0.52, origin=(25,axis-2.2))
    for sign in (-1,1):
        word("BRUSHLESS", f"Grip trim {sign}", "dark inset", size=0.53,
             origin=(39.7,body.axis-85), face=17.05, slope=1.24 if sign>0 else -1.24, side=sign)
    for n in range(4):
        y = 48+5*n
        body.panel(f"Plate key {n}", "dark inset", rounded(y,axis+4,y+3.2,axis+9,0.5),
                   0.42, middle=depth-0.3)
    for i, (h, length) in enumerate(((10.6,22),(5.2,22),(-5.3,28),(-7.4,22),(-9.5,25))):
        body.panel(f"Plate rule {i}", "dark inset", rounded(21,axis+h,21+length,axis+h+0.51,0.2),
                   0.42, middle=depth-0.3)
