"""Try to break it No. 02 hero: Mvule Court lettings key board at dusk. Brass number tags on an oak board, one hook
(B3) empty except for a manila tag stamped REFUSED. CC0 Poly Haven textures and HDRI; everything else modelled here.
usage: python3 hero.py OUT W H SAMPLES"""
import sys, math, os, bpy
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../../brand/code/r3d")); import real as R
OUT, W, H, SAMP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sc = R.reset()
def mat(name, col, rough=.5, metal=0., coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = R.lin(col); p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal; p.inputs["Coat Weight"].default_value = coat; return m, p
def box(sx, sy, sz, loc, m, bev=.002, seg=4, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(scale=True); b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = seg
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cyl(r, d, loc, m, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); o = bpy.context.object
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); b = o.modifiers.new("b", "BEVEL"); b.width = min(r, d) * .25; b.segments = 3; return o
def torus(R_, r, loc, m, rot):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=rot, major_segments=48, minor_segments=12)
    o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def brass_mat(name, col="A8823F", rough=.26):
    m, p = mat(name, col, rough, 1.)
    nz = m.node_tree.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 260; nz.inputs["Detail"].default_value = 8
    ramp = m.node_tree.nodes.new("ShaderNodeMapRange"); ramp.inputs[3].default_value = rough * .6; ramp.inputs[4].default_value = rough * 1.6
    m.node_tree.links.new(nz.outputs["Fac"], ramp.inputs[0]); m.node_tree.links.new(ramp.outputs[0], p.inputs["Roughness"]); return m

# --- set: plaster wall, oak key board
bpy.ops.mesh.primitive_plane_add(size=3, location=(0, .02, .3), rotation=(math.radians(90), 0, 0)); wall = bpy.context.object
wall.data.materials.append(R.pbr("painted_plaster_wall", scale=1.6, tint="EDE4D6"))
BW, BH, BT = .62, .44, .022; BZ = .32
board = box(BW, BT, BH, (0, .02 - BT / 2, BZ), R.pbr("oak_veneer_01", scale=1.4, tint="6F6152", rough_mul=.9), .003)
bpy.context.view_layer.objects.active = board; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
FY = .02 - BT                                                     # board front face (y)
screw = mat("screw", "3A3632", .4, 1.)[0]
for sx in (-1, 1):
    for sz in (-1, 1): cyl(.005, .002, (sx * (BW / 2 - .025), FY - .001, BZ + sz * (BH / 2 - .025)), screw, rot=(math.radians(90), 0, 0))

