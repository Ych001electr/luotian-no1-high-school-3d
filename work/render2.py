import sys, math
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D/'blib'))
import bpy
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=str(D.parent/'outputs'/'Luotian_v3.blend'))
s=bpy.context.scene
if 'cpu' not in sys.argv:
 pref=bpy.context.preferences.addons['cycles'].preferences
 pref.compute_device_type='OPTIX'
 for dev in pref.get_devices_for_type('OPTIX'):dev.use=dev.type=='OPTIX'
 s.cycles.device='GPU'
if 'sunset' in sys.argv:
 # Golden-hour sunset lighting + warm coral-amber-twilight sky with sun glow
 sun_ob=next(o for o in s.objects if o.type=='LIGHT')
 sun_ob.data.energy=5.6; sun_ob.data.angle=math.radians(2.8); sun_ob.data.color=(1.0,0.48,0.19)
 sun_ob.rotation_euler=Vector((0.88,0.34,-0.19)).to_track_quat('-Z','Y').to_euler()
 wt=s.world.node_tree; N=wt.nodes; E=wt.links; N.clear()
 out=N.new('ShaderNodeOutputWorld')
 bg=N.new('ShaderNodeBackground'); bg.inputs[1].default_value=1.08
 coord=N.new('ShaderNodeTexCoord')
 v=N.new('ShaderNodeVectorMath'); v.operation='SCALE'; v.inputs['Scale'].default_value=-1
 E.new(coord.outputs['Normal'],v.inputs[0])
 sep=N.new('ShaderNodeSeparateXYZ'); E.new(v.outputs[0],sep.inputs[0])
 # Warm fiery sunset sky gradient (deep twilight zenith -> rose-violet -> rich golden-orange horizon)
 ramp=N.new('ShaderNodeValToRGB'); el=ramp.color_ramp.elements
 el[0].position=0.0; el[0].color=(1.0,0.34,0.09,1)
 el[1].position=0.11; el[1].color=(0.98,0.48,0.22,1)
 p2=el.new(0.24); p2.color=(0.68,0.38,0.46,1)
 p3=el.new(0.45); p3.color=(0.24,0.24,0.44,1)
 p4=el.new(0.75); p4.color=(0.07,0.12,0.28,1)
 E.new(sep.outputs['Z'],ramp.inputs['Fac'])
 # Warm sunlit sunset clouds
 co=N.new('ShaderNodeVectorMath'); co.operation='MULTIPLY'; co.inputs[1].default_value=(1.6,1.6,3.6)
 E.new(v.outputs[0],co.inputs[0])
 ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=3.2; ns.inputs['Detail'].default_value=7; ns.inputs['Roughness'].default_value=.66
 E.new(co.outputs[0],ns.inputs['Vector'])
 cr=N.new('ShaderNodeValToRGB'); ce=cr.color_ramp.elements
 ce[0].position=.48; ce[0].color=(0,0,0,1); ce[1].position=.66; ce[1].color=(1,1,1,1)
 E.new(ns.outputs['Fac'],cr.inputs['Fac'])
 mx=N.new('ShaderNodeMixRGB')
 E.new(cr.outputs['Color'],mx.inputs[0]); E.new(ramp.outputs['Color'],mx.inputs[1])
 mx.inputs[2].default_value=(1.55,0.68,0.34,1)
 # Glowing sunset orb positioned gently right-upper of ESE Tashan (streaming warm golden evening glow over the track & town)
 dot=N.new('ShaderNodeVectorMath'); dot.operation='DOT_PRODUCT'
 sun_dir=Vector((0.68,-0.72,0.115)).normalized()
 dot.inputs[1].default_value=tuple(sun_dir)
 E.new(v.outputs[0],dot.inputs[0])
 halo=N.new('ShaderNodeValToRGB'); he=halo.color_ramp.elements
 he[0].position=.955; he[0].color=(0,0,0,1); he[1].position=.9975; he[1].color=(1,1,1,1)
 E.new(dot.outputs['Value'],halo.inputs['Fac'])
 mx2=N.new('ShaderNodeMixRGB')
 E.new(halo.outputs['Color'],mx2.inputs[0]); E.new(mx.outputs[0],mx2.inputs[1])
 mx2.inputs[2].default_value=(2.4,1.05,0.35,1)
 disc=N.new('ShaderNodeValToRGB'); de=disc.color_ramp.elements
 de[0].position=.9986; de[0].color=(0,0,0,1); de[1].position=.9994; de[1].color=(1,1,1,1)
 E.new(dot.outputs['Value'],disc.inputs['Fac'])
 mx3=N.new('ShaderNodeMixRGB')
 E.new(disc.outputs['Color'],mx3.inputs[0]); E.new(mx2.outputs[0],mx3.inputs[1])
 mx3.inputs[2].default_value=(9.0,5.5,2.2,1)
 E.new(mx3.outputs[0],bg.inputs[0]); E.new(bg.outputs[0],out.inputs[0])
 s.view_settings.exposure=0.04
s.cycles.samples=int(sys.argv[1]);s.render.resolution_x=int(sys.argv[2]);s.render.resolution_y=int(s.render.resolution_x*.625)
s.render.image_settings.color_mode='RGBA'
from PIL import Image
for n in sys.argv[3:]:
 if n in ('cpu','sunset'):continue
 s.camera=next(c for c in s.objects if c.type=='CAMERA' and c.name.startswith(n.zfill(2)+' '))
 s.render.film_transparent=n in ('1','6')
 s.render.filepath=str(D/('shot'+n+'.png'))
 bpy.ops.render.render(write_still=True)
 im=Image.open(s.render.filepath).convert('RGBA')
 back=Image.new('RGB',im.size,'#e9efed' if n in ('1','6') else '#c4deed')
 back.paste(im,mask=im.getchannel('A'))
 back.save(D/('test'+n+'.jpg'),quality=96)
 back.thumbnail((1024,640));back.save(D/('sh'+n+'.jpg'),quality=95)
