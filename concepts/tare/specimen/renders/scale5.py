import bpy,sys,math,random
from mathutils import Vector
import os
variant=int(sys.argv[-5]);TXT=os.environ.get('TXT');PEAR=os.environ.get('PEAR')=='1';E=float(os.environ.get('EXPL','0'));out=sys.argv[-4];W=int(sys.argv[-3]);H=int(sys.argv[-2]);S=int(sys.argv[-1])
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.device='CPU'
sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.film_transparent=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.cycles.max_bounces=10;sc.cycles.glossy_bounces=6;sc.cycles.transmission_bounces=8
def P(m):return m.node_tree.nodes['Principled BSDF']
def mat(name,col,rough=.5,metal=0,coat=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=P(m)
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    return m
# anodised body: slightly bluish near-black, fine noise bump
body=mat('body','#1A1D1F',.38,.0,coat=.3)
nt=body.node_tree;n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=900;n.inputs['Detail'].default_value=3
bm=nt.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.04;nt.links.new(n.outputs['Fac'],bm.inputs['Height']);nt.links.new(bm.outputs['Normal'],P(body).inputs['Normal'])
# brushed steel pan: concentric-ish streaks via stretched noise
steel=mat('steel','#C9CCCA',.32,1)
nt=steel.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,90,1)
nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=60;nz.inputs['Detail'].default_value=6
nt.links.new(tc.outputs['Object'],mp.inputs['Vector']);nt.links.new(mp.outputs['Vector'],nz.inputs['Vector'])
bm=nt.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.12;nt.links.new(nz.outputs['Fac'],bm.inputs['Height']);nt.links.new(bm.outputs['Normal'],P(steel).inputs['Normal'])
rr=nt.nodes.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=.22;rr.inputs['To Max'].default_value=.45;nt.links.new(nz.outputs['Fac'],rr.inputs['Value']);nt.links.new(rr.outputs['Result'],P(steel).inputs['Roughness'])
rubber=mat('rub','#0B0C0D',.7)
glass=mat('dglass','#050606',.05,0,coat=1)
lime=mat('lime','#D3F05A',.5);b=P(lime);b.inputs['Emission Color'].default_value=lin('#D3F05A');b.inputs['Emission Strength'].default_value=9
dimlime=mat('dim','#D3F05A',.5);b=P(dimlime);b.inputs['Emission Color'].default_value=lin('#D3F05A');b.inputs['Emission Strength'].default_value=.9
def bev(o,w,seg=8):
    md=o.modifiers.new('b','BEVEL');md.width=w;md.segments=seg;md.limit_method='ANGLE';md.angle_limit=math.radians(30)
    bpy.ops.object.shade_smooth()
def rbox(name,w,d,h,loc,m,b,seg=8):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.scale=(w,d,h);bpy.ops.object.transform_apply(scale=True)
    bev(o,b,seg);o.data.materials.append(m);return o
def cyl(name,r,h,loc,m,b):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,vertices=128);o=bpy.context.object;o.name=name;bev(o,b,6);o.data.materials.append(m);return o
if variant==0: bw,bd,bh=12,7,2.4;pw,pd=9.8,5.6;txt='0.0';ph=.22
elif variant==1: bw,bd,bh=26,18,3.6;pw,pd=23,16;txt='0.00';ph=.3
else: bw,bd,bh=20,15,3.4;pw,pd=0,0;txt='0.000';ph=.26
# body: tapered look via two stacked boxes
rbox('body',bw,bd,bh,(0,0,bh/2+.3),body,min(bh,bd)*.16,10)
rbox('seam',bw+.05,bd+.05,.09,(0,0,bh*.62+.3),rubber,.02,2)
for sx in(-1,1):
  for sy in(-1,1):cyl('foot',.45,.3,(sx*(bw/2-1.2),sy*(bd/2-1.2),.15),rubber,.05)
top=bh+.3
cyl('post',.7 if variant==0 else 1.1,.5,(0,0,top+.2+E*9),body,.05)
if E>0:
    rbox('pcb',bw*.7,bd*.6,.18,(0,0,top+.4+E*3),mat('pcb','#1E4D3A',.45),.03,3)
    rbox('cell',bw*.5,bd*.22,1.4,(0,0,top+1.4+E*5),steel,.12,5)
if variant<2:
    rbox('panplate',pw+.7,pd+.7,.16,(0,0,top+.5+.08+E*20),body,.06,4)
    rbox('pan',pw,pd,ph,(0,0,top+.5+.16+ph/2+E*20),steel,.1,6)
else:
    cyl('pan',5.2,ph,(0,0,top+.5+ph/2),steel,.08)
    # draft shield: thin glass walls
    gm=mat('glass','#FFFFFF',.02);P(gm).inputs['Transmission Weight'].default_value=1;P(gm).inputs['IOR'].default_value=1.5
    gw,gd,gh=15,13,11;t=.1;z=top+.3
    for (w,d,h,loc) in [(gw,t,gh,(0,-gd/2,z+gh/2)),(gw,t,gh,(0,gd/2,z+gh/2)),(t,gd,gh,(-gw/2,0,z+gh/2)),(t,gd,gh,(gw/2,0,z+gh/2)),(gw,gd,t,(0,0,z+gh))]:
        rbox('gl',w,d,h,loc,gm,.03,2)
