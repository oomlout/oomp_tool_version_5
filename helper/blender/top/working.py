"""Top view in Z-up world coordinates."""
from helper.blender.settings import camera, vector


def action(**kwargs):
    eye = vector(kwargs.get("eye", [0, 0, 1]))
    margin = kwargs.get("margin", 1.18)
    transparent = kwargs.get("transparent", False)
    exposure = kwargs.get("exposure", -0.85)
    spread = 0
    # Softbox offsets are multiples of model size. Power is in watts at 100 mm.
    lights = [
        ([-1.3, -1.4, 2.6], 2.6, 2),
        ([0.5, 1.7, 1.2], 1, 1),
        ([2, -0.3, 1.2], 0.5, 1.2),
    ]
    if eye[2] < 0:
        if not transparent:
            raise ValueError("Use transparent: true to remove the floor for an underside view")
        lights = [([x, y, -z], watts, size) for (x,y,z),watts,size in lights]
    return camera(
        eye=eye,
        margin=margin,
        transparent=transparent,
        exposure=exposure,
        spread=spread,
        lights=lights,
        ambient=0.32,
        transform="Khronos PBR Neutral",
    )
