G='10 ｜ 立面、铺装与花池'
place(-12,-85,-2.4)
for k in [-1,1]:
 for j in range(2):
  box(6.66*k,-2.33,5.97+j*.62,1.51,.033,.016,'D1B698')
 for j in range(5):
  box(8.86*k,-1.916,.63*j+.3,2.88,.03,.016,'C5AC95')
 for j in range(9):
  pole(8.7*k,-1.04,4.1,.61,.04,'657454')
  patch((8.3+.2*(j%5))*k,-1.23+.27*(j//5),4.43,.24,.24,.42,'4E732D',6)
 for j in range(5):
  pole(k*5.12,-.1,.12,1.93,.06,'AF8F57')
 box(5.1*k,-.14,1.98,1.51,.19,.13,'AB8A4E')
for x in [-4.96,-1.83,1.83,4.96]:
 pole(x,-1.35,5.733,.09,.21,'9D876E')
 pole(x,-1.35,5.717,.02,.162,white)
for i in [-1,1]:
 box(i*7.24,-2.298,2.01,.24,.16,.26,'AB8A4E')
box(-5.26,-2.7,0,.42,.32,1.18,'AF9355')
box(-5.26,-2.7,1.16,.54,.4,.26,deep)
for j in range(11):
 x=-4.56-.18*j
 box(x,2,.1,.126,.13,1.68,'AD8A51')
box(-5.45,2,1.81,1.93,.13,.105,'BE9755')
# Building south elevation with blue spandrels seen behind the gate
for x in np.arange(-20.59,20.1,3.305):
 box(x,13.26,0,.45,.47,19.75,cream)
 if x<-17 or x>17:continue
 pole(x+1.3,13,3.32,.54,.34,pale)
for z in [1.2,5.32,9.44,13.56,17.68]:
 box(0,13.28,z-.71,41,.41,.39,'526D89')
place()
flush('老校门 · 柱间花槽、檐灯与门内蓝色饰带')
# Foreground hedge made from small leaves strictly behind the track-concentric blue fence (center (38,0), r=49.85..50.78)
rng=random.Random(955)
for i in range(7200):
 t=rng.random()*1.56
 d=rng.uniform(49.85,50.78)
 x=38+d*cos(t);y=d*sin(t);z=roadlevel(y)+rng.uniform(.35,.96)+.10*sin(t*29)
 w=rng.uniform(.025,.079);a=rng.uniform(0,6.28);u=w*cos(a);v=w*sin(a)
 add([(x-u,y-v,z),(x+.61*v,y-.61*u,z+w*.38),(x+u,y+v,z+w*.62),(x-.61*v,y+.61*u,z)],[(0,1,2),(2,3,0)],rng.choice(['3C6121','648939','406026','7F9E41','496E28']))
# Rich fallen leaves across the east tree-lined curve, pond promenade, north terrace, and west track curve
leaf_pal=['8D5F33','B87D32','CFA03E','A6682B','7A5631','DCAC4A','9F7A38','C28A38']
def scatter_leaf(x,y,z,lo=.065,hi=.165):
 w=rng.uniform(lo,hi);ang=rng.uniform(0,6.28);u=w*cos(ang);v=w*sin(ang)
 tilt=rng.uniform(.008,.025)
 add([(x-u,y-v,z),(x+.54*v,y-.54*u,z+tilt),(x+u,y+v,z+.006),(x-.54*v,y+.54*u,z+.002)],[(0,1,2),(0,2,3)],rng.choice(leaf_pal))

# 1. Curved east tree-lined road (concentric around (38,0), inner gutter r=51.1, asphalt lane 51.1..58.4, open plaza 58.6..64.0)
for i in range(2300):
 a=rng.uniform(.02,1.55)
 mode=rng.random()
 if mode<.46:
  d=51.12+rng.uniform(0,1)**2.1*2.5
 elif mode<.78:
  d=51.20+rng.uniform(0,1)*7.1
 else:
  a=rng.uniform(.42,1.52)
  d=58.65+rng.uniform(0,1)**1.4*5.8
 x=38+cos(a)*d;y=sin(a)*d
 z=(roadlevel(y)+.074) if d<58.52 else 1.524
 scatter_leaf(x,y,z)
# 2. Straight ascending tree-lined road section & Y-fork apron (y = -4..19, x = 89.1..101.5)
for i in range(950):
 y=rng.uniform(-4.0,19.0)
 x=(89.15+rng.uniform(0,1)**2.0*2.6) if rng.random()<.54 else (89.25+rng.uniform(0,1)*8.2)
 scatter_leaf(x,y,roadlevel(y)+.074)
# 3. Pond-side tiled plaza & around benches / 玉石留止 walk (avoiding water interior)
for i in range(420):
 mode=rng.random()
 if mode<.45:
  x=rng.uniform(106.5,112.4);y=rng.uniform(32.5,64.0)
 elif mode<.75:
  x=rng.uniform(82.0,105.0);y=rng.uniform(61.8,65.5)
 else:
  x=rng.uniform(96.5,111.5);y=rng.uniform(28.0,34.0)
 scatter_leaf(x,y,1.524,.06,.145)
# 4. North terrace & parking apron under shade trees (x = -38..56, y = 48.3..58, clear of the wide north stairs y=44.2..48.0!)
for i in range(520):
 x=rng.uniform(-38.0,56.0);y=rng.uniform(48.3,58.0)
 scatter_leaf(x,y,1.528,.06,.145)
# 5. West track curve shaded outer walkway (arc around (-44, 0), r = 46..50.5)
for i in range(380):
 a=radians(rng.uniform(135,242));r=rng.uniform(45.8,50.2)
 scatter_leaf(-44+r*cos(a),r*sin(a),.055,.065,.15)
# 6. Delicate fallen pink crabapple (海棠) petals scattered around the blooming crabapple tree at (88.8, 48.8)
petal_pal=['F5AFC2','FCD5DA','E9809A','FFF1EA','F39BB3']
for i in range(420):
 r=0.40+rng.uniform(0,1)**1.35*3.4
 a=rng.uniform(0,6.28)
 x=88.8+r*cos(a);y=48.8+r*sin(a)
 z=1.527
 w=rng.uniform(.028,.068);ang=rng.uniform(0,6.28);u=w*cos(ang);v=w*sin(ang)
 add([(x-u,y-v,z),(x+.6*v,y-.6*u,z+.008),(x+u,y+v,z+.003),(x-.6*v,y+.6*u,z)],[(0,1,2),(0,2,3)],rng.choice(petal_pal))
# Road painted split arrow centered cleanly on the track-concentric NE curve (a=36 deg, r=54.75)
place(38+54.75*cos(radians(36)),54.75*sin(radians(36)),1.572,36)
stripe([(-.13,-2),(.13,-2),(.13,.38),(.52,.38),(0,2),(-.52,.38),(-.13,.38)],0,'E5DCBC')
stripe([(0,-1.27),(1.12,-.2),(1.12,-.7),(2,.23),(.8,.47),(.96,.1),(0,-.87)],.003,'E5DCBC')
place()
flush('东庭 · 分向箭头、绿篱叶片、地面落叶与落花')
