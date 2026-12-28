"""Dimension the plate in isolation so the switch overhang cannot enlarge it."""
from html import escape

from helper.dimension.a4 import GUIDE, Sheet, fit_scale, ratio
from helper.dimension.cordless_driver.working import project_body, side_layers, surface, visible_seams
from helper.dimension.tool_orthographic.sheet import view
from helper.dimension.tool_orthographic.working import view_panel
from oomp_labels import digest_for, printed_codes
from tool_model import solids


def action(**kwargs):
    part = kwargs["part"]
    paper = kwargs.get("paper", "standalone")
    parameters = part["parameters"]
    title = part["print_title"]
    segments = part.get("oobb_details", {}).get("segments")
    if not segments:
        from helper._framework.discovery import registry
        segments = registry().require("three_d/trim_router").run(**parameters)
    pieces = solids(segments=segments)

    def elevation(rotation, layers, **options):
        names = options.get("isolate")
        selection = [solid for section,solid in zip(segments,pieces,strict=True)
                     if not names or section["name"].startswith(names)]
        projection = project_body(selection, rotation=rotation)
        faces = side_layers(patterns=layers, segments=segments, pieces=pieces, rotation=rotation)
        return projection, visible_seams(boundary=surface(projection[0][0]), layers=faces)

    common = ["Spindle","Hex nut","Lower flange","Motor","Shoulder","Upper band",
              "Bridge",["Housing","Shell *"],["Rail *","Slide stop"],"Pod","Sole","Rim"]
    front = elevation([-90,0,0], common + [
        "Cheek *","Clear collar","Pad *","Depth strip","Rack","Clamp ear *",
        "Hinge","Lever","Latch face","Switch plate","Switch *",
    ])
    speed = elevation([-90,-90,0], common + [
        "Rear guide","Cheek 1","Clear collar","Pad 1 *","Clamp ear 1","Hinge","Lever",
        "Lever pin","Badge 1","Dial seat",
    ])
    base = elevation([180,0,0], ["Fastener *"], isolate=("Sole",))
    shoe = elevation([0,0,0], [["Housing","Shell *"],"Slide floor","Rail *","Slide stop",
                                "Contact block","Lip *","Catch recess"],
                     isolate=("Pod","Housing","Rail ","Bridge","Slide ","Shell "))
    width,height = front[0][2]-front[0][1]
    bw,bd = base[0][2]-base[0][1]
    grip = parameters["sleeve_diameter_mm"]
    holder = parameters["shoe_width_mm"]
    if paper == "standalone":
        panels = [
            view_panel(front[0], label="Clamp face", box=(22,78,225,300), seams=front[1]),
            view_panel(speed[0], label="Speed side", box=(253,78,225,300), seams=speed[1]),
            view_panel(shoe[0], label="Battery shoe", box=(484,78,225,300), seams=shoe[1]),
            view_panel(base[0], label="Sole from below", box=(715,78,225,300), seams=base[1]),
        ]
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="470" viewBox="0 0 960 470">
<title>{escape(title)} dimensions</title>
<style>text {{font:16px Arial,sans-serif;fill:#123b3d}} .title {{font-size:26px;font-weight:bold}}
.label {{font-size:15px;font-weight:bold}} .panel {{fill:none;stroke:#bed4cd}}
.object {{stroke:#164f50;stroke-width:1.5;fill:#b9ded8;stroke-linejoin:round}}
.seam {{stroke:#286563;stroke-width:.95;stroke-linecap:round;stroke-linejoin:round;fill:none}}
.dim {{stroke:#587674;stroke-width:1}} .measure {{font-size:14px;text-anchor:middle}}</style>
<rect width="960" height="470" fill="white"/>
<text class="title" x="22" y="35">{escape(title)}</text>
<text x="22" y="60">Empty slide   /   Fixed depth   /   Views scaled independently</text>
{''.join(panels)}
<text class="label" x="22" y="412">Height {height:g} mm    /    Padded Ø {grip:g} mm    /    Shoe width {holder:g} mm    /    Sole {bw:g} × {bd:g} mm</text>
<text x="22" y="444">Side span includes the switches and is estimated. Verify the aperture and screw centres on the tool.</text></svg>"""

    sheet = Sheet()
    scale = fit_scale(speed[0][2][0]-speed[0][1][0],height,70,102)
    sheet.line(94,6,94,170,GUIDE)
    sheet.line(183,6,183,170,GUIDE)
    sheet.line(183,87,291,87,GUIDE)
    sheet.caption(11,16,"01   Clamp face")
    sheet.caption(100,16,"02   Speed side")
    sheet.caption(189,16,"03   Clear sole from below")
    sheet.caption(189,96,"04   Empty slide")

    def draw(data, x, y):
        return view(sheet=sheet, projection=data[0], seams=data[1], centre=(x,y), scale=scale)

    x,y,right,bottom = draw(front,46,78)
    sheet.vertical(y,bottom,right,right+10,f"{height:g} HEIGHT")
    sheet.horizontal(x,right,bottom,bottom+11,f"{width:g}")
    sheet.text(12,148,"Padded sleeve",bold=True)
    sheet.text(12,159,f"Outside diameter   {grip:g} mm")
    draw(speed,137,78)
    sheet.text(100,148,"Recorded setting",bold=True)
    sheet.text(100,159,"No battery or cutter fitted")
    x,y,right,bottom = draw(base,233,46)
    sheet.horizontal(x,right,bottom,bottom+11,f"{bw:g}")
    sheet.vertical(y,bottom,right,right+10,f"{bd:g}")
    x,y,right,bottom = draw(shoe,233,128)
    sheet.horizontal(x,right,bottom,bottom+10,f"{holder:g} SHOE")
    return sheet.finish(
        brand="OOMP   /   Cordless tools",
        title=title,
        subtitle="Trim router   /   Workshop reference",
        scale=ratio(scale),
        code=digest_for(part["oomp_id"])[:6],
        phrase=printed_codes(part)[1].replace("_"," "),
        notes=[
            "Height changes with the depth setting.",
            "Check the slide and screw positions on the tool.",
            "Sole aperture and spindle are estimates.",
        ],
    )


def preview(result):
    return result
