"""The stock enters a notched, sloping heater housing. The shoe stays horizontal."""
from math import cos, pi, radians, sin

from helper.three_d.cordless_driver.working import Body
from helper.three_d.cordless_driver.single_light import rounded
from helper.three_d.one_plus import foot, handle, inset, lettering, deck
from helper.three_d.preview import preview as project_preview
from helper.three_d.primitives import outline


def tube(body, name, finish, start, stop, radius, bore):
    def circle(r):
        return [[r*cos(i*pi/24),r*sin(i*pi/24)] for i in range(48)]
    rim = outline(circle(radius), depth_mm=stop-start)
    rim["holes"] = [circle(bore)]
    rim["rot"] = [-90,0,0]
    rim["pos"] = [0,start,0]
    body.add(name,finish,rim)


def heater(body, **kwargs):
    length = kwargs["body_length_mm"]
    diameter = kwargs["nozzle_diameter_mm"]
    bore = kwargs["nozzle_opening_mm"]/2
    stick = kwargs["feed_diameter_mm"]
    plate = kwargs["plate_code"]
    width = kwargs["head_diameter_mm"]
    w = width/2
    first = len(body.parts)
    angle = radians(kwargs["slope_deg"])
    # Local coordinates along the feed line. Transform the completed upper assembly once.
    lime = body.case
    shoulder = length-33
    body.panel("Heater shell", lime,[
        (5,-21),(10,18),(21,18),(27,10),(48,10),(61,18),(shoulder-8,18),
        (shoulder,12),(shoulder,-12),(shoulder-8,-24),(106,-24),
        (98,-19),(84,-19),(79,-15),(70,-21),
    ],width,bevel=4)
    body.barrel("Feed bridge","charcoal",17,59,23)
    tube(body,"Feed inlet",lime,0,13,13,stick/2+1)
    body.barrel("Feed shadow","vent",4,9,stick+2.4)
    deck(body,"Inspection window","vent",rounded(26,-9,48,9,4),9,11.7)
    for i in range(4):
        y = 76+i*19
        deck(body,f"Heater fin {i}",lime,rounded(y,-12,y+5,12,1.5),17,19)
    body.barrel("Nozzle seat",lime,shoulder-4,shoulder+4,34,30)
    body.barrel("Nozzle root","charcoal",shoulder+3,shoulder+9,diameter)
    body.barrel("Nozzle taper","black oxide",shoulder+8,length-7,diameter-0.35,8.3,facets=64)
    for i in range(10):
        a = i*pi/5
        body.barrel(f"Nozzle groove {i}","vent",shoulder+5,shoulder+12,1.7,0.5,
                    offset=[(diameter/2-1)*cos(a),(diameter/2-1)*sin(a)],facets=8)
    tube(body,"Nozzle tip","black oxide",length-8,length,3.8,bore)
    body.barrel("Nozzle recess","vent",length-8,length-6,3.4)
    for sign in (-1,1):
        inset(body,f"Side badge {sign}","dark inset",rounded(72,-9,120,11,1.6),
              face=w+0.13,side=sign)
        if sign == -1:
            lettering(body,"Maker","RYOBI",centre=(96,1),size=2.45,width=1.85,face=w+0.37,side=sign)
        else:
            inset(body,"Plate strip","charcoal",rounded(19,-13,143,4,1),face=w+0.4,side=sign)
            lettering(body,"Nameplate","RYOBI",centre=(38,-4),size=1.7,width=1.31,face=w+0.62)
            lettering(body,"Model",plate,centre=(124,-1.5),size=1,width=0.86,face=w+0.62)
            lettering(body,"Voltage","18V",centre=(90,-1.5),size=1,face=w+0.62)
            for i in range(3):
                inset(body,f"Rule {i}","ground steel",rounded(79,-7-1.7*i,138-i*4,-6.5-1.7*i,0.2),
                      face=w+0.53,depth=0.35)
        inset(body,f"Heat triangle {sign}","one plus lime",[(134,-8),(141,4),(148,-8)],
              face=w+0.27,side=sign)
    for i,(y,h) in enumerate(((14,11),(13,-14),(66,12),(94,-14),(154,9))):
        inset(body,f"Case bolt {i}","vent",rounded(y-3,h-3,y+3,h+3,3),face=w+0.18,depth=4)
    # Establish the highest real surface even when the angle changes.
    from tool_model import solids
    for part in body.parts[first:]:
        x,y,z = part["pos"]
        part["pos"] = [x*cos(angle)+y*sin(angle),y*cos(angle)-x*sin(angle),z]
        part["rot"][2] -= kwargs["slope_deg"]
    top = -min(s.bounding_box()[0] for s in solids(segments=body.parts[first:]))
    for part in body.parts[first:]:
        part["pos"][0] -= kwargs["height_mm"]-top


def action(**kwargs):
    h = kwargs["height_mm"]
    body = Body(axis=0,housing=kwargs["housing"],accent=kwargs["accent"])
    foot(body,**kwargs)
    handle(body,**kwargs)
    body.panel("Underbody","grip rubber",[(1,h-29),(78,h-38),(66,h-50),
               (57,h-73),(20,h-69),(13,h-49)],39,bevel=4)
    body.panel("Trigger","satin alloy",[(69,h-42),(78,h-45),(74,h-52),
               (88,h-80),(95,h-84),(94,h-87),(86,h-85),(69,h-55)],19,bevel=1.2)
    for side in (-1,1):
        for i,points in enumerate((
            [(15,h-49),(38,h-52),(44,h-61),(39,h-61),(35,h-55),(15,h-52)],
            [(40,h-66),(47,h-67),(49,h-74),(42,h-73)],
            [(46,h-79),(52,h-79),(51,h-85),(16,h-100),(20,h-95),(46,h-83)],
        )):
            inset(body,f"Grip stripe {side} {i}",body.case,points,face=19.7,depth=7,side=side)
    inset(body,"Switch frame","vent",rounded(27,h-48,44,h-38,1),face=20.7,depth=6,side=-1)
    inset(body,"Rocker","graphite",[(30,h-47),(41,h-47),(40,h-39),(29,h-39)],
          face=21.4,depth=2,side=-1)
    heater(body,**kwargs)
    return body.parts


def preview(result):
    return project_preview([s for s in result if not s["name"].startswith(("Maker","Nameplate","Model"))])
