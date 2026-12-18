import sys,os,math,random,json,time,struct,gzip,base64
from pathlib import Path
D=Path(__file__).resolve().parent
O=D.parent/'outputs'
for sub in ['blib','lib']:
 if (D/sub/'bpy').is_dir():sys.path.insert(0,str(D/sub));break
import bpy,mathutils
from mathutils import Vector,Matrix
import numpy as np
from math import pi,sin,cos,sqrt,radians,atan2,hypot
random.seed(823)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.unit_settings.system='METRIC'
mats={};groups={};verts=[];faces=[];colors=[];T=Matrix.Identity(4)
def mat(code):
 if code not in mats:
  m=bpy.data.materials.new('饰面 · '+code)
  rgba=[((x/255+.055)/1.055)**2.4 for x in bytes.fromhex(code)]+[1.]
  m.diffuse_color=rgba;m.use_nodes=True
  node=m.node_tree.nodes.get('Principled BSDF');node.inputs['Base Color'].default_value=rgba
  node.inputs['Roughness'].default_value=.81 if code not in glazing else .22
  if code in glazing:node.inputs['Metallic'].default_value=.26
  mats[code]=m
 return mats[code]
def collection(g):
 if g not in groups:
  groups[g]=bpy.data.collections.new(g);S.collection.children.link(groups[g])
 return groups[g]
def flush(name,note=''):
 if not faces:return
 me=bpy.data.meshes.new(name)
 me.from_pydata(verts,[],faces);me.update()
 lut={c:i for i,c in enumerate(dict.fromkeys(colors))}
 for c in lut:me.materials.append(mat(c))
 me.polygons.foreach_set('material_index',np.array([lut[c] for c in colors],dtype=np.int32))
 ob=bpy.data.objects.new(name,me);collection(G).objects.link(ob)
 center=sum((Vector(v) for v in ob.bound_box),Vector())/8
 me.transform(Matrix.Translation(-center));ob.location=center
 if note:ob['还原依据']=note
 verts.clear();faces.clear();colors.clear()
 return ob
def place(x=0,y=0,z=0,a=0):
 global T
 T=Matrix.Translation((x,y,z))@Matrix.Rotation(radians(a),4,'Z')
def add(v,f,c):
 n=len(verts)
 verts.extend(tuple(T@Vector(p)) for p in v)
 faces.extend(tuple(i+n for i in face) for face in f)
 colors.extend([c]*len(f))
def slab(pts,z,h,c):
 n=len(pts)
 if sum(x*b-y*a for (x,y),(a,b) in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
 add([(x,y,z+j) for j in (0,h) for x,y in pts],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],c)
def box(x,y,z,w,d,h,c,a=0):
 pts=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
 t=radians(a)
 slab([(x+u*cos(t)-v*sin(t),y+u*sin(t)+v*cos(t)) for u,v in pts],z,h,c)
def rod(p,q,r,c,n=8,r2=None):
 P=Vector(p);Q=Vector(q);dr=(Q-P).normalized()
 if dr.length<.01:return
 u=dr.orthogonal().normalized();v=dr.cross(u)
 pts=[u*cos(2*pi*i/n)+v*sin(2*pi*i/n) for i in range(n)]
 add([P+j*r for j in pts]+[Q+j*(r if r2 is None else r2) for j in pts],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],c)
def pole(x,y,z,h,r,c,n=10):rod((x,y,z),(x,y,z+h),r,c,n)
def path(ps,r,c,n=6):
 for a,b in zip(ps,ps[1:]):rod(a,b,r,c,n)
def arc(x,y,r,a=0,b=360,n=40):
 return [(x+r*cos(radians(t)),y+r*sin(radians(t))) for t in np.linspace(a,b,n+1)]
def stripe(points,z,c):
 add([(x,y,z) for x,y in points],[tuple(range(len(points)))],c)
def strip(A,B,z,c):
 n=len(A);add([(x,y,z) for x,y in A+B],[(i,i+1,n+i+1,n+i) for i in range(n-1)],c)
def circle(x,y,z,r,w,c,a=0,b=360,n=48):
 strip(arc(x,y,r+w/2,a,b,n),arc(x,y,r-w/2,a,b,n),z,c)
def ramp(x,y1,y2,w,h1,h2,c,bottom=-.11):
 add([(x+side*w/2,y,ht) for ht1,ht2 in [(bottom,bottom),(h1,h2)] for side,y,ht in [(-1,y1,ht1),(1,y1,ht1),(1,y2,ht2),(-1,y2,ht2)]],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
def label(s,x,y,z,w,h,c,a=0,fancy=False):
 if s=="一":h*=.135
 cu=bpy.data.curves.new('牌匾','FONT');cu.body=s;cu.align_x='CENTER';cu.align_y='CENTER';cu.font=fonts[int(fancy)];cu.extrude=.009;cu.resolution_u=3
 obj=bpy.data.objects.new('临时字模',cu);S.collection.objects.link(obj)
 bpy.context.view_layer.update();me=obj.to_mesh()
 if len(me.vertices):
  vx=[v.co for v in me.vertices];lo=Vector(map(min,zip(*vx)));hi=Vector(map(max,zip(*vx)));ctr=(lo+hi)/2
  M=Matrix.Translation((x,y,z))@Matrix.Rotation(radians(a),4,'Z')@Matrix.Rotation(pi/2,4,'X')@Matrix.Diagonal((w/max(.001,hi.x-lo.x),h/max(.001,hi.y-lo.y),1,1))
  add([M@(v-ctr) for v in vx],[tuple(p.vertices) for p in me.polygons],c)
 obj.to_mesh_clear();bpy.data.objects.remove(obj,do_unlink=True);bpy.data.curves.remove(cu)
fonts=[bpy.data.fonts.load('C:/Windows/Fonts/'+s) for s in ['simhei.ttf','simkai.ttf','STLITI.TTF']]
white='F7F4E8';cream='E2DFD2';warm='EBD5B3';pale='D3D9DA';shadow='879898';deep='2A424B';tile='ECEDE8';glass='476573';blue='527D9A';stone='B5B4AA';red='AC3029';brick='974A39';gold='F7CD74';green='43785F';metal='A9B8BA'
glazing=[glass,'327E73','428F80','328878','508E93','426677','648595','3D616A','3F8979','497B8F']
def run(name):
 print(name,flush=True);exec(compile((D/name).read_text(encoding='utf-8-sig'),name,'exec'),globals())
for script in ['site.py','field.py','buildings.py','garden.py','extra.py','details.py','polish.py','gate3.py','hall.py','terrace.py','perimeter.py','east.py','cliff.py','horizon.py','forest.py','finish.py']:run(script)

