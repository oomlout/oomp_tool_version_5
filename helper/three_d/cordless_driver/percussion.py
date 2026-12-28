"""ONE+ percussion drill, independent gear case, mode ring, clutch and chuck."""
from math import cos, pi, sin

from helper.three_d.one_plus import deck, foot, handle, inset, lettering
from helper.three_d.primitives import outline
from .single_light import rear_panel, rounded


def head(body, **kwargs):
    joint = kwargs["motor_end_mm"]
    axis = body.axis
    height = kwargs["height_mm"]
    width = kwargs["head_diameter_mm"]
    half = width/2
    lime = body.case
    selector = kwargs["selector_mm"]
    body.barrel("Rear cap","charcoal",0.6,12,width-8,width)
    body.barrel("Motor core",lime,11,joint+1,width)
    body.panel("Lower casing","charcoal",[
        (4,axis-15),(11,axis+8),(joint+5,axis+6),(joint+26,axis-17),
        (joint+20,axis-37),(22,axis-37),(16,axis-29),(7,axis-27),
    ],width-5,bevel=4)
    body.panel("Motor shell",lime,[
        (3,axis+16),(10,axis+27),(joint-2,axis+27),(joint+3,axis+23),
        (joint+3,axis-23),(39,axis-23),(28,axis-20),(10,axis-4),
    ],width-1,bevel=5)
    body.panel("Crown",lime,rounded(selector-31,axis+14,joint+2,height-1.5,4),
               40,bevel=3.5)
    deck(body,"Selector bed","charcoal",rounded(selector-29,-14,selector+17,14,5),height-4,height-1)
    deck(body,"Gear window","satin alloy",rounded(selector-10,-9,selector+11,9,3),height-1.3,height-0.7)
    deck(body,"Second gear","graphite",
         [(selector+x,z) for x,z in [(-3,-2),(-3,2),(-6,2),(-6,-1),(-7,-1),(-7,2),
                                     (-8,2),(-8,-2),(-5,-2),(-5,1),(-4,1),(-4,-2)]],
         height-1,height-0.56)
    deck(body,"Speed switch","grip rubber",rounded(selector-1,-8,selector+10,8,3),height-0.9,height)
    for i in range(3):
        deck(body,f"Speed ridge {i}","graphite",rounded(selector+1+3*i,-7,selector+2+3*i,7,0.3),
             height-0.32,height)
    for i,y in enumerate((19,27)):
        deck(body,f"Top vent {i}","vent",rounded(y,-11,y+4,11,1),axis+20,axis+27.24)
    rear_panel(body,"Rear rim",lime,rounded(-17,-9,17,11,7),face=0.35)
    rear_panel(body,"Rear badge","graphite",rounded(-16,-8,16,10,6),face=0.16)
    rear_panel(body,"Rear R","vent",[(-4,-5),(-4,7),(4,7),(4,0),(1,0),(5,-5),(2,-5),
                                      (-2,0),(-2,-5)],face=0.04)
    rear_panel(body,"Rear counter","graphite",[(-2,2),(2,2),(2,5),(-2,5)],face=0)
    for sign in (-1,1):
        face = half-0.1
        inset(body,f"Side casting {sign}",lime,[(12,axis+17),(joint,axis+17),
              (joint,axis-21),(40,axis-21),(13,axis+4)],side=sign,face=face,depth=5)
        inset(body,f"Vent strip {sign}","vent",rounded(22,axis+12,66,axis+14.6,0.5),
              side=sign,face=half,depth=3)
        for i in range(5):
            y,h = 27+i*3.75,axis+5-i*4
            for j in range(2):
                a = y+j*8
                inset(body,f"Louvre {sign} {i} {j}","vent",[(a,h),(a+6.5,h),(a+9,h-2.7),(a+2.5,h-2.7)],
                      side=sign,face=half,depth=3)
        for i in range(4):
            y,h = 12+i*4,axis-5-i*4
            inset(body,f"Rear slot {sign} {i}","vent",[(y,h),(y+5,h),(y+8,h-3),(y+3,h-3)],
                  side=sign,face=half-2,depth=8)
        inset(body,f"Badge {sign}","dark inset",rounded(53,axis-10,joint-1,axis+10,2),
              face=half+0.1,side=sign,depth=3)
        if sign < 0:
            lettering(body,"Brand","RYOBI",centre=((joint+52)/2,axis),size=2.36,width=1.79,
                      side=sign,face=half+0.35)
        else:
            lettering(body,"Plate model",kwargs["plate_code"],centre=(joint-12,axis+4.5),
                      size=0.9,width=0.65,face=half+0.36)
            lettering(body,"Plate name","RYOBI",centre=(65,axis+4.4),size=0.93,width=0.76,face=half+0.36)
            lettering(body,"Plate rating","18V",centre=(63,axis-3.5),size=0.94,face=half+0.36)
            for i in range(3):
                inset(body,f"Plate rule {i}","ground steel",rounded(73,axis-2-i*2,100-i*4,axis-1.4-i*2,0.2),
                      face=half+0.27,depth=0.45)
        inset(body,f"Reverse {sign}","satin alloy",[(joint-20,axis-25),(joint,axis-25),
              (joint-3,axis-29),(joint-17,axis-29)],side=sign,face=half-1,depth=6)
    for i,(y,h) in enumerate(((11,19),(11,-18),(44,24),(joint+5,24),(joint+5,-28))):
        inset(body,f"Housing screw {i}","black oxide",rounded(y-3,h+axis-3,y+3,h+axis+3,3),
              face=half-2.2,depth=10)


