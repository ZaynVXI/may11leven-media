# Sebule two-seat sofa, Blender (bpy) scene. Concept only.
# Run: python3 sofa.py <out_dir> [hero|side|all] [samples]
# True size: W 182 x D 84 x H 76 cm, legs 14 cm (unscrew). Units: metres.
import bpy, sys, math, os
from mathutils import Vector

out = sys.argv[1] if len(sys.argv) > 1 else "."
which = sys.argv[2] if len(sys.argv) > 2 else "all"
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 96

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat(name, base, rough=0.6, sheen=0.0, bump=None, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*base, 1)
    p.inputs["Roughness"].default_value = rough
    if sheen:
        p.inputs["Sheen Weight"].default_value = sheen
        p.inputs["Sheen Roughness"].default_value = 0.6
    if coat:
        p.inputs["Coat Weight"].default_value = coat
        p.inputs["Coat Roughness"].default_value = 0.35
    if bump:
        scale, strength, kind = bump
        tc = nt.nodes.new("ShaderNodeTexCoord")
        if kind == "weave":
            # fine noise only: a wave texture on object coords made moire rings at this distance
            n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale * 2
            n.inputs["Detail"].default_value = 6; n.inputs["Roughness"].default_value = 0.7
            nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
            src = n.outputs["Fac"]
            ramp = nt.nodes.new("ShaderNodeMixRGB"); ramp.blend_type = "MULTIPLY"; ramp.inputs["Fac"].default_value = 0.15
            ramp.inputs[1].default_value = (*base, 1)
            nt.links.new(n.outputs["Color"], ramp.inputs[2]); nt.links.new(ramp.outputs[0], p.inputs["Base Color"])
        else:  # wood grain
            w = nt.nodes.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.bands_direction = "Y"
            w.inputs["Scale"].default_value = scale; w.inputs["Distortion"].default_value = 3
            w.inputs["Detail"].default_value = 4
            mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.15, 1, 1)
            nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs[0], w.inputs["Vector"])
            src = w.outputs["Fac"]
            c = nt.nodes.new("ShaderNodeMixRGB"); c.inputs[1].default_value = (*base, 1)
            c.inputs[2].default_value = (base[0] * 0.72, base[1] * 0.66, base[2] * 0.6, 1)
            nt.links.new(w.outputs["Fac"], c.inputs["Fac"]); nt.links.new(c.outputs[0], p.inputs["Base Color"])
        b = nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = strength
        b.inputs["Distance"].default_value = 0.002
        nt.links.new(src, b.inputs["Height"]); nt.links.new(b.outputs["Normal"], p.inputs["Normal"])
    return m

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

FABRIC = mat("wool_clay", srgb("#9A6A52"), rough=0.92, sheen=0.5, bump=(220, 0.35, "weave"))
WOOD = mat("cypress", srgb("#C49A6C"), rough=0.5, bump=(14, 0.03, "wood"), coat=0.15)
WALL = mat("limewash", srgb("#E6E1D8"), rough=0.95)

def block(name, size, loc, m, bevel=0.035, segs=6, sub=True):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = segs; bv.limit_method = "NONE"
    if sub:
        sd = o.modifiers.new("sub", "SUBSURF"); sd.levels = 1; sd.render_levels = 2
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    return o

W, D, H, LEG = 1.82, 0.84, 0.76, 0.14
ARM = 0.15
# frame: a thin cypress tray the body sits on
block("tray", (W, D, 0.04), (0, 0, LEG + 0.02), WOOD, bevel=0.008, segs=3, sub=False)
# body
block("base", (W - 0.02, D - 0.02, 0.18), (0, 0, LEG + 0.04 + 0.09), FABRIC, bevel=0.04)
for sx in (-1, 1):
    block("arm", (ARM, D - 0.02, 0.38), (sx * (W / 2 - ARM / 2 - 0.01), 0, LEG + 0.04 + 0.19), FABRIC, bevel=0.06)
