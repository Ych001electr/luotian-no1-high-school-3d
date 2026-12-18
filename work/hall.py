G='12 ｜ 报告厅及西侧连廊'
place()
# upper forecourt at inner edge of the service road
front=[(-73+34*t,44+11*t+1.5*sin(pi*t)) for t in np.linspace(0,1,19)]
front=[(x,y-4.2*sin(pi*(x+73)/34)-1.6*(x+73)/34) for x,y in front]
apron=front+[(-37,57),(-37,73),(-47,79),(-77,70)]
slab(apron,-.03,6.12,cream)
slab(apron,6.09,.04,'AAA8A0')
for a,b in zip(front,front[1:]):
 x,y=a;u,v=b
 angle=math.degrees(atan2(v-y,u-x))
 for z,h,d,c in [(2.53,1.99,.16,'AFA699'),(2.45,.1,.2,stone),(4.51,.11,.2,white),(5.97,.15,.26,white)]:
  box((x+u)/2,(y+v)/2,z,hypot(u-x,v-y)+.03,d,h,c,angle)
 for j in range(6):
  for k in range(3):
   box(x+(u-x)*(k+.5)/3,y+(v-y)*(k+.5)/3,2.56+.32*j,.57,.18,.298,random.choice(['BBB6AC','ACA99C','C6BFB0','999889']),angle)
 rail((x,y,6.12),(u,v,6.12))
for x,y in [front[0],front[-1]]:box(x,y,.03,.56,.51,6.52,'A01E32')
flush('报告厅 · 上层弧形挡墙及镶石平台')
place(0,6.12,0)
for i in range(14):
 for k in (0,1):
  x=(-36.12+.3186*i if k==0 else -32-.36*i)
  z=1.52+2.30*(k+(i+1)/14)
  box(x,55.94+k*2.74,z-.39,.37,2.73,.39,stone)
  box(x,55.94+k*2.74,z-.045,.369,2.74,.045,cream)
for k in (0,1):
 for j in (-1,1):
  y=55.94+2.74*k+j*1.31
  rail((-35.13,y,2.33) if k==0 and j<0 else (-36.88,y,1.58+k*4.54),(-31.82,y,3.82))
box(-37.02,58.68,5.77,.45,2.7,.35,stone)
box(-30.71,57.31,3.46,2.25,5.48,.36,stone)
for x in [-31.4,-29.99]:
 for y in [55.05,59.57]:pole(x,y,1.5,1.97,.138,cream)
for a,b in [((-31.82,54.6),(-29.61,54.6)),((-29.61,54.6),(-29.61,60.03)),((-29.61,60.03),(-31.82,60.03))]:rail((*a,3.82),(*b,3.82))
place()
flush('报告厅 · 外折梯及平台')
place(-58.36,60.75,6.13,10)
box(-1,0,0,30,13.4,10.25,tile)
box(-1,0,0,30.24,13.61,.44,'ADB2AF')
for i in range(6):
 x=-11.6+i*4.3
 window(x,-6.74,5.95,2.79,1.84)
 for k in (-1,0,1):box(x+k*1.08,-6.793,8.09,1.04,.10,.88,'527365')
 for z in [5.09,7.97]:box(x,-6.823,z,3.77,.29,.16,pale)
 if i>=3:window(x,-6.74,1.78,2.71,1.96,ac=i==4)
 window(x,6.72,5.85,3,2,1)
 window(x,6.72,1.3,3,2,1)
box(-7.2,-6.84,.1,12.3,.22,4.64,'383F41')
for i in range(10):box(-12.7+1.21*i,-6.973,.19,.063,.065,2.45,metal)
for x in [-10,-5.6]:pole(x,-7.42,.02,4.83,.39,'98453D',24)
for z,w in [(.03,12.9),(.15,12.56)]:box(-7,-7.4,z,w,1.94,.13,'A36E5B')
box(-7.11,-7.37,2.72,12.74,1.94,.37,cream)
label('报  告  厅',-7.2,-8.372,2.927,2.88,.34,'432E1B',0,True)
box(-1,-6.79,9.1,30,.22,1.95,white)
for i,words in enumerate(['富强 民主    自由 平等    爱国 敬业','文明 和谐    公正 法治    诚信 友善']):
 label(words,-.68,-6.946,10.55-.94*i,22.8,.82,'A12A37')
