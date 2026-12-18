place()
G='16 ｜ 水庭东岸及二层平台'
# Granite/plaster retaining wall facing west along the pond east edge (south segment stops cleanly at y=37.8 beside ramp top-left)
for yc,L in [(39.8,4.0),(60.35,19.1)]:
 box(113.26,yc,1.49,.62,L,3.26,'DEDCCF')
 box(113.26,yc,4.75,.72,L,.14,white)
 for h in [1.59,2.04,4.53]:box(112.93,yc,h,.08,L,.062,stone)
# Reddish-brown coping trim and overhanging greenery on north white retaining wall (per IMG_20240626_153444)
box(113.26,60.35,4.89,.76,19.1,.13,'9A4338')
for y in np.arange(51.8,68.2,.85):
 patch(113.15,y,5.28,.72,.68,.55,random.choice(['4E7432','5C8338','3F6229','6C8F40']),7)
# North lower flowerbed along retaining wall base
box(112.31,58.65,1.49,1.18,12.5,.31,'969A88')
for y in np.arange(52.7,64.6,.56):
 patch(112.29,y,2.12,.52,.58,.49,random.choice(['587234','65903D','70933D','4B6C2F']),8)
# South compact rectangular planter box with 2 trimmed shrubs (y=38.0..41.4, clear of both 玉石留止 & NNE ramp)
box(112.18,39.7,1.495,1.42,3.4,.68,'DFDDD2')
box(112.18,39.7,2.175,1.50,3.52,.075,white)
box(112.18,39.7,2.14,1.18,3.08,.06,'5E4D3E')
for i in range(2):
 y=38.85+i*1.7
 for k in range(5):
  a=k*1.2566
  patch(112.18+.16*cos(a),y+.18*sin(a),2.54,.44,.46,.42,random.choice(['456A2E','527936','60853D']),7)
 patch(112.18,y,2.76,.49,.51,.36,'5A8038',8)
# 玉石留止 recessed stone-tiled inscription wall (fully unobstructed)
box(113.16,46.49,1.5,.93,8.43,3.71,'B1A893')
for i in range(20):
 for j in range(8):
  box(112.68,42.52+i*.418,1.62+j*.424,.095,.411,.416,random.choice(['958E83','A0998C','9B9688','948D81','A19A8C']))
for y in [42.18,50.78]:
 box(113.07,y,1.5,1.27,.31,3.79,cream)
 for h in [1.54,5.14]:box(113.07,y,h,1.36,.4,.19,stone)
for h,w,c in [(1.51,1.18,'74716A'),(1.8,1.23,stone),(5.07,1.24,cream),(5.24,1.38,'706F68')]:
 box(113.06,46.49,h,w,8.85,.171,c)
# Traditional Chinese calligraphy (华文隶书) for 玉石留止
for i,ch in enumerate('玉石留止'):
 y=49.34-1.90*i
 label(ch,112.592,y,3.55,1.34,1.36,'5E3D1C',-90,2)
 label(ch,112.545,y+.012,3.584,1.33,1.34,'E5B567',-90,2)
# Wooden bridge landing deck & 3 short wooden bollards per side (per IMG_20240626_153444)
for i in range(23):
 box(107.94+i*.2,46.31,1.527,.19,3.31,.207,random.choice(['926549','805C47','704B37','805844']))
for x in [109.1,110.2,111.3]:
 for side in [-1,1]:
  box(x,46.31+side*1.52,1.72,.16,.16,.46,'805844')
for y in [56.11,61.22]:
 bx=109.4
 for x in [bx,bx+.59]:
  for dy in [-1,1]:box(x,y+dy,1.51,.131,.18,.45,deep)
 for x in np.arange(bx-.08,bx+.68,.139):box(x,y,1.94,.12,2.7,.071,'926549')
 for k in range(3):box(bx+.73,y,2.19+.141*k,.08,2.7,.12,'926549')
 for dy in [-1,1]:box(bx+.68,y+dy,1.96,.09,.09,.641,deep)
