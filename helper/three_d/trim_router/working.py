"""Trim router. The control panel faces -Y, spindle on Z, work surface Z=0."""
from math import cos, radians, sin

from helper.three_d.battery_pack.markings import word
from helper.three_d.battery_pack.working import Pack
from helper.three_d.cordless_driver.single_light import rounded
from helper.three_d.preview import preview as project_preview
from helper.three_d.primitives import cylinder


def arc(radius, **kwargs):
    start = kwargs.get("start", 0)
    stop = kwargs.get("stop", 360)
    count = kwargs.get("count", 96)
    x, y = kwargs.get("centre", (0, 0))
    angles = [radians(start + (stop-start)*i/count) for i in range(count + (stop-start != 360))]
    if start < 0 < stop and 0 not in angles:
        angles = sorted([*angles, 0.0])
    return [[x+radius*cos(a), y+radius*sin(a)] for a in angles]


def round_part(body, name, finish, diameter, z0, z1, **kwargs):
    x, y = kwargs.get("centre", (0, 0))
    rotation = kwargs.get("rotation", [0, 0, 0])
    facets = kwargs.get("facets", 96)
    end = kwargs.get("end", diameter)
    body.parts.append({
        "name": name,
        "material": finish,
        **cylinder(
            diameter_mm=diameter,
            end_diameter_mm=end,
            length_mm=z1-z0,
            rot=rotation,
            pos=[x, y, z0],
            facets=facets,
        ),
    })


def sole(body, **kwargs):
    w = kwargs["base_width_mm"]/2
    d = kwargs["base_depth_mm"]/2
    offset = kwargs["axis_offset_mm"]
    t = kwargs["base_thickness_mm"]
    bore = kwargs["opening_diameter_mm"]/2
    px = kwargs["screw_pitch_x_mm"]/2
    py = kwargs["screw_pitch_y_mm"]/2
    front, rear = -offset-d, d-offset
    clear = "clear plastic"
    holes = [arc(bore)]
    for i, x in enumerate((-px, px)):
        for j, y in enumerate((-offset-py, py-offset)):
            label = f"{i}{j}"
            holes.append(arc(4.1, centre=(x,y), count=32))
            round_part(body,"Boss "+label,clear,11.4,3.9,t+1,centre=(x,y))
            round_part(body,"Fastener "+label,"bright steel",7.7,0.45,4.3,centre=(x,y),end=5)
            for k, (a,b) in enumerate(((2.4,0.52),(0.52,2.4))):
                body.rect(f"Slot {label} {k}","black oxide",[x-a,y-b,x+a,y+b,0.22],0.4,0.65)
    body.rect("Sole",clear,[-w,front,w,rear,4],0,4.4,holes=holes)
    body.rect("Rim",clear,[-w+0.3,front+0.3,w-0.3,rear-0.3,3.9],4,t,
              holes=[rounded(-w+2.7,front+2.7,w-2.7,rear-2.7,2.4)])
    body.panel("Sight ring",clear,arc(bore+2),4.1,t+1,holes=[arc(bore)])
    for sign in (-1,1):
        left,right = sorted([sign*(bore-0.7), sign*(w-1)])
        body.rect(f"Cross rib {sign}",clear,[left,-1,right,1,0.4],4.2,t)
        x = sign*13
        body.rect(f"Guide rib {sign}",clear,[x-1,front+1,x+1,-bore+3,0.3],4.2,t)
        for direction in (-1,1):
            y = -offset+direction*py
            body.panel(f"Diagonal {sign} {direction}",clear,
                       [(sign*a,b*y) for a,b in ((px-2,1),(px+1,1),(16,0.38),(13.6,0.38))],4.1,t)
    # Rear rail and two cheeks leave the large viewing window open at the front.
    body.rect("Rear guide",clear,[-16,rear-8,16,rear,2],t-1,59,bevel=1.2)
    for sign in (-1,1):
        body.panel(f"Cheek {sign}",clear,
                   [(sign*x,y) for x,y in arc(36,start=-24,stop=78,count=32)
                    + arc(32.9,start=78,stop=-24,count=32)],t-1,58)
    body.rect("Rear web",clear,[-5,rear-5,5,rear+2,1.5],t-1,62,bevel=1.3)
    body.panel("Guide screw","ground steel",arc(3.6, centre=(0,21)),rear+1.5,rear+3.5,
               plane="side", holes=[arc(1.7, centre=(0,21), count=6)])


