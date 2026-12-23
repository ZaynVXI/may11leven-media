import bpy,sys,math,os
from mathutils import Vector
out=sys.argv[-4];W=int(sys.argv[-3]);H=int(sys.argv[-2]);S=int(sys.argv[-1])
TXT=os.environ.get('TXT','0.000');PEAR=os.environ.get('PEAR')=='1';EL=float(os.environ.get('EL','17'));AZ=float(os.environ.get('AZ','-28'));LENS=float(os.environ.get('LENS','85'));OPEN=float(os.environ.get('OPEN','5'));MODEL=os.environ.get('MODEL','lab');E=float(os.environ.get('EXPL','0'));DD=float(os.environ.get('D','62'));TGT=[float(x) for x in os.environ.get('TGT','0,0,3.3').split(',')]
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.render.threads_mode='FIXED';sc.render.threads=1
sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.film_transparent=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.cycles.max_bounces=12;sc.cycles.glossy_bounces=6;sc.cycles.transmission_bounces=10;sc.cycles.transparent_max_bounces=10
def P(m):return m.node_tree.nodes['Principled BSDF']
def mat(name,col,rough=.5,metal=0,coat=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=P(m)
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.1
    return m
def bump(m,tex,strength):
    nt=m.node_tree;bm=nt.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=strength;nt.links.new(tex,bm.inputs['Height']);nt.links.new(bm.outputs['Normal'],P(m).inputs['Normal'])
# machined aluminium, anodised graphite: fine grain, satin
alu=mat('alu','#666B70',.3,.95)
nt=alu.node_tree;n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1200;n.inputs['Detail'].default_value=2;bump(alu,n.outputs['Fac'],.05)
alu2=mat('alu2','#5A5F63',.42,.92)
# brushed steel pan with concentric turning marks
steel=mat('steel','#EEF0EF',.24,1)
nt=steel.node_tree;wv=nt.nodes.new('ShaderNodeTexWave');wv.wave_type='RINGS';wv.rings_direction='Z';wv.inputs['Scale'].default_value=70;wv.inputs['Distortion'].default_value=1.5;wv.inputs['Detail'].default_value=3
tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],wv.inputs['Vector']);bump(steel,wv.outputs['Fac'],.08)
rr=nt.nodes.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=.2;rr.inputs['To Max'].default_value=.42;nt.links.new(wv.outputs['Fac'],rr.inputs['Value']);nt.links.new(rr.outputs['Result'],P(steel).inputs['Roughness'])
rubber=mat('rub','#0B0C0D',.7)
dglass=mat('dglass','#030404',.04,0,coat=1)
lime=mat('lime','#D3F05A',.5);b=P(lime);b.inputs['Emission Color'].default_value=lin('#D3F05A');b.inputs['Emission Strength'].default_value=8
dim=mat('dim','#D3F05A',.5);b=P(dim);b.inputs['Emission Color'].default_value=lin('#D3F05A');b.inputs['Emission Strength'].default_value=1
glass=bpy.data.materials.new('glass');glass.use_nodes=True;nt=glass.node_tree
for n in list(nt.nodes):nt.nodes.remove(n)
tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.inputs['Color'].default_value=lin('#FBFDFC')
gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=0.0;gl.inputs['Color'].default_value=(1,1,1,1)
fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs['IOR'].default_value=1.5
mx=nt.nodes.new('ShaderNodeMixShader');ot=nt.nodes.new('ShaderNodeOutputMaterial')
sc_=nt.nodes.new('ShaderNodeMath');sc_.operation='MULTIPLY';sc_.inputs[1].default_value=.3;nt.links.new(fr.outputs['Fac'],sc_.inputs[0]);nt.links.new(sc_.outputs['Value'],mx.inputs['Fac']);nt.links.new(tr.outputs['BSDF'],mx.inputs[1]);nt.links.new(gl.outputs['BSDF'],mx.inputs[2]);nt.links.new(mx.outputs['Shader'],ot.inputs['Surface'])
mark=mat('mark','#9A9EA0',.55)
def bev(o,w,seg=4):
    md=o.modifiers.new('b','BEVEL');md.width=w;md.segments=seg;md.limit_method='ANGLE';md.angle_limit=math.radians(30)
    bpy.ops.object.shade_smooth()
