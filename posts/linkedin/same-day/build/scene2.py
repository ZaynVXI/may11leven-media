"""Three different Same Day shots. usage: python3 scene2.py MODE PRINT.png OUT W H SAMPLES
MODE flat: sheet on concrete, top-down, raking sun. grazing: dark sheet on hessian, camera low along the line. stamp: ink printed on hessian, front-on."""
import sys, os, math, bpy, bmesh
from mathutils import Vector, noise
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../../brand/code/r3d")); import real as R
MODE, PR, OUT, W, HH, SAMP = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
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
def printmat(path, rough=.62, bump=.04):
    m = bpy.data.materials.new("print"); m.use_nodes = True; nt = m.node_tree; P = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(path)); nt.links.new(t.outputs["Color"], P.inputs["Base Color"])
    P.inputs["Roughness"].default_value = rough
    pn = nt.nodes.new("ShaderNodeTexNoise"); pn.inputs["Scale"].default_value = 900; b = nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = bump
    nt.links.new(pn.outputs[0], b.inputs["Height"]); nt.links.new(b.outputs[0], P.inputs["Normal"]); return m
def sheet(S, loc, rot, lift=.02, z0=.003):
    def pz(x, y, u, v): return z0 + lift * max(0, (u - .78) / .22) ** 2 * max(0, (.22 - v) / .22) ** 1.5
    pap = grid(80, 80, S, S, pz, "sheet"); pap.location = loc; pap.rotation_euler = (0, 0, math.radians(rot))
    s = pap.modifiers.new("t", "SOLIDIFY"); s.thickness = .0012; pap.data.materials.append(printmat(PR)); return pap
def hessian(SX, SY, scale, tint="C9AE8A", bump=True):
    def sz(x, y, u, v): return .006 * noise.noise(Vector((x * 4, y * 4, .3))) + .003 * noise.noise(Vector((x * 11, y * 11, 1.7)))
    o = grid(220, 220, SX, SY, sz, "sack"); o.data.materials.append(R.pbr("hessian_230", scale=scale, tint=tint)); return o
if MODE == "flat":
    bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, 0)); bpy.context.object.data.materials.append(R.pbr("concrete_floor_02", scale=7.0, tint="F0EEE8"))
    sheet(.5, (.2, -.33, 0), 11, lift=.025, z0=.0015)
    R.world_hdri("brown_photostudio_02", strength=.55, rot=40)
    R.sun(Vector((-.9, .25, .3)).normalized(), energy=7.5, angle=1.0, color=(1, .95, .86))
    R.camera((.0, -.0, 2.3), (0, 0, 0), lens=50, fstop=8)
elif MODE == "grazing":
    hessian(1.6, 1.6, 6.0)
    sheet(.5, (0, 0.05, 0), -4, lift=.02, z0=.004)
    R.world_hdri("brown_photostudio_02", strength=.12, rot=40)
    R.sun(Vector((-.97, .22, .09)).normalized(), energy=5.5, angle=1.0, color=(1, .88, .74))
    R.camera((.04, -.5, .17), (0, .1, .004), lens=70, fstop=3.2, focus=(0, .04, .004))
else:
    o = hessian(.9, 1.1, 9.0)
    m = o.data.materials[0]; nt = m.node_tree; P = nt.nodes["Principled BSDF"]
    base = P.inputs["Base Color"]; src = base.links[0].from_socket
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(PR))
    # S printed across the sack: map the print so the S sits in the frame centre
    mp = nt.nodes.new("ShaderNodeMapping"); tc = nt.nodes.new("ShaderNodeTexCoord")
    mp.inputs["Scale"].default_value = (2.3, 1.9, 1); mp.inputs["Location"].default_value = (-.65, -.45, 0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs[0], t.inputs["Vector"]); t.extension = "EXTEND"
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"; mix.inputs["Factor"].default_value = .93
    nt.links.new(src, mix.inputs["A"]); nt.links.new(t.outputs["Color"], mix.inputs["B"]); nt.links.new(mix.outputs["Result"], base)
    R.world_hdri("brown_photostudio_02", strength=.25, rot=60)
    R.sun(Vector((-.8, .35, .35)).normalized(), energy=5.0, angle=2.0, color=(1, .9, .76))
    R.camera((0, -.01, 1.5), (0, 0, 0), lens=70, fstop=5.6, focus=(0, 0, 0))
bpy.context.scene.camera.data.sensor_fit = "VERTICAL"
R.render(OUT, W, HH, SAMP)
