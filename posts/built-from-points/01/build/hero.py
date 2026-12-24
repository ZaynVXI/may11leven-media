"""Same Day cover: the mark stamped on a hessian coffee sack (green road, red station dot), a wooden
stamp block beside it, low morning sun. CC0 Poly Haven textures. usage: python3 hero.py OUT W H SAMPLES"""
import sys, os, math, bpy, bmesh, random
from mathutils import Vector, noise
H=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "../../../../brand/code/r3d")); import real as R
OUT, W, HH, SAMP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sc = R.reset()
# --- the sack: a soft, full surface with real folds
bm = bmesh.new(); nx, ny = 220, 260; SX, SY = 1.0, 1.2
uvl = bm.loops.layers.uv.new()
vs = []
for j in range(ny+1):
    row=[]
    for i in range(nx+1):
        u, v = i/nx, j/ny; x, y = (u-.5)*SX, (v-.5)*SY
        z = .14*(1-(2*u-1)**2)**.55*(1-(2*v-1)**2)**.55
        z += .012*noise.noise(Vector((x*3.1, y*3.1, .3))) + .004*noise.noise(Vector((x*9, y*9, 1.7)))
        z += .006*math.exp(-((x+.18)**2)/.002)*max(0,math.sin(y*6))  # one soft crease
        row.append(bm.verts.new((x, y, z)))
    vs.append(row)
for j in range(ny):
    for i in range(nx):
        f = bm.faces.new((vs[j][i], vs[j][i+1], vs[j+1][i+1], vs[j+1][i]))
        for l in f.loops:
            co=l.vert.co; l[uvl].uv=(co.x/SX+.5, co.y/SY+.5)
me = bpy.data.meshes.new("sack"); bm.to_mesh(me); sack = bpy.data.objects.new("sack", me); sc.collection.objects.link(sack)
for p in me.polygons: p.use_smooth = True
# hessian + ink material
m = bpy.data.materials.new("hessian_ink"); m.use_nodes=True; nt=m.node_tree; P=nt.nodes["Principled BSDF"]
tc=nt.nodes.new("ShaderNodeTexCoord"); mp=nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(2.2,2.6,1)
nt.links.new(tc.outputs["UV"],mp.inputs["Vector"])
def tex(path,cs,vec):
    t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(path); t.image.colorspace_settings.name=cs
    nt.links.new(vec,t.inputs["Vector"]); return t
A=R.ASSETS+"/tex/hessian_230/hessian_230_"
dif=tex(A+"Diffuse.jpg","sRGB",mp.outputs[0]); rgh=tex(A+"Rough.jpg","Non-Color",mp.outputs[0]); nrm=tex(A+"nor_gl.jpg","Non-Color",mp.outputs[0]); dsp=tex(A+"Displacement.jpg","Non-Color",mp.outputs[0])
# ink placement: mark centred a little above middle, 0.46 m wide
im=nt.nodes.new("ShaderNodeMapping"); im.inputs["Location"].default_value=(-.5*(1/.46*SX)+.5, -.5*(1/.46*SY)+.62, 0)
im.inputs["Scale"].default_value=(SX/.46, SY/.46, 1); nt.links.new(tc.outputs["UV"],im.inputs["Vector"])
road=tex(H+"/ink_road.png","Non-Color",im.outputs[0]); road.extension="CLIP"
dot=tex(H+"/ink_dot.png","Non-Color",im.outputs[0]); dot.extension="CLIP"
# ink sits on the raised threads: mask * displacement-driven contrast * mottle
cr=nt.nodes.new("ShaderNodeMapRange"); cr.inputs[1].default_value=.25; cr.inputs[2].default_value=.75; nt.links.new(dsp.outputs[0],cr.inputs[0])
nz=nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=38; nt.links.new(tc.outputs["UV"],nz.inputs["Vector"])
nzr=nt.nodes.new("ShaderNodeMapRange"); nzr.inputs[1].default_value=.35; nzr.inputs[2].default_value=.65; nzr.inputs[3].default_value=.72; nzr.inputs[4].default_value=1.0; nt.links.new(nz.outputs[0],nzr.inputs[0])
def inkfac(mask):
    a=nt.nodes.new("ShaderNodeMath"); a.operation="MULTIPLY"; nt.links.new(mask.outputs[0],a.inputs[0]); nt.links.new(cr.outputs[0],a.inputs[1])
    a2=nt.nodes.new("ShaderNodeMath"); a2.operation="MULTIPLY"; nt.links.new(a.outputs[0],a2.inputs[0]); nt.links.new(nzr.outputs[0],a2.inputs[1])
    b=nt.nodes.new("ShaderNodeMath"); b.operation="MULTIPLY"; b.inputs[1].default_value=2.3; b.use_clamp=True; nt.links.new(a2.outputs[0],b.inputs[0]); return b
