"""Shared ONE+ exterior details. Coordinates of tool elevations are (forward, up)."""
from math import cos, pi, sin

from helper.three_d.primitives import outline
from helper.three_d.cordless_driver.single_light import rounded
from helper.three_d.cordless_driver.working import loft
from helper.three_d.battery_pack.markings import word


def stadium(start, end, width, **kwargs):
    """Round heel and tighter corners at the other end, for the pack and its receiver."""
    radius = kwargs.get("corner", 4)
    half = width/2
    points = []
    for x,y,r,index in ((end-radius,half-radius,radius,0),
                        (start+half,0,half,1), (start+half,0,half,2),
                        (end-radius,-half+radius,radius,3)):
        for i in range(9):
            if index == 2 and i == 0:
                continue
            a = (index+i/8)*pi/2
            points.append([x+r*cos(a),y+r*sin(a)])
    return points


def deck(body, name, material, points, lower, upper, **kwargs):
    holes = kwargs.get("holes", [])
    shape = outline(points, depth_mm=upper-lower)
    shape["rot"] = [0,-90,0]
    shape["pos"] = [-lower,0,0]
    # After rotation local x is across and local y runs forward.
    shape["points"] = [[z,y] for y,z in points]
    if holes:
        shape["holes"] = [[[z,y] for y,z in ring] for ring in holes]
    body.add(name,material,shape)


def inset(body, name, material, points, **kwargs):
    side = kwargs.get("side", 1)
    face = kwargs["face"]
    depth = kwargs.get("depth", 1)
    body.panel(name,material,points,depth,middle=side*(face-depth/2))


def lettering(body, name, text, **kwargs):
    centre = kwargs["centre"]
    side = kwargs.get("side", 1)
    face = kwargs["face"]
    size = kwargs.get("size", 1)
    paint = kwargs.get("paint", "lens")
    slope = kwargs.get("slope", 0)
    width = kwargs.get("width", size)
    # Reuse the pack glyphs, counters and letter spacing on both tool faces.
    class Face:
        def panel(self, label, finish, points, a, b, **options):
            def convert(loop):
                return [[-centre[1]-x*sin(slope)-h*cos(slope),
                         centre[0]+x*cos(slope)-h*sin(slope)] for x,h in loop]
            glyph = outline(convert(points), bottom_mm=min(a,b), depth_mm=abs(a-b))
            if options["holes"]:
                glyph["holes"] = [convert(loop) for loop in options["holes"]]
            body.add(label,finish,glyph)
    word(Face(),name,text,centre=(0,0),size=(width,size),paint=paint,
         side=-side,face=-face,near=0.5-face)


def foot(body, **kwargs):
    rear = kwargs["heel_mm"]
    width = kwargs["width_mm"]
    toe = rear+kwargs["shoe_length_mm"]
    centre = rear+kwargs["socket_offset_mm"]
    socket_width = kwargs["socket_width_mm"]
    socket_length = kwargs["socket_length_mm"]
    lamp = kwargs.get("foot_light",False)
    lime = body.case
    w = width/2
    bore = stadium(centre-socket_length/2,centre+socket_length/2,socket_width)
    outside = stadium(rear,toe,width,corner=12)
    inside = stadium(rear+3,toe-3,width-6,corner=10)
    deck(body,"Shoe rim",lime,outside,0,1.3,holes=[inside])
    deck(body,"Shoe wall",lime,stadium(rear+0.28,toe-0.28,width-0.56,corner=12),
         0.82,9,holes=[stadium(rear+2.85,toe-2.85,width-5.7,corner=10)])
    deck(body,"Socket plate",lime,stadium(rear+0.4,toe-0.4,width-0.8,corner=12),
         7.5,13,holes=[bore])
    deck(body,"Socket walls",lime,stadium(centre-25,centre+26,46,corner=7),12,23,holes=[bore])
    deck(body,"Socket shadow","vent",stadium(centre-21,centre+22,40),21.7,23.5)
    deck(body,"Contact bridge","dark inset",rounded(centre-3,-16,centre+2,16,1),14,22)
    for sign in (-1,1):
        deck(body,f"Contact tab {sign}","ground steel",
             rounded(centre-3,sign*10-2,centre+2,sign*10+2,0.4),13.7,16)
    deck(body,"Toe shelf",lime,rounded(toe-48,-w+4,toe-5,w-4,9),4,10)
    deck(body,"Heel crown",lime,stadium(rear+5,centre+32,width-8,corner=8),12,20,holes=[bore])
    deck(body,"Toe ramp",lime,rounded(centre+22,-w+5,toe-6,w-5,8),11,17)
    for sign in (-1,1):
        edge = w-0.1
        badge = centre+20
        inset(body,f"Foot surround {sign}",lime,
              [(badge-18,0.6),(badge+18,0.6),(badge+15,13),(badge-15,13)],
              side=sign,face=edge,depth=6)
        inset(body,f"Foot badge {sign}","charcoal",rounded(badge-13,2,badge+13,11,2),
              side=sign,face=w-0.04,depth=0.6)
        lettering(body,f"Foot mark {sign}","ONE+",centre=(badge,6.5),
                  size=1.1,face=w,paint=lime,side=sign)
    if lamp:
        body.panel("Lamp hood",lime,[(toe-37,14),(toe-8,14),(toe-4,21),
                   (toe-10,28),(toe-28,23)],35,bevel=2)
        body.panel("Lamp bezel","charcoal",[(toe-9,17),(toe-4,17),(toe-3,21),
                   (toe-8,26),(toe-11,23)],19,bevel=1)
        body.panel("Work light","lens",[(toe-6,18),(toe-2.7,19),(toe-3,22),
                   (toe-7,25),(toe-9,22)],13,bevel=0.8)


def handle(body, **kwargs):
    stations = kwargs["grip_profile"]
    anchors = kwargs["grip_screws"]
    lime = body.case
    y = kwargs["heel_mm"]+kwargs["socket_offset_mm"]
    body.add("Handle heel",lime,loft(stations=[
        (19.1,y-23,y+26,44),(24,y-21,y+24,41),(33,y-19,y+18,36),
        (54,y-19,y+12,32),(61,y-16,y+10,29),
    ]))
    body.add("Grip overmould","grip rubber",loft(stations=stations,power=0.53))
    for side in (-1,1):
        for i,(a,b) in enumerate(zip(stations[1:-2],stations[2:-1])):
            h0,y0,_,w0 = a
            h1,y1,_,w1 = b
            if h1-h0 < 2:
                continue
            face = min(w0,w1)/2+0.13
            inset(body,f"Palm trim {side} {i}","graphite",
                  [(y0+11,h0),(y0+12,h0),(y1+12,h1),(y1+11,h1)],
                  face=face,side=side,depth=3)
    for i,(station,height,face) in enumerate(anchors):
        for label,r,offset,mat in (("Socket",3.5,0,"vent"),("Screw",2.3,0.15,"black oxide")):
            inset(body,f"Handle {label} {i}",mat,
                  rounded(station-r,height-r,station+r,height+r,r),face=face+offset,depth=4)
