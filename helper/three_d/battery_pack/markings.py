"""Small polygon legends shared with the driver family. No raster artwork."""
from helper.three_d.cordless_driver.lettering import letters


def word(pack, name, text, **kwargs):
    centre = kwargs["centre"]
    size = kwargs["size"]
    paint = kwargs.get("paint", "charcoal")
    plane = kwargs.get("plane", "side")
    side = kwargs.get("side", -1)
    face = kwargs["face"]
    near = kwargs.get("near", face-0.35)
    custom = {
        "P": [(0,0),(0,5),(4,5),(4,2.5),(1,2.5),(1,0)],
        "K": [(0,0),(1,0),(1,1.8),(3,0),(4.2,0),(1.8,2.5),(4.1,5),(3,5),(1,3.1),(1,5),(0,5)],
        "R": [(0,0),(1,0),(1,2),(2,2),(3,0),(4,0),(3,2),(4,2),(4,5),(0,5)],
        "X": [(0,0),(1.7,2.5),(0,5),(1.3,5),(2.3,3.5),(3.3,5),(4.6,5),
              (2.9,2.5),(4.6,0),(3.3,0),(2.3,1.5),(1.3,0)],
        ".": [(0,0),(1,0),(1,1),(0,1)],
    }
    advances = [1.55 if c=="." else 4.75 for c in text]
    cursor = -(sum(advances)-0.75)/2
    for i,c in enumerate(text):
        def convert(points):
            if plane == "bottom":
                return [[centre[0]-size[1]*(y-2.5),centre[1]-size[0]*(cursor+x)]
                        for x,y in points]
            return [[centre[0] + size[0]*(cursor+x)*(-side if plane=="side" else 1),
                     centre[1] + size[1]*(y-2.5)]
                    for x,y in points]
        holes = []
        if c in "OD0":
            holes.append(convert([(1,1),(3,1),(3,4),(1,4)]))
        if c in "B68":
            holes.append(convert([(1,0.9),(3,0.9),(3,2),(1,2)]))
        if c in "P":
            holes.append(convert([(1,3.15),(3,3.15),(3,4.35),(1,4.35)]))
        if c in "B89R":
            holes.append(convert([(1,3),(3,3),(3,4),(1,4)]))
        if c != " ":
            glyph = custom.get(c, letters.get(c))
            if not glyph:
                raise ValueError(f"Missing battery marking glyph {c!r}")
            pack.panel(f"{name} {i}",paint,convert(glyph),near*side,face*side,
                       plane="plan" if plane=="bottom" else plane, holes=holes)
        cursor += advances[i]


def side_label(pack, **kwargs):
    side = kwargs["side"]
    left, bottom, right, upper = kwargs["bounds"]
    face = kwargs["face"]
    accent = kwargs.get("accent","yellow")
    capacity = kwargs["capacity_ah"]
    width = right-left
    height = upper-bottom
    cx = (left+right)/2
    def point(x,z):
        return [cx-side*(x-0.5)*width, bottom+z*height]
    def ink(name, colour, path, layer):
        pack.panel(f"Print {name} {side}",colour,[point(x,z) for x,z in path],
                   side*(face-0.21),side*(face+layer),plane="side")
    def legend(name, text, x, z, sx, sy, colour):
        word(pack, f"Print {name} {side}",text,centre=point(x,z),
             size=[width*sx,height*sy],side=side,face=face+0.31,near=face-0.12,paint=colour)
    # A flowing stripe and two rules frame the factory mark on the ribbed case.
    ink("crown",accent,[
        (0.01,0.82),(0.14,0.82),(0.17,0.8),(0.25,0.63),(0.29,0.6),
        (0.71,0.6),(0.75,0.63),(0.83,0.8),(0.86,0.82),(0.99,0.82),
        (0.99,0.88),(0.98,0.94),(0.95,0.99),(0.05,0.99),(0.02,0.94),(0.01,0.88),
    ],0.13)
    ink("sill",accent,[(0.19,0.01),(0.26,0.15),(0.29,0.17),(0.71,0.17),
                       (0.74,0.15),(0.81,0.01)],0.13)
    for n,z in enumerate((0.68,0.92)):
        ink(f"line {n}","vent",[(0.29,z),(0.71,z),(0.71,z+0.021),(0.29,z+0.021)],0.24)
    legend("maker","DEWALT",0.5,0.81,0.0146,0.035,"vent")
    legend("voltage","18V",0.166,0.37,0.014,0.035,"lens")
    legend("series","XR",0.50,0.385,0.039,0.094,accent)
    decimals = kwargs.get("capacity_decimals", 1)
    if kwargs.get("case_variant", "ribbed") == "full_badge":
        legend("capacity", f"{capacity:.{decimals}f}", 0.84, 0.49, 0.025, 0.058, accent)
        legend("unit", "AH", 0.84, 0.18, 0.0087, 0.017, accent)
    else:
        legend("capacity", f"{capacity:.{decimals}f}", 0.80, 0.38, 0.014, 0.035, accent)
        legend("unit", "AH", 0.922, 0.335, 0.0087, 0.017, accent)
        legend("type", "LI ION", 0.5, 0.083, 0.0065, 0.013, "vent")
