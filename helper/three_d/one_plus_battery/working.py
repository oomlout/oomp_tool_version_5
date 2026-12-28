"""ONE+ exterior. X points from the round end towards the gauge, Z is up."""
from helper.three_d.battery_pack.working import Pack
from helper.three_d.battery_pack.markings import word
from helper.three_d.cordless_driver.single_light import rounded
from helper.three_d.one_plus import stadium
from helper.three_d.preview import preview as project_preview


def tower(pack, **kwargs):
    x = kwargs["post_offset_mm"]
    half = kwargs["post_width_mm"]/2
    reach = kwargs["post_length_mm"]/2
    height = kwargs["height_mm"]
    platform = height-kwargs["post_height_mm"]
    shoulder = kwargs["shoulder_mm"]
    colour = kwargs["post_colour"]
    if platform <= shoulder+3 or reach <= half:
        raise ValueError("Check platform height and D post dimensions")
    pack.panel("Collar","dark inset",stadium(x-30,x+32,59),shoulder-2,platform-1,bevel=1.3)
    pack.panel("Landing",colour,stadium(x-28,x+31,55),platform-2,platform)
    pack.panel("Post",colour,stadium(x-reach,x+reach,2*half),platform-0.8,height,
               holes=[rounded(x-4,-3,x+2,3,3)])
    pack.rect("Post recess","vent",[x-5,-4,x+3,4,3],platform-0.25,height-4)
    for sign in (-1,1):
        for delta in (-20,20):
            pack.rect(f"Terminal icon {sign} {delta}","dark inset",
                      [x+delta/2-5,sign*19-4,x+delta/2+5,sign*19+4,2],platform-1,platform+0.12)
            for j in range(3):
                u = x+delta/2-2+j*1.7
                pack.rect(f"Index {sign} {delta} {j}","ground steel",
                          [u,sign*19-1.9,u+0.85,sign*19+1.9,0.3],platform-0.3,platform+0.2)
        pack.rect(f"Contact {sign}","bright steel",[x+2,height-14,x+9,height-3,0.6],
                  sign*(half-1),sign*(half+0.22),plane="side")
    pack.rect("Post key",colour,[-2,platform-0.3,2,height-6,1],x+reach-2,x+reach+1.2,plane="end")
    pack.rect("End contact","bright steel",[3,height-14,9,height-3,0.65],
              x+reach-2,x+reach+0.28,plane="end")
    pack.rect("Landing mark","vent",[x+17,-18,x+30,18,3],platform-0.7,platform+0.13)
    word(pack,"Top logo","ONE+",plane="bottom",side=1,face=platform+0.3,
         size=(-1.45,1.55),centre=(x+23.5,0),paint="one plus lime")


def enclosure(pack, **kwargs):
    length = kwargs["length_mm"]
    half = kwargs["width_mm"]/2
    shoulder = kwargs["shoulder_mm"]
    shell = kwargs["shell"]
    catch = kwargs["catch_offset_mm"]
    gauge = kwargs["gauge_present"]
    legend = kwargs["legend"]
    code = kwargs["plate_code"]
    h = shoulder
    w = half-3
    pack.rect("Lower case",shell,[1,-w,length-1,w,15],1,h-6,bevel=5)
    pack.rect("Case split","vent",[3,-w+2,length-3,w-2,15.2],h-10.6,h-4)
    pack.rect("Shoulder","charcoal",[0,-w-1,length,w+1,15],h-7,h,bevel=2)
    pack.rect("Toe panel","dark inset",[93,-30,length-6,30,7],h-1,h+0.3)
    word(pack,"Top type","18V",plane="bottom",side=1,face=h+0.49,
         size=(-1.5,1.7),centre=(114,0),paint="lens")
    pack.rect("Bottom guard","grip rubber",[1.6,-w-0.4,length-1.6,w+0.4,14],0,9,
              holes=[rounded(15,-28,length-15,28,5)])
    # Slightly recessed underside, text reads from the long edge.
    pack.rect("Base label","vent",[14,-29,length-14,29,5],0.65,2)
    for label,text,y in (("Maker","RYOBI",-15),("Plate",code,0),("Rating","18V "+legend+"AH",15)):
        word(pack,label,text,plane="plan",side=1,face=0.32,near=1.2,
             size=(1.45,-1.76),centre=(67,y),paint="lens")
    for side in (-1,1):
        def panel(name,finish,points,edge,depth=4):
            pack.panel(f"{name} {side}",finish,points,side*(edge-depth),side*edge,plane="side")
        panel("Catch well","vent",[(catch-11,h-25),(catch+11,h-25),
              (catch+16,h-1),(catch-16,h-1)],half-1.65,7)
        panel("Catch","dark inset",[(catch-9,h-22),(catch+9,h-22),(catch+13,h+3),
              (catch-13,h+3)],half-0.85,5)
        for j in range(7):
            x = catch-9+3*j
            panel(f"Latch rib {j}","charcoal",rounded(x-0.74,h-19,x+0.74,h-2,0.7),half,1.5)
        z = (h-1)/2
        panel("Maker panel","vent",rounded(12,z-5,37,z+5,1),w+0.18)
        word(pack,f"Brand {side}","RYOBI",side=side,face=w+0.38,
             size=(0.96,1.36),centre=(24.5,z),paint="lens")
        panel("Label","dark inset",[(78,10),(117,10),(125,z),(119,h-10),
              (78,h-10),(74,z)],w+0.21)
        word(pack,f"Chemistry {side}","LITHIUM+" if gauge else "LITHIUM",side=side,face=w+0.44,
             size=(1,1.18),centre=(98,z+(8 if gauge else 3.9)),paint="lens")
        word(pack,f"Capacity {side}",legend+"AH",side=side,face=w+0.44,
             size=(1.54,2.4 if gauge else 1.22),centre=(98,z-(4 if gauge else 3.5)),paint="lens")
        if gauge:
            panel("Toe guard","grip rubber",[(length-17,6),(length-8,z),(length-17,h-8),
                  (length-12,h-8),(length-3,z),(length-12,6)],w+1,13)
    if gauge:
        pack.panel("Heel badge","dark inset",[(-31,23),(-21,12),(21,12),(31,23),
                   (24,41),(-24,41)],0.3,10,plane="end")
        word(pack,"End type","LITHIUM+",plane="end",side=-1,face=-0.18,near=-1,
             size=(-1.15,1.4),centre=(0,31),paint="lens")
        word(pack,"End rating",legend+"AH",plane="end",side=-1,face=-0.18,near=-1,
             size=(-1.16,1.2),centre=(0,21),paint="lens")
        pack.rect("Gauge mask","vent",[-29,10,29,h-3,6],length-10,length-0.1,plane="end")
        pack.rect("Gauge bezel","charcoal",[-24,h-17,24,h-1,4],length-4,length-0.06,plane="end")
        for i in range(4):
            y = -19+5.1*i
            pack.rect(f"Window {i}","vent",[y,h-13,y+3.6,h-5,1.2],
                      length-1,length,plane="end")
        pack.rect("Test button","one plus lime",[5,h-13,18,h-5,2],
                  length-1,length,plane="end")
        word(pack,"Gauge logo","ONE+",plane="end",side=1,face=length,near=length-1,
             size=(1.32,1.55),centre=(0,23),paint="one plus lime")


def action(**kwargs):
    pack = Pack()
    enclosure(pack,**kwargs)
    tower(pack,**kwargs)
    return pack.parts


def preview(result):
    return project_preview(result)
