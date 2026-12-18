G='02 ｜ 田径场与球场'
def oval(r):return arc(38,0,r,-90,90,72)+arc(-44,0,r,90,270,72)+[(38,-r)]
slab(oval(43.5)[:-1],.002,.036,'B8513E')
slab(oval(36.35)[:-1],.039,.013,'508F78')
for i in range(7):
 r=36.45+1.14*i
 strip(oval(r+.037),oval(r-.037),.05,'F6E2CD')
for i in range(12):
 x=-41+i*.91;box(x,-39.9,.052,.072,6.85,.008,white)
for s in [-1,1]:
 x=38 if s==1 else -44
 for j in range(6):
  r=36.45+1.14*j;t=-90+j*5.25
  a=radians(t if s==1 else t+180)
  box(x+(r+.57)*cos(a),(r+.57)*sin(a),.052,1.12,.068,.01,white,math.degrees(a))
slab(arc(-44,0,36.32,90,270,60),.053,.007,'49ABA7')
# West D-zone throwing sectors (two brownish-earth wedges + concrete throwing pads, per aerial f100)
for k in [-1,1]:
 slab([(-75.2,k*4.2),(-58.0,k*2.2),(-58.5,k*9.8),(-60.2,k*15.8),(-63.5,k*17.2)],.062,.020,'8F7F5C')
 pole(-76.0,k*4.6,.06,.024,1.25,'B9BBB6',20)
 # North & South long-jump sandpits aligned along x=-50.2 just west of basketball courts
 box(-50.2,k*29.5,.062,3.95,7.85,.032,cream)
 box(-50.2,k*29.5,.072,3.52,7.40,.028,'D8BE8E')
# Continuous North-South red tartan long-jump runway connecting both sandpits (per aerial f100)
box(-50.2,0,.076,1.38,51.6,.022,'9D3F35')
for dx in [-.68,.68]:box(-50.2+dx,0,.098,.055,51.6,.009,white)
for k in [-1,1]:
 box(-50.2,k*24.3,.098,1.32,.28,.010,white)
 box(-50.2,k*22.6,.098,1.32,.14,.009,cream)
flush('六道环形跑道 · 西弯道、沙坑与南北助跑道')
def outline_rect(x,y,w,d,z=.103,t=.11,c=white):
 for j in (-1,1):
  box(x+j*w/2,y,z,t,d,.007,c);box(x,y+j*d/2,z,w,t,.007,c)
for j in range(14):
 box(0,(j-6.5)*5.15,.055,60.1,5.152,.031,['397B47','4D8C4F'][j%2])
outline_rect(0,0,50,69.5)
box(0,0,.104,50,.125,.01,white)
circle(0,0,.115,6,.12,white)
for k in [-1,1]:
 outline_rect(0,k*(34.75-6.05),25.3,12.1)
 outline_rect(0,k*(34.75-2),13,4)
 circle(0,k*26.4,.113,6.05,.12,white,219 if k>0 else 39,321 if k>0 else 141,32)
 pole(0,k*26.4,.103,.01,.14,white)
 for i in [-1,1]:
  path([(3.08*i,34.72*k,.11),(3.08*i,34.72*k,2.45),(3.08*i,36.15*k,2.2),(3.08*i,36.15*k,.11),(3.08*i,34.72*k,.11)],.054,white)
 rod((-3.1,34.72*k,2.45),(3.1,34.72*k,2.45),.061,white)
 for x in np.arange(-3,3.1,.24):path([(x,k*34.72,2.44),(x,k*36.15,2.2),(x,k*36.15,.1)],.012,cream,4)
 for z in np.arange(.16,2.25,.22):rod((-3,k*36.15,z),(3,k*36.15,z),.012,white,4)
flush('足球场 · 白线 50 × 69.5 m','Google z20 白线四角估读')
def hoops(x,y):
 redpaint='C77463';surface='578E78'
 box(x,y,.06,16.6,32.7,.025,surface)
 outline_rect(x,y,15,28,.091,.082)
 box(x,y,.09,15,.081,.012,cream);circle(x,y,.104,1.82,.08,cream)
 for s in [-1,1]:
  c=redpaint if s<0 else 'C68170'
  box(x,y+s*11,.086,5,5.9,.012,c)
  outline_rect(x,y+11*s,5,6,.101,.081)
  circle(x,y+8*s,.115,1.81,.074,white)
  circle(x,y+12.45*s,.11,6.68,.08,white,179 if s>0 else 0,361 if s>0 else 180)
  box(x,y+s*15.2,.10,1.2,1.3,.51,green)
  path([(x,y+s*15.2,.5),(x,y+s*15.2,3.84),(x,y+s*12.87,3.84)],.106,'247155')
  rod((x,y+s*15.2,2.25),(x,y+s*13,3.71),.066,'1E624A')
  box(x,y+s*12.86,2.98,1.82,.08,1.12,'C0DCD1')
  for u in [-.33,.33]:box(x+u,y+s*12.8,3.1,.032,.045,.48,white)
  box(x,y+12.8*s,3.54,.69,.045,.032,white)
  path([(a,b,3.16) for a,b in arc(x,y+12.55*s,.24,n=14)],.025,'C64C1C')
  for a in np.arange(0,6.25,.79):rod((x+.24*cos(a),y+12.55*s+.24*sin(a),3.15),(x+.14*cos(a),y+12.55*s+.14*sin(a),2.77),.009,cream,4)
for x in [-39,38.5]:
 for y in [-16.6,16.6]:hoops(x,y)
for x,ys in [(52,[-21,-7,7,21]),(61,[-15,0,15]),(69,[-7,7])]:
 for y in ys:
  outline_rect(x,y,6.1,13.4,.085,.062)
  for u in [-2,0,2]:box(x,y+u,.081,6.1,.06,.007,white)
  box(x,y,.08,.05,13.4,.008,white)
flush('篮球场 · 球架与东侧小球场')
place(134,-13,0,-26)
box(0,0,-.02,36,36,.076,'568A75')
for x in (-8.5,8.5):hoops(x,0)
place()
flush('东侧独立双球场','根据卫星图定位，校界未核实')

