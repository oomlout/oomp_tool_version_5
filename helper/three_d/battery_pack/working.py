"""XR reference pack. X goes from thumb release to gauge, Y across, Z up."""
from helper.three_d.primitives import cylinder, outline
from helper.three_d.cordless_driver.single_light import rounded
from helper.three_d.preview import preview as project_preview
from .markings import side_label, word
from .slide import add_slide


class Pack:
    def __init__(self):
        self.parts = []

    def panel(self, name, material, points, start, stop, **kwargs):
        plane = kwargs.get("plane","plan")
        bevel = kwargs.get("bevel",0)
        holes = kwargs.get("holes",[])
        a,b = sorted([start,stop])
        shape = outline([list(p) for p in points], depth_mm=b-a)
        if plane == "side":
            shape["rot"] = [90,0,0]
            shape["pos"] = [0,b,0]
        elif plane == "end":
            shape["rot"] = [90,0,90]
            shape["pos"] = [a,0,0]
        elif plane == "plan":
            shape["pos"] = [0,0,a]
        else:
            raise ValueError(f"Unknown panel plane {plane}")
        if holes:
            shape["holes"] = [[list(p) for p in loop] for loop in holes]
        if bevel:
            shape["bevel_mm"] = bevel
        self.parts.append({
            "name": name,
            "material": material,
            **shape,
        })

    def rect(self, name, material, bounds, start, stop, **kwargs):
        self.panel(name,material,rounded(*bounds),start,stop,**kwargs)


def case(pack, **kwargs):
    length = kwargs["length_mm"]
    half = kwargs["width_mm"]/2
    height = kwargs["shoulder_mm"]
    shell = kwargs.get("shell","grip rubber")
    parting = height*0.685
    # Continuous spine, then separate top and lower shells with a visible mould split.
    pack.rect("Case seam","vent",[1,-half+3.1,length-3,half-3.1,9],2,height-3,bevel=4)
    for name,z0,z1 in (("Lower shell",1.2,parting),("Shoulder",parting+0.38,height)):
        pack.rect(name,shell,[0.88,-half+2.8,length-2.5,half-2.8,10],z0,z1,bevel=4.3)
    # Side guards stand proud of the plaque. Text lives inside the guard width.
    edge = half-0.95
    for sign in (-1,1):
        pack.rect(f"Guard {sign}",shell,[3,0,length-3,height-0.25,10],
                  sign*(edge-11),sign*(edge-0.23),plane="side",bevel=4.2)
        pack.rect(f"Panel lip {sign}","dark inset",[7,3,length-6,height-4,7],
                  sign*(edge-6),sign*edge,plane="side",bevel=1.9)
        pack.rect(f"Plaque {sign}","charcoal",[9,5.8,length-8,height-7.8,5],
                  sign*(edge-1.4),sign*(edge+0.09),plane="side",bevel=0.58)
        pack.rect(f"Grip pad {sign}","vent",[9,5.5,33,height-7.5,4],
                  sign*(edge-2),sign*(edge+0.18),plane="side",bevel=0.86)
        for i in range(5):
            x = 13.2+3.65*i
            pack.rect(f"Grip rib {sign} {i}",shell,[x,7,x+1.45,height-9,0.66],
                      sign*(edge-0.65),sign*(edge+0.95),plane="side",bevel=0.51)
        side_label(pack, side=sign, bounds=[33,6.2,length-8,height-8],face=edge+0.09,**kwargs)


def gauge(pack, **kwargs):
    length = kwargs["length_mm"]
    centre = kwargs["shoulder_mm"]*0.69
    half = kwargs["gauge_width_mm"]/2
    yellow = kwargs.get("accent","yellow")
    shell = kwargs.get("shell","grip rubber")
    gauge_housing = kwargs.get("gauge_housing") or shell
    gauge_face = kwargs.get("gauge_face") or yellow
    dark_face = gauge_face == "dark inset"
    gauge_ink = "lens" if dark_face else "vent"
    gauge_bottom = centre - 10 if dark_face else 2
    def end(name, finish, bounds, reach, bevel=0.25):
        pack.rect(name,finish,bounds,length-5,length-reach,plane="end",bevel=bevel)
    end("Gauge housing",gauge_housing,[-half-8,gauge_bottom,half+8,centre+11,5],1.5,1.5)
    end("Gauge rim","vent",[-half-2,centre-8.7,half+2,centre+8.7,3.5],0,1.2)
    end("Gauge label",gauge_face,[-half,centre-6.8,half,centre+6.8,1.5],0.52)
    # Frame overlaps the label around its edges while leaving a shallow recess.
    rim = next(p for p in pack.parts if p["name"]=="Gauge rim")
    rim.pop("bevel_mm")
    rim["holes"] = [[list(p) for p in rounded(-half+0.52,centre-6.28,half-0.52,centre+6.28,1.22)]]
    end("Gauge rule",gauge_ink,[-half+5,centre-0.25,half-3,centre+0.25,0.2],0.39,0.08)
    for i in range(3):
        y = 0.7+i*(half-4)/2
        end(f"Indicator {i}","graphite",[y-1.15,centre-2.9,y+1.15,centre+2.9,0.34],0.23)
    y = -half+7
    end("Check button","vent",[y-5.2,centre-4,y+5.2,centre+4,1],0.26)
    end("Check key",("vent" if dark_face else yellow),[y-4.5,centre-3.3,y+4.5,centre+3.3,0.7],0.2)
    end("Cell symbol",gauge_ink,[y-3.4,centre-2,y+2.7,centre+2,0.32],0.11)
    end("Cell pole",gauge_ink,[y+2.2,centre-1,y+3.5,centre+1,0.21],0.09,0.1)
    for i in range(4):
        y = (i-1.5)*8.4
        end(f"Rear rib {i}",shell,[y-1.8,2.5,y+1.8,centre-11,1],0.65,0.68)
        pack.rect(f"Front rib {i}",shell,[y-1.8,2,y+1.8,centre-4,1.6],
                  0,4,plane="end",bevel=1)


