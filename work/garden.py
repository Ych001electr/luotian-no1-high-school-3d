G='05 ｜ 西侧建筑与膳食服务中心'
wing('西侧长楼',-102,-9,0,100,47,11,5,13,'walk')
wing('西北翼楼',-98,33,0,19,52,10,7,16,'west')
wing('膳食中心西翼',-93,-61,0,170,34,14,4,9,'class')
place(-73,-62,0,151)
box(0,1,-.04,19,14,15.55,tile)
roof(19,14,15.5)
for k in range(4):
 for s in [-1,1]:
  window(s*8,-6,k*3.79+.9,2.37,2.3)
for j in range(6):slab(arc(0,-5,10.3-j*.39,180,360),j*.15,.152,stone)
for u in [-6,-3,0,3,6]:pole(u,-8,.82,4.18,.31,'D2CEBD',18)
slab(arc(0,-4.85,8.28,180,360),4.69,1,white)
slab(arc(0,-4.85,8.33,180,360),4.69,.22,'4D8FC5')
for j in range(17):
 a=pi+(j+.5)*pi/17
 for k in range(6):
  box(7.65*cos(a),-4.85+7.65*sin(a),5.7+k*1.52,1.44,.2,1.502,random.choice(glazing[1:4]),math.degrees(a)+90)
slab(arc(0,-4.85,8,180,360),14.83,.37,pale)
for j,t in enumerate('膳食服务中心'):
 a=(j-2.5)*.21
 label(t,7.93*sin(a),-4.85-7.93*cos(a),6.41,.92,.87,gold,math.degrees(a),True)
flush('膳食服务中心 · 弧形绿玻璃与金字','入口依据雨天近景，西南角位置按卫星轮廓估读')
place()
# Keep the entrance passage clear
G='06 ｜ 林荫道与水庭'
def patch(x,y,z,rx,ry,rz,c,n=9):
 phase=random.random()
 vs=[(x,y,z-rz*.89)]
 for t in [-.58,.08,.65]:
  for a in np.arange(n)*2*pi/n:
   f=random.uniform(.82,1.18)*sqrt(1-t*t);u=a+t*.6+phase
   vs.append((x+rx*cos(u)*f,y+ry*sin(u)*f,z+(t+random.uniform(-.13,.13))*rz))
 vs.append((x,y,z+rz))
 fs=[]
 for j in range(n):
  k=(j+1)%n
  fs.extend([(0,1+k,1+j),(3*n+1,2*n+1+j,2*n+1+k)])
  for t in [1,n+1]:
   fs.extend([(j+t,k+t,k+t+n),(j+t,k+t+n,j+t+n)])
 add(vs,fs,c)
stand=[]
def tree(x,y,z,h,close=True):
 stand.append((x,y,z,h,close))
def palm(x,y,z,h=1):
 pole(x,y,z,.13,.42,'755035');rod((x,y,z+.1),(x,y,z+.68),.39,'855F40',12,.56)
 pole(x,y,z+.65,.09,.58,'BB9254')
 pole(x,y,z+.7,h,.22,'755035')
 for j in range(29):
  a=j*pi*2/29;u=cos(a);v=sin(a);f=random.uniform(.6,1.31)
  zp=z+.69+h
  for t in np.arange(.22,1.1,.072):
   dx=u*t*f;dy=v*t*f;zz=zp+1.65*t*f-t*t*(f+.29)
   for q in [-1,1]:
    add([(x+dx,y+dy,zz),(x+dx+.045*u,y+dy+.045*v,zz+.017),(x+dx+.14*u+.16*q*v,y+dy+.14*v-.16*q*u,zz-.054)],[(0,1,2)],random.choice(['2C5B28','537C24','658E27']))
  add([(x,y,zp),(x+.59*u-.19*v,y+.59*v+.19*u,zp+f*.68),(x+.59*u+.19*v,y+.59*v-.19*u,zp+f*.68),(x+u*f,y+v*f,zp+f*.76-.28)],[(0,2,1),(1,2,3)],random.choice(['245A3D','487934','658533']))
