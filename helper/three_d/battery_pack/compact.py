"""Compact shallow XR case and narrow, independently readable side badges."""

from .markings import word


def case(pack, **kwargs):
    length = kwargs["length_mm"]
    width = kwargs["width_mm"]
    shoulder = kwargs["shoulder_mm"]
    capacity = kwargs["capacity_ah"]
    shell = kwargs.get("shell", "grip rubber")
    accent = kwargs.get("accent", "yellow")
    upper_finish = kwargs.get("case_upper_finish") or accent
    artwork = kwargs.get("compact_artwork", "modern")
    edge = width / 2
    split = shoulder * 0.43
    label_bottom = 5.0
    label_top = shoulder * 0.68

    pack.rect("Case seam", shell, [1, -edge + 2.8, length - 3, edge - 2.8, 8],
              1.3, shoulder - 2, bevel=3)
    pack.rect("Lower shell", shell, [0.9, -edge, length - 2.5, edge, 8],
              1, label_bottom + 0.1, bevel=1.2)
    pack.rect("Shoulder", upper_finish, [1, -edge + 2.6, length - 2.5, edge - 2.6, 9],
              split, shoulder, bevel=3)
    for side in (-1, 1):
        pack.rect(f"Compact edge {side}", shell, [3, 1, length - 4, split + 4, 5],
                  side * (edge - 8), side * (edge - 0.8), plane="side", bevel=1.6)
        pack.rect(f"Panel lip {side}", "dark inset", [8, label_bottom - 0.8, length - 8, label_top + 0.8, 3],
                  side * (edge - 0.9), side * (edge - 0.08), plane="side")
        pack.rect(f"Plaque {side}", "charcoal", [9, label_bottom, length - 9, label_top, 2],
                  side * (edge - 0.7), side * (edge - 0.07), plane="side")
        for index, bounds in enumerate(((3, 3, 12, label_top + 1, 3),
                                         (length - 12, 3, length - 4, label_top + 1, 3))):
            pack.rect(f"Compact end guard {side} {index}", shell, list(bounds),
                      side * (edge - 2.5), side * edge, plane="side", bevel=0.65)
        if artwork == "legacy":
            from .compact_legacy import add_label
            add_label(pack, side=side, label_bottom=label_bottom, label_top=label_top,
                      edge=edge, **kwargs)
            continue
        if artwork == "classic":
            from .compact_classic import add_label
            add_label(pack, side=side, label_bottom=label_bottom, label_top=label_top,
                      edge=edge, **kwargs)
            continue
        if artwork != "modern":
            raise ValueError(f"Unknown compact artwork {artwork}")
        centre = length / 2
        label_height = label_top - label_bottom
        face = edge - 0.035
        near = edge - 0.35
        def x_at(fraction):
            return centre - side * (fraction - 0.5) * (length - 18)
        pack.rect(f"Compact brand field {side}", accent,
                  [centre - 15, label_bottom + 0.5, centre + 15, label_top - 0.5, 0.6],
                  side * (edge - 0.25), side * (edge - 0.025), plane="side")
        word(pack, f"Print compact voltage {side}", "18V",
             centre=[x_at(0.15), label_bottom + label_height * 0.5], size=[0.62, 0.76],
             side=side, face=face, near=near, paint="lens")
        word(pack, f"Print compact XR {side}", "XR",
             centre=[x_at(0.29), label_bottom + label_height * 0.5], size=[0.62, 0.76],
             side=side, face=face, near=near, paint=accent)
        word(pack, f"Print compact maker {side}", "DEWALT",
             centre=[centre, label_bottom + label_height * 0.5], size=[0.80, 0.80],
             side=side, face=edge - 0.005, near=near, paint="vent")
        word(pack, f"Print compact rating {side}", f"{capacity:.1f}AH",
             centre=[x_at(0.82), label_bottom + label_height * 0.5], size=[0.57, 0.73],
             side=side, face=face, near=near, paint=accent)