def underside(pack, **kwargs):
    length = kwargs["length_mm"]
    wide = kwargs["width_mm"]/2
    code = kwargs["model_code"]
    capacity = kwargs["capacity_ah"]
    shell = kwargs.get("shell","grip rubber")
    centre = length*0.595
    # Raised skid lands frame a transverse relief below the latch.
    pack.rect("ID plate","dark inset",[length*0.40,-wide+9,length-9,wide-9,2],0.64,2.6,bevel=0.35)
    for i in range(6):
        y = (i-2.5)*8
        for j,(a,b) in enumerate(((3,25),(37,44),(length-8,length-2))):
            pack.rect(f"Foot {i} {j}",shell,[a,y-2,b,y+2,0.9],0,3.9,bevel=0.65)
    for i,(x,y) in enumerate(((6,-25),(6,25),(length-5,-20),(length-5,20))):
        for label,finish,diam,z,n in (("Boss",shell,7.8,0.12,32),("Bolt","black oxide",5,0.08,24),
                                     ("Socket","vent",2.9,0.04,6)):
            pack.parts.append({
                "name": f"{label} {i}",
                "material": finish,
                **cylinder(diameter_mm=diam,length_mm=4,pos=[x,y,z],rot=[0,0,0],facets=n),
            })
    legends = []
    legends.append(("Maker", "DEWALT", -13, 1.25))
    legends.append(("Code", code, -2, 1.05))
    legends.append(("Rating", f"18V {capacity:.1f}AH", 7, 0.88))
    if kwargs.get("case_variant") == "flexvolt":
        high_capacity = kwargs.get("capacity_54v_ah") or capacity / 3
        legends.append(("High rating", f"54V {high_capacity:g}AH", 14, 0.8))
        legends.append(("Energy", f"{capacity*18:g}WH", 21, 0.8))
    else:
        legends.append(("Energy", f"{capacity*18:g}WH", 14, 0.8))
    for label, text, x, size in legends:
        word(pack, f"Base {label}", text, plane="bottom", centre=[centre + 7 + x, 0],
             size=[size, size], paint="graphite", face=-0.35, near=-1.45)


def action(**kwargs):
    pack = Pack()
    case_variant = kwargs.get("case_variant", "ribbed")
    slide_shell = kwargs.get("slide_shell") or kwargs.get("shell", "grip rubber")
    slide_control = kwargs.get("slide_control") or kwargs.get("accent", "yellow")
    if case_variant == "flexvolt":
        from . import flexvolt
        flexvolt.case(pack, **kwargs)
    elif case_variant in ("powerstack_mid", "powerstack_large"):
        from . import powerstack_mid
        powerstack_mid.case(pack, **kwargs)
    elif case_variant == "powerstack":
        from . import powerstack
        powerstack.case(pack, **kwargs)
    elif case_variant == "mid_xr":
        from . import mid_xr
        mid_xr.case(pack, **kwargs)
    elif case_variant == "compact_xr":
        from . import compact
        compact.case(pack, **kwargs)
    elif case_variant == "full_badge":
        from . import full_badge
        full_badge.case(pack, **kwargs)
    elif case_variant == "ribbed":
        case(pack, **kwargs)
    else:
        raise ValueError(f"Unknown case variant {case_variant}")
    if kwargs.get("gauge_present", True):
        gauge_start = len(pack.parts)
        gauge(pack, **kwargs)
        if kwargs.get("gauge_end", "rear") == "front":
            # The photographed FLEXVOLT gauge end is smooth below the indicator.
            gauge_parts = []
            for segment in pack.parts[gauge_start:]:
                if segment["name"].startswith("Rear rib "):
                    continue
                segment["pos"][0] = kwargs["length_mm"] - segment["pos"][0] - segment["h"]
                segment["points"] = [[-point[0], point[1]] for point in segment["points"]]
                if "holes" in segment:
                    segment["holes"] = [[[-point[0], point[1]] for point in hole]
                                        for hole in segment["holes"]]
                gauge_parts.append(segment)
            pack.parts[gauge_start:] = gauge_parts
    else:
        length = kwargs["length_mm"]
        half = kwargs["width_mm"] / 2
        shoulder = kwargs["shoulder_mm"]
        pack.rect("Rear housing", kwargs.get("shell", "grip rubber"),
                  [-half + 4, 2, half - 4, shoulder - 2, 5],
                  length - 5, length, plane="end", bevel=1)
    underside(pack, **kwargs)
    slide_inputs = dict(kwargs)
    slide_inputs["shell"] = slide_shell
    slide_inputs["accent"] = slide_control
    add_slide(pack, **slide_inputs)
    return pack.parts


def preview(result):
    hidden = ("Print ", "Base ", "Contact glint", "Socket ", "Bolt ", "Boss ", "Foot ", "ID plate")
    return project_preview([s for s in result if not s["name"].startswith(hidden)])
