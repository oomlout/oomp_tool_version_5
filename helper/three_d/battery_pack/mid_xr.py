"""Mid-height XR shell with a contoured lower band and separate side marks."""

from .markings import word


def case(pack, **kwargs):
    length = kwargs["length_mm"]
    width = kwargs["width_mm"]
    shoulder = kwargs["shoulder_mm"]
    capacity = kwargs["capacity_ah"]
    shell = kwargs.get("shell", "grip rubber")
    accent = kwargs.get("accent", "yellow")
    half = width / 2
    pack.rect("Case seam", "vent", [1, -half + 3, length - 4, half - 3, 9],
              1, shoulder - 2, bevel=3)
    pack.rect("Lower shell", shell, [1, -half, length - 4, half, 9],
              1, 7, bevel=1.5)
    pack.rect("Shoulder", shell, [1, -half + 3, length - 4, half - 3, 9],
              6, shoulder, bevel=3.5)
    for side in (-1, 1):
        pack.rect(f"Mid side surround {side}", shell, [4, 4, length - 5, shoulder - 2, 8],
                  side * (half - 8), side * (half - 0.8), plane="side", bevel=1.8)
        pack.rect(f"Panel lip {side}", "dark inset", [10, 8, length - 10, shoulder - 8, 5],
                  side * (half - 1.0), side * (half - 0.08), plane="side")
        pack.rect(f"Plaque {side}", "charcoal", [11, 9, length - 11, shoulder - 9, 4],
                  side * (half - 0.8), side * (half - 0.07), plane="side")
        for index, bounds in enumerate(((3, 3, 13, shoulder - 7, 3),
                                         (length - 13, 3, length - 4, shoulder - 7, 3))):
            pack.rect(f"Mid end guard {side} {index}", shell, list(bounds),
                      side * (half - 2.5), side * half, plane="side")
        center = length / 2
        mid = (shoulder - 9 + 9) / 2
        def x_at(fraction):
            return center - side * (fraction - 0.5) * (length - 22)
        strip_left, strip_right = sorted((x_at(0.30), x_at(0.78)))
        for index, z in enumerate((mid - 4.5, mid + 4.2)):
            pack.rect(f"Mid label band {side} {index}", accent,
                      [strip_left, z, strip_right, z + 0.3, 0.1],
                      side * (half - 0.3), side * (half - 0.015), plane="side")
        left, right = sorted((x_at(0.35), x_at(0.70)))
        pack.rect(f"Mid maker field {side}", accent, [left, mid - 4, right, mid + 4, 1],
                  side * (half - 0.35), side * (half - 0.025), plane="side")
        word(pack, f"Print mid voltage {side}", "18V",
             centre=[x_at(0.16), mid], size=[0.7, 0.8], side=side,
             face=half - 0.02, near=half - 0.5, paint="lens")
        word(pack, f"Print mid maker {side}", "DEWALT",
             centre=[x_at(0.525), mid], size=[0.65, 0.7], side=side,
             face=half - 0.005, near=half - 0.5, paint="vent")
        word(pack, f"Print mid rating {side}", f"{capacity:.1f}AH",
             centre=[x_at(0.85), mid], size=[0.50, 0.6], side=side,
             face=half - 0.02, near=half - 0.5, paint=accent)