brass = brass_mat("brass"); brass_dark = brass_mat("brass_old", "9C7A40", .42); steel = mat("steel", "A7A6A2", .3, 1.)[0]
ring_m = mat("ring", "8E8C88", .25, 1.)[0]
cols, rows = 4, 3; DX, DZ = .135, .125
units = [["A1", "A2", "A3", "A4"], ["B1", "B2", "B3", "B4"], ["C1", "C2", "C3", "C4"]]
import random; random.seed(11)
for r in range(rows):
    for c in range(cols):
        u = units[r][c]; hx = (c - 1.5) * DX; hz = BZ + .14 - r * DZ
        # hook: a brass peg with a rounded tip, angled slightly up
        cyl(.0035, .034, (hx, FY - .017, hz), brass, rot=(math.radians(84), 0, 0), v=24)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0048, location=(hx, FY - .034, hz + .0018)); bpy.context.object.data.materials.append(brass); bpy.ops.object.shade_smooth()
        cyl(.0075, .003, (hx, FY - .0015, hz), brass, rot=(math.radians(90), 0, 0))   # rose
        if u == "B3":
            # manila tag on a loop of string from the empty hook
            twine = mat("twine", "8C7350", .95)[0]
            torus(.012, .0008, (hx, FY - .024, hz - .012), twine, (0, math.radians(90), 0))
            tw, th = .05, .084
            bpy.ops.mesh.primitive_plane_add(size=1, location=(hx + .004, FY - .026, hz - .024 - th / 2), rotation=(math.radians(90), math.radians(4), 0))
            tg = bpy.context.object; tg.scale = (tw, th, 1); bpy.ops.object.transform_apply(scale=True)
            tm, tp = mat("tag", "FFFFFF", .8); ti = tm.node_tree.nodes.new("ShaderNodeTexImage"); ti.image = bpy.data.images.load(HERE + "/tag_b3.png")
            tm.node_tree.links.new(ti.outputs["Color"], tp.inputs["Base Color"])
            fib = tm.node_tree.nodes.new("ShaderNodeTexNoise"); fib.inputs["Scale"].default_value = 700; fb = tm.node_tree.nodes.new("ShaderNodeBump"); fb.inputs["Strength"].default_value = .08
            tm.node_tree.links.new(fib.outputs["Fac"], fb.inputs["Height"]); tm.node_tree.links.new(fb.outputs["Normal"], tp.inputs["Normal"])
            tg.data.materials.append(tm); tg.modifiers.new("s", "SOLIDIFY").thickness = .0005
            sw = tg.modifiers.new("bend", "SIMPLE_DEFORM"); sw.deform_method = "BEND"; sw.angle = math.radians(9); sw.deform_axis = "Z"
            cyl(.0042, .0007, (hx + .002, FY - .0268, hz - .024 - .009), mat("eyelet", "C9A24F", .3, 1.)[0], rot=(math.radians(90), 0, 0), v=24)
            continue
        sway = math.radians(random.uniform(-5, 5)); swz = math.radians(random.uniform(-14, 14))
        RR = .0105; rc = Vector((hx, FY - .028, hz - RR + .002))
        torus(RR, .0011, rc, ring_m, (0, math.radians(90) + swz * .3, 0))                  # split ring on the hook
        tz = rc.z - RR - .024
        # number tag: brass disc with the unit number engraved (image used for colour and bump)
        disc = cyl(.022, .0018, (rc.x + math.sin(sway) * .02, rc.y - .002, tz), brass_dark if r == 2 else brass, rot=(math.radians(90), sway, 0), v=64)
        bpy.ops.mesh.primitive_plane_add(size=.044, location=(rc.x + math.sin(sway) * .02, rc.y - .0031, tz), rotation=(math.radians(90), sway, 0))
        en = bpy.context.object; em, ep = mat("eng_" + u, "B8924E", .32, 1.)
        it = em.node_tree.nodes.new("ShaderNodeTexImage"); it.image = bpy.data.images.load(f"{HERE}/num_{u}.png")
        mx = em.node_tree.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = R.lin("2A2116"); mx.inputs[7].default_value = R.lin("8E6E36" if r == 2 else "A8823F")
        em.node_tree.links.new(it.outputs["Color"], mx.inputs[0]); em.node_tree.links.new(mx.outputs[2], ep.inputs["Base Color"])
        bp = em.node_tree.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .25; em.node_tree.links.new(it.outputs["Color"], bp.inputs["Height"])
        em.node_tree.links.new(bp.outputs["Normal"], ep.inputs["Normal"]); em.node_tree.links.new(it.outputs["Alpha"], ep.inputs["Alpha"])
        en.data.materials.append(em)
        cyl(.0028, .0021, (rc.x, rc.y - .002, rc.z - RR - .003), mat("hole", "1A1612", .8)[0], rot=(math.radians(90), 0, 0), v=16)
        # the key behind the tag: bow, shaft, cut teeth
        kx = rc.x - .012; ka = math.radians(random.uniform(8, 20))
        k0 = Vector((kx, rc.y + .002, rc.z - RR - .006))
        cyl(.0105, .0022, k0 - Vector((0, 0, .008)), steel, rot=(math.radians(90), ka, 0))
        sh = box(.0055, .002, .04, k0 - Vector((math.sin(ka) * .03, 0, .036)), steel, .0006, 2, rot=(0, -ka, 0))
        for t in range(4):
            box(.003, .0019, .004, k0 - Vector((math.sin(ka) * (.024 + t * .007) - .004, 0, .03 + t * .007)), steel, .0004, 1, rot=(0, -ka, 0))

# --- light: warm desk lamp out of frame left, cool dusk from a window right, soft studio HDRI under it all
R.world_hdri("brown_photostudio_02", strength=.12, rot=40)
R.area((-.55, -.35, .5), target=(.05, FY, .32), size=.22, energy=34, color=(1, .72, .46))
R.area((.8, -.5, .55), target=(0, FY, .3), size=1.0, energy=9, color=(.55, .68, 1.0))
R.area((-.1, -.6, .05), target=(0, FY, .3), size=.6, energy=1.5, color=(1, .9, .8))

# --- camera: three-quarter from the left, 70 mm, focus on the B3 tag
bx = (2 - 1.5) * DX; bz = BZ + .14 - DZ - .08
R.camera((-.5, -.5, .40), (bx - .02, FY, bz + .04), lens=85, fstop=2.4, focus=(bx, FY - .027, bz))
sc.view_settings.exposure = -.1
R.render(OUT, W, H, SAMP)
R.finish(OUT, grain=.012, vignette=.2, warm=.015)