def box(name,w,d,h,x,y,z0,m,b,seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z0+h/2));o=bpy.context.object;o.name=name;o.scale=(w,d,h);bpy.ops.object.transform_apply(scale=True)
    bev(o,b,seg);o.data.materials.append(m);return o
def cyl(name,r,h,x,y,z0,m,b,v=160):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z0+h/2),vertices=v);o=bpy.context.object;o.name=name;bev(o,b,4);o.data.materials.append(m);return o
# --- Tare models, cm
DIM={'lab':(15.2,15.2,1.1,.5),'bench':(23.0,16.0,1.1,.5),'pocket':(10.4,8.6,.9,.4)}
BW,BD,BH,PH=DIM[MODEL]
# brushed rectangular steel for the bench pan
steelr=mat('steelr','#EEF0EF',.26,1)
_nt=steelr.node_tree;_tc=_nt.nodes.new('ShaderNodeTexCoord');_mp=_nt.nodes.new('ShaderNodeMapping');_mp.inputs['Scale'].default_value=(1,70,1)
_nz=_nt.nodes.new('ShaderNodeTexNoise');_nz.inputs['Scale'].default_value=50;_nz.inputs['Detail'].default_value=5
_nt.links.new(_tc.outputs['Object'],_mp.inputs['Vector']);_nt.links.new(_mp.outputs['Vector'],_nz.inputs['Vector']);bump(steelr,_nz.outputs['Fac'],.1)
fx=BW/2-1.0;fy=BD/2-1.0
for sx in(-1,1):
  for sy in(-1,1):cyl('foot',.5,.15,sx*fx,sy*fy,0,rubber,.03,48)
box('base',BW,BD,BH,0,0,.15,alu,min(.16,BH*.15),4)
zt=.15+BH
box('plate',BW-.3,BD-.3,PH,0,0,zt,alu2,.08,4)
ztop=zt+PH
fy0=-BD/2-.02
dw=min(6.3,BW*.42);dxc=-BW*.09
box('bezel',dw+.3,.1,BH*.56,dxc,fy0-.03,.15+BH*.2,rubber,.04,2)
box('disp',dw,.08,BH*.45,dxc,fy0-.07,.15+BH*.25,dglass,.03,2)
bpy.ops.object.text_add(location=(dxc+dw/2-.2,fy0-.13,.15+BH*.28),rotation=(math.pi/2,0,0));t=bpy.context.object;t.data.body=TXT;t.data.size=BH*.38;t.data.align_x='RIGHT';t.data.materials.append(lime)
bpy.ops.object.text_add(location=(dxc-dw/2+.2,fy0-.13,.15+BH*.62),rotation=(math.pi/2,0,0));t=bpy.context.object;t.data.body='STABLE  g';t.data.size=BH*.14;t.data.materials.append(dim)
for xx in ((BW/2-2.6,BW/2-1.3) if MODEL!='pocket' else (BW/2-1.2,)):cyl('touch',.3,.06,xx,fy0-.05,.15+BH*.45,mark,.015,48).rotation_euler=(math.pi/2,0,0)
bpy.ops.object.text_add(location=(-BW/2+.7,-BD/2+.5,ztop+.01),rotation=(0,0,0));t=bpy.context.object;t.data.body='TARE';t.data.size=.34;t.data.materials.append(mark)
if MODEL=='lab':
    cyl('stand',.7,.55,0,0,ztop,alu,.05,64)
    cyl('pan',5.0,.2,0,0,ztop+.55,steel,.05,200);PAN_TOP=ztop+.75
    gx=6.2
    # grounding: dark channels in the plate where the panes seat, and collars at the post feet
    for (w_,d_,x_,y_) in [(12.9,.55,0,-gx),(12.9,.55,0,gx),(.55,12.9,-gx,0),(.55,12.9,gx,0)]:
        box('channel',w_,d_,.08,x_,y_,ztop-.02,rubber,.015,2)
    for sx in(-1,1):
      for sy in(-1,1):cyl('collar',.46,.14,sx*gx,sy*gx,ztop,alu2,.03,48)
    gx=6.2;gz=ztop;gh=6.0;t_=.3
    for (w,d,x,y) in [(12.4,t_,0,-gx),(12.4,t_,0,gx),(t_,12.4,-gx,0),(t_,12.4,gx,0)]:box('pane',w,d,gh-.2,x,y,gz+.1,glass,.025,2)
    for sx in(-1,1):
      for sy in(-1,1):box('post',.5,.5,gh,sx*gx,sy*gx,gz,alu,.04,3)
    box('toppane',13.0,13.0,t_,0,OPEN,gz+gh,glass,.025,2)
