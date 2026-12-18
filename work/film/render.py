import sys,os,json,struct,math,time,subprocess
from pathlib import Path
import numpy as np
import cv2,imageio_ffmpeg
from scipy.spatial.transform import Rotation
from shots import names,seconds,shot
D=Path(__file__).resolve().parent
W=D.parent
O=W.parent/'outputs'
sys.path.insert(0,str(W/'movie_lib'))
import moderngl as gl
def unit(x):
 return x/np.linalg.norm(x)
def view(p,q):
 z=unit(p-q);x=unit(np.cross([0,0,1],z));y=np.cross(z,x)
 m=np.eye(4);m[:3,:3]=[x,y,z];m[:3,3]=m[:3,:3]@-p
 return m
def proj(fov,ar):
 f=1/math.tan(math.radians(fov)/2)
 n=.25;d=3000.
 return np.array([[f/ar,0,0,0],[0,f,0,0],[0,0,(d+n)/(n-d),2*d*n/(n-d)],[0,0,-1,0]])
def src(name):
 return (D/name).read_text(encoding='utf-8-sig').replace('#include common',(D/'common.glsl').read_text(encoding='utf-8-sig'))
def setv(program,**kw):
 for k,v in kw.items():
  if k not in program:continue
  if isinstance(v,np.ndarray):
   if v.ndim==2:program[k].write(v.T.astype('f4').tobytes());continue
   v=tuple(v)
  program[k].value=v
def kind(i):
 if i in (69,70):return 0
 if i==30:return 7
 if i in (71,3):return 8
 if i==0:return 9
 if i in (4,5,6,7):return 2
 if i>=72:return 3
 if i==54:return 4
 if i in (30,31,37,40,42,62,64):return 5
 if i==24:return 6
 return 1