block("back", (W - 0.02, 0.18, H - LEG - 0.04), (0, D / 2 - 0.10, LEG + 0.04 + (H - LEG - 0.04) / 2), FABRIC, bevel=0.06)
inner = W - 2 * ARM - 0.02
cw = inner / 2 - 0.004
for sx in (-1, 1):
    block("seat", (cw, D - 0.22, 0.13), (sx * (cw / 2 + 0.002), -0.08, LEG + 0.04 + 0.18 + 0.06), FABRIC, bevel=0.05)
    bc = block("backcush", (cw, 0.15, 0.30), (sx * (cw / 2 + 0.002), D / 2 - 0.25, H - 0.03 - 0.15), FABRIC, bevel=0.06)
    bc.rotation_euler.x = math.radians(-8)
# legs: tapered cylinders, removable
for sx in (-1, 1):
    for sy in (-1, 1):
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.018, radius2=0.026, depth=LEG,
                                        location=(sx * (W / 2 - 0.09), sy * (D / 2 - 0.09), LEG / 2))
        l = bpy.context.object; l.data.materials.append(WOOD); bpy.ops.object.shade_smooth()

# cyclorama: floor + curved wall in limewash
bpy.ops.mesh.primitive_plane_add(size=1)
cyc = bpy.context.object; cyc.name = "cyc"
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT")
import bmesh
bm = bmesh.new(); R = 1.2; pts = []
for i in range(40):  # profile in YZ: floor from y=-6 to the curve, then up
    pts.append((-6 + i * (6 - 0.0) / 39, 0.0))
for i in range(1, 25):
    a = i / 24 * math.pi / 2
    pts.append((R * math.sin(a), R - R * math.cos(a)))
for i in range(1, 10):
    pts.append((R, R + i * 0.6))
rows = []
for x in (-8, 8):
    rows.append([bm.verts.new((x, y + 1.4, z)) for (y, z) in pts])
for i in range(len(pts) - 1):
    bm.faces.new((rows[0][i], rows[0][i + 1], rows[1][i + 1], rows[1][i]))
bm.to_mesh(cyc.data); bm.free(); cyc.data.materials.append(WALL)
bpy.ops.object.shade_smooth()

# light: one big soft key from front-left (a window), a weak fill, a rim from behind-right
def area(name, loc, rot, size, power, col=(1, 0.97, 0.92)):
    bpy.ops.object.light_add(type="AREA", location=loc)
    L = bpy.context.object; L.name = name; L.data.shape = "RECTANGLE"
    L.data.size, L.data.size_y = size; L.data.energy = power; L.data.color = col
    L.rotation_euler = [math.radians(a) for a in rot]
    L.visible_camera = False  # v1 showed the rim light as a hot blob on the wall
    return L
area("key", (-3.2, -1.2, 1.9), (62, 0, -72), (1.1, 0.9), 420)
area("fill", (2.8, -2.6, 1.0), (75, 0, 48), (2.0, 2.0), 50, (0.92, 0.95, 1))
area("rim", (1.9, 1.6, 1.1), (-70, 0, 130), (1.2, 0.6), 90)

world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.9, 0.88, 0.85, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.12

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.cycles.samples = samples; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = -0.7
sc.render.image_settings.file_format = "PNG"

def cam(loc, target, lens=None, ortho=None):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object; sc.camera = c
    d = Vector(target) - Vector(loc); c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    if ortho: c.data.type = "ORTHO"; c.data.ortho_scale = ortho
    else: c.data.lens = lens
    return c

if which in ("hero", "all"):
    cam((-2.6, -3.65, 0.8), (-0.12, 0, 0.36), lens=55)
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1200
    sc.render.film_transparent = False
    sc.render.filepath = os.path.join(out, "hero.png"); bpy.ops.render.render(write_still=True)

if which in ("side", "all"):
    # true side elevation, orthographic, 1 px = 1 mm at 1000 px across 1.0 m
    cyc.hide_render = True
    # light the +X side the camera sees (v1 side view came out almost black)
    area("side_key", (3.2, -1.6, 1.6), (70, 0, 63), (1.6, 1.2), 380)
    area("side_fill", (3.0, 1.8, 0.6), (85, 0, 120), (1.6, 1.6), 90, (0.92, 0.95, 1))
    c = cam((5, 0, H / 2), (0, 0, H / 2), ortho=1.0)
    sc.render.resolution_x, sc.render.resolution_y = 1000, 1000
    sc.render.film_transparent = True
    sc.render.filepath = os.path.join(out, "side.png"); bpy.ops.render.render(write_still=True)
print("done")