def mixink(base,fac,hexc):
    mx=nt.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.blend_type="MIX"
    nt.links.new(fac.outputs[0],mx.inputs[0]); nt.links.new(base,mx.inputs[6])
    sh=nt.nodes.new("ShaderNodeMix"); sh.data_type="RGBA"; sh.blend_type="MULTIPLY"; sh.inputs[0].default_value=.55
    nt.links.new(dif.outputs["Color"],sh.inputs[6]); sh.inputs[7].default_value=R.lin(hexc)
    lift=nt.nodes.new("ShaderNodeMix"); lift.data_type="RGBA"; lift.inputs[0].default_value=.3; lift.inputs[6].default_value=R.lin(hexc); nt.links.new(sh.outputs[2],lift.inputs[7])
    nt.links.new(lift.outputs[2],mx.inputs[7]); return mx.outputs[2]
c=mixink(dif.outputs["Color"],inkfac(road),"173826")
c=mixink(c,inkfac(dot),"D7322B")
nt.links.new(c,P.inputs["Base Color"])
nt.links.new(rgh.outputs[0],P.inputs["Roughness"])
nm=nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value=1.4; nt.links.new(nrm.outputs[0],nm.inputs["Color"]); nt.links.new(nm.outputs[0],P.inputs["Normal"])
sack.data.materials.append(m)
# --- floor: concrete around the sack
bpy.ops.mesh.primitive_plane_add(size=6, location=(0,0,-.002)); fl=bpy.context.object
fl.data.materials.append(R.pbr("concrete_floor_02", scale=3.5, tint="B9B4AA", rough_mul=1.0))
# --- the stamp: wooden block with a rubber face, lying on its side, bottom right
bpy.ops.mesh.primitive_cube_add(size=1); blk=bpy.context.object; blk.scale=(.11,.11,.035)
bv=blk.modifiers.new("b","BEVEL"); bv.width=.006; bv.segments=4
bpy.ops.object.transform_apply(scale=True)
bpy.ops.mesh.primitive_cylinder_add(radius=.022, depth=.06, location=(0,0,.048)); st=bpy.context.object
bpy.ops.mesh.primitive_uv_sphere_add(radius=.034, location=(0,0,.09)); kn=bpy.context.object
for o in (st,kn): o.select_set(True)
blk.select_set(True); bpy.context.view_layer.objects.active=blk; bpy.ops.object.join()
blk.data.materials.append(R.pbr("rough_wood", scale=.6, tint="C9A27E", rough_mul=.9))
for p in blk.data.polygons: p.use_smooth=True
bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0,-.039)); rub=bpy.context.object; rub.scale=(.108,.108,.008)
rm=bpy.data.materials.new("rubber"); rm.use_nodes=True; rp=rm.node_tree.nodes["Principled BSDF"]; rp.inputs["Base Color"].default_value=R.lin("2A2420"); rp.inputs["Roughness"].default_value=.7
rub.data.materials.append(rm); rub.parent=blk
blk.location=(.22,-.33,.112); blk.rotation_euler=(0,0,math.radians(-24))
# --- light: low morning sun from the left, studio HDRI fill
R.world_hdri("brown_photostudio_02", strength=.35, rot=40)
R.sun(Vector((-.9,.32,.26)).normalized(), energy=5.0, angle=2.2, color=(1,.88,.72))
R.camera((.05,-1.28,1.02),(0.02,.05,.06),lens=62,fstop=5.0,focus=(0,.06,.12))
bpy.context.scene.camera.data.sensor_fit="HORIZONTAL"
R.render(OUT,W,HH,SAMP)
