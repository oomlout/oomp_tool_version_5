"""POWERSTACK pouch-style outer shell with separate grey overmould and side art."""

from .markings import word


def case(pack, **kwargs):
    length = kwargs["length_mm"]
    width = kwargs["width_mm"]
    shoulder = kwargs["shoulder_mm"]
    shell = kwargs.get("shell", "grip rubber")
    accent = kwargs.get("accent", "yellow")
    half = width / 2
    band_top = shoulder - 9
    pack.rect("Case seam", shell, [1, -half + 1.5, length - 4, half - 1.5, 6],
              1, shoulder - 2, bevel=2)
    pack.rect("Lower shell", shell, [1, -half, length - 4, half, 7],
              1, 7, bevel=1.3)
    pack.rect("Pouch band", "graphite", [1, -half + 2, length - 4, half - 2, 7],
              6, band_top, bevel=2)
    pack.rect("Shoulder", accent, [1, -half + 2, length - 4, half - 2, 7],
              band_top - 1, shoulder, bevel=2.5)
    for side in (-1, 1):
        pack.rect(f"Pouch side {side}", "graphite", [5, 4, length - 6, band_top + 1, 5],
                  side * (half - 5), side * (half - 0.8), plane="side", bevel=1)
        pack.rect(f"Panel lip {side}", "dark inset", [30, 7, length - 8, band_top - 3, 3],
                  side * (half - 1), side * (half - 0.08), plane="side")
        pack.rect(f"Plaque {side}", "graphite", [31, 8, length - 9, band_top - 4, 2],
                  side * (half - 0.8), side * (half - 0.07), plane="side")
        for index, bounds in enumerate(((3, 3, 12, band_top - 2, 2),
                                         (length - 12, 3, length - 4, band_top - 2, 2))):
            pack.rect(f"Pouch end guard {side} {index}", shell, list(bounds),
                      side * (half - 2), side * half, plane="side")
        centre = (30 + length - 8) / 2
        mid = (8 + band_top - 4) / 2
        label_width = length - 38
        def x_at(fraction):
            return centre - side * (fraction - 0.5) * label_width
        def legend(name, text, x, z, sx, sy, colour):
            word(pack, f"Print pouch {name} {side}", text, centre=[x_at(x), z],
                 size=[sx, sy], side=side, face=half - 0.015, near=half - 0.6, paint=colour)
        a, b = sorted((x_at(0.03), x_at(0.28)))
        pack.rect(f"Pouch maker field {side}", accent, [a, mid + 0.2, b, mid + 4.5, 0.4],
                  side * (half - 0.30), side * (half - 0.02), plane="side")
        legend("maker", "DEWALT", 0.155, mid + 2.1, 0.45, 0.5, "vent")
        legend("voltage", "18V", 0.15, mid - 3, 0.48, 0.55, "lens")
        legend("XR", "XR", 0.50, mid, 2.15, 2.1, accent)
        legend("power", "POWER", 0.84, mid + 1.7, 0.32, 0.4, "lens")
        legend("stack", "STACK", 0.84, mid - 1.8, 0.32, 0.4, "lens")
        blue_x = x_at(0.92)
        for index in range(3):
            z = mid - 2 + index * 1.7
            pack.rect(f"Pouch blue bar {side} {index}", "powerstack blue",
                      [blue_x - 1.0, z, blue_x + 1.0, z + 0.55, 0.1],
                      side * (half - 0.3), side * (half - 0.015), plane="side")
