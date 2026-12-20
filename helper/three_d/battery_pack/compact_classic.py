"""Compact XR side printing and dark guard, with rating independent of the shell."""

from .markings import word


def add_label(pack, **kwargs):
    side = kwargs["side"]
    edge = kwargs["edge"]
    length = kwargs["length_mm"]
    bottom = kwargs["label_bottom"]
    top = kwargs["label_top"]
    capacity = kwargs["capacity_ah"]
    accent = kwargs.get("accent", "yellow")
    midpoint = (bottom + top) / 2
    def x_at(fraction):
        return length / 2 - side * (fraction - 0.5) * (length - 18)
    face = edge - 0.02
    near = edge - 0.5
    x1, x2 = sorted((x_at(0.23), x_at(0.46)))
    pack.rect(f"Classic maker field {side}", accent, [x1, bottom + 0.4, x2, top - 0.4, 0.5],
              side * (edge - 0.26), side * (edge - 0.025), plane="side")
    word(pack, f"Print classic maker {side}", "DEWALT",
         centre=[x_at(0.345), midpoint], size=[0.62, 0.66], side=side,
         face=edge - 0.005, near=near, paint="vent")
    word(pack, f"Print classic XR {side}", "XR",
         centre=[x_at(0.63), midpoint], size=[1.85, 1.5], side=side,
         face=face, near=near, paint=accent)
    word(pack, f"Print classic voltage {side}", "18V",
         centre=[x_at(0.88), midpoint + 2], size=[0.38, 0.42], side=side,
         face=face, near=near, paint="lens")
    word(pack, f"Print classic rating {side}", f"{capacity:.1f}AH",
         centre=[x_at(0.88), midpoint - 2], size=[0.37, 0.4], side=side,
         face=face, near=near, paint=accent)
    for index in range(4):
        x = x_at(0.08 + index * 0.025)
        pack.rect(f"Classic side rib {side} {index}", "black oxide",
                  [x - 0.6, bottom + 1, x + 0.6, top - 1, 0.5],
                  side * (edge - 0.3), side * (edge - 0.01), plane="side")
