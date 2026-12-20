"""Tall FLEXVOLT casing and dual-voltage side markings."""

from helper.three_d.cordless_driver.single_light import rounded
from .markings import word


def case(pack, **kwargs):
    length = kwargs["length_mm"]
    width = kwargs["width_mm"]
    shoulder = kwargs["shoulder_mm"]
    capacity = kwargs["capacity_ah"]
    shell = kwargs.get("shell", "grip rubber")
    accent = kwargs.get("accent", "yellow")
    vents = kwargs.get("flex_vent_count", 0)
    half = width / 2
    pack.rect("Case seam", "vent", [1.2, -half + 4, length - 4, half - 4, 10],
              1, shoulder - 2, bevel=3)
    pack.rect("Lower shell", shell, [1.2, -half + 3, length - 4, half - 3, 9],
              1, shoulder - 7, bevel=3)
    pack.rect("Shoulder", accent, [2, -half + 3.8, length - 4, half - 3.8, 9],
              shoulder - 9, shoulder, bevel=2.5)
    pack.rect("Flex rear cap", shell, [-half + 5, 2, half - 5, shoulder - 5, 5],
              length - 5, length, plane="end", bevel=1)
    for side in (-1, 1):
        pack.rect(f"Flex surround {side}", shell, [3, 3, length - 4, shoulder - 4, 9],
                  side * (half - 6), side * (half - 0.7), plane="side", bevel=2)
        if vents:
            surround = pack.parts[-1]
            surround.pop("bevel_mm", None)
            openings = []
            for index in range(vents):
                x = 20 + index * ((length - 40) / max(1, vents - 1))
                openings.append([list(point) for point in rounded(x - 2, 5, x + 2, 10, 0.5)])
            surround["holes"] = openings
        pack.rect(f"Flex yellow rim {side}", accent, [14, 12, length - 13, shoulder - 14, 5],
                  side * (half - 0.9), side * (half - 0.12), plane="side")
        pack.rect(f"Flex plaque {side}", "charcoal", [15.5, 13.5, length - 14.5, shoulder - 15.5, 4],
                  side * (half - 0.8), side * (half - 0.07), plane="side")
        for end, x in enumerate((6, length - 9)):
            for index, z in enumerate((12, shoulder - 20)):
                pack.rect(f"Flex fastener {side} {end} {index}", "black oxide",
                          [x, z, x + 4, z + 4, 1.8], side * (half - 1),
                          side * half, plane="side")
        for index in range(vents):
            x = 20 + index * ((length - 40) / max(1, vents - 1))
            pack.rect(f"Flex lower vent {side} {index}", "vent", [x - 2, 5, x + 2, 10, 0.5],
                      side * (half - 3.2), side * (half - 2.9), plane="side")
        center = length / 2
        label_width = length - 30
        mid = (shoulder - 2) / 2
        def x_at(fraction):
            return center - side * (fraction - 0.5) * label_width
        def legend(name, text, x, z, sx, sy, colour):
            word(pack, f"Print flex {name} {side}", text, centre=[x_at(x), z],
                 size=[sx, sy], side=side, face=half - 0.015, near=half - 0.6, paint=colour)
        crown = []
        crown.append([x_at(0.02), mid + 8])
        crown.append([x_at(0.14), mid + 8])
        crown.append([x_at(0.24), mid + 11])
        crown.append([x_at(0.76), mid + 11])
        crown.append([x_at(0.86), mid + 8])
        crown.append([x_at(0.98), mid + 8])
        crown.append([x_at(0.98), mid + 17])
        crown.append([x_at(0.02), mid + 17])
        pack.panel(f"Flex maker field {side}", accent, crown,
                   side * (half - 0.3), side * (half - 0.02), plane="side")
        legend("maker", "DEWALT", 0.50, mid + 14, 0.7, 0.7, "vent")
        word(pack, f"Print flex moulded {side}", "LI ION",
             centre=[x_at(0.50), shoulder - 11], size=[0.53, 0.5], side=side,
             face=half - 0.015, near=half - 3, paint="graphite")
        legend("capacity", f"{capacity:g}AH", 0.14, mid + 5, 0.56, 0.58, "lens")
        legend("low", "18V", 0.14, mid - 5, 0.72, 0.8, "lens")
        legend("high", "54V", 0.87, mid - 5, 0.72, 0.8, "lens")
        legend("XR", "XR", 0.39, mid, 2.2, 2.2, "lens")
        legend("FLEX", "FLEX", 0.66, mid + 3, 0.8, 0.82, "lens")
        legend("VOLT", "VOLT", 0.66, mid - 2, 0.8, 0.82, "red vinyl")
