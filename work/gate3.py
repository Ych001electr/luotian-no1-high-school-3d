G='11 ｜ 老校门 · 实拍校正'
letters=json.loads((D/'glyph.json').read_text())
def tracing(index,x,y,z,width,thick,c):
 ox,oy=((291,42),(334,71))[index]
 f=width/(2*ox)
 def pos(pt,off=0):return (x+f*(pt[0]-ox),y+off,z+f*(oy-pt[1]))
 for loops,tris in letters[index]:
  for tri in tris:
   v=[pos(t) for t in tri]
   if (Vector(v[1])-Vector(v[0])).cross(Vector(v[2])-Vector(v[0])).y>0:v.reverse()
   add(v,[(0,1,2)],c)
  for q in loops:
   for a,b in zip(q,q[1:]+q[:1]):add([pos(a),pos(b),pos(b,thick),pos(a,thick)],[(0,1,2,3)],c)
place(-12,-85,-2.4)
tracing(0,0,-2.37,6.58,8.33,.12,'251E22')
for k in [-1,1]:
 for h0,r0 in [(0,.54),(.14,.476),(.28,.42),(5.54,.42),(5.68,.48)]:
  pole(3.52*k,-.84,h0,.15,r0,warm,24)
 for j in range(7):
  box(k*9.2,-1.862,4.68+j*.41,1.58,.019,.019,'6B392C')
 # Grey retractable gates in their open position
 for j in range(8):
  x=k*(3.06-.128*j)
  box(x,-.72,.11,.081,.46,1.58,'586064')
  box(x,-.72,.06,.12,.51,.14,deep)
 for zz in [.25,1.52]:box(k*2.64,-.72,zz,1.12,.52,.138,'52555A')
 for j in range(5):
  box(k*1.59,-1.99,.04,.19,.71,1.05,'737E82')
  box(k*1.59,-1.99,1.09,.245,.76,.12,deep)
 for n in range(8):
  u=k*(11.1+1.12*n)
  box(u,-1.43,.12,.12,.12,3.18,deep)
  for j in range(4):pole(u+k*j*.25,-1.43,.21,2.91,.031,deep,6)
 for z0 in [.53,2.76]:box(k*15.12,-1.43,z0,9.1,.09,.073,deep)
 for j in range(3):box(k*(10.8+j*4.25),-1.4,0,.39,.49,3.58,'99604B')
box(-6.56,-2.46,.47,.53,.17,2.79,'74756D')
for j,ch in enumerate('黄冈中学联校'):label(ch,-6.56,-2.569,2.91-.402*j,.288,.30,'2E302E',0,True)
box(-4.75,-1.72,0,2.04,1.9,2.87,'1A477D')
box(-4.75,-2.69,.94,1.96,.09,1.12,'233E4A')
box(-4.75,-1.72,2.81,2.31,2.18,.15,'145183')
for i in range(3):
 box(-5.42+.665*i,-2.71,1.94,.617,.055,.807,'EBD998')
 for j in range(7):box(-5.42+.665*i,-2.745,2.55-.081*j,.49,.01,.016,shadow)
label('做文明市民　创文明城市',-4.75,-2.735,.49,1.73,.148,white)
for s0 in (-1,1):
 for a in range(2):box(s0*3.57,-.89,0,.08,.09,.23,cream)
box(0,.19,8.95,20.76,4,.14,'AC705A')
for x in [-1.62,1.62]:
 pole(x,-1.25,5.52,.32,.028,deep)
 for j in range(8):
  a=pi*j/8;b=pi*(j+1)/8
  rod((x,-1.25,5.07+.41*cos(a)),(x,-1.25,5.07+.41*cos(b)),.45*sin(a)+.008,'AD1414',20,.45*sin(b)+.008)
 pole(x,-1.25,4.41,.28,.067,'DDA744')
flush('校门 · 影像描摹校名、伸缩门与门房','航拍 00:02 笔画轮廓转为网格，采用通行状态。')
# Gate-facing building
for x in [-12.5,12.5]:
 box(x,13.03,.1,3.24,1.49,22.74,tile)
 for k in range(5):
  box(x,12.25,1.6+4.11*k,2.37,.092,1.15,glass)
  for u in [-1,1]:box(x+u*.81,12.16,1.6+4.11*k,.067,.18,1.15,pale)
for j in range(4):
 for i in range(6):
  x=-8.3+i*3.31
  box(x,13.10,5.04+j*4.12,2.69,.11,1.93,'486572')
  for off in [-.87,0,.87]:box(x+off,13,5.04+j*4.12,.067,.11,1.94,'293840')
  box(x,12.96,6.52+j*4.12,2.7,.15,.07,deep)
  if i%2==0:
   box(x-1,12.95,4.25+j*4.12,.86,.71,.75,cream)
   rod((x-1,12.581,4.62+j*4.12),(x-1,12.54,4.62+j*4.12),.282,'7A8282',16)
box(0,12.79,21.84,25,.82,.56,cream)
for i,ch in enumerate('罗田一中'):
 x=-7.02+i*4.68
 for k in [-1,1]:
  rod((x+k*.82,12.81,22.34),(x+k*.82,12.81,24.98),.045,deep)
  rod((x+k*.82,12.81,22.34),(x-k*.82,12.81,24.02),.036,deep)
  rod((x+k*.82,14.78,20.93),(x+k*.82,12.81,24.63),.045,deep)
 label(ch,x,12.744,24.41,1.99,1.99,'DF2625')
flush('南楼临街立面 · 红色罗田一中及钢支架','新增正面截图和航拍 00:13–00:16')
# Limestone stele. Local y grows towards the school.
box(0,10.98,.003,13.62,3.73,.169,'668140')
box(0,9.13,.007,13.77,.19,.19,stone)
pts=[(-4.1,.16),(-4,1.87),(-3.43,2.87),(-.24,2.96),(3.61,2.87),(4.14,2.55),(4.29,1.3),(4.26,.17)]
n=len(pts)
add([(x,y,z) for y in (10.09,11.58) for x,z in pts],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],'DEDAD0')
tracing(1,0,10.062,1.65,6.17,.036,'972331')
for sign in [-1,1]:
 palm(5.19*sign,10.39,.18,1.19)
 palm(4.68*sign,9.88,.18,.45)
 for j in range(5):
  patch(sign*(4.82+.394*j),11.88,.58,.69,.68,.54,'466027',8)
for i in range(37):
 x=(i-18)*.244
 pole(x,9.763,.17,.186,.115,'A45835')
 patch(x,9.763,.395,.19,.17,.14,'486B2C',6)
 for j in range(3):patch(x+.083*cos(j*2),9.78+.07*sin(j*2),.511,.073,.073,.056,'AB1F45' if abs(i-18)<11 else 'EEBF36',5)
place()
flush('校门正对 · 校名石、苏铁与花带','照片 070 提取红色字形，盆栽参考车窗视角。')