def barrel(body, **kwargs):
    r = kwargs["sleeve_diameter_mm"]/2
    motor = kwargs["motor_diameter_mm"]
    low = kwargs["sleeve_bottom_mm"]
    high = kwargs["sleeve_top_mm"]
    neck = kwargs["height_mm"]-38
    clear = "clear plastic"
    # A blind, symbolic spindle socket. No bit or cutter geometry.
    body.panel("Hex nut","black oxide",arc(12.4,count=6),0.1,13,holes=[arc(5.8)])
    body.panel("Chuck","ground steel",arc(6),0.5,14,holes=[arc(3.2)])
    round_part(body,"Spindle","black oxide",17,12,32)
    round_part(body,"Lower flange","graphite",44,25,33,end=58)
    round_part(body,"Motor","satin alloy",motor,31,high+11)
    round_part(body,"Upper band","bright steel",motor+0.7,high+6,high+10)
    round_part(body,"Shoulder","moulded grey",motor,high+10,neck+2,end=motor+6)
    body.rect("Lock mount","graphite",[-10,17,2,34,4],-29,-13,plane="end",bevel=1.8)
    for name, size, start, stop, finish in (
        ("Spindle lock",5,-31,-28,"vent"), ("Lock button",3.5,-32,-30,"charcoal")
    ):
        body.panel(name,finish,arc(size,centre=(-4,22)),start,stop,plane="end")
    body.panel("Clear collar",clear,arc(r-1.2),36,high+4,holes=[arc(motor/2+0.15)])
    # The split overmould leaves a front scale and a shallow U at the rear.
    for sign in (-1,1):
        for index, (bottom,top,angle) in enumerate(((low,low+10,55),(low+9.9,high,90.5))):
            points = arc(r,start=-50,stop=angle,count=48) + arc(r-2,start=angle,stop=-50,count=48)
            body.panel(f"Pad {sign} {index}","grip rubber",[(sign*x,y) for x,y in points],bottom,top)
        for row in range(6):
            z = low+(row+0.5)*(high-low)/6
            for col in range(7):
                a = -42 + col*16 + (row%2)*8
                if row == 0 and a > 50:
                    continue
                theta = a if sign == 1 else 180-a
                centre = [(r-0.65)*cos(radians(theta)), (r-0.65)*sin(radians(theta))]
                round_part(body,f"Dimple {sign} {row} {col}","vent",3.45,z,z+0.65,
                           centre=centre,rotation=[0,90,theta],end=2.8,facets=14)
    body.rect("Depth strip","bright steel",[-11,32,11,78,0.8],-33.4,-29,plane="side")
    body.rect("Rack","vent",[-3,33,3,77,0.3],-34,-33,plane="side")
    for i in range(15):
        z = 34+2.9*i
        body.rect(f"Tooth {i}","ground steel",[-3,z,3,z+1.3,0.2],-34.3,-33.6,plane="side")
    for i in range(41):
        z = 34+i
        a = 10 if i%5==0 else 7
        for sign in (-1,1):
            body.panel(f"Tick {sign} {i}","black oxide",
                       [(sign*x,z+y) for x,y in ((4,0),(a,0),(a,0.28),(4,0.28))],
                       -33.56,-33,plane="side")
    for i in range(3):
        word(body,f"Mark {i}",str(10*i),centre=(-8,35.5+10*i),size=(0.48,0.42),face=33.59)


def clamp(body, **kwargs):
    z = kwargs["sleeve_bottom_mm"] + 23
    for sign in (-1,1):
        x = 9*sign
        body.rect(f"Clamp ear {sign}","clear plastic",[x-6,-46,x+6,-30,2],
                  z-15,z+15,bevel=1.5)
    body.panel("Pin","ground steel",arc(3.8,centre=(-42,z)),-21,28,plane="end")
    body.rect("Hinge","vent",[6,-51,31,-37,3],z-11,z+11,bevel=1.8)
    body.rect("Lever","dark inset",[-34,z-9,17,z+9,2],-51,-44,plane="side",bevel=1.5)
    body.panel("Latch face","charcoal",arc(8.3,centre=(17,z),count=12),-52,-50,plane="side")
    body.panel("Lever pin","black oxide",arc(4.2,centre=(-44,z)),30,35,plane="end")
    for i in range(6):
        x = -30+i*6
        body.rect(f"Latch groove {i}","vent",[x,z-4,x+3.7,z+4,0.5],-51.14,-50.7,plane="side")


