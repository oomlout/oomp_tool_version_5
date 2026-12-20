"""Blender-side workbench scene. All layout coordinates are millimetres."""
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_printed_pieces import load_meshes, setup_scene, surface


def linear(hex_colour):
    values = bytes.fromhex(hex_colour.lstrip("#"))
    return tuple(v / 3294.6 if v <= 10 else ((v / 255 + 0.055) / 1.055) ** 2.4 for v in values)


def finish(name, colour, **kwargs):
    roughness = kwargs.get("roughness", 0.62)
    settings = {
        "linear": linear(colour),
        "metallic": 0,
        "roughness": roughness,
    }
    mat = surface(settings)
    mat.name = name
    return mat


def anchor(name, centre, **kwargs):
    angle = kwargs.get("turn_deg", 0)
    depth = kwargs.get("depth_mm", 0)
    obj = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(obj)
    obj.empty_display_size = 0.01
    obj.location = Vector((*centre, depth)) / 1000
    obj.rotation_euler.z = math.radians(angle)
    return obj


def block(parent, name, size, material, **kwargs):
    bevel = kwargs.get("bevel", 0.2)
    centre = kwargs.get("centre", (0, 0, 0))
    bpy.ops.mesh.primitive_cube_add(size=1)
    obj = bpy.context.object
    obj.name = name
    obj.parent = parent
    obj.location = Vector(centre) / 1000
    obj.dimensions = Vector(size) / 1000
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    mod = obj.modifiers.new("Softened edge", "BEVEL")
    mod.width = bevel / 1000
    mod.segments = 4
    obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    return obj


