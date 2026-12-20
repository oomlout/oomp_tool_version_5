"""Yellow-shouldered XR battery case with a full-width side badge."""

from .markings import side_label


def case(pack, **kwargs):
    length = kwargs["length_mm"]
    half = kwargs["width_mm"] / 2
    shoulder = kwargs["shoulder_mm"]
    shell = kwargs.get("shell", "grip rubber")
    accent = kwargs.get("accent", "yellow")
    parting = shoulder * 0.56
    edge = half - 0.95

    pack.rect("Case seam", "vent", [1, -half + 3.1, length - 3, half - 3.1, 9],
              2, shoulder - 3, bevel=4)
    pack.rect("Lower shell", shell, [0.88, -half + 2.8, length - 2.5, half - 2.8, 10],
              1.2, parting, bevel=4.3)
    pack.rect("Shoulder", accent, [0.88, -half + 2.8, length - 2.5, half - 2.8, 10],
              parting + 0.38, shoulder, bevel=4.3)
    for sign in (-1, 1):
        pack.rect(f"Guard {sign}", shell, [3, 0, length - 3, parting + 3, 9],
                  sign * (edge - 11), sign * (edge - 0.23), plane="side", bevel=4.2)
        pack.rect(f"Upper rim {sign}", accent, [5, parting - 1, length - 5, shoulder - 0.25, 8],
                  sign * (edge - 7), sign * (edge - 0.23), plane="side", bevel=3)
        pack.rect(f"Panel lip {sign}", "dark inset", [6, 3, length - 6, shoulder - 8, 7],
                  sign * (edge - 6), sign * edge, plane="side", bevel=1.9)
        pack.rect(f"Plaque {sign}", "charcoal", [8, 5, length - 8, shoulder - 10, 5],
                  sign * (edge - 1.4), sign * (edge + 0.09), plane="side", bevel=0.58)
        side_label(pack, side=sign, bounds=[8, 5, length - 8, shoulder - 10],
                   face=edge + 0.09, **kwargs)
        pack.rect(f"Outer bumper {sign}", shell, [1, 3, 6, parting - 1, 2],
                  sign * (half - 2), sign * half, plane="side", bevel=0.6)
        for index in range(5):
            y = sign * (edge - 0.45)
            pack.rect(f"End guard rib {sign} {index}", shell,
                      [1.4 + index * 1.1, 5, 2.1 + index * 1.1, parting - 2, 0.3],
                      y - 0.4, y + 0.4, plane="side", bevel=0.2)