flush('科技楼水庭 · 玉石留止题墙、桥头和石座','手机 IMG_20240626_153444，繁体隶书“玉石留止”与木栈道收口，南侧长条花坛退让题墙无穿模。')

# Second-level platform (二层平台): south mouth aligns flush with the straight NNE light-gray concrete ramp (top at (114.29,38.35)-(118.71,35.25))
plaza=[(113.55,38.35),(114.29,38.35),(118.71,35.25),(132.5,35.2),(140.5,47.5),(133.5,64.0),(121.0,68.8),(113.55,68.8)]
slab(plaza,1.48,3.27,'AEAEA5')
slab(plaza,4.749,.02,'B7B8AF')
# Paving joint grid inside central open plaza
for x in np.arange(114.6,133.0,1.5):box(x,50.5,4.77,.017,24.0,.003,'A0A19A')
for y in np.arange(38.5,62.5,1.5):box(123.5,y,4.77,18.0,.018,.003,'A0A19A')
# Perimeter guardrails stop cleanly at the 2 stone spheres flanking the ramp mouth — zero crossing!
for a,b in [((113.75,38.4),(113.75,68.6)),((118.9,35.25),(132.4,35.2)),((132.4,35.2),(140.2,47.2))]:
 rail((*a,4.77),(*b,4.77))
# Parallel inner shrub strip neatly tucked along west parapet north of ramp mouth
box(115.2,46.5,4.768,1.30,7.2,.42,'DFDDD2')
box(115.2,46.5,5.188,1.36,7.3,.06,white)
for y in np.arange(43.4,49.8,1.4):
 patch(115.2,y,5.56,.56,.60,.46,random.choice(['496E2F','587E36','3F622A']),7)
# Prominent central square planter bed
box(123.6,49.8,4.768,3.4,3.4,.36,cream)
box(123.6,49.8,5.128,3.5,3.5,.07,white)
box(123.6,49.8,5.08,3.05,3.05,.06,'5E4D3E')
for dx,dy in [(-.9,-.9),(.9,-.9),(.9,.9),(-.9,.9)]:
 patch(123.6+dx,49.8+dy,5.38,.55,.55,.38,random.choice(['4D7431','5B8138','3F652B']),7)
# Trees & iconic twin-globe plaza lamps
for x,y in [(117.5,58.5),(133.0,44.5)]:
 box(x,y,4.767,2.3,2.3,.16,cream)
 box(x,y,4.926,2.05,2.05,.016,'635040')
 tree(x,y,4.94,5.4,True)
for x,y in [(115.2,54.5),(120.5,43.0),(129.6,39.2),(118.4,63.5)]:
 pole(x,y,4.77,4.25,.082,deep)
 for u in [-.42,.42]:
  rod((x,y,8.65),(x+u,y,9.02),.042,deep)
  patch(x+u,y,9.12,.18,.18,.22,'FFF0D6',8)

# Photo-accurate light-gray paved concrete ramp going STRAIGHT NNE from the Y-fork (103.0, 17.5, z=1.50)
# directly up to the 2nd-level platform (116.5, 36.8, z=4.76), per street photo media_1797519783256!
place(103.0,17.5,0,-34.97)
# Split into 2 seamless walkable concrete segments (each dz=1.63m < 4.5m navmesh limit)
ramp(0,-.6,11.8,5.4,1.51,3.14,'D7D6CE',1.35)
ramp(0,11.8,24.1,5.4,3.14,4.77,'D7D6CE',1.35)
# Subtle horizontal concrete paving joints (NO dark asphalt, NO white lane dashes, NO pipe rails!)
for v in np.arange(0.6,23.2,1.35):
 zv=1.51+(v/23.55)*(4.77-1.51)
 box(0,v,zv+.005,5.32,.035,.006,'B6B5AC')
