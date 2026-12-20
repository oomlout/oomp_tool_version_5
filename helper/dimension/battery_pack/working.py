"""Battery side, plan and ends. Derive overall dimensions from the entire mesh."""
from html import escape

from helper.dimension.a4 import GUIDE, Sheet, fit_scale, ratio
from helper.dimension.cordless_driver.working import project_body, side_layers, surface, visible_seams
from helper.dimension.tool_orthographic.sheet import view
from helper.dimension.tool_orthographic.working import view_panel
from oomp_labels import digest_for, printed_codes
from tool_model import solids


def action(**kwargs):
    part = kwargs["part"]
    paper = kwargs.get("paper","standalone")
    segments = part.get("oobb_details",{}).get("segments")
    layers = part.get("detail_patterns",{})
    parameters = part["parameters"]
    title = part["print_title"]
    gauge_present = parameters.get("gauge_present", True)
    front_gauge = gauge_present and parameters.get("gauge_end", "rear") == "front"
    rear_label = "Gauge and release" if front_gauge else "Gauge end" if gauge_present else "Rear end"
    if not segments:
        from helper._framework.discovery import registry
        segments = registry().require("three_d/battery_pack").run(**parameters)
    pieces = solids(segments=segments)

    def elevation(name,rotation):
        proj = project_body(pieces,rotation=rotation)
        faces = side_layers(patterns=layers.get(name,[]),segments=segments,
                            pieces=pieces,rotation=rotation)
        return proj,visible_seams(boundary=surface(proj[0][0]),layers=faces)

    side,s_lines = elevation("side",[-90,0,0])
    top,t_lines = elevation("top",[0,0,0])
    gauge,g_lines = elevation("gauge",[-90,90,0] if front_gauge else [-90,-90,0])
    length,height = side[2]-side[1]
    width = (gauge[2]-gauge[1])[0]
    shoulder = parameters["shoulder_mm"]
    basis = part.get("measurement_basis",{}).get("envelope")
    status = "Published" if basis=="manufacturer_nominal" else "Reference"
    if paper == "standalone":
        panels = [
            view_panel(side, label="Side profile", box=(22,90,310,292), seams=s_lines),
            view_panel(top, label="Slide and latch", box=(343,90,310,292), seams=t_lines),
            view_panel(gauge, label=rear_label, box=(664,90,274,292), seams=g_lines),
        ]
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="470" viewBox="0 0 960 470">
<title>{escape(title)} reference</title>
<style>text {{font:16px Arial,sans-serif;fill:#123b3d}} .title {{font-size:26px;font-weight:bold}}
.label {{font-size:15px;font-weight:bold}} .panel {{fill:none;stroke:#bed4cd}}
.object {{stroke:#164f50;stroke-width:1.5;fill:#b9ded8;stroke-linejoin:round}}
.seam {{stroke:#286563;stroke-width:.95;stroke-linecap:round;stroke-linejoin:round;fill:none}}
.dim {{stroke:#587674;stroke-width:1}} .measure {{font-size:14px;text-anchor:middle}}</style>
<rect width="960" height="470" fill="white"/>
<text class="title" x="22" y="38">{escape(title)}</text>
<text x="22" y="67">Slide pack   /   Release at left   /   Independently scaled views</text>
{''.join(panels)}
<text x="22" y="416" class="label">{status} envelope   {length:g} × {width:g} × {height:g} mm</text>
<text x="22" y="445">Shoulder estimate   {shoulder:g} mm   /   Confirm rail and latch clearances on the pack.</text></svg>"""

    release,r_lines = elevation("release",[-90,-90,0] if front_gauge else [-90,90,0])
    scale = fit_scale(length,max(width,height),78,47)
    sheet = Sheet()
    sheet.line(103,6,103,170,GUIDE)
    sheet.line(190,6,190,170,GUIDE)
    sheet.line(6,88,190,88,GUIDE)
    sheet.caption(12,16,"01   Side profile")
    sheet.caption(109,16,"02   Fuel gauge" if gauge_present else "02   Rear end")
    sheet.caption(12,98,"03   Slide and latch")
    sheet.caption(109,98,"04   Rear end" if front_gauge else "04   Thumb release")
    sheet.caption(197,16,"05   Reference dimensions")
    def draw(proj,lines,x,y):
        return view(sheet=sheet,projection=proj,seams=lines,centre=(x,y),scale=scale)
    x,y,right,bottom = draw(side,s_lines,51,47)
    sheet.horizontal(x,right,bottom,bottom+10,f"{length:g} LENGTH")
    sheet.vertical(y,bottom,right,right+9,f"{height:g}")
    x,y,right,bottom = draw(gauge,g_lines,146,47)
    sheet.horizontal(x,right,bottom,bottom+10,f"{width:g} WIDTH")
    draw(top,t_lines,51,132)
    draw(release,r_lines,146,132)
    sheet.text(197,32,f"{status} envelope",bold=True)
    sheet.text(197,43,f"{length:g} × {width:g} × {height:g} mm",size=5,bold=True)
    sheet.text(197,55,"Length × width × height")
    sheet.line(197,64,284,64,GUIDE)
    sheet.text(197,76,f"Estimated shoulder     {shoulder:g} mm",bold=True)
    sheet.text(197,86,"From base to casing below slide")
    sheet.text(197,103,"Release at left in views 01 and 03.")
    sheet.text(197,112,"Latch shown at rest.")
    sheet.text(197,121,"Check on the actual pack before use.")
    sheet.line(215,145,265,145,GUIDE)
    for i in range(51):
        tick = 4 if i%10==0 else 2 if i%5==0 else 1
        sheet.line(215+i,145,215+i,145-tick,GUIDE)
    sheet.text(240,154,"50 mm AT 100%",anchor="middle",mono=True)
    return sheet.finish(
        brand="OOMP   /   Cordless tools",
        title=title,
        subtitle="Slide pack   /   External reference",
        scale=ratio(scale),
        code=digest_for(part["oomp_id"])[:6],
        phrase=printed_codes(part)[1].replace("_"," "),
        notes=[
            "Overall size includes the release and gauge." if gauge_present else "Overall size includes the release and rear end.",
            "Rails and latch are estimated from photographs.",
            "Verify the fit before designing a holder.",
        ],
    )


def preview(result):
    return result
