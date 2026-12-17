"""Bright, clean Same Day shots on a pale seamless. usage: python3 scene3.py MODE PRINT.png OUT W H SAMPLES
MODE tag | card | darkcard | tube"""
import sys, os, math, bpy, bmesh
from mathutils import Vector
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../../brand/code/r3d")); import real as R
MODE, PR, OUT, W, HH, SAMP = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
sc = R.reset()
BG = "E6E8E4"
def grid(nx, ny, SX, SY, zf, name):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new(); vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            u, v = i / nx, j / ny; x, y = (u - .5) * SX, (v - .5) * SY
            row.append(bm.verts.new((x, y, zf(x, y, u, v))))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
            for l in f.loops: l[uv].uv = (l.vert.co.x / SX + .5, l.vert.co.y / SY + .5)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    return o
def flat(color, rough=.9, metal=0.0):
    m = bpy.data.materials.new("m"); m.use_nodes = True; P = m.node_tree.nodes["Principled BSDF"]
    P.inputs["Base Color"].default_value = R.lin(color) if isinstance(color, str) else color; P.inputs["Roughness"].default_value = rough; P.inputs["Metallic"].default_value = metal; return m
def printmat(path, rough=.55):
    m = bpy.data.materials.new("print"); m.use_nodes = True; nt = m.node_tree; P = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(path)); nt.links.new(t.outputs["Color"], P.inputs["Base Color"])
    P.inputs["Roughness"].default_value = rough
    pn = nt.nodes.new("ShaderNodeTexNoise"); pn.inputs["Scale"].default_value = 1100; b = nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = .03
    nt.links.new(pn.outputs[0], b.inputs["Height"]); nt.links.new(b.outputs[0], P.inputs["Normal"]); return m
def card(SX, SY, loc, rotz, lift=.012, z0=.0015, name="card"):
    def pz(x, y, u, v): return z0 + lift * max(0, (u - .8) / .2) ** 2 * max(0, (.2 - v) / .2) ** 1.5
    o = grid(60, 60, SX, SY, pz, name); o.location = loc; o.rotation_euler = (0, 0, math.radians(rotz))
    s = o.modifiers.new("t", "SOLIDIFY"); s.thickness = .0012; o.data.materials.append(printmat(PR)); return o
floor = bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, 0)); bpy.context.object.data.materials.append(flat(BG, .95))
R.world_hdri("brown_photostudio_02", strength=.6, rot=40, bg=BG)
sc.view_settings.exposure = -.9
if MODE == "tag":
    o = card(.10, .16, (.0, -.03, 0), -16, lift=.006)
    cu = bpy.data.curves.new("s", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0007
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(3)
    for bp, p in zip(sp.bezier_points, [(-.035, .052, .004), (-.09, .1, .003), (-.15, .02, .0015), (-.22, .08, .0015)]):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
    so = bpy.data.objects.new("string", cu); sc.collection.objects.link(so); cu.materials.append(flat("1F2A24", .8))
    R.area((-.5, -.4, .7), (0, 0, 0), size=.7, energy=60, color=(1, .98, .95))
    R.camera((.0, -.42, .5), (-.005, -.035, 0), lens=85, fstop=5.0, focus=(-.005, -.04, .002))
elif MODE in ("card", "darkcard"):
    o = card(.5, .5, (.04, -.02, 0), 10 if MODE == "card" else -8, lift=.02)
    R.area((-.7, -.5, .9), (0, 0, 0), size=.9, energy=190, color=(1, .98, .95))
    if MODE == "card": R.camera((.0, -.01, 2.1), (0, 0, 0), lens=60, fstop=11)
    else: R.camera((.05, -.95, 1.0), (0, 0, 0), lens=60, fstop=9, focus=(0, 0, 0))
elif MODE == "cherry":
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.0105, location=(.012, -.02, .0098), segments=64, ring_count=32)
    ch = bpy.context.object; ch.scale = (1, 1, .93); ch.data.materials.append(flat("7A1220", .5)); [setattr(p, "use_smooth", True) for p in ch.data.polygons]
    cu = bpy.data.curves.new("st", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0007; cu.bevel_resolution = 6
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(2)
    for bp, p in zip(sp.bezier_points, [(.012, -.02, .0185), (.0145, -.017, .0225), (.0185, -.013, .0245)]):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
    so = bpy.data.objects.new("stem", cu); sc.collection.objects.link(so); cu.materials.append(flat("4A3A22", .7))
    R.area((-.4, -.4, .5), (0, 0, 0), size=.5, energy=45, color=(1, .98, .95))
    R.camera((-.02, -.28, .42), (.01, -.03, .008), lens=85, fstop=6.0, focus=(.012, -.02, .01))
else:  # tube S
    def arc(cx, cy, r, a0, a1, n=40): return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n), 0) for i in range(n + 1)]
    L, r = .17, .075
    pts = [(L, 2 * r)] + [(L - i * (2 * L) / 20, 2 * r) for i in range(1, 21)]            # top run, right to left
    pts += arc(-L, r, r, math.pi / 2, 3 * math.pi / 2)[1:]                                    # left bend down
    pts += [(-L + i * (2 * L) / 20, 0) for i in range(1, 21)]                                 # middle run left to right
    pts += arc(L, -r, r, math.pi / 2, -math.pi / 2)[1:]                                       # right bend down
    pts += [(L - i * (2 * L) / 20, -2 * r) for i in range(1, 21)]
    cu = bpy.data.curves.new("S", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .026; cu.bevel_resolution = 14; cu.use_fill_caps = True
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (c[0], c[1] + r, .026, 1)
    so = bpy.data.objects.new("S", cu); sc.collection.objects.link(so); cu.materials.append(flat("151A17", .32))
    for c in (pts[0], pts[-1]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.026, location=(c[0], c[1] + r, .026), segments=48, ring_count=24); bpy.context.object.data.materials.append(flat("151A17", .32))
        for p in bpy.context.object.data.polygons: p.use_smooth = True
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.034, location=(pts[-1][0] - .07, pts[-1][1] + r, .034), segments=48, ring_count=24)
    bpy.context.object.data.materials.append(flat("B9201A", .4)); [setattr(p, "use_smooth", True) for p in bpy.context.object.data.polygons]
    R.area((-.5, -.5, .8), (0, .12, 0), size=.8, energy=90, color=(1, .98, .95))
    R.camera((0, -.75, 2.1), (0, .125, 0), lens=70, fstop=9)
bpy.context.scene.camera.data.sensor_fit = "VERTICAL"
R.render(OUT, W, HH, SAMP)