# Right (east) sloped plastered retaining wall rising cleanly past the 2-story building's north end
ramp(2.88,.2,11.8,.36,2.10,3.82,'D0CFC7',1.40)
ramp(2.88,11.8,23.6,.36,3.82,5.38,'D0CFC7',1.40)
ramp(2.88,.2,23.6,.42,2.14,5.42,white,2.06)
# Left (west) low granite curb bordering the lush green shrub bank
ramp(-2.82,0.0,11.8,.24,1.68,3.31,'C4C3BC',1.42)
ramp(-2.82,11.8,23.6,.24,3.31,4.93,'C4C3BC',1.42)
# Two iconic granite stone spheres flanking the TOP mouth of the light-gray ramp (per street photo!)
for sx in [-2.52,2.52]:
 pole(sx,23.85,4.77,.12,.30,stone)
 for j in range(10):
  f=pi*(j/10-.5);g=f+pi*.1
  rod((sx,23.85,5.19+.33*sin(f)),(sx,23.85,5.19+.33*sin(g)),max(.001,.33*cos(f)),'B5B4AC',16,max(.001,.33*cos(g)))
# Helper for crisp organic leafy shrubs (replaces faceted low-poly balls in foreground!)
rng_sh=random.Random(8841)
def leaf_shrub(cx,cy,cz,rx,ry,rz,pal,cnt=56):
 patch(cx,cy,cz,rx*.68,ry*.68,rz*.64,pal[0],7)
 for k in range(cnt):
  a=k*2.39996323
  t=rng_sh.uniform(-.75,1.0);u=cos(a)*sqrt(max(0.,1-t*t));v=sin(a)*sqrt(max(0.,1-t*t))
  d=rng_sh.uniform(.64,1.06)
  x=cx+rx*d*u;y=cy+ry*d*v;z=cz+rz*t*d
  w=rng_sh.uniform(.075,.145)
  ang=a+rng_sh.uniform(-.8,.8);dx=cos(ang)*w;dy=sin(ang)*w;dz=rng_sh.uniform(-.6,.7)*w
  col=pal[max(0,min(len(pal)-1,int((t+.75)/1.75*(len(pal)-.01))))]
  add([(x-dx*1.4,y-dy*1.4,z-dz),(x+.65*dy,y-.65*dx,z+w*.24),(x+1.3*dx,y+1.3*dy,z+dz),(x-.55*dy,y+.55*dx,z-w*.15)],[(0,1,2),(2,3,0)],col)
g_shrub=['335624','456E2C','578234','6C933E','81A448']
p_shrub=['411A24','522230','642D3C','773849','8B4558']
# Lush rising green shrub bank along the LEFT (west) side of the light-gray ramp (organic leafy foliage!)
for k in range(13):
 v=1.2+k*1.75
 zv=1.51+(v/23.55)*(4.77-1.51)
 # Sloped soil bank base
 box(-4.5,v,1.50,3.2,1.9,max(.25,(zv-1.50)*.72),'6B5A45')
 # Multi-layer leafy green shrub foliage cascading down the bank
 for du,dz,rx,rz in [(-.4,.28,.95,.72),(-1.45,-.05,1.02,.78),(-2.45,-.32,.92,.68)]:
  leaf_shrub(-3.2+du,v+rng_sh.uniform(-.25,.25),max(1.88,zv+dz),rx,.96,rz,g_shrub,46)
# Iconic round dark-purple/burgundy 红花檵木 bush right at the Y-fork bottom-left corner (per street photo!)
for du,dv,dz,rr in [(0,0,.52,.98),(-.36,.22,.46,.68),(.34,.18,.48,.66),(0,-.30,.44,.64),(0,.12,.82,.62)]:
 leaf_shrub(-3.65+du,-.35+dv,1.52+dz,rr,rr*.94,rr*.78,p_shrub,54)
# Classic multi-globe warm garden lamps rising out of the green shrub bank along the left of the ramp!
for v in [6.4,13.4,19.6]:
 zv=1.51+(v/23.55)*(4.77-1.51)
 lx=-4.1
 pole(lx,v,1.50,(zv-1.50)+3.05,.068,'283E3A')
 for gu,gv,gh in [(0,0,.38),(-.52,0,.18),(.52,0,.18),(0,-.42,.18)]:
  rod((lx,v,zv+2.85),(lx+gu,v+gv,zv+3.05+gh),.028,'283E3A',6)
  patch(lx+gu,v+gv,zv+3.18+gh,.17,.17,.19,'F7D97E',8)
