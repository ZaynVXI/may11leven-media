"""Macro: a kraft hang tag on the Same Day hessian, one tiny printed line, shallow depth of field.
usage: python3 tag.py PRINT.png OUT W H SAMPLES"""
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
            for l in f.loops: l[uv].uv = (i / nx + (l.vert.co.x - vs[j][i].co.x) / SX if False else (l.vert.co.x / SX + .5), l.vert.co.y / SY + .5)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    return o
def sackz(x, y, u, v):
    return .02 * math.sin(x * 9) * .5 + .012 * noise.noise(Vector((x * 14, y * 14, .3))) + .005 * noise.noise(Vector((x * 40, y * 40, 1.7)))
sack = grid(300, 300, .9, .9, sackz, "sack")
sack.data.materials.append(R.pbr("hessian_230", scale=14, tint="C9AE8A", rough_mul=1.0))
TW, TH = .10, .16
def tagz(x, y, u, v):
    return .004 + .006 * max(0, (v - .55)) ** 2 * 2 + .002 * math.sin(x * 60) * .2
tag = grid(60, 90, TW, TH, tagz, "tag"); tag.location = (.012, 0, .008); tag.rotation_euler = (0, 0, math.radians(-14))
sol = tag.modifiers.new("t", "SOLIDIFY"); sol.thickness = .0011
m = bpy.data.materials.new("kraft"); m.use_nodes = True; nt = m.node_tree; P = nt.nodes["Principled BSDF"]
t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(PR)); nt.links.new(t.outputs["Color"], P.inputs["Base Color"])
P.inputs["Roughness"].default_value = .78
pn = nt.nodes.new("ShaderNodeTexNoise"); pn.inputs["Scale"].default_value = 1400; bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = .12
nt.links.new(pn.outputs[0], bmp.inputs["Height"]); nt.links.new(bmp.outputs[0], P.inputs["Normal"])
tag.data.materials.append(m)
# string: a thin curve out of the punched corner
cu = bpy.data.curves.new("s", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0007
sp = cu.splines.new("BEZIER"); sp.bezier_points.add(3)
pts = [(-.026, .064, .01), (-.07, .09, .012), (-.12, .03, .006), (-.2, .07, .004)]
for bp, p in zip(sp.bezier_points, pts):
    bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
so = bpy.data.objects.new("string", cu); sc.collection.objects.link(so)
sm = bpy.data.materials.new("sm"); sm.use_nodes = True; sm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.55, .42, .27, 1); sm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .9
cu.materials.append(sm)
R.world_hdri("brown_photostudio_02", strength=.10, rot=40)
R.sun(Vector((-.97, .22, .09)).normalized(), energy=5.0, angle=1.2, color=(1, .88, .72))
R.camera((-.06, -.36, .20), (-.03, -.03, .006), lens=85, fstop=4.5, focus=(-.03, -.04, .008))
bpy.context.scene.camera.data.sensor_fit = "VERTICAL"
R.render(OUT, W, HH, SAMP)