def lamp(x,y,z,h=4):
 pole(x,y,z,h,.07,deep)
 pole(x,y,z,.51,.17,deep)
 rod((x,y,z+h),(x,y,z+h+.48),.13,'FFE4AB',8,.29)
 rod((x,y,z+h+.48),(x,y,z+h+.62),.38,deep,8,.06)
def rail(a,b,h=.95):
 v=Vector(b)-Vector(a);n=int(v.length/.16)
 for j in range(n+1):
  x,y,z=Vector(a)+v*(j/n);pole(x,y,z,h,.022,'43647C',5)
 for u in [.15,h-.15,h]:
  rod((a[0],a[1],a[2]+u),(b[0],b[1],b[2]+u),.044,'426379')
# Eastern road concentric with NE track curve (center (38,0), inner r=51.0, outer r=58.5, width 7.5 m)
# Strictly ONE single row of shade trees (r=48.2) between track wall (45.7) and road inner curb (51.0); everything outside is open road/plaza!
def roadlevel(y):return min(1.5,max(0.,(y+5.)*1.5/21.))
A=[(96.5,-37),(96.5,-5)]+arc(38,0,58.5,0,90,36)+[(29,58.5)]
B=[(89.0,-37),(89.0,-5)]+arc(38,0,51.0,0,90,36)+[(29,51.0)]
# Inner cream curb runs continuously; outer curb breaks open at y=-5..24 for the 2-story building frontage & Y-fork to the light-gray ramp
path([(x,y,roadlevel(y)+.10) for x,y in B],.09,cream)
path([(x,y,roadlevel(y)+.10) for x,y in A[:2]],.09,cream)
path([(x,y,roadlevel(y)+.10) for x,y in A[11:]],.09,cream)
# Solid extruded asphalt road deck (never floats along the climbing grade y=-5..16)
for i in range(len(A)-1):
 b0,a0,a1,b1=B[i],A[i],A[i+1],B[i+1]
 top=[(x,y,roadlevel(y)+.064) for x,y in [b0,a0,a1,b1]]
 bot=[(x,y,-.06) for x,y in [b0,a0,a1,b1]]
 add(top+bot,[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'828689')
# Smooth asphalt widening along east side of straight climbing road (y=-5..16) beside the 2-story building up to the Y-fork apron
flare_l=[(96.5,-5),(96.5,0)]+arc(38,0,58.5,0,16,8)[1:]
flare_r=[(96.5,-5),(99.6,0)]+[(99.6+(105.2-99.6)*t,16.0*t) for t in np.linspace(0,1,9)[1:]]
for i in range(len(flare_l)-1):
 l0,r0,r1,l1=flare_l[i],flare_r[i],flare_r[i+1],flare_l[i+1]
 top=[(x,y,roadlevel(y)+.064) for x,y in [l0,r0,r1,l1]]
 bot=[(x,y,-.06) for x,y in [l0,r0,r1,l1]]
 add(top+bot,[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'828689')
# Flat Y-fork asphalt apron at z=1.50 joining curved road (a=16..24 deg) smoothly to light-gray NNE ramp bottom (100.8,19.0)-(105.2,16.0)
yfork=arc(38,0,58.5,16,24,6)+[(98.5,20.8),(100.8,19.0),(105.2,16.0)]
slab(yfork,1.44,.124,'828689')
# Clean retaining curb closing the narrow east gap between the Y-fork apron and the east terrace behind 东侧配楼
box(110.5,15.7,-.05,11.0,.6,1.55,'D6D4CA')
# Straight road painted forward arrow
rod((92.8,2.0,roadlevel(2.0)+.078),(92.8,5.5,roadlevel(5.5)+.078),.087,white)
for x in [-1,1]:rod((92.8+x*.96,4.5,roadlevel(4.5)+.078),(92.8,5.5,roadlevel(5.5)+.078),.087,white)
# Row of granite stone spheres along outer curve of road (a=23..60 deg) curving smoothly to the purple bush at Y-fork
spheres=arc(38,0,59.2,23,60,9)+[(94.2,22.0),(96.6,21.0)]
for x,y in spheres:
 pole(x,y,1.5,.14,.33,stone)
 for j in range(10):
  f=pi*(j/10-.5);g=f+pi*.1
  rod((x,y,2.01+.39*sin(f)),(x,y,2.01+.39*sin(g)),max(.001,.39*cos(f)),'AAA9A3',16,max(.001,.39*cos(g)))
for x,y in [(85,55),(63,61),(32,60),(16,60),(-18,60)]:palm(x,y,1.5)
flush('操场东侧 · 沥青弯道与石球')
# Strictly ONE SINGLE ROW of shade trees around the NE track curve (center (38,0), r=48.1, a=5..87 deg)
for idx,t in enumerate(np.arange(5,88,8.2)):
 x,y=arc(38,0,48.1,t,t,1)[0]
 f_t=max(0.,min(1.,(90.-t)/105.))
 tz=max(.35,1.52*(1.-.89*(f_t**1.15)))
 tree(x,y,min(1.5,max(tz,roadlevel(y)-.25)),random.uniform(9.8,12.8),True)
 if idx%2==0:
  lx,ly=arc(38,0,50.15,t,t,1)[0]
  lamp(lx,ly,roadlevel(ly))
# Straight north trackside planter boxes stop cleanly at x=37.3 (where the NE curve begins at x=38.0!)
for j in range(9):
 x=7.8+j*3.47
 box(x,46.8,0,3.47,2.1,1.55,'D7BA83')
 box(x,46.8,1.55,3.47,2.1,.13,white)
 if j%3==0:box(x,45.722,.31,3,.08,1.03,cream)
 for d in range(5):patch(x-1.33+d*.65,47.33,1.84,.57,.49,.41,random.choice(['496A28','527531','56793A']),6)
 if j%2==0 and x<35:tree(x,48.4,1.5,random.uniform(7.5,10.5),True)
# Straight south-east entry curb hedge & blue rail (y=-5..0, right where road climbs before NE curve begins)
ramp(87.9,-5,0,2.2,.05,roadlevel(0)+.08,'65783D')
for j in range(9):
 y=-4.5+.58*j
 patch(88.25,y,roadlevel(y)+.47,.73,.78,.57,'5A823B',6)
rail((88.95,-5,.10),(88.95,0,roadlevel(0)+.08),.68)
for x,y in [(84,60),(84.87,65.1),(37,60)]:tree(x,y,1.5,6.5,True)
for x in [-29,-15,10,28]:lamp(x,49,1.5)
pole(-14,48.9,1.5,12,.084,metal)
add([(-14,48.9,13.47),(-12.66,49.15,13.27),(-11,48.96,13.31),(-11,48.96,11.51),(-12.66,49.15,11.47),(-14,48.9,11.67)],[(0,5,4,1),(1,4,3,2)],'DC2720')
for u,v,r in [(.48,.47,.285),(.96,.17,.094),(1.19,.41,.094),(1.19,.75,.094),(.96,.98,.094)]:
 pts=[(-14+u+r*(.4 if j%2 else 1)*sin(pi*j/5),48.87+.189*u,13.47-v+r*(.4 if j%2 else 1)*cos(pi*j/5)) for j in range(10)]
 add(pts,[tuple(reversed(range(10)))],'FFDE51')
flush('树荫、蓝色护栏与路灯','树列和石球参考 IMG_20240626_153444 与 153447')
for t in range(138,200,17):
 x,y=arc(-44,0,46,t,t,1)[0]
 if y<41 and t<198:tree(x,y,0,random.uniform(6.7,9.3),t%20==5)
for t in range(-76,-2,10):
 x,y=arc(38,0,47.6,t,t,1)[0]
 tree(x,y,0,random.uniform(7,9.5),True)
for j in range(9):
 y=-68.6+j*3.54;lamp(-62.4,y,0)
rail((-62,-69,.01),(-62,-43,.01))
for j in range(6):tree(-16+j*6,92,4.4,random.uniform(6,10))
flush('西弯道、入口林荫坡与内院')
for j in range(310):
 x=random.uniform(-68,137);y=random.uniform(108,151)
 if y>130 or x<-27 or 41<x<65:tree(x,y,terrain(x,y),random.uniform(8.2,14),False)
for j in range(0):
 x=random.uniform(-72,-23);y=random.uniform(69,107)
 if y>91 and x>-.98*y+13 and x<-29:tree(x,y,4.4,random.uniform(7,13),False)
flush('北坡混交树冠 · 示意')