# Low decorative cycad nestled in the shrub bank
palm(-5.1,8.8,1.72,.45)
place()
flush('水庭二层平台 · 东路及直行浅灰斜坡','对照街拍实景：由东主路分叉口直行东北偏北上二层平台的浅灰石板坡道，左侧配红花檵木圆球灌木、绿坡与多球庭院灯，坡顶两侧设石球，全程无穿模可通行。')

# Sweeping diagonal multi-tier white terraced flowerbeds along the NE/E hillside
place(135.8,57.2,4.75,-24)
for i in range(4):
 u0=-13.2+i*1.65; u1=11.5-i*.45
 w=u1-u0; uc=(u0+u1)/2
 y0=i*2.35; h=1.05*(i+1)
 box(uc,y0+1.18,-3.27,w-.014,2.35,3.27,'AAA99D')
 box(uc,y0+1.18,0,w,2.36,h,'E4E3DB')
 box(uc,y0,.0,w+.12,.22,h+.12,white)
 box(uc,y0,h+.08,w+.16,.34,.10,stone)
 box(uc,y0+1.25,h-.04,w-.35,2.05,.08,'69513D')
 for u in np.arange(u0+.6,u1-.5,.95):
  patch(u,y0+1.05,h+.38,.66,.74,.52,random.choice(['497031','5B8238','3D6129','6C8F40']),7)
  if (int(u*10)+i)%3==0:
   patch(u,y0+.55,h+.52,.22,.22,.18,random.choice(['D9687B','E8A0B0','F5CF6B','C74B58']),5)
 if i>=2:
  for u in np.arange(u0+1.8,u1-1.4,4.2):
   wx=135.8+u*cos(radians(-24))-(y0+1.4)*sin(radians(-24))
   wy=57.2+u*sin(radians(-24))+(y0+1.4)*cos(radians(-24))
   tree(wx,wy,4.75+h,random.uniform(5.5,8.8),False)
for j in range(14):
 y=-0.4+j*.38; z=.15*(j+1)
 box(-14.6,y,-3.27,2.2,.40,z+3.27,stone)
 box(-14.6,y-.14,z,2.2,.09,.012,cream)
for sx in [-15.65,-13.55]:
 rail((sx,-.5,.04),(sx,4.9,2.15))
box(-14.6,5.8,-3.27,2.4,1.9,5.39,'AEAEA5')
rail((-15.75,4.9,2.14),(-15.75,6.7,2.14))
rail((-15.75,6.7,2.14),(-13.45,6.7,2.14))
slab([(11.4,0.0),(22.0,-3.5),(24.0,13.5),(9.6,10.0)],-3.2,3.4,'6F8B50')
slab([(9.6,8.8),(24.0,12.5),(22.0,19.5),(-5.5,11.0)],-3.27,8.07,'627E47')
place()
for wx,wy,wz in [(146,52,5.0),(150,48,5.0),(152,56,7.5),(148,60,8.2),(144,64,8.6),(154,62,8.5),(156,52,5.0),(149,43,4.2)]:
 tree(wx,wy,wz,random.uniform(6.5,10.5),False)
flush('水庭二层平台 · 东北坡四级梯田花坛与侧梯','沿东北山坡呈斜向四级白色长条梯田花坛逐级抬升，退让科技楼与东院侧翼。')

# Flowering crabapple (盛开的海棠花) centered cleanly on the widened tiled promenade west of the semi-circular landing
G='17 ｜ 水边海棠'
place(88.8,48.8,1.50)
box(0,0,.01,.98,.98,.08,stone)
box(0,0,.085,.82,.82,.025,'5E4B39')
rng=random.Random(34220)
def leafBud(origin,tangent):
 p=Vector(origin);u=tangent.normalized()
 a=u.orthogonal().normalized()
 b=u.cross(a)
 for k in range(5):
  t=1.2566*k+rng.uniform(-.22,.22)
  d=cos(t)*a+sin(t)*b
  base=p+.042*d
  tip=p+.11*u+.135*d
  v=d.cross(u)*.033
  add([base,(base+tip)*.50+v,tip,(base+tip)*.50-v,(base+tip)*.50+.011*u],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],rng.choice(['5B7138','466231','778B43','6A833A']))