def nose(body, **kwargs):
    length = kwargs["body_length_mm"]
    joint = kwargs["motor_end_mm"]
    clutch = kwargs["clutch_mm"]
    chuck = kwargs["chuck_start_mm"]
    diameter = kwargs["chuck_diameter_mm"]
    opening = kwargs["mouth_mm"]
    axis = body.axis
    body.barrel("Mode ring","graphite",joint-0.8,clutch+0.4,59,58)
    body.barrel("Torque scale","dark inset",clutch,chuck-16,59,58)
    body.barrel("Fluted collar","charcoal",chuck-17,chuck+0.4,57,51)
    for i in range(12):
        angle = i*pi/6
        body.barrel(f"Clutch rib {i}","grip rubber",chuck-17,chuck-1,5,2.8,
                    offset=[26*cos(angle),26*sin(angle)],facets=12)
        # Tangential markings around the scale. Rotate about the drive line.
        start = len(body.parts)
        lettering(body,f"Torque {i}",str(2*(i+1)),centre=(clutch+4,0),
                  face=29.55,size=0.8,width=0.66,paint="satin alloy")
        for item in body.parts[start:]:
            item["rot"] = [0,-60+30*i,0]
            item["pos"] = [-axis+item["pos"][2]*sin(angle-pi/3),0,item["pos"][2]*cos(angle-pi/3)]
    body.barrel("Lime band",body.case,chuck-1,chuck+4,diameter)
    body.barrel("Keyless chuck","black oxide",chuck+3,length-14,diameter-0.45,facets=96)
    for i in range(72):
        angle = i*pi/36
        radius = diameter/2-0.55
        body.barrel(f"Knurl {i}","charcoal",chuck+10,length-15,1.1,
                    offset=[radius*cos(angle),radius*sin(angle)],facets=8)
    body.barrel("Ferrule","black oxide",length-14.5,length-5,diameter,29)
    # Recess the jaws behind the actual annular metal endpoint.
    def circle(r):
        return [[r*cos(i*pi/32),r*sin(i*pi/32)] for i in range(64)]
    rim = outline(circle(14.2),depth_mm=5.4)
    rim["holes"] = [circle(opening/2)]
    rim["rot"] = [-90,0,0]
    rim["pos"] = [-axis,length-5.4,0]
    body.add("Chuck nose","bright steel",rim)
    body.barrel("Recess","vent",length-6,length-4.7,opening+1)
    for i in range(3):
        body.barrel(f"Jaw {i}","ground steel",length-5,length-1.4,4.4,
                    offset=[opening/2*cos(i*2*pi/3),opening/2*sin(i*2*pi/3)],facets=5)


def build(body, **kwargs):
    axis = kwargs["axis_mm"]
    height = kwargs["height_mm"]
    if not (axis+30 <= height and kwargs["motor_end_mm"] < kwargs["clutch_mm"]
            < kwargs["chuck_start_mm"]-19 < kwargs["body_length_mm"]-46):
        raise ValueError("Check crown height and head stations")
    body.axis = axis
    foot(body,foot_light=True,**kwargs)
    handle(body,**kwargs)
    head(body,**kwargs)
    nose(body,**kwargs)
    body.panel("Trigger guard",body.case,[(71,axis-30),(121,axis-30),(119,axis-39),
               (97,axis-39),(94,axis-65),(89,axis-67),(78,axis-51)],34,bevel=2)
    body.panel("Trigger","vent",[(93,axis-35),(115,axis-36),(109,axis-42),
               (107,axis-51),(111,axis-62),(97,axis-63),(92,axis-57)],21,bevel=2)
    for sign in (-1,1):
        inset(body,f"Shoulder flash {sign}",body.case,[(23,axis-34),(62,axis-34),
              (84,axis-52),(80,axis-57),(58,axis-37),(23,axis-37)],side=sign,face=22,depth=10)
    return body.parts
