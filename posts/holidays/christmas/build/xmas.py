"""usage: python3 xmas.py OUT W H SAMPLES"""
import sys, os, math, bpy
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../../brand/code/r3d")); import real as R
OUT, W, HH, SAMP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sc = R.reset(); BG = "E6E8E4"
def mat(color, rough, metal=0.0, coat=0.0):
    m = bpy.data.materials.new("m"); m.use_nodes = True; P = m.node_tree.nodes["Principled BSDF"]
    P.inputs["Base Color"].default_value = R.lin(color); P.inputs["Roughness"].default_value = rough; P.inputs["Metallic"].default_value = metal
    if "IOR" in P.inputs and color=="8E1017": P.inputs["IOR"].default_value = 1.15
    if coat:
        for k in ("Coat Weight", "Clearcoat"):
            if k in P.inputs: P.inputs[k].default_value = coat; break
    return m
def smooth(o): [setattr(p, "use_smooth", True) for p in o.data.polygons]

bpy.ops.mesh.primitive_plane_add(size=8, location=(0, .45, 0), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(mat(BG, .95))
R.world_hdri("brown_photostudio_02", strength=.6, rot=40, bg=BG); sc.view_settings.exposure = -.9
cz, rr = .30, .04
bpy.ops.mesh.primitive_uv_sphere_add(radius=rr, location=(0, 0, cz), segments=96, ring_count=48)
b = bpy.context.object; b.data.materials.append(mat("8E1017", .3, 0, 0)); smooth(b)
bpy.ops.mesh.primitive_cylinder_add(radius=.011, depth=.012, location=(0, 0, cz + rr + .002), vertices=64)
c = bpy.context.object; c.data.materials.append(mat("151A17", .35, .6)); smooth(c)
bpy.ops.mesh.primitive_torus_add(major_radius=.006, minor_radius=.0015, location=(0, 0, cz + rr + .014), rotation=(math.pi / 2, 0, 0), major_segments=48, minor_segments=12)
t = bpy.context.object; t.data.materials.append(mat("151A17", .35, .6))
bpy.ops.mesh.primitive_cylinder_add(radius=.0004, depth=.5, location=(0, 0, cz + rr + .02 + .25), vertices=12)
th = bpy.context.object; th.data.materials.append(mat("151A17", .6))
R.area((-.55, -.5, .55), (0, 0, cz), size=.5, energy=70, color=(1, .98, .95))
R.camera((0, -1.15, cz - .04), (-.035, 0, cz - .02), lens=85, fstop=32.0, focus=(0, -.03, cz))
bpy.context.scene.camera.data.sensor_fit = "VERTICAL"
R.render(OUT, W, HH, SAMP)