def blossom(origin,normal,r):
 p=Vector(origin);n=normal.normalized()
 a=n.orthogonal().normalized()
 b=n.cross(a)
 colors=rng.choice([('EB7F9A','FCD6DA'),('E56684','F9B8CE'),('D95377','FBA3B5'),('F5AEC2','FFF4EC')])
 for k in range(5):
  t=1.25664*k
  d=cos(t)*a+sin(t)*b;v=-sin(t)*a+cos(t)*b
  mid=p+r*(d*.56+n*.14)
  vs=[p,mid-v*.38*r+r*n*.12,mid+(.35*d-.30*v+.33*n)*r,mid+(.46*d+.32*n)*r,mid+(.35*d+.30*v+.33*n)*r,mid+v*.38*r+r*n*.12,mid]
  add(vs,[(0,1,6),(0,6,5)],colors[0]);add(vs[1:],[(0,1,5),(1,2,5),(2,3,5),(3,4,5)],colors[1])
 add([p+r*(n*.30+.24*(a*cos(k*1.047)+b*sin(k*1.047))) for k in range(6)],[tuple(range(6))],'EAB14D')
def sprayBough(p,v,r,depth):
 q=p+v
 rod(p,q,r,rng.choice(['674536','533732','734738']),7,r*.59)
 if depth:
  for j in range(3):
   t=rng.random()*6.28
   w=Vector((cos(t),sin(t),rng.uniform(-.25,.76)))
   sprayBough(p+v*rng.uniform(.56,.99),(.66*v.normalized()+w*.89).normalized()*v.length*rng.uniform(.56,.84),r*.54,depth-1)
 else:
  leafBud(q,v)
  for k in range(6):
   t=k*2.4+rng.random();n=Vector((cos(t),sin(t),rng.uniform(-.72,1.08)))
   base=p+v*(.28+k*.14);b=base+n*.054
   rod(base,b,.0052,'81533C',4)
   blossom(b,n,rng.uniform(.042,.076))
rod((0,0,.10),(.09,.04,.94),.13,'634131',12,.092)
rod((.09,.04,.94),(-.05,.03,1.74),.098,'624539',11,.062)
for i in range(13):
 t=2.39996*i;d=rng.uniform(.70,1.12) if i<9 else .40
 sprayBough(Vector((.08-.13*i/12,.03,.94+.072*i)),Vector((cos(t)*d,sin(t)*d,rng.uniform(.58,1.04) if i<9 else 1.28)),.054,3)
place()
flush('水池半圆岸边 · 盛花期海棠','定位在加宽后的池边铺装与半圆平台西侧之间，盛花期枝叶与五瓣海棠花簇独立建模。')

# 科技楼北楼 courtyard: raised 2nd-level terrace platform (east-shifted), west ascending ramp (斜),
# north-side greenery, square tree pit (□) with a monumental 6-story-tall hero tree, and south parking stalls!
G='18 ｜ 科技楼北院平台、巨树与车位'
# 1. Walkable 2nd-level platform + 2-segment west ascending ramp (aligned flush to 东院后楼 at angle -6 deg)
place(109,123,3.85,-6)
# Main raised flat platform (local x = -6.0..+28.0, y = -15.3..-7.5, height = +3.50 m -> world z = 7.35 m)
box(11.0,-11.4,0,34.0,7.8,3.50,'E0DED4')
box(11.0,-11.4,3.49,34.08,7.86,.03,'C8C7BF')
# Paving joint grid on the 2nd-level terrace deck
for x in np.arange(-5.0,27.5,2.0):box(x,-11.4,3.522,.02,7.6,.004,'ACAFA8')
for y in np.arange(-14.6,-8.0,1.8):box(11.0,y,3.522,33.6,.02,.004,'ACAFA8')
# Architectural horizontal shadow reveals & white coping along south retaining facade
for hz in [.9,1.8,2.7]:box(11.0,-15.34,hz,34.0,.06,.05,'B7B6AE')
box(11.0,-15.32,3.42,34.1,.24,.14,white)
# Guardrails along south edge of raised platform (leaves west ramp mouth completely open!)
rail((-6.0,-15.18,3.52),(27.8,-15.18,3.52),.96)
# Courtyard ground-level north planting strip along base of platform retaining wall (只有北侧有绿化)
box(11.0,-16.15,0,33.6,1.65,.44,'DFDDD4')
box(11.0,-16.15,.44,33.7,1.72,.06,white)
box(11.0,-16.15,.42,33.1,1.35,.06,'5A4A3A')
for x in np.arange(-4.8,27.0,1.25):
 leaf_shrub(x,-16.15,.84,.78,.68,.52,g_shrub,36)
 if int(abs(x)*2)%5==0:
  leaf_shrub(x,-16.28,1.02,.32,.28,.24,['C74B58','D9687B','EBA6B6','F3CF6E'],18)
