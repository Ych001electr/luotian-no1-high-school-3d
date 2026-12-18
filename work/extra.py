G='06 ｜ 林荫道与水庭'
place()
for x in [-37,-27,1,14,29]:
 lamp(x,-73.55,-2.4)
for side,x0,x1 in [(-1,-23,-52),(1,0,38)]:
 for t in np.linspace(0,1,6):
  x=x0+(x1-x0)*t
  z=-2.39+abs(x-(-19.5 if side<0 else -4.5))/(39.0 if side<0 else 50.0)*1.19
  box(x,-82.55,-2.42,4.6,1.15,z+2.74,cream)
  for j in range(5):patch(x-1.85+j*.92,-82.55,z+.52,.62,.58,.48,'52763D',7)
box(-8,-71.32,-2.32,15,.27,.92,'6D8999')
for z in [1.35,2.95,4.6]:
 box(-8,-71.47,z,23,.55,.18,'62809C')
flush('校门内 · 路灯与南楼基座饰条')
# Campus street furniture
def car(x,y,z,c,a):
 place(x,y,z,a)
 box(0,0,.25,1.78,4.3,.72,c)
 box(0,.12,.97,1.66,2.6,.48,'394E55')
 box(0,.13,1.45,1.59,2.42,.1,c)
 for m in [-1,1]:
  for n in [-1,1]:
   rod((m*.81,1.38*n,.33),(m*.95,1.38*n,.33),.34,'354143',12)
   rod((m*.94,1.38*n,.33),(m*.96,1.38*n,.33),.2,metal,10)
   box(m*.61,n*2.16,.68,.44,.05,.18,white if n<0 else 'B73626')
   box(m*.826,.12+n*1.24,.89,.094,.094,.59,c)
 box(0,-2.167,.46,.56,.035,.19,blue)
 place()
for x in [-27.61,-24.75,10.05,15.85,18.75]:car(x,56.75,1.54,random.choice([white,deep,stone]),0)
for x in [-49.5,-40.5,9.5,12.5,21.5,30.5]:car(x,-54.5,.03,random.choice([white,deep,stone]),180)
flush('停车平台 · 比例参照车辆')
for i in range(18):
 x=random.uniform(-79,-35);y=random.uniform(64,116)
 if y<100:continue
 tree(x,y,4.4 if x>-69 else 1.5,random.uniform(7,13),False)
for x in [55,62,81]:
 tree(x,-64,0 if x>=54 else -1.5,random.uniform(7,11),False)
for i in range(12):
 tree(119+i*3.7,random.uniform(15,21),0,random.uniform(6,9),False)
for i in range(12):tree(157,-30+i*6,0 if i<10 else 1.5,random.uniform(5,9),False)
flush('外围绿化与东院种植带 · 示意')
G='08 ｜ 东侧体量与红色细部'
# Per street photo media_1797519783256 & aerial media_1797516413623:
# Sleek 2-story white building lining the east side of the main road just south of the light-gray ramp,
# featuring a white paneled west canopy/awning facing the road and bold bright-red sloped north gable fin!
place(106.5,-1.5,0,74)
box(0,0,-.04,30,8.2,8.4,tile)
roof(30,8.2,8.4)
# Continuous upper 2nd-floor window band with crisp white vertical mullions (facing west toward road & east)
for s in [-1,1]:
 box(0,s*4.14,5.45,26.5,.10,2.35,'3B5460')
 for u in np.arange(-12.5,13.0,1.2):box(u,s*4.21,5.45,.11,.14,2.40,white)
 box(0,s*4.22,5.30,27.5,.24,.18,white)
 box(0,s*4.22,7.80,27.5,.24,.22,white)
 # Ground floor recessed openings & pilasters
 for u in np.arange(-11.5,12.5,4.0):box(u,s*4.15,.0,.45,.32,4.45,white)
 box(0,s*4.12,.4,25.5,.10,3.5,'4A5F69')
# Iconic white paneled overhanging canopy along the west side (local +Y, facing main east road per street photo)
box(0,4.85,4.35,28.4,1.65,1.02,'E7E6DF')
for u in np.arange(-13.5,14.0,1.15):box(u,5.69,4.36,.03,.03,1.00,'B8B9B2')
box(0,5.68,4.34,28.5,.08,.10,white)
# Subtle teal utility cabinet beneath the north corner of the canopy (per street photo right edge)
box(12.0,4.78,1.25,2.2,1.15,2.25,'298B7C')
box(12.0,5.37,1.25,.05,.04,2.20,'1D6358')
# Iconic bold bright-red sloped fin/gable wrapping the north end (matching aerial photo)
box(15.1,0,0,.55,8.6,8.8,'C62928')
slab([(14.6,-4.3),(15.6,-4.3),(15.6,4.3),(14.6,4.3)],8.8,1.2,'CC2C2A')
add([(14.6,-4.3,10.0),(15.6,-4.3,10.0),(15.6,4.3,12.8),(14.6,4.3,12.8),(14.6,4.3,10.0),(15.6,4.3,10.0)],
 [(0,1,2,3),(0,3,4),(1,5,2),(3,2,5,4)],'CC2C2A')
# Red side accent band wrapping cleanly onto north corners (keeping west facade around white canopy crisp white per street photo!)
for s in [-1,1]:
 box(14.55,s*4.26,0,1.1,.28,10.0,'C62928')
 box(0,s*4.26,7.95,30.2,.24,.55,'C62928')
box(-15.1,0,0,.45,8.4,8.6,'B82726')
place()
flush('东侧配楼 · 二层红白建筑与北端红色斜坡山墙','对照街拍与航拍：位于东主路东侧、浅灰二层斜坡南端，西侧带白色挑檐雨篷，北端配鲜红斜坡立面。')
wing('东南沿街楼',72,-73,-2.4,178,27,10,5,8)
place()
box(71,-71,-2.41,28,6,2.41,stone)
flush('东南连接带','位置参考卫星图，归属待核')