elif MODEL=='bench':
    box('pan',19.0,12.4,.22,0,0,ztop+.35,steelr,.08,4);PAN_TOP=ztop+.57
    for sx in(-1,1):
      for sy in(-1,1):box('padpost',.9,.9,.35,sx*8.5,sy*5.2,ztop,alu,.05,2)
else:
    cyl('stand',.55,.35,0,0,ztop,alu,.04,48)
    cyl('pan',3.6,.16,0,0,ztop+.35,steel,.04,160);PAN_TOP=ztop+.51
if PEAR:
    pm=mat('pear','#C7CF4A',.45)
    prof=[(0,0),(1.2,.08),(2.0,.8),(2.3,1.7),(2.05,2.7),(1.55,3.6),(1.2,4.5),(1.05,5.5),(.8,6.2),(.3,6.5),(0,6.45)]
    import bmesh
    me=bpy.data.meshes.new('pear');bm_=bmesh.new();pts=[bm_.verts.new((x,0,z)) for x,z in prof]
    for i in range(len(pts)-1):bm_.edges.new((pts[i],pts[i+1]))
    bmesh.ops.spin(bm_,geom=bm_.verts[:]+bm_.edges[:],axis=(0,0,1),cent=(0,0,0),angle=math.pi*2,steps=64);bmesh.ops.remove_doubles(bm_,verts=bm_.verts,dist=.001);bm_.to_mesh(me);bm_.free()
    po=bpy.data.objects.new('pear',me);sc.collection.objects.link(po);po.location=(0,0,PAN_TOP+E*19);po.scale=(.75,.75,.75)
    bpy.context.view_layer.objects.active=po;po.select_set(True);bpy.ops.object.shade_smooth();po.data.materials.append(pm)
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,0));f=bpy.context.object;f.is_shadow_catcher=True
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=lin('#D4D6D1');bg.inputs[1].default_value=float(os.environ.get('WORLD','.5'))
def area(loc,size,energy,rot,sy=None,col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA',location=loc);a=bpy.context.object;a.data.energy=energy;a.data.size=size
    if sy:a.data.shape='RECTANGLE';a.data.size_y=sy
    a.data.color=col;a.rotation_euler=tuple(math.radians(r) for r in rot)
area((-38,-30,38),40,26000,(58,0,-40),26)
area((46,-6,16),5,9000,(80,0,62),60,(.93,.97,1))
area((6,38,24),30,5200,(-72,0,0),9)
area((0,-44,5),34,1400,(84,0,0),5)
area((0,-6,46),34,22000,(0,0,0),34)
D=DD*{'lab':1,'bench':1.18,'pocket':.55}[MODEL]+E*55;az=math.radians(AZ);el=math.radians(EL);tgt=Vector((TGT[0],TGT[1],(TGT[2] if MODEL=='lab' else (1.6 if MODEL=='bench' else 1.2))+E*13))
cam=bpy.data.cameras.new('c');cam.lens=LENS;cam.dof.use_dof=True;cam.dof.aperture_fstop=8
co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
co.location=tgt+Vector((D*math.sin(az)*math.cos(el),-D*math.cos(az)*math.cos(el),D*math.sin(el)))
cam.dof.focus_distance=(co.location-tgt).length;co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler()
sc.render.filepath=out;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
bpy.ops.render.render(write_still=True)
