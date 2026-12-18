G='15 ｜ 跑道外场与林荫步道'
place()
# Smoothly tapering curved perimeter walls around NW & NE bends of the track (per aerial video f132, f151 & user photo)
def taper_h(cx,ang):
 if cx<0:
  f=max(0.,min(1.,(ang-90.)/80.))
 else:
  f=max(0.,min(1.,(90.-ang)/105.))
 return 1.52*(1.-.89*(f**1.15))

def tapered_wall(cx,a0,a1,n=36,outer_r=50.8):
 angs=np.linspace(a0,a1,n+1)
 for i in range(n):
  t0,t1=angs[i],angs[i+1]
  h0,h1=taper_h(cx,t0),taper_h(cx,t1)
  r0,r1=45.68,outer_r
  p0=(cx+r0*cos(radians(t0)),r0*sin(radians(t0)))
  p1=(cx+r0*cos(radians(t1)),r0*sin(radians(t1)))
  q0=(cx+r1*cos(radians(t0)),r1*sin(radians(t0)))
  q1=(cx+r1*cos(radians(t1)),r1*sin(radians(t1)))
  # On NE bend (cx>0), outer planting bed connects smoothly up to roadlevel(y) at inner curb r=50.95 (single-row tree strip)
  ho0=max(h0,roadlevel(q0[1])) if cx>0 and t0>=0 else h0
  ho1=max(h1,roadlevel(q1[1])) if cx>0 and t1>=0 else h1
  vs=[(*p0,0),(*p1,0),(*q1,0),(*q0,0),(*p0,h0),(*p1,h1),(*q1,ho1),(*q0,ho0)]
  add(vs,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'E3CA98')
  # Top skin: lush single-row green planting bed on NE bend; concrete walk on NW bend
  add([(*p0,h0+.008),(*p1,h1+.008),(*q1,ho1+.008),(*q0,ho0+.008)],[(0,1,2,3)],'5E7B3D' if (cx>0 and t0>=0) else 'A6A49B')
  # Tapered white wall coping cap along the inner curve
  w=0.38
  c0=(cx+(r0+w)*cos(radians(t0)),(r0+w)*sin(radians(t0)))
  c1=(cx+(r0+w)*cos(radians(t1)),(r0+w)*sin(radians(t1)))
  cv=[(*p0,h0),(*p1,h1),(*c1,h1),(*c0,h0),(*p0,h0+.13),(*p1,h1+.13),(*c1,h1+.13),(*c0,h0+.13)]
  add(cv,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],white)
  # Railing follows the gently declining coping while wall height > 0.42 m
  if min(h0,h1)>.42:
   rail((*p0,h0+.13),(*p1,h1+.13),.80)
  # Display board panels on the taller upper half of the curve wall
  if min(h0,h1)>1.08 and i%3!=2:
   hm=min(h0,h1)
   ang_seg=math.degrees(atan2(p1[1]-p0[1],p1[0]-p0[0]))
   l=hypot(p1[0]-p0[0],p1[1]-p0[1])
   box((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,.22,l-.12,.14,hm-.36,'F1DFC4',ang_seg)
  if i%9==2 and h0>.75:lamp(p0[0],p0[1],h0+.12,3.8)

tapered_wall(-44,90,170,36,51.2)
tapered_wall(38,90,-15,40,50.95)
box(-30,46.78,.01,28,2.19,1.52,'DEBE8A')
box(-30,46.78,1.53,28,2.19,.05,'B1AFA2')
slab([(-76.4,37.7),(-72,37.4),(-43,48.28),(-38,49.7),(-70,50)],0,1.525,'B1AFA2')
for a,b in [(-44,-16.5),(6.55,36)]:
 rail((a,45.68,1.58),(b,45.68,1.58),.84)
 for x in np.arange(a+.91,b-1,3.52):
  box(x,45.64,.3,3,.115,1.02,'EADAC5')
  for i in range(3):box(x,45.56,1.06-i*.17,2.52,.02,.034,stone)
for x in [-33,-22,-18.19]:tree(x,47.14,1.56,8.8)
for x in [-16.7,6.71,-44,39]:
 for i in [-1,1]:
  box(x+.31*i,44.73,.04,.53,.46,.91,'326C86' if i==1 else '337154')
  box(x+.31*i,44.73,.96,.56,.49,.09,deep)
  box(x+.31*i,44.48,.74,.39,.04,.14,deep)
flush('操场 · 渐降弧形挡墙、围栏、展示板与果皮箱','对照航拍视频：北侧墙高 1.52m 沿东西弯道向南平滑渐降至跑道面。')

# Low trackside paths & curbs beyond the tapered walls
for cx,aa,bb in [(-44,172,246),(38,-67,-17)]:
 inner=arc(cx,0,45.13,aa,bb,32)
 outer=arc(cx,0,50.14,aa,bb,32)
 slab(inner+outer[::-1],.002,.035,'A8A89D')
 for t in range(aa,bb,3):
  u,v=arc(cx,0,45.3,t,min(t+3,bb),1)
  for h in [0,.20]:
   box((u[0]+v[0])/2,(u[1]+v[1])/2,h,hypot(v[0]-u[0],v[1]-u[1])+.04,.30,.22 if h==0 else .06,cream if h else 'CFC9B2',t+91.5)
  if t%2:
   x,y=arc(cx,0,46.02,t,t,1)[0]
   for i in range(8):
    a=radians(45*i)
    patch(x+cos(a)*.51,y+sin(a)*.56,.49,.47,.43,.48,random.choice(['52712D','597B30','304F25']),6)
for i in range(11):
 x=-89.7+1.61*i
 box(x,23,.007,.07,4.72,.013,white,16)
for x,y,z in [(-89.94,11,0),(-87,-18,0),(82.92,-18,0),(78.9,25,1.02)]:
 pole(x,y,z,.59,.33,shadow)
 pole(x,y,z+.59,13.8,.124,metal)
 box(x,y,z+14,2.42,.18,.25,metal)
 for dx in [-.91,-.31,.31,.91]:
  box(x+dx,y,z+14,.51,.38,.54,'747E81')
  box(x+dx,y-.196,z+14.04,.43,.026,.42,white)
for x in [-85,-74,-67]:
 for s in [-1,1]:box(x+s,-40,.05,.13,.6,.37,stone)
 for y in [-40.17,-39.96,-39.75]:box(x,y,.42,2.43,.19,.074,'875A3C')
flush('操场 · 环场步道、灌木丛与灯架')
# secondary steps by eastern courts
for j in range(10):box(149,21.2+.4*j,0,6,.406,.15*(j+1),stone)
for x in [146,152]:rail((x,21,.02),(x,25,1.51))
flush('东场台阶与路肩')

place(-91,16,0,-32.0)
ramp(0,0,19.72,3.44,.029,1.535,'888C8E')
for x in [-1.72,1.72]:
 ramp(x,0,19.72,.19,.127,1.63,cream)
 rail((x,0,.12),(x,19.72,1.63),.73)
place()
slab([(-82.31,33.57),(-79.34,31.67),(-76.61,34.88),(-80.76,35.13)],0,1.53,'A8A89D')
flush('操场 · 环场西北坡道','坡度及遮挡段推定')