# Tidy low planters on top of the platform south parapet (leaving >5.5m wide pedestrian deck)
for px in [1.5,10.5]:
 box(px,-14.35,3.52,5.6,1.15,.40,'DFDDD4')
 box(px,-14.35,3.92,5.7,1.22,.06,white)
 for dx in np.arange(-2.1,2.3,1.05):
  leaf_shrub(px+dx,-14.35,4.28,.56,.52,.42,g_shrub,28)
# Two courtyard deck lamps along the platform edge
for lx in [-3.5,14.5]:
 lamp(lx,-14.75,3.52,3.6)
# Square raised granite tree pit (□) on the east end of the platform (local x = +21.5, y = -11.4, z = 3.52)
box(21.5,-11.4,3.52,3.9,3.9,.56,'DAD8CE')
box(21.5,-11.4,4.08,4.02,4.02,.08,white)
box(21.5,-11.4,4.02,3.42,3.42,.08,'524132')
for a in np.linspace(0,2*pi,10,endpoint=False):
 patch(21.5+1.25*cos(a),-11.4+1.25*sin(a),4.30,.46,.46,.32,random.choice(['3E662B','4E7833','5F873B']),6)
place()

# West ascending ramp (斜) climbing eastward from local x=-23.0 (z=3.85) to local x=-6.0 (z=7.35)
# World origin of (local x=-23.0, local y=-11.4) in 东院后楼 frame: (84.94, 114.06), heading +X_local = angle -96 deg!
place(84.94,114.06,3.85,-96)
# Split into 2 seamless walkable segments (each dz=1.75 m < 4.5 m navmesh limit)
ramp(0,-.35,8.5,7.6,.01,1.76,'CFCFC7',-.06)
ramp(0,8.5,17.35,7.6,1.76,3.51,'CFCFC7',-.06)
# Subtle transverse anti-slip concrete grooves across the ramp
for v in np.arange(.8,16.8,1.15):
 zv=.01+(v/17.0)*3.50
 box(0,v,zv+.005,7.4,.035,.006,'AEAEA6')
# South outer sloped retaining cheek wall + guardrail along the ramp (local +X is south!)
ramp(3.82,0.0,8.5,.28,.16,1.91,'DFDDD4',-.05)
ramp(3.82,8.5,17.1,.28,1.91,3.66,'DFDDD4',-.05)
rail((3.82,.2,0.18),(3.82,17.0,3.66),.96)
# North low planting strip along the south foot of the ramp (继续北侧绿化)
for v in np.arange(1.2,16.5,1.45):
 box(4.65,v,0,1.35,1.4,.42,'DFDDD4')
 leaf_shrub(4.65,v,.78,.72,.74,.50,g_shrub,32)
place()
flush('东院 · 北楼二层平台与斜坡','对照用户示意图与卫星图：科技楼北楼楼下偏东侧二层平台(世界标高+7.35m)、西端上行斜坡、北侧花带与东端方形树池，全程可步行。')

