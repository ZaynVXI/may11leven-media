"""usage: python3 ny.py OUT W H SAMPLES"""
import sys, os, math, bpy
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../../brand/code/r3d")); import real as R
OUT, W, HH, SAMP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sc = R.reset(); BG = "E6E8E4"
def mat(color, rough, coat=0.0):
    m = bpy.data.materials.new("m"); m.use_nodes = True; P = m.node_tree.nodes["Principled BSDF"]
    P.inputs["Base Color"].default_value = R.lin(color); P.inputs["Roughness"].default_value = rough
    if "IOR" in P.inputs: P.inputs["IOR"].default_value = 1.2
    return m
bpy.ops.mesh.primitive_plane_add(size=3, location=(0, 0, 0)); bpy.context.object.data.materials.append(mat("DCDFDA", .95))
R.world_hdri("brown_photostudio_02", strength=.6, rot=40, bg=BG); sc.view_settings.exposure = -1.2
p, rad = .02, .0074
base = mat("F4F5F2", .55); red = mat("86080F", .45)
n = 0
for r in range(20):
    cols = 19 if r < 19 else 4
    for c in range(cols):
        x = (c - 9) * p; y = (9.5 - r) * p + .042
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rad, location=(x, y, 0), segments=32, ring_count=16)
        o = bpy.context.object; [setattr(q, "use_smooth", True) for q in o.data.polygons]
        o.scale = (1, 1, .8); o.data.materials.append(red if n == 0 else base); n += 1
print("dots", n)
R.area((-.35, .25, .6), (0, 0, 0), size=.6, energy=60, color=(1, .98, .95))
R.camera((0, -.001, 1.95), (0, .021, 0), lens=85, fstop=16.0, focus=(0, 0, 0))
bpy.context.scene.camera.data.sensor_fit = "VERTICAL"
R.render(OUT, W, HH, SAMP)