# front display: recessed glass + lime digits
dw=bw*.62;dh=bh*.48;fy=-bd/2-.02
rbox('bezel',dw+.5,.08,dh+.5,(0,fy+.01,bh*.5+.3),rubber,.08,4)
rbox('disp',dw,.06,dh,(0,fy-.02,bh*.5+.3),glass,.06,4)
bpy.ops.object.text_add(location=(dw/2-.3,fy-.07,bh*.5+.3-dh*.36),rotation=(math.pi/2,0,0))
t=bpy.context.object;t.data.body=TXT or txt;t.data.size=dh*.78;t.data.align_x='RIGHT';t.data.extrude=.01
try:t.data.font=bpy.data.fonts.load('/home/claude/r3d/tare/GeistMono.ttf')
except Exception as e:print('font',e)
t.data.materials.append(lime)
bpy.ops.object.text_add(location=(-dw/2+.35,fy-.07,bh*.5+.3+dh*.2),rotation=(math.pi/2,0,0))
t2=bpy.context.object;t2.data.body='STABLE  g';t2.data.size=dh*.14;t2.data.materials.append(dimlime)
try:t2.data.font=bpy.data.fonts.load('/home/claude/r3d/tare/GeistMono.ttf')
except:pass

if PEAR:
    pm=mat('pear','#C7CF4A',.45);nt=pm.node_tree
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=8
    cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=lin('#A9B83A');cr.color_ramp.elements[1].color=lin('#D9C24E')
    nt.links.new(n.outputs['Fac'],cr.inputs['Fac']);nt.links.new(cr.outputs['Color'],P(pm).inputs['Base Color'])
    b2=nt.nodes.new('ShaderNodeTexNoise');b2.inputs['Scale'].default_value=140;bm=nt.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.06
    nt.links.new(b2.outputs['Fac'],bm.inputs['Height']);nt.links.new(bm.outputs['Normal'],P(pm).inputs['Normal'])
    P(pm).inputs['Subsurface Weight'].default_value=.25;P(pm).inputs['Subsurface Radius'].default_value=(1.2,1.0,.4)
    prof=[(0,0),(1.4,.1),(2.4,.9),(2.8,2.0),(2.5,3.2),(1.9,4.3),(1.45,5.4),(1.3,6.6),(1.0,7.5),(.35,7.85),(0,7.8)]
    import bmesh
    me=bpy.data.meshes.new('pear');bm_=bmesh.new()
    pts=[bm_.verts.new((x,0,z)) for x,z in prof]
    for i in range(len(pts)-1):bm_.edges.new((pts[i],pts[i+1]))
    bmesh.ops.spin(bm_,geom=bm_.verts[:]+bm_.edges[:],axis=(0,0,1),cent=(0,0,0),angle=math.pi*2,steps=64)
    bmesh.ops.remove_doubles(bm_,verts=bm_.verts,dist=.001);bm_.to_mesh(me);bm_.free()
    po=bpy.data.objects.new('pear',me);sc.collection.objects.link(po);po.location=(-3,-1,top+.5+ph+E*20);po.rotation_euler=(.05,.04,.3)
    bpy.context.view_layer.objects.active=po;po.select_set(True);bpy.ops.object.shade_smooth();po.data.materials.append(pm)
    sm=po.modifiers.new('s','SUBSURF');sm.levels=2
    # stem
    sm2=mat('stem','#4A3A22',.7)
    bpy.ops.mesh.primitive_cylinder_add(radius=.12,depth=1.3,location=(-3+.05,-1,top+.5+ph+8.1+E*20),rotation=(.25,0,0));st=bpy.context.object;st.data.materials.append(sm2);bpy.ops.object.shade_smooth()

# printed spec line on the front, lower left
lab=mat('lab','#B9BDB8',.5)
bpy.ops.object.text_add(location=(-dw/2+.35,fy-.07,bh*.5+.3-dh*.95),rotation=(math.pi/2,0,0))
t3=bpy.context.object;t3.data.body=['POCKET 200 g / 0.1 g','BENCH 1000 g / 0.1 g','LAB 600 g / 0.01 g'][variant];t3.data.size=dh*.13;t3.data.materials.append(lab)
try:t3.data.font=bpy.data.fonts.load('/home/claude/r3d/tare/GeistMono.ttf')
except:pass
# tare button
cyl('btn',.55,.12,(bw/2-1.4,-bd/2+.2,top-.01),steel,.03).rotation_euler=(math.pi/2,0,0)
# floor shadow catcher
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,0));f=bpy.context.object;f.is_shadow_catcher=True
# world: soft studio gradient
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=lin('#C9CCC6');bg.inputs[1].default_value=float(os.environ.get('WORLD','.22'))
# big softbox key left-top, strip rim right, floor bounce
def area(loc,size,energy,rot,sx=None,col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA',location=loc);a=bpy.context.object;a.data.energy=energy;a.data.size=size
    if sx:a.data.shape='RECTANGLE';a.data.size=size;a.data.size_y=sx
    a.data.color=col;a.rotation_euler=tuple(math.radians(r) for r in rot);return a
area((-60,-50,55),90,34000,(55,0,-40),38)
area((75,8,20),8,11000,(75,0,62),95,(.92,.96,1))
area((0,55,35),45,2600,(-70,0,0),14)
area((8,-70,10),60,1500,(80,0,0),8)
# camera 3/4
D=(95 if not PEAR else 120)+E*45;az=math.radians(-27);el=math.radians(13)
tgt=Vector((0,0,(bh*.55+.5+(3.5 if PEAR else 0)+E*11) if variant<2 else 6))
cam=bpy.data.cameras.new('c');cam.lens=75;cam.dof.use_dof=True;cam.dof.aperture_fstop=6.3;
co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
co.location=tgt+Vector((D*math.sin(az)*math.cos(el),-D*math.cos(az)*math.cos(el),D*math.sin(el)))
cam.dof.focus_distance=(co.location-tgt).length
co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler()
sc.render.filepath=out;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
bpy.ops.render.render(write_still=True)
