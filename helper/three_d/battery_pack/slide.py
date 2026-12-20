"""Exterior XR slide module. All stations referenced to the release end and shoulder."""


def add_slide(pack, **kwargs):
    rail = kwargs["rail_width_mm"] / 2
    end = kwargs["rail_end_mm"]
    catch = kwargs["latch_x_mm"]
    tongue = kwargs["latch_width_mm"] / 2
    slots = kwargs["contact_offsets_mm"]
    button = kwargs["release_width_mm"] / 2
    crown = kwargs["height_mm"]
    shoulder = kwargs["shoulder_mm"]
    base = shoulder + 2
    top = crown - 5.6
    yellow = kwargs.get("accent", "yellow")
    shell = kwargs.get("shell", "grip rubber")
    terminal_finish = kwargs.get("terminal_finish") or "dark inset"
    if end > kwargs["length_mm"] - 9 or 2*rail > kwargs["width_mm"]-10:
        raise ValueError("Slide must fit inside the shoulder")
    if not 16 <= crown-shoulder <= 24:
        raise ValueError("This slide expects 16 to 24 mm above the shoulder")
    if (len(slots) != 5 or any(abs(y) > rail-9 for y in slots)
            or any(b-a < 3.5 for a, b in zip(slots, slots[1:]))):
        raise ValueError("Provide five spaced slot offsets inside the terminal block")
    # The shelf and overhanging flanges deliberately leave shadow gaps below the rails.
    pack.rect("Deck", shell, [7, -rail-4, end+12, rail+4, 7], shoulder-4, base, bevel=1)
    pack.rect("Slide core", "dark inset", [16,-rail+4,end-11,rail-4,3], base-1,top-1,bevel=1)
    pack.rect("Guide flange", shell, [18,-rail,end-20,rail,2], top-3.6,top,bevel=0.7)
    for sign in (-1,1):
        y = sign*(rail-3)
        pack.rect(f"Rail land {sign}", shell, [24,y-2.7,42,y+2.7,1],base-0.5,top-2,bevel=0.6)
        pack.rect(f"Rail lip {sign}", "charcoal", [44,y-3,end-23,y+3,1],base-0.5,base+1.1,bevel=0.5)
        for i in range(2):
            x = 43 + 13*i
            pack.rect(f"Guide notch {sign} {i}", "vent", [x,top-3,x+8,top-0.9,0.7],
                      sign*rail-0.17, sign*rail+0.17, plane="side")
    # Separate fingers close against a recessed floor. No pin assignment or mating tolerances.
    pack.rect("Terminal recess", "vent", [end-24,-rail+7,end,rail-7,1.5],base-0.6,base+1)
    pack.rect("Terminal bridge", shell, [end-22,-rail+4,end-10,rail-4,1.2],base-0.3,top-0.08,bevel=0.55)
    edges = [-rail+7, *slots, rail-7]
    for i, (a,b) in enumerate(zip(edges,edges[1:])):
        pack.rect(f"Terminal finger {i}", terminal_finish, [end-12,a+1,end,b-1,0.48],
                  base+0.2,top-0.15,bevel=0.32)
    for i,y in enumerate(slots):
        pack.rect(f"Contact shadow {i}", "vent", [end-11,y-1.08,end-2,y+1.08,0.35],
                  base+0.4,top-3.8)
        pack.rect(f"Contact glint {i}", "brass", [end-9,y-0.6,end-4,y-0.1,0.2],
                  top-4,top-3.45)
    # Rounded shoulders rise above the dark slide and surround a pitched release paddle.
    def ridge(name, finish, points, half, bevel):
        pack.panel(name, finish, points, -half, half, plane="side", bevel=bevel)
    ridge("Release hood",shell,[
        (0.65,shoulder-12),(0.65,shoulder-5),(2,shoulder+0.3),(9,crown-10),
        (18,crown-1),(20,crown),(22,crown),(24,crown-1.7),(26,top),
        (32,base+2),(37,base),(40,shoulder-3),(40,shoulder-12),
    ],rail+2,2)
    ridge("Paddle surround","vent",[
        (0.36,shoulder-14),(0.36,shoulder-4),(2,shoulder+1.5),(18,crown-0.7),
        (22,crown-1.6),(22,shoulder-14),
    ],button+1,1)
    ridge("Release paddle",yellow,[
        (0,shoulder-13),(0,shoulder-4),(1,shoulder+1),(16,crown-1.8),
        (18,crown-2.3),(18,shoulder-12),
    ],button,1.25)
    for i in range(3):
        x = 3.8+2.6*i
        z = shoulder+1+(x-1)*(crown-shoulder-2.8)/15
        ridge(f"Paddle ridge {i}",yellow,[(x-1,z-0.4),(x,z+1.1),(x+1,z+1.3),(x+0.9,z-2)],button-4,0.32)
    pack.rect("Latch slot","vent",[catch-4,-tongue-1,catch+4,tongue+1,1],top-0.6,top+0.16)
    ridge("Latch",yellow,[(catch-3,top-1),(catch-3,crown-1),(catch-1.5,crown-0.7),
                          (catch+3,top+0.65),(catch+3,top-1)],tongue,0.45)
    for i in range(4):
        y = (i-1.5)*tongue/2.4
        pack.rect(f"Latch rib {i}",yellow,[catch-2.2,y-0.35,catch+2.3,y+0.35,0.2],
                  top-0.2,crown-1.7,bevel=0.12)