# 2. Monumental 6-story-tall landmark tree (一颗楼那么高的树) standing in the east-end square tree pit (world (129.19, 109.41, 7.85))
# Reaches height ~20.5 m above the platform (world z ~ 28.0 m, level with 6th-floor roof parapet of 东院后楼!)
place(109,123,3.85,-6)
rng_g=random.Random(202406)
g_bark=['46362B','564234','3D2F26','624C3C']
g_leaf=['183E26','265531','366B38','4C7E3D','679144','85A550']
tx0,ty0,tz0=21.5,-11.4,4.04
# Sculpted monumental trunk with 7 height rings & flaring buttress roots (r=0.82 -> 0.46 at fork z=6.6m above pit)
g_rings=[]
g_zs=[-.15,.35,1.2,2.4,3.8,5.3,6.7]
g_rs=[.84,.68,.58,.52,.49,.47,.46]
for vi,(zz,rr0) in enumerate(zip(g_zs,g_rs)):
 ring=[]
 for j in range(20):
  a=2*pi*j/20
  flute=1.0+.09*cos(5*a+vi*.15)+.06*cos(8*a)+rng_g.uniform(-.03,.03)
  ring.append((tx0+.12*sin(vi*.5)+rr0*flute*cos(a),ty0-.10*sin(vi*.4)+rr0*flute*sin(a),tz0+zz))
 g_rings.append(ring)
for vi in range(len(g_rings)-1):
 for j in range(20):
  add([g_rings[vi][j-1],g_rings[vi][j],g_rings[vi+1][j],g_rings[vi+1][j-1]],[(0,1,2,3)],g_bark[(j*3+vi)%4])
for k in range(7):
 a=k*2*pi/7+rng_g.uniform(-.2,.2)
 rod((tx0+1.35*cos(a),ty0+1.35*sin(a),tz0-.02),(tx0+.34*cos(a),ty0+.34*sin(a),tz0+rng_g.uniform(.75,1.25)),.08,rng_g.choice(g_bark),7,.24)

def hero_spray(cx,cy,cz,rad,shade_base,cnt=135):
 for k in range(cnt):
  a=k*2.39996323
  t=rng_g.uniform(-1,1);u=cos(a)*sqrt(1-t*t);v=sin(a)*sqrt(1-t*t)
  d=rng_g.uniform(.22,1.06)*rad
  x=cx+d*u;y=cy+d*v;z=cz+t*d*.76
  w=rng_g.uniform(.14,.26)
  ang=a+rng_g.uniform(-.8,.8);dx=cos(ang)*w;dy=sin(ang)*w;dz=rng_g.uniform(-.95,.85)*w
  col=g_leaf[max(0,min(5,shade_base+int(t*1.6+rng_g.uniform(-.5,1.8))))]
  add([(x-dx*1.45,y-dy*1.45,z-dz),(x+.68*dy,y-.68*dx,z+w*.25),(x+1.32*dx,y+1.32*dy,z+dz),(x-.56*dy,y+.56*dx,z-w*.16)],[(0,1,2),(2,3,0)],col)

