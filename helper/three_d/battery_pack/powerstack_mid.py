"""Mid-size pouch battery casing with a broad yellow shoulder and dark base."""

from .markings import word


def case(pack, **kwargs):
    length = kwargs["length_mm"]
    width = kwargs["width_mm"]
    shoulder = kwargs["shoulder_mm"]
    capacity = kwargs["capacity_ah"]
    shell = kwargs.get("shell", "grip rubber")
    accent = kwargs.get("accent", "yellow")
    half = width / 2
    large = kwargs.get("case_variant") == "powerstack_large"
    split = shoulder * (0.56 if large else 0.48)
    pack.rect("Case seam", shell, [1, -half + 2, length - 4, half - 2, 7],
              1, shoulder - 1, bevel=2)
    pack.rect("Lower shell", shell, [1, -half + 2, length - 4, half - 2, 7],
              1, split + 2, bevel=1.5)
    pack.rect("Shoulder", accent, [1, -half + 1.5, length - 4, half - 1.5, 7],
              split, shoulder, bevel=2.5)
    for side in (-1, 1):
        pack.rect(f"Mid pouch surround {side}", "graphite", [5, 4, length - 6, split + 4, 5],
                  side * (half - 5), side * (half - 0.8), plane="side", bevel=1)
        pack.rect(f"Panel lip {side}", "dark inset", [12, 5, length - 12, split + 3, 4],
                  side * (half - 1), side * (half - 0.08), plane="side")
        pack.rect(f"Plaque {side}", "graphite", [13, 6, length - 13, split + 2, 3],
                  side * (half - 0.8), side * (half - 0.07), plane="side")
        for index, bounds in enumerate(((3, 3, 12, split, 2),
                                         (length - 12, 3, length - 4, split, 2))):
            pack.rect(f"Mid pouch guard {side} {index}", shell, list(bounds),
                      side * (half - 2), side * (half - 0.25 if large else half), plane="side")
        if large:
            for end, x0 in enumerate((4, length - 11)):
                for index in range(4):
                    z = 5 + index * 3.0
                    pack.rect(f"Large pouch end rib {side} {end} {index}", "graphite",
                              [x0, z, x0 + 7, z + 0.8, 0.2],
                              side * (half - 0.45), side * half, plane="side")
        centre = length / 2
        label_width = length - 26
        mid = (split + 8) / 2
        def x_at(fraction):
            return centre - side * (fraction - 0.5) * label_width
        def legend(name, text, x, z, sx, sy, colour):
            word(pack, f"Print mid pouch {name} {side}", text, centre=[x_at(x), z],
                 size=[sx, sy], side=side, face=half - 0.015, near=half - 0.6, paint=colour)
        a, b = sorted((x_at(0.03), x_at(0.31)))
        pack.rect(f"Mid pouch maker field {side}", accent, [a, mid + 1, b, mid + 4.5, 0.4],
                  side * (half - 0.3), side * (half - 0.02), plane="side")
        legend("maker", "DEWALT", 0.17, mid + 2.8, 0.4, 0.42, "vent")
        legend("rating", f"18V {capacity:.1f}AH", 0.17, mid - 2, 0.31, 0.43, "lens")
        legend("XR", "XR", 0.51, mid, 3.3 if large else 2.4,
               2.6 if large else 1.95, accent)
        if large:
            a, b = sorted((x_at(0.04), x_at(0.93)))
            pack.rect(f"Large pouch badge crown {side}", accent,
                      [a, mid + 7, b, mid + 7.8, 0.2],
                      side * (half - 0.3), side * (half - 0.015), plane="side")
        legend("power", "POWER", 0.82, mid + 1.5, 0.32, 0.38, "lens")
        legend("stack", "STACK", 0.82, mid - 1.5, 0.32, 0.38, "lens")
        x = x_at(0.93)
        for index in range(3):
            z = mid - 1.7 + index * 1.5
            pack.rect(f"Mid pouch blue bar {side} {index}", "powerstack blue",
                      [x - 1, z, x + 1, z + 0.5, 0.1],
                      side * (half - 0.3), side * (half - 0.015), plane="side")
