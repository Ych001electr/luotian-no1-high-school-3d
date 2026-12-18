from pathlib import Path
import json, struct, cv2, numpy as np
from numba import njit
from math import ceil,floor,hypot
D=Path(__file__).resolve().parent
data=(D.parent/'outputs/Luotian_v4.glb').read_bytes()
n=struct.unpack_from('<I',data,12)[0];g=json.loads(data[20:20+n])
def read(i,d):
 v=g['bufferViews'][g['accessors'][i]['bufferView']]
 return np.frombuffer(data,d,v['byteLength']//4,28+n+v['byteOffset'])
W,H=3050,2700
def pt(x,y):return (round((x+130)*10),round((y+110)*10))
def cell(x,y):return pt(x,y)[::-1]
# Bake from the actual GLB. Trees are instanced and use trunk footprints.
walkable=[('南侧街面',.06),('北侧场边',1.56),('逸夫楼 · 双向',5.14),('六道',.12),('足球场',.13),('篮球场',.13),('东侧独立',.12),('东院 · 科技',3.86),('东院 · 北楼二层平台',7.60),('南楼 · 跑道',.5),('膳食服务中心',.94),('操场东侧',1.58),('东南连接',.1),('报告厅 · 上层',6.15),('报告厅 · 外折',6.14),('科技楼西侧',3.91),('科技楼水庭',1.75),('水庭二层平台 · 东路',4.79),('水庭二层平台 · 东北坡',6.95),('报告厅 · 内凹',6.78),('操场 · 渐降',1.6),('操场 · 环场',1.55),('东场台阶',1.55)]
floorZ=np.full((H,W),-30.,np.float32)
block=np.zeros((H,W),np.uint8)
pond=np.zeros_like(block)
groups=[]
for m,mesh in enumerate(g['meshes']):
 name=mesh['name'];nodes=[nd for nd in g['nodes'] if nd['mesh']==m]
 if len(nodes)>1:
  for nd in nodes:
   x,z,y=nd['translation']
   cv2.circle(block,pt(x,-y),max(2,round(nd['scale'][0]*2.2)),1,-1)
  continue
 p=mesh['primitives'][0];v=read(p['attributes']['POSITION'],'<f4').reshape(-1,3)+nodes[0]['translation']
 v=v[:,[0,2,1]].copy();v[:,1]*=-1
 v[:,0]=(v[:,0]+130)*10;v[:,1]=(v[:,1]+110)*10
 f=read(p['indices'],'<u4').reshape(-1,3)
 cap=next((z for k,z in walkable if name.startswith(k)),-31.)
 groups.append((v,f,cap,name.startswith('科技楼水庭')))
@njit(cache=True)
def raster(v,f,cap,pool,floorZ,block,pond,phase):
 for a,b,c in f:
  x,y,z=v[a]
  u,t,w=v[b]
  r,s,h=v[c]
  hi=max(z,w,h);lo=min(z,w,h)
  if hi < -2.48 or lo>9.8:continue
  dx=u-x;dy=t-y;ex=r-x;ey=s-y
  det=dx*ey-dy*ex
  if phase==0 and (hi>cap or det<=.0001 or hi-lo>4.5):continue
  if abs(det)>.0001:
   for j in range(max(0,ceil(min(y,t,s)-1e-4)),min(H,floor(max(y,t,s)+1e-4)+1)):
    for i in range(max(0,ceil(min(x,u,r)-1e-4)),min(W,floor(max(x,u,r)+1e-4)+1)):
     A=((i-x)*ey-(j-y)*ex)/det
     B=(dx*(j-y)-dy*(i-x))/det
     if A>=-1e-5 and B>=-1e-5 and A+B<=1.00001:
      q=z+(w-z)*A+(h-z)*B
      if phase==0:
       if pool and abs(q-1.551)<.0005:pond[j,i]=1
       if q>floorZ[j,i]:floorZ[j,i]=q
      elif .32<q-floorZ[j,i]<1.89:block[j,i]=1
  if phase==0:continue
  # Thin railings, vertical walls and sloping handrails
  for l,m in ((a,b),(b,c),(c,a)):
   x1,y1,z1=v[l];x2,y2,z2=v[m]
   n=1+int(max(abs(x2-x1),abs(y2-y1),abs(z2-z1)*3)*1.54)
   for k in range(n+1):
    j=round(y1+(y2-y1)*k/n);i=round(x1+(x2-x1)*k/n)
    if j<0 or i<0 or j>=H or i>=W:continue
    if .34<z1+(z2-z1)*k/n-floorZ[j,i]<1.89:block[j,i]=1
for phase in [0,1]:
 for group in groups:raster(*group,floorZ,block,pond,phase)
block[(pond>0)&(floorZ<1.65)]=1
block[floorZ<-3]=1
block=cv2.dilate(block,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
@njit(cache=True)
def flood(z,block,start):
 seen=np.zeros_like(block)
 q=np.empty((H*W,2),np.int64)
 q[0,0],q[0,1]=start
 last=1;k=0
 while k<last:
  j,i=q[k];k+=1
  for jj,ii in [(j-1,i),(j+1,i),(j,i-1),(j,i+1)]:
   if jj<H and jj>=0 and ii<W and ii>=0 and block[jj,ii]==0 and seen[jj,ii]==0 and abs(z[j,i]-z[jj,ii])<.31:
    seen[jj,ii]=1
    q[last,0]=jj;q[last,1]=ii;last+=1
 return seen
seen=flood(floorZ,block,cell(-12,-105))
nav=np.rint(floorZ*100).astype('<i2');nav[seen==0]=-32768
(D/'nav.bin').write_bytes(nav.tobytes())
img=np.zeros((H,W,3),np.uint8)
img[(block==0)&(seen==0)]=[60,10,162]
img[seen>0]=cv2.applyColorMap(np.rint((floorZ[seen>0]+2.5)*27).astype('uint8'),cv2.COLORMAP_VIRIDIS).reshape(-1,3)
for label,x,y,w,h in [('yl',-39,52,64,22),('pd',88,44,21,7)]:
 j,i=cell(x,y)
 cv2.imwrite(str(D/(label+'.jpg')),cv2.resize(img[j:j+h*10,i:i+w*10][::-1],None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST))
for x in range(-120,170,20):
 for y in range(-100,160,20):cv2.circle(img,pt(x,y),3,(240,240,240),-1)
cv2.imwrite(str(D/'nav.jpg'),cv2.resize(img[::-1],(1220,1080),interpolation=cv2.INTER_AREA))
for x,y in [(-12,-105),(-12,-85),(-58,-52),(-80,-13),(-94,6),(-5,46),(-17,69),(-33,58.55),(-45,56),(-51,53),(42,-67),(94,14),(73,60),(72.9,80),(91.7,48.57),(96,48.62),(103,46.29),(105,65),(87,95),(150,1),(149,27),(151,51),(93.35,30)]:
 a=cell(x,y)
 print(x,y,round(floorZ[a],2),'BLOCK' if block[a] else ('PASS' if seen[a] else 'ISOLATED'))
print('Accessible area',int(seen.sum()*.01))



