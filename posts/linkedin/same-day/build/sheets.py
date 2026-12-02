"""A printed construction sheet lying on the Same Day hessian sack, low side sun (matches the cover set).
usage: python3 sheets.py PRINT.png OUT W H SAMPLES"""
import sys, os, math, bpy, bmesh
from mathutils import Vector, noise
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../../brand/code/r3d")); import real as R
PR, OUT, W, HH, SAMP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
sc = R.reset()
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
# the sack: a broad, softly folded surface
def sackz(x, y, u, v):
    z = .10 * (1 - (2 * u - 1) ** 2) ** .5 * (1 - (2 * v - 1) ** 2) ** .5
    return z + .010 * noise.noise(Vector((x * 3.1, y * 3.1, .3))) + .004 * noise.noise(Vector((x * 9, y * 9, 1.7)))
sack = grid(200, 240, 1.3, 1.6, sackz, "sack")
sack.data.materials.append(R.pbr("hessian_230", scale=5.2, tint="C9AE8A", rough_mul=1.0))
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, -.002)); bpy.context.object.data.materials.append(R.pbr("concrete_floor_02", scale=3.5, tint="B9B4AA"))
# the sheet: 0.5 m square card, resting on the sack's crown, one corner lifting
S = .5
def paperz(x, y, u, v):
    base = .10 * (1 - (2 * (x / 1.3 + .5) - 1) ** 2) ** .5 * (1 - (2 * (y / 1.6 + .5) - 1) ** 2) ** .5 + .006
    lift = .03 * max(0, (u - .78) / .22) ** 2 * max(0, (.22 - v) / .22) ** 1.5
    return base + lift
pap = grid(80, 80, S, S, paperz, "sheet"); pap.location = (0, .1, 0); pap.rotation_euler = (0, 0, math.radians(-3))
sol = pap.modifiers.new("t", "SOLIDIFY"); sol.thickness = .0012
m = bpy.data.materials.new("print"); m.use_nodes = True; nt = m.node_tree; P = nt.nodes["Principled BSDF"]
t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(PR)); nt.links.new(t.outputs["Color"], P.inputs["Base Color"])
P.inputs["Roughness"].default_value = .62
pn = nt.nodes.new("ShaderNodeTexNoise"); pn.inputs["Scale"].default_value = 900; bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = .04
nt.links.new(pn.outputs[0], bmp.inputs["Height"]); nt.links.new(bmp.outputs[0], P.inputs["Normal"])
pap.data.materials.append(m)
# light: same low morning sun as the cover, studio fill
R.world_hdri("brown_photostudio_02", strength=.22, rot=40)
R.sun(Vector((-.95, .38, .22)).normalized(), energy=5.6, angle=2.2, color=(1, .9, .76))
R.camera((0, -.22, 1.66), (0, -.02, .1), lens=48, fstop=8.0, focus=(0, .08, .1))
bpy.context.scene.camera.data.sensor_fit = "VERTICAL"
R.render(OUT, W, HH, SAMP)
