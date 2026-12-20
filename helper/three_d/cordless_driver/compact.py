"""Compact impact housing details from side, front and rear workshop views."""
from math import cos, pi, sin

from .working import loft
from helper.three_d.primitives import outline


def base(body, **kwargs):
    rear = kwargs["grip_shift_mm"] - kwargs["rear_overhang_mm"]
    front = rear + kwargs["shoe_length_mm"]
    width = kwargs["width_mm"]
    # Only the small central heel extends to the rear datum. Leave the underside open.
    body.add("Shoe tab", "dark inset", loft(power=0.42, stations=[
        (1, rear+1, rear+19, 20),
        (5, rear, rear+20, 22),
        (10, rear+2, rear+21, 25),
        (13, rear+6, rear+22, 26),
    ]))
    body.add("Battery shoe", "dark inset", loft(power=0.39, stations=[
        (7, rear+6, front-3, width-7),
        (11, rear+6, front, width),
        (16, rear+7, front, width),
        (20, rear+8, front-1, width-4),
    ]))
    for sign in (-1, 1):
        body.panel(f"Shoe edge {sign}", "dark inset", [
            (rear+8, 12), (rear+9, 2), (rear+14, 0), (front-13, 0),
            (front-4, 5), (front-2, 12),
        ], 10, middle=sign*(width/2-6), bevel=1.5)
    body.add("Foot surround", body.case, loft(power=0.43, stations=[
        (18, rear+7, front, width-2),
        (22, rear+7, front-1, width-3),
        (29, rear+8, front-3, width-8),
        (34, rear+11, front-6, width-15),
        (36, rear+14, front-10, width-24),
    ]))
    body.add("Grip flare", "grip rubber", loft(stations=[
        (31, rear+9, rear+60, 51),
        (37, rear+11, rear+52, 37),
        (44, rear+13, rear+47, 30),
    ]))
    body.panel("Mode pad", "dark inset", [(front-34,34),(front-10,34),(front-12,37),(front-34,37)], 34, bevel=1)
    body.panel("Mode selector", body.accent, [(front-31,36),(front-19,36),(front-20,39),(front-30,39)], 16, bevel=1)
    body.panel("Selector ridge", body.accent, [(front-30,38),(front-20,38),(front-21,40),(front-29,40)], 5, middle=3, bevel=0.6)
    for n in range(6):
        y = rear + 17 + n * 9
        body.panel(f"Shoe slot {n}", "vent", [(y,15),(y+6.5,15),(y+6,18.8),(y+0.5,18.8)], width-0.35)
    body.button("Clip socket", "black oxide", rear+26, 8, 6.6, width-1)
    body.button("Clip hole marking", "vent", rear+26, 8, 3.4, width-0.7)


def shoulder(body, **kwargs):
    height = kwargs["height_mm"]
    shift = kwargs["grip_shift_mm"]
    def panel(name, finish, points, width, bevel):
        body.panel(name, finish, [(y+shift, height-d) for y, d in points], width, bevel=bevel)
    panel("Handle shoulder", body.case, [
        (10,43),(81,42),(83,56),(82,73),(78,77),(66,79),(65,98),
        (57,103),(23,98),(21,87),(16,81),(9,74),(7,69),(8,61),
    ], 30, 3)
    panel("Thumb rest", "grip rubber", [
        (8,63),(30,62),(36,57),(44,58),(45,73),(61,85),(61,98),
        (54,103),(22,100),(21,88),(16,80),(8,73),(7,67),
    ], 31, 2)
    body.add("Rounded neck", "grip rubber", loft(power=0.85, stations=[
        (height-112, 14+shift, 54+shift, 29),
        (height-98, 17+shift, 58+shift, 31),
        (height-85, 16+shift, 56+shift, 30),
        (height-76, 10+shift, 55+shift, 32),
        (height-71, 5+shift, 59+shift, 34),
        (height-64, 5+shift, 61+shift, 36),
        (height-54, 9+shift, 62+shift, 41),
    ]))
    panel("Trigger shroud", "grip rubber", [
        (56,76),(77,73),(76,94),(68,100),(55,103),
    ], 26, 2)
    panel("Trigger", "dark inset", [
        (63,73),(82,74),(82,77),(79,82),(78,88),(80,98),(68,99),(62,96),
    ], 19, 1.6)
    panel("Reversing switch", body.accent, [
        (53,66),(64,66),(66,68),(65,72),(54,72),(52,70),
    ], 39, 1)
    body.button("Shoulder fastener", "black oxide", 41+shift, height-65, 4.5, 36, facets=6)