def worktop(**kwargs):
    count = kwargs.get("planks", 11)
    pitch = kwargs.get("pitch_mm", 90)
    table = anchor("Ash worktop", [0, 0], turn_deg=4)
    oak = finish("Oiled ash", "bb8a63", roughness=0.5)
    nodes = oak.node_tree.nodes
    link = oak.node_tree.links.new
    shader = nodes["Principled BSDF"]
    coords = nodes.new("ShaderNodeTexCoord")
    random = nodes.new("ShaderNodeObjectInfo")
    scale = nodes.new("ShaderNodeVectorMath")
    scale.operation = "MULTIPLY"
    scale.inputs[1].default_value = (3, 88, 9)
    link(coords.outputs["Object"], scale.inputs[0])
    noise = nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "4D"
    noise.inputs["Scale"].default_value = 4
    noise.inputs["Detail"].default_value = 6
    noise.inputs["Roughness"].default_value = 0.59
    noise.inputs["Distortion"].default_value = 0.32
    link(scale.outputs[0], noise.inputs["Vector"])
    link(random.outputs["Random"], noise.inputs["W"])
    ramp = nodes.new("ShaderNodeValToRGB")
    for stop, position, colour in zip(ramp.color_ramp.elements, [0.18, 0.79], ["955a34", "e6bd8f"]):
        stop.position = position
        stop.color = (*linear(colour), 1)
    link(noise.outputs["Fac"], ramp.inputs["Fac"])
    link(ramp.outputs[0], shader.inputs["Base Color"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.18
    bump.inputs["Distance"].default_value = 0.00012
    link(noise.outputs["Fac"], bump.inputs["Height"])
    link(bump.outputs["Normal"], shader.inputs["Normal"])
    for i in range(count):
        block(table, "Ash stave", (1400, pitch, 32), oak,
              centre=(0, (i - count // 2) * pitch, -16), bevel=0.36)


def cutting_mat(data, **kwargs):
    accent = kwargs["accent"]
    step = kwargs.get("grid_mm", 10)
    width, height = data["size_mm"]
    depth = data["depth_mm"]
    base = anchor("Cutting mat", data["centre_mm"], turn_deg=data["turn_deg"])
    rubber = finish("OOBB teal", accent, roughness=0.82)
    shader = rubber.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*[v * 0.40 for v in linear(accent)], 1)
    block(base, "Mat", (width, height, depth), rubber, centre=(0, 0, depth/2), bevel=1)
    # Single mesh for the printed 10 mm grid and every fifth heavier division.
    vertices = []
    faces = []
    bounds = [int((v / 2 - 8) // step) * step for v in (width, height)]
    for axis in (0, 1):
        limit, run = bounds[axis], bounds[1 - axis]
        for i in range(-limit, limit + 1, step):
            half = 0.23 if i % (step * 5) == 0 or abs(i) == limit else 0.095
            first = len(vertices)
            for a, b in ((-half, -run), (half, -run), (half, run), (-half, run)):
                x, y = (i + a, b) if axis == 0 else (-b, i + a)
                vertices.append((x / 1000, y / 1000, (depth + 0.016 + axis * 0.005) / 1000))
            faces.append(tuple(range(first, first + 4)))
    mesh = bpy.data.meshes.new("Metric grid")
    mesh.from_pydata(vertices, [], faces)
    grid = bpy.data.objects.new("10 mm divisions", mesh)
    bpy.context.collection.objects.link(grid)
    grid.parent = base
    mesh.materials.append(finish("Grid ink", "508382"))


def drawing(item, **kwargs):
    index = kwargs["index"]
    sheet = item["sheet"]
    centre = sheet["centre_mm"]
    title = item["name"]
    base = anchor("A4 • " + title, centre, turn_deg=sheet["turn_deg"], depth_mm=0.18 + index * 0.24)
    paper = finish("A4 • " + title, "ffffff", roughness=0.81)
    texture = paper.node_tree.nodes.new("ShaderNodeTexImage")
    texture.image = bpy.data.images.load(sheet["texture"])
    texture.image.pack()
    texture.image.filepath_raw = "//" + texture.image.name
    paper.node_tree.links.new(texture.outputs["Color"], paper.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    # Physical A4 with a slight lift at two corners and an unbroken UV map.
    cols, rows = 54, 38
    points = []
    faces = []
    uv = []
    for row in range(rows + 1):
        for col in range(cols + 1):
            u, v = col / cols, row / rows
            rise = 0.0027 * (u*v) ** 9 + 0.0014 * (u*(1-v)) ** 8
            points.append(((u-0.5)*0.297, (v-0.5)*0.210, rise))
            uv.append((u, v))
            if row and col:
                i = len(points) - 1
                faces.append((i - cols - 2, i - cols - 1, i, i - 1))
    mesh = bpy.data.meshes.new("Landscape A4")
    mesh.from_pydata(points, [], faces)
    mapping = mesh.uv_layers.new()
    for loop in mesh.loops:
        mapping.data[loop.index].uv = uv[loop.vertex_index]
    page = bpy.data.objects.new("Dimension print • " + title, mesh)
    bpy.context.collection.objects.link(page)
    page.parent = base
    mesh.materials.append(paper)
    page.modifiers.new("Card stock", "SOLIDIFY").thickness = 0.00016


def place(item, **kwargs):
    depth = kwargs["depth_mm"]
    meshes = load_meshes(item["mesh"], item["bevel_mm"])
    bpy.context.view_layer.update()
    points = [obj.matrix_world @ v.co for obj, _, _ in meshes for v in obj.data.vertices]
    low = Vector([min(v[i] for v in points) for i in range(3)])
    high = Vector([max(v[i] for v in points) for i in range(3)])
    shift = (low + high) * 0.5
    shift.z = low.z
    group = anchor(item["name"], item["centre_mm"], depth_mm=depth + 0.025)
    for obj, position, _ in meshes:
        obj.parent = group
        obj.location = position - shift


def studio(scene, **kwargs):
    camera = kwargs["camera"]
    lights = kwargs.get("lights", (
        ("Window", (-0.52, 0.34, 0.72), 13, 0.33, (1, 0.94, 0.85)),
        ("Fill", (0.18, -0.52, 0.52), 5, 0.58, (0.82, 0.91, 1)),
        ("Edge", (0.42, 0.56, 0.42), 7, 0.35, (1, 0.98, 0.93)),
    ))
    centre = Vector(camera["centre_mm"]) / 1000
    elev = math.radians(camera["elevation_deg"])
    axis = Vector((0, -math.cos(elev), math.sin(elev)))
    bpy.ops.object.camera_add(location=centre + 1.5 * axis)
    cam = bpy.context.object
    cam.name = "Workbench"
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = camera["span_mm"] / 1000
    cam.rotation_euler = (-axis).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam
    scene.view_settings.view_transform = "Khronos PBR Neutral"
    scene.view_settings.exposure = -0.55
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.38
    for name, loc, watts, size, tint in lights:
        bpy.ops.object.light_add(type="AREA", location=loc)
        light = bpy.context.object
        light.name = name
        light.data.energy = watts
        light.data.size = size
        light.data.color = tint
        light.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()


def run(job):
    stage = Path(job["stage"])
    scene = setup_scene(job)
    worktop()
    cutting_mat(job["mat"], accent=job["accent"])
    count = 0
    for item in job["items"]:
        if item["sheet"]:
            drawing(item, index=count)
            count += 1
        place(item, depth_mm=job["mat"]["depth_mm"])
    studio(scene, camera=job["camera"])
    scene.render.filepath = str(stage / "focus.png")
    bpy.ops.render.render(write_still=True)
    scene.render.filepath = "//focus.png"
    bpy.ops.object.select_all(action="DESELECT")
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
                area.spaces.active.overlay.show_overlays = False
                area.spaces.active.shading.color_type = "TEXTURE"
    bpy.ops.wm.save_as_mainfile(filepath=str(stage / "focus.blend"), compress=True)


if __name__ == "__main__":
    run(json.loads(Path(sys.argv[-1]).read_text(encoding="utf-8")))