# Open square tower and green vertical light
box(-15.55,-5.22,0,3.16,3.84,11.36,white)
box(-15.55,-7.16,.37,1.54,.083,7.06,'436260')
for x in [-16.89,-14.2]:
 for y in [-7,-3.49]:box(x,y,11.36,.42,.44,2.2,tile)
for z in [11.24,13.49]:box(-15.54,-5.23,z,3.4,4.14,.24,white)
box(-.8,0,10.88,30.83,14.21,.33,white)
def hip(x,y):
 return 11.24+max(0,min(7.2-abs(y),15.6-abs(x+.8)))*.225
V=[(-16.4,-7.2,11.24),(14.8,-7.2,11.24),(14.8,7.2,11.24),(-16.4,7.2,11.24),(-9.2,0,12.86),(7.6,0,12.86)]
add(V,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],'41749B')
for a,b in [(0,4),(1,5),(2,5),(3,4),(4,5)]:rod(V[a],V[b],.098,'375F81')
for x in np.arange(-16.2,14.8,.46):
 path([(x,y,hip(x,y)) for y in [-7.2,-min(x+16.4,14.8-x),0,min(x+16.4,14.8-x),7.2] if abs(y)<=7.2],.031,'5991AD')
flush('报告厅 · 蓝瓦四坡顶、塔楼、门厅与标语','航拍 01:56 及 02:36')
# Deep entrance loggia with two unequal round screened balconies
box(15.44,-3.91,0,2.89,5.48,3.66,tile)
window(15.45,-6.69,1.42,2.18,1.55)
box(15.61,6.44,0,3.24,5.01,3.93,tile)
for y in (4.81,6.48):
 box(17.269,y,.62,.09,1.15,1.88,glass)
 for dy in [-.59,0,.59]:box(17.34,y+dy,.59,.064,.071,1.98,white)
 box(17.34,y,1.99,.075,1.2,.073,white)
def curvedScreen(x,y,r,a,b,base,top):
 pts=arc(x,y,r,a,b,48)
 slab([(x,y)]+pts,base-.34,.372,white)
 slab([(x,y)]+pts,top-.16,.21,white)
 slab([(x,y)]+arc(x,y,r-.18,a,b,48),top+.06,.06,'596361')
 for z,h,c in [(base-.26,.76,white),(base+.5,.21,'AFB8BD'),(base+.71,.46,tile),(top-.29,.58,tile)]:
  slab(pts+arc(x,y,r-.19,b,a,48),z,h,c)
 for u,v in arc(x,y,r-.108,a,b,int(.35*r*(b-a)/2.5)):pole(u,v,base+1.13,top-base-1.38,.021,'7A7B73',6)
 for z in [base+1.15,base+2.25,top-.3]:path([(u,v,z) for u,v in arc(x,y,r-.097,a,b,48)],.035,'6D726D')
curvedScreen(14.62,-4.65,2.89,-106,0,3.92,7.63)
curvedScreen(16.34,7.16,2.23,-90,90,3.88,7.61)
box(15.14,6.54,3.83,2.65,5.68,3.85,tile)
box(15.44,-5.63,4.24,2.92,1.46,3.23,'505254')
# Recessed entrance and wide steps
box(15.84,.36,0,3.68,8.88,.62,'B58D72')
for i in range(4):
 box(19.08-.41*i,.33,0,.416,8.45,.155*(i+1),'B77962')
 box(19.24-.41*i,.33,.155*(i+1),.083,8.46,.012,'F1BD96')
for y in [-3.96,.28,4.64]:box(17.37,y,.55,.47,.47,3.64,white)
for y in [-2.18,1.91]:
 box(14.11,y,.56,.21,3.28,2.61,deep)
 for i in range(5):box(14.26,y-1.46+.73*i,.62,.052,.053,2.49,metal)
 box(14.28,y,2.94,.066,3.07,.087,metal)
for y in [-4.04,4.53]:
 box(16.16,y,4.18,3.46,.55,3.69,white)