def motor(body, **kwargs):
    diameter = kwargs["head_diameter_mm"]
    end = kwargs["motor_end_mm"]
    axis = body.axis
    # Transform the loft so its stations follow the drive axis.
    def cover(name, material, stations, power):
        shape = loft(stations=stations, power=power)
        shape["vertices"] = [[-axis-y, -x, -z] for x, y, z in shape["vertices"]]
        body.add(name, material, shape)
    r = diameter/2
    body.barrel("Motor shell", body.case, 4, end, diameter-3, diameter-1.5)
    body.barrel("Crown", body.case, 19, end-3, 19, offset=[-r+9.5, 0])
    cover("Rear housing", "grip rubber", [
        (1, -r+6, r-5, diameter-19), (4, -r+2, r-1, diameter-10),
        (11, -r+2, r-1, diameter-9), (15, -r+5, r-4, diameter-10),
    ], 0.52)
    cover("Rear cap", "dark inset", [
        (0.7, -14, 14, diameter-10), (1, -17, 17, diameter-4),
        (4, -18, 18, diameter), (10, -17, 17, diameter-1),
    ], 0.54)
    cover("Rear badge", "grip rubber", [
        (0.35,-6,6,41), (0.6,-6.6,6.6,43), (2,-7,7,44),
    ], 0.4)
    for i in (-1, 1):
        for j in (-1, 1):
            offset = [i*diameter*0.333,j*diameter*0.34]
            body.barrel(f"Cap boss {i} {j}", "dark inset", 1.5, 17, 10.6, 10, offset=offset)
            body.barrel(f"Cap screw {i} {j}", "ground steel", 0.9, 2, 5.5, offset=offset)
            body.barrel(f"Cap socket {i} {j}", "vent", 0.8, 1.2, 2.9, facets=6, offset=offset)
    body.panel("Badge backing", "dark inset", [
        (10,axis-14),(end-1,axis-14),(end+2,axis-9),(end+2,axis+11),
        (end-1,axis+15),(12,axis+15),(9,axis+11),
    ], diameter-0.9, bevel=1.1)
    body.panel("Rear vent", "vent", [(7,axis-13),(10,axis-13),(10,axis+13),(7,axis+13)], diameter-0.6)
    for n, h in enumerate((-22,-16.8,16.8,22)):
        reach = (r*r-h*h)**0.5
        body.panel(f"Cooling slot {n}", "vent", [
            (22,axis+h-2),(27,axis+h-2),(27,axis+h+2),(22,axis+h+2),
        ], 2*reach-0.4)


def lights(body, **kwargs):
    front = kwargs["body_length_mm"]
    for n in range(3):
        angle = 2*pi*n/3
        offset = [19*cos(angle), 19*sin(angle)]
        body.barrel(f"Light bezel {n}", "grip rubber", front-21, front-13, 10, offset=offset)
        body.barrel(f"LED {n}", "graphite", front-13.5, front-12.7, 5.5, offset=offset)
    body.panel("Lower nose guard", "grip rubber", [
        (front-24,body.axis-15),(front-13,body.axis-15),
        (front-14,body.axis-36),(front-22,body.axis-37),
    ], 15, bevel=1.5)

def markings(body, **kwargs):
    """Small raised identification marks. Closed outlines keep CAD exports portable."""
    radius = kwargs["head_diameter_mm"]/2
    start = (kwargs["motor_end_mm"]+8)/2
    from .lettering import letters
    for i, letter in enumerate("LIMITED EDITION"):
        if letter == " ":
            continue
        glyph = outline([[(x+5*i-37)*0.52, (y-2.5)*0.67] for x,y in letters[letter]], depth_mm=0.55)
        if letter in "DO":
            glyph["holes"] = [[[(x+5*i-37)*0.52, (y-2.5)*0.67] for x,y in [(1,1),(3,1),(3,4),(1,4)]]]
        glyph["rot"] = [90,-90,0]
        glyph["pos"] = [-body.axis,0.55,0]
        body.add(f"Rear letter {i}", "ground steel" if i<7 else body.accent, glyph)
    for sign in (-1,1):
        for i, letter in enumerate("MCLAREN"):
            height = 0.87 if i in (0,2) else 0.66
            loop = [(start+sign*(0.73*(5*i+x-18)+0.23*y), body.axis-9+y*height)
                    for x,y in letters[letter]]
            body.panel(f"Edition {sign} {i}", "ground steel", loop, 0.7, middle=sign*(radius-0.5))
        loop = [(start+sign*x, body.axis+h) for x,h in [(10,-4.7),(15,-4),(16,-4.3),(13.5,-7),(14,-5.3)]]
        body.panel(f"Accent {sign}", body.accent, loop, 0.7, middle=sign*(radius-0.5))
