"""Compact XR label with voltage first and maker field at the trailing end."""

from .markings import word


def add_label(pack, **kwargs):
    side = kwargs["side"]
    edge = kwargs["edge"]
    length = kwargs["length_mm"]
    bottom = kwargs["label_bottom"]
    top = kwargs["label_top"]
    capacity = kwargs["capacity_ah"]
    accent = kwargs.get("accent", "yellow")
    mid = (bottom + top) / 2
    near = edge - 0.5
    face = edge - 0.02
    def x_at(fraction):
        return length / 2 - side * (fraction - 0.5) * (length - 18)
    left, right = sorted((x_at(0.12), x_at(0.97)))
    for index, height in enumerate((bottom + 0.35, top - 0.65)):
        pack.rect(f"Legacy border {side} {index}", accent,
                  [left, height, right, height + 0.30, 0.1],
                  side * (edge - 0.25), side * (edge - 0.015), plane="side")
    for index, x in enumerate((left, right - 0.3)):
        pack.rect(f"Legacy border end {side} {index}", accent,
                  [x, bottom + 0.35, x + 0.3, top - 0.35, 0.1],
                  side * (edge - 0.25), side * (edge - 0.015), plane="side")
    a, b = sorted((x_at(0.76), x_at(0.97)))
    pack.rect(f"Legacy maker field {side}", accent, [a, bottom + 0.4, b, top - 0.4, 0.5],
              side * (edge - 0.26), side * (edge - 0.025), plane="side")
    word(pack, f"Print legacy voltage {side}", "18V",
         centre=[x_at(0.25), mid], size=[0.70, 0.88], side=side,
         face=face, near=near, paint="lens")
    word(pack, f"Print legacy XR {side}", "XR",
         centre=[x_at(0.47), mid], size=[0.95, 1.0], side=side,
         face=face, near=near, paint=accent)
    word(pack, f"Print legacy rating {side}", f"{capacity:.1f}AH",
         centre=[x_at(0.67), mid - 1.5], size=[0.31, 0.35], side=side,
         face=face, near=near, paint="lens")
    word(pack, f"Print legacy chemistry {side}", "LI ION",
         centre=[x_at(0.67), mid + 1.6], size=[0.31, 0.35], side=side,
         face=face, near=near, paint="lens")
    word(pack, f"Print legacy maker {side}", "DEWALT",
         centre=[x_at(0.86), mid], size=[0.56, 0.60], side=side,
         face=edge - 0.005, near=near, paint="vent")
    for index in range(5):
        x = x_at(0.025 + index * 0.025)
        pack.rect(f"Legacy side rib {side} {index}", "black oxide",
                  [x - 0.55, bottom + 1, x + 0.55, top - 1, 0.4],
                  side * (edge - 0.3), side * (edge - 0.01), plane="side")