# Three-tier soaring crown rising to 20.4 m above platform (biased gently SW/W so zero boughs clip north or east walls!)
fork_p=Vector((tx0+.08,ty0-.08,tz0+6.4))
# Central ascending leader up to z=15.5 m above pit
mid_top=Vector((tx0-.25,ty0-.35,tz0+12.2))
apex_p=Vector((tx0-.35,ty0-.45,tz0+16.6))
rod(fork_p,mid_top,.38,g_bark[0],9,.24)
rod(mid_top,apex_p,.24,g_bark[1],8,.11)
# Tier 1 (lower spreading boughs, z=9..12.5m), Tier 2 (mid crown, z=12.5..16.5m), Tier 3 (upper crown, z=16..20.4m)
bough_specs=[
 # (origin, dx, dy, dz, r0, r1, spread_clusters)
 (fork_p,-5.4,-2.8,3.6,.24,.09,4),
 (fork_p,-5.6,-.6,4.8,.23,.09,4),
 (fork_p,-4.6,1.6,4.2,.22,.08,4),
 (fork_p,-1.8,-5.2,3.8,.23,.09,4),
 (fork_p,-4.0,-4.2,5.2,.21,.08,4),
 (fork_p,3.2,-4.0,4.0,.21,.08,4),
 (fork_p,3.8,1.2,4.6,.20,.08,3),
 (fork_p,-1.2,2.4,4.8,.19,.08,3),
 (mid_top,-5.2,-2.2,3.4,.19,.07,4),
 (mid_top,-3.6,-4.4,3.8,.18,.07,4),
 (mid_top,3.6,-2.8,3.6,.18,.07,4),
 (mid_top,3.2,2.0,4.0,.17,.07,3),
 (mid_top,-2.8,2.2,3.9,.17,.07,3),
 (apex_p,-3.2,-2.0,3.0,.12,.04,3),
 (apex_p,2.6,-2.2,2.8,.12,.04,3),
 (apex_p,-2.0,1.8,3.2,.11,.04,3),
 (apex_p,2.0,1.6,3.1,.11,.04,3),
 (apex_p,-.3,-.4,3.6,.11,.04,3),
]
for orig,dx,dy,dz,r0,r1,nc in bough_specs:
 end=orig+Vector((dx,dy,dz))
 end.y=min(end.y,-9.8); end.x=min(end.x,25.2)
 mid=orig.lerp(end,.48)+Vector((rng_g.uniform(-.45,.45),rng_g.uniform(-.45,.45),rng_g.uniform(.2,.6)))
 rod(orig,mid,r0,rng_g.choice(g_bark),7,(r0+r1)*.55)
 rod(mid,end,(r0+r1)*.55,rng_g.choice(g_bark),6,r1)
 shade=1 if end.z<tz0+12 else (2 if end.z<tz0+16.5 else 3)
 hero_spray(end.x,end.y,end.z,rng_g.uniform(1.85,2.40),shade,145)
 for c in range(nc):
  ca=c*2.4+rng_g.uniform(-.3,.3);cd=rng_g.uniform(1.1,2.2)
  sub=end+Vector((cd*cos(ca),cd*sin(ca),rng_g.uniform(-.3,1.25)))
  # Clamp north (y<=-9.6) and east (x<=25.2) so ZERO leaves ever pierce building walls
  sub.y=min(sub.y,-9.6); sub.x=min(sub.x,25.2)
  rod(mid.lerp(end,.65),sub,r1*.85,rng_g.choice(g_bark),5,.028)
  hero_spray(sub.x,sub.y,sub.z,rng_g.uniform(1.40,1.95),min(4,shade+rng_g.randint(0,1)),115)
place()
flush('东院 · 北楼平台六层高巨树','位于科技楼北楼二层平台东端树池，树高约20.5m（顶达世界标高28m，与北楼六层平齐），枝叶精细独立建模且退让楼墙无穿模。')

# 3. South side of 科技楼 courtyard: open parking lot with crisp white stalls & parked cars (南侧没有树木，南侧是停车位!)
place(106,78,3.85,-3)
# Asphalt parking strip right along north side of 东院前楼 (local y = +7.8..+13.4)
box(-3.5,10.6,.012,43.0,5.6,.016,'898D8F')
# 14 crisp white parking stall dividers & curb wheel stops
for i in range(15):
 sx=-24.0+i*2.85
 box(sx,10.6,.032,.09,5.0,.010,white)
box(-4.05,8.1,.032,40.0,.09,.010,white)
for i in range(14):
 sx=-22.575+i*2.85
 box(sx,8.55,.030,1.75,.14,.10,'3A3E40')
place()
# Park 6 realistic campus cars neatly inside the south stalls (4 clustered on west side per satellite photo!)
c_ang=radians(-3)
for idx,col in [(0,white),(1,'C9CDD0'),(2,white),(3,deep),(6,stone),(10,white)]:
 lx=-22.575+idx*2.85; ly=10.65
 wx=106+lx*cos(c_ang)-ly*sin(c_ang)
 wy=78+lx*sin(c_ang)+ly*cos(c_ang)
 car(wx,wy,3.88,col,-3)
flush('东院 · 科技楼南侧停车位与车辆','南侧移除原错误树排，对照卫星图改建为14个白色标线停车位及停放车辆。')