def geometry(data):
 n=struct.unpack_from('<I',data,12)[0];g=json.loads(data[20:20+n])
 def attr(i,ty,dim):
  a=g['accessors'][i];b=g['bufferViews'][a['bufferView']]
  return np.frombuffer(data,ty,dim*a['count'],28+n+b['byteOffset']).reshape(-1,dim)
 inv=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]],dtype='f4')
 assert g['meshes'][54]['name'].startswith('科技楼水庭') and len(g['meshes'])==80
 for i,m in enumerate(g['meshes']):
  inst=[]
  for nd in g['nodes']:
   if nd['mesh']!=i:continue
   mat=np.eye(4,dtype='f4');mat[:3,3]=nd['translation']
   mat[:3,:3]=Rotation.from_quat(nd['rotation']).as_matrix()@np.diag(nd['scale'])
   inst.append(inv@mat@inv.T)
  p=m['primitives'][0]
  xyz=attr(p['attributes']['POSITION'],'<f4',3)@inv[:3,:3].T
  col=attr(p['attributes']['COLOR_0'],'u1',4).astype('f4')/255.
  f=attr(p['indices'],'<u4',1).reshape(-1,3)
  mask=np.zeros((len(f),3,3),dtype='f4')
  if i<72:
   # Silence the diagonal edges of coplanar Blender quads in the technical drawing
   mask[:,range(3),range(3)]=1.
   a,b,c=[xyz[f[:,l]] for l in range(3)]
   no=np.cross(b-a,c-a)
   no/=np.maximum(np.linalg.norm(no,axis=1)[:,None],.000001)
   edges=np.stack((f[:,[1,2]],f[:,[2,0]],f[:,[0,1]]),axis=1).reshape(-1,2)
   edges.sort(axis=1);key=edges[:,0].astype('i8')*len(xyz)+edges[:,1];idx=key.argsort()
   z=key[idx[:-1]]==key[idx[1:]]
   l,r=idx[:-1][z],idx[1:][z]
   same=np.abs(np.sum(no[l//3]*no[r//3],axis=1))>.9996
   for j in (l[same],r[same]):mask[j//3,:,j%3]=1.
  else:mask.fill(1.)
  verts=np.hstack((xyz[f.ravel()],col[f.ravel()],mask.reshape(-1,3))).astype('f4')
  yield i,verts,np.array(inst,dtype='f4')
fsquad="""#version 430
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,.9999999,1.);}
"""
skyfrag="""#version 430
#include common
in vec2 uv;out vec4 col;
void main(){col=vec4(skyCol(viewRay(uv)),2900.);}
""".replace('#include common',src('common.glsl'))
class Render:
 def __init__(self,w,h,ss=1.,shadow=4096):
  self.w=w;self.h=h;self.size=(int(w*ss),int(h*ss))
  self.ctx=c=gl.create_standalone_context(require=430)
  print(c.info['GL_RENDERER'],self.size,flush=True)
  self.main=c.program(vertex_shader=src('scene.vert'),fragment_shader=src('scene.frag'))
  self.shad=c.program(vertex_shader=src('scene.vert'),fragment_shader="""#version 430
in float order;uniform float build;uniform int kind;
void main(){if(kind>0&&build<order-.032)discard;}
""")
  self.sky=c.program(vertex_shader=fsquad,fragment_shader=skyfrag)
  self.skyq=c.vertex_array(self.sky,[])
  self.post=c.program(vertex_shader=fsquad,fragment_shader=src('post.frag'))
  self.postq=c.vertex_array(self.post,[])
  self.wind=c.program(vertex_shader=src('wind.vert'),fragment_shader=src('wind.frag'))
  self.wa=c.vertex_array(self.wind,[])
  self.accum=c.program(vertex_shader=fsquad,fragment_shader="""#version 430
  uniform sampler2D rendered;uniform float factor;
  in vec2 uv;out vec4 frag;
  void main(){vec3 c=texture(rendered,uv).rgb;frag=vec4(c,factor);}
  """)
  self.accumQ=c.vertex_array(self.accum,[])
  self.accumFB=c.framebuffer([c.texture(self.size,4)])
  self.drawables=[]
  for i,v,inst in geometry((O/'Luotian_v4.glb').read_bytes()):
   vb=c.buffer(v.tobytes());ib=c.buffer(inst.transpose(0,2,1).tobytes())
   bright=c.vertex_array(self.main,[(vb,'3f 4f 3f','inpos','col','basis'),(ib,'16f /i','model')])
   shade=c.vertex_array(self.shad,[(vb,'3f 28x','inpos'),(ib,'16f /i','model')])
   self.drawables.append((i,kind(i),bright,shade,ib,inst))
  self.shadow=c.depth_texture((shadow,shadow));self.shadow.repeat_x=self.shadow.repeat_y=False;self.shadow.compare_func='<='
  self.shadowfb=c.framebuffer(depth_attachment=self.shadow)
  self.color=c.texture(self.size,4,dtype='f2');self.color.repeat_x=self.color.repeat_y=False
  self.frame=c.framebuffer([self.color],c.depth_renderbuffer(self.size))
  sm=(w//2,h//2)
  self.refl=c.texture(sm,4,dtype='f2');self.refl.repeat_x=self.refl.repeat_y=False
  self.mirror=c.framebuffer([self.refl],c.depth_renderbuffer(sm))
  self.final=c.framebuffer([c.texture(self.size,4)])
  self.noise=c.texture((512,512),1,np.random.default_rng(581).integers(0,256,(512,512),dtype='u1').tobytes())
  self.noise.build_mipmaps();self.noise.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
  self.dummy=c.texture((1,1),4)
  for p in (self.sky,self.post,self.main):
   setv(p,noiseTex=0,sunMap=1,colorTex=2,mirrorTex=3)
  self.shadowkey=None
 def render_geo(self,shader,params,shadow=False):
  setv(shader,**params)
  vp=params['VP']
  planes=np.array([vp[3]+s*vp[k] for k in range(3) for s in [-1,1]])
  planes/=np.linalg.norm(planes[:,:3],axis=1)[:,None]
  for i,group,main,sh,ib,allinst in self.drawables:
   if shadow and i in [69,70,71]:continue
   if group==3 and params['build']<.56:continue
   n=len(allinst)
   if group==3:
    pts=allinst[:,:3,3].copy();pts[:,2]+=5
    ok=np.min(pts@planes[:,:3].T+planes[:,3],axis=1)>-13
    n=int(ok.sum())
    if not n:continue
    ib.write(allinst[ok].transpose(0,2,1).tobytes())
   shader['kind'].value=group
   (sh if shadow else main).render(instances=n)
 def draw(self,i,t,mode,jitter=None):
  c=self.ctx
  eye,aim,fov,sun,conf=shot(i,t,mode)
  vp=proj(fov,16/9)@view(eye,aim)
  if jitter is not None:
   vp[0]+=2*jitter[0]/self.size[0]*vp[3];vp[1]+=2*jitter[1]/self.size[1]*vp[3]
  centre=np.array([0.,18.,4.])
  size=174.
  if i in (2,3,4,5,8,9,10):
   centre=np.array({2:(-12,-80,6),3:(85,39,5),4:(60,54,6),5:(90,54,5),8:(-4,38,6),9:(-36,63,11),10:(97,51,4)}[i])
   size=82.
  lightmat=np.diag([1/size,1/size,-1/375.,1.])@view(centre+sun*375,centre)
  lightmat[2,3]-=1.
  proj_sun=vp@np.array([*sun,0.])
  uv=proj_sun[:2]/proj_sun[3]*.5+.5 if proj_sun[3]>.005 else (-2.,-2.)
  water=i in (3,4,5,10)
  plane=1.551 if water else (-2.37 if i==2 else .068)
  params=dict(**conf,eye=eye,sun=sun,VP=vp,invVP=np.linalg.inv(vp),lightmat=lightmat,screen=self.size,sunUV=uv,aspect=16/9,reflection=0,plane=plane)
  c.enable(gl.DEPTH_TEST);c.depth_func='<'
  self.noise.use(0)
  key=(i,mode,round(conf['build'],4),round(float(sun[0]),4),round(float(sun[1]),4),round(float(sun[2]),4))
  if self.shadowkey!=key:
   self.dummy.use(1)
   self.shadowfb.use();self.shadowfb.clear(depth=1.)
   self.render_geo(self.shad,{**params,'VP':lightmat},True)
   self.shadowkey=key
  self.shadow.use(1);self.dummy.use(3)
  if water or conf['wet']>.002:
   ref=np.diag([1.,1.,-1.,1.]);ref[2,3]=2*plane
   pe=eye.copy();pe[2]=2*plane-eye[2]
   mv=vp@ref
   mirror={**params,'VP':mv,'invVP':np.linalg.inv(mv),'reflection':1,'eye':pe,'screen':self.mirror.size}
   self.mirror.use();self.mirror.clear(0,0,0,1,depth=1.)
   setv(self.sky,**mirror);self.skyq.render(vertices=3)
   self.render_geo(self.main,mirror)
  self.refl.use(3)
  self.frame.use();self.frame.clear(0,0,0,1,depth=1.)
  setv(self.sky,**params);self.skyq.render(vertices=3)
  self.render_geo(self.main,params)
  if i in (3,4,5,10):
   setv(self.wind,**params,shot=i)
   self.wa.render(vertices=6,instances=156 if i in (3,4) else 87)
  c.disable(gl.DEPTH_TEST)
  self.color.use(2);self.final.use()
  setv(self.post,**params);self.postq.render(vertices=3)
  if jitter is None:return self.final.read(components=3,alignment=1)
  self.accumFB.use()
  self.final.color_attachments[0].use(4)
  setv(self.accum,rendered=4,factor=1./(1+jitter[2]))
  if jitter[2]>0:
   c.enable(gl.BLEND);c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
  self.accumQ.render(vertices=3);c.disable(gl.BLEND)
 def expose(self,i,j,total,mode):
  taps=int(os.getenv('TAPS','4'))
  samples=[(-.125,-.375),(.375,-.125),(-.375,.125),(.125,.375)] if taps==4 else [(.25,.25),(-.25,-.25)] if taps==2 else [(0.,0.)]
  for k,(a,b) in enumerate(samples):
   st=np.clip((j+((k+.5)/len(samples)-.5)*.48)/(total-1),0.,1.)
   self.draw(i,st,mode,(a,b,k))
  return self.accumFB.read(components=3,alignment=1)
 def photo(self,i,t,m,fn):
  b=self.draw(i,t,m)
  a=np.frombuffer(b,dtype='u1').reshape(self.size[1],self.size[0],3)[::-1,:,::-1]
  if self.size!=(self.w,self.h):a=cv2.resize(a,(self.w,self.h),interpolation=cv2.INTER_AREA)
  cv2.imwrite(str(W/(fn+'.jpg')),a,[cv2.IMWRITE_JPEG_QUALITY,94])
 def movie(self,i,mode,fps=30):
  fn=O/'Promo'/(f'{i:02}_'+names[i]+'_'+mode+'.mp4')
  tmp=W/('running_'+fn.name)
  sw,sh=self.size
  cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{sw}x{sh}','-framerate',str(fps),'-i','-','-vf',f'vflip,scale={self.w}:{self.h}:flags=lanczos:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-cq','16','-b:v','0','-g','60','-bf','3','-spatial-aq','1','-aq-strength','7','-movflags','+faststart','-an',str(tmp)]
  st=time.perf_counter()
  print('START',fn.name,flush=True)
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  total=fps*seconds[i]
  try:
   for j in range(total):
    frame=self.expose(i,j,total,mode)
    proc.stdin.write(frame)
    if j%60==0:print(fn.stem,j,'/',total,round(time.perf_counter()-st,2),flush=True)
  finally:
   proc.stdin.close();exitcode=proc.wait()
  if exitcode:raise RuntimeError(exitcode)
  tmp.replace(fn)
  print('DONE',fn.name,round(time.perf_counter()-st,2),flush=True)
if __name__=='__main__':
 mode=sys.argv[1]
 indices=list(map(int,sys.argv[2:])) or list(range(1,len(names)))
 if mode=='photos':
  r=Render(960,540,1.25,4096)
  for i in indices:
   for m in (['weather'] if i==1 else ['day','sunset']):
    for t in ([0,.06,.14,.23,.32,.41,.52,.61,.7,.8,.9,1] if i==1 else [0,.5,1]):
     r.photo(i,t,m,'p%02d%s%03d'%(i,m[0],round(t*100)))
     print(i,m,t,flush=True)
 elif mode=='bench':
  r=Render(1920,1080,1.5,4096)
  for i in indices:
   st=time.perf_counter()
   for j in range(15):r.draw(i,.811+.001*j,'sunset')
   print(i,'s/frame',(time.perf_counter()-st)/15,flush=True)
 else:
  r=Render(3840,2160,1.,int(os.getenv('SHADOW','6144')))
  for i in indices:
   for m in (['weather'] if (i==1 and mode=='both') else ['day','sunset'] if mode=='both' else [mode]):
    r.movie(i,m)