def shoe(body, **kwargs):
    h = kwargs["height_mm"]
    w = kwargs["shoe_width_mm"]/2
    channel = kwargs["channel_width_mm"]/2
    rear = kwargs["shoe_depth_mm"]/2-5
    front = rear-kwargs["shoe_depth_mm"]
    yellow = "yellow"
    # Grey motor bridge then a stepped yellow slide with a narrower, offset switch pod.
    body.rect("Bridge","moulded grey",[-w+0.6,front+9,w-0.6,rear,12],h-46,h-37,bevel=3)
    for sign in (-1,1):
        for i,y in enumerate((front+18,rear-16)):
            centre = [sign*(w-9),y]
            round_part(body,f"Seat {sign} {i}","vent",8,h-46.3,h-45,centre=centre)
            round_part(body,f"Stud {sign} {i}","ground steel",5,h-46.6,h-46,centre=centre,facets=6)
    body.rect("Housing",yellow,[-w+0.65,front+8,w-0.65,rear,10],h-38,h-14,bevel=3)
    body.rect("Pod",yellow,[-28,front,16,front+22,5],h-34,h-1,bevel=2.8)
    body.rect("Switch plate","dark inset",[-23,h-27,11,h-12,1.2],front-0.28,front+1,plane="side")
    for index,x in enumerate((-16,4)):
        z = h-21
        body.panel(f"Switch {index}","red vinyl",arc(4.6,centre=(x,z)),front-0.5,front,plane="side")
        if index == 0:
            ring = arc(3,start=120,stop=420,count=40)+arc(2.1,start=420,stop=120,count=40)
            body.panel("Power","lens",[(x+a,z+b) for a,b in ring],front-0.67,front-0.38,plane="side")
            body.rect("Power line","lens",[x-0.5,z,x+0.5,z+3.6,0.3],front-0.7,front-0.4,plane="side")
        else:
            body.panel("Light","lens",arc(2.2,centre=(x,z+0.55)),front-0.69,front-0.3,plane="side")
            body.rect("Lamp base","lens",[x-1,z-3,x+1,z-1,0.2],front-0.7,front-0.4,plane="side")
    body.rect("Slide floor",yellow,[-w+3,front+9,w-3,rear-1,8],h-17,h-11.5,bevel=1.8)
    body.rect("Slide stop",yellow,[-w+6,front+10,w-6,-14,9],h-16,h,bevel=3)
    body.rect("Contact block","dark inset",[-21,-16,21,-2,1],h-12,h-4)
    for i,x in enumerate((-12,-6,6,12)):
        body.rect(f"Contact {i}","bright steel",[x-0.42,-15,x+0.42,-2,0.23],h-5,h-1.5)
    body.rect("Catch recess","brass",[-12,rear-16,12,rear-10,1],h-12,h-11.35)
    for sign in (-1,1):
        # The caliper lands on the outer yellow cheeks. Recess the dial and badges.
        windows = [rounded(-28.2,h-27.2,29.2,h-14.8,1.5)]
        if sign == 1:
            windows.append(rounded(-21.2,h-37.3,6.2,h-27.8,1))
        else:
            for y in (-13,9):
                windows.append(rounded(y-8.2,h-34.2,y+8.2,h-30.8,0.6))
        body.panel(f"Shell {sign}",yellow,
                   [(-41,h-38),(39,h-38),(39,h-26),(31,h-10),(28,h-8),
                    (-32,h-8),(-37,h-13),(-41,h-23)],
                   sign*(w-2.5),sign*w,plane="end",holes=windows)
        wall = [(sign*x,y) for x,y in ((channel,-20),(w-2,-30),(w-1.5,29),(w-7,rear),
                                       (channel,rear),(channel,31),(channel-1,30),(channel-1,0))]
        body.panel(f"Rail {sign}",yellow,wall,h-14,h,bevel=1.1)
        for i,(start,end,inner) in enumerate(((-10,13,channel-6),(12,37,channel-3))):
            x0,x1 = sorted([sign*inner,sign*(channel+2)])
            body.rect(f"Lip {sign} {i}",yellow,[x0,start,x1,end,1],h-4,h,bevel=0.8)
        body.rect(f"Badge {sign}","dark inset",[-28,h-27,29,h-15,1.4],
                  sign*(w-2),sign*(w-0.22),plane="end")
        # Keep the inlaid artwork inside the measured outside faces.
        words = [(kwargs["nameplate"],h-18.5,0.95),(kwargs["code"],h-24,0.61)]
        if sign < 0:
            words = [(kwargs["nameplate"],h-21,1.19)]
        for i,(text,z,size) in enumerate(words):
            word(body,f"Legend {sign} {i}",text,centre=(0,z),size=(size,size),
                 paint="satin alloy",plane="end",face=w,near=w-0.55,side=sign)
            if sign < 0:
                for letter in body.parts[-len(text):]:
                    for loop in [letter["points"],*letter.get("holes",[])]:
                        for point in loop:
                            point[0] *= -1
    for i,y in enumerate((-13,9)):
        body.rect(f"Vent {i}","dark inset",[y-8,h-34,y+8,h-31,0.55],-w,-w+1,plane="end")
    body.rect("Dial seat","vent",[-21,h-37,6,h-28,1],w-3,w-0.25,plane="end")
    for i in range(11):
        y = -20+i*2.36
        body.rect(f"Dial rib {i}","graphite",[y,h-36.6,y+0.8,h-28.4,0.3],w-0.45,w-0.1,plane="end")
    word(body,"Speed","6",centre=(-9,h-32.5),size=(0.85,1.08),paint="lens",plane="end",side=1,face=w)


def action(**kwargs):
    opacity = kwargs.get("opacity", 0.22)
    body = Pack()
    sole(body, **kwargs)
    barrel(body, **kwargs)
    clamp(body, **kwargs)
    shoe(body, **kwargs)
    for section in body.parts:
        if section["material"] == "clear plastic":
            section["opacity"] = opacity/2 if section["name"].startswith(("Clear collar","Cheek")) else opacity
    return body.parts


def preview(result):
    return project_preview([s for s in result if not s["name"].startswith(("Dimple","Tick","Legend"))])
