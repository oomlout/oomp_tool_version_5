"""A field worksheet. No tool dimensions are implied by the schematic."""
from html import escape


def action(**kwargs):
    part = kwargs["part"]
    title = escape(part["print_title"])
    parameters = part.get("parameters", {})
    measured = part.get("measurement_basis", {}).get("owner_measured", [])
    rows = (
        "Overall height with base",
        "Motor barrel diameter",
        "Base width and length",
        "Clear opening diameter",
        "Shoe width and length",
        "Collet size",
    )
    known = {}
    if "height_mm" in measured:
        known[0] = f'{parameters["height_mm"]:g}'
    if {"base_width_mm","base_depth_mm"}.issubset(measured):
        known[2] = f'{parameters["base_width_mm"]:g} × {parameters["base_depth_mm"]:g}'
    if "shoe_width_mm" in measured:
        known[4] = f'{parameters["shoe_width_mm"]:g} × _____'
    note = "Verify the nameplate and battery platform first."
    if "sleeve_diameter_mm" in measured:
        note = f'Padded sleeve Ø {parameters["sleeve_diameter_mm"]:g} mm. Measure the metal barrel separately.'
    fields = []
    for index, name in enumerate(rows):
        y = 155 + index * 51
        fields.append(f'<text x="415" y="{y}">{index+1:02}    {name}</text>')
        if index in known:
            fields.append(f'<text x="745" y="{y}">{known[index]}</text>')
        else:
            fields.append(f'<path d="M745 {y}h134"/>')
        fields.append(f'<text x="889" y="{y}">mm</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="520" viewBox="0 0 960 520">
<title>{title} measurement worksheet</title>
<style>text {{font: 17px Arial;fill:#123b3d}} .title {{font:bold 28px Arial}}
path,rect {{stroke:#175758;stroke-width:1.8;fill:none}} .body {{fill:#d3eee8}}
.num {{font:bold 16px Arial;fill:#975006}}</style>
<path fill="white" style="stroke:none;fill:white" d="M0 0H960V520H0Z"/>
<text class="title" x="30" y="50">{title}   /   Field measurements</text>
<text x="30" y="83">Trim router diagram   ·   Not to scale   ·   {note}</text>
<rect class="body" x="133" y="122" width="190" height="45" rx="10"/>
<rect x="156" y="167" width="144" height="174" rx="15"/>
<rect class="body" x="145" y="266" width="166" height="95" rx="8"/>
<rect x="111" y="391" width="234" height="19" rx="3"/>
<path d="M146 359L134 391M310 359L322 391M210 361v21h36v-21M199 410v10h58v-10"/>
<path d="M90 122H70V410H90M156 211h144M111 424v12h234v-12"/>
<g class="num"><text class="num" x="40" y="270">01</text><text class="num" x="217" y="205">02</text>
<text class="num" x="216" y="457">03</text><text class="num" x="263" y="427">04</text>
<text class="num" x="218" y="149">05</text><text class="num" x="254" y="380">06</text></g>
{''.join(fields)}
<text x="30" y="496">Photograph the plate, shoe and base with a ruler in the same plane. Record the depth setting.</text>
</svg>"""


def preview(result):
    return result