box(15.99,.21,3.99,3.98,9.55,.42,white)
box(15.95,.21,7.38,4.06,9.57,.45,tile)
box(15.95,.21,7.83,3.92,9.36,.059,'727575')
box(17.9,.19,3.58,.21,9.72,1.4,'B13834')
for z in [3.55,4.968]:box(17.99,.19,z,.12,9.78,.052,'E8C594')
label('一校两院士　双星耀荆楚',18.033,.19,4.28,9.08,.79,gold,90)
for y in np.arange(-4.64,5,.105):box(17.83,y,4.97,.054,.027,2.42,'696D69')
for z in [5.09,6.18,7.31]:box(17.86,.17,z,.065,9.55,.061,metal)
for i in range(4):box(15.89,-4.5+i*3.06,4.42,.34,.31,3.14,cream)
# Upper overhang bends upward towards the outside edge, aligned with south parapet per aerial photos
for y in [-3.4,2.82]:box(16.47,y,7.88,.39,.49,3.05,white)
for j in range(20):
 t=j/20;u=(j+1)/20
 p=[(13.82+5.09*f,y,10.56+.78*f**3+z) for z in [0,.36] for f,y in [(t,-5.1),(u,-5.1),(u,3.81),(t,3.81)]]
 add(p,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],tile)
 if j==19:box(18.91,-.645,11.32,.09,8.91,.39,white)
for y in np.arange(-5.0,3.81,.19):
 path([(13.82+5.09*t,y,10.55+.78*t**3) for t in np.linspace(0,1,9)],.019,stone)
for y in [-3.12,3.25]:
 pole(16.5,y,.63,.52,.54,'866142')
 for k in range(16):
  a=2*pi*k/16
  patch(16.5+.46*cos(a),y+.46*sin(a),1.53,.41,.42,.67,'4A6C31',8)
for y in [-5.32,4.74]:
 pole(18.21,y,.02,.44,.48,'82604B')
 for k in range(7):
  a=2*pi*k/7
  patch(18.21+.28*cos(a),y+.28*sin(a),.96,.48,.48,.52,random.choice(['47672E','527834','3D5E29']),8)
 patch(18.21,y,1.26,.54,.54,.44,'567B37',9)
# Light grey rails and tile detailing
for z in [.92,1.06,3.84,4.96,7.99]:
 for u,w in [(-13.42,1.06),(5.82,14.17)]:box(u,-6.714,z,w,.021,.029,'B3B6B1')
for u in [-13.53,-9.41,-5.12,-.78,3.47,7.75,12.09]:
 box(u,-6.716,5.01,.029,.025,3.9,'B3B6B1')
for x in [-11.6+i*4.3 for i in range(6)]:
 for k in [-1,1]:box(x+k*1.4,-6.845,5.92,.093,.147,1.92,white)
 for k in [-1,0,1]:box(x+k*1.1,-6.866,8.12,1.012,.085,.79,'43604B')
 box(x,-6.86,5.24,2.39,.063,.32,'A5ACAC')
for x in [-15.85,-15.25]:box(x,-7.27,.41,.056,.073,7.02,'677C77')
for z in [2.65,4.98]:box(-15.55,-7.27,z,1.55,.073,.073,metal)
place()
flush('报告厅 · 内凹东门、不等径弧廊和上挑屋檐','补充侧面实拍、航拍 02:36–02:38。')
# Subtle stone bas-relief panels facing Yifu, stopping cleanly before the switchback stairs
box(-36.96,59.7,2.84,.12,5.6,1.88,'ABA59B')
for j in range(5):
 y=57.46+j*1.12
 box(-36.89,y,2.94,.06,.98,1.62,'B6B0A6')
 box(-36.85,y,3.22,.05,.62,.76,'9E988E')
 box(-36.85,y,2.98,.04,.78,.14,'C2BCB2')
 box(-36.85,y,4.34,.04,.78,.12,'C2BCB2')
for y0,y1 in [(57,63.33),(66.26,70.62)]:rail((-36.98,y0,6.13),(-36.98,y1,6.13))
for j in range(9):
 y=64.5+j*1.43
 box(-26.76,y,1.5,.16,1.45,1.57,'693A2E')
 box(-26.64,y,1.87,.09,1.29,.97,'DED9CC')
 box(-26.71,y,3.12,.6,1.46,.14,shadow)
flush('报告厅 · 东侧挡墙浮雕带与展板')

