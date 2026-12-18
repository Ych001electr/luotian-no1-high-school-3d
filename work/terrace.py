G='13 ｜ 行政楼前庭与科技楼'
place()
# asphalt spur and raised rear drive
box(72.88,110.98,1.49,9.35,42,2.36,'949593')
ramp(72.88,54,90,8.22,1.57,3.86,'4A5054',1.46)
def grade(y):return 1.57+(y-54)*2.29/36
for u in [-1,1]:
 for dx,w,h,c in [(3.8,.12,.018,'F2EDDE'),(4.29,.36,.156,stone)]:
  ramp(72.88+u*dx,54,90,w,1.57+h,3.86+h,c,1.51)
 for i in range(7):
  y=54.76+2.32*i;x=72.88+4.3*u
  pole(x,y,grade(y)+.15,.13,.31,'939391')
  for j in range(10):
   a=pi*j/10;b=pi*(j+1)/10
   rod((x,y,grade(y)+.61-.34*cos(a)),(x,y,grade(y)+.61-.34*cos(b)),.004+.34*sin(a),'B5B5B2',12,.004+.34*sin(b))
 for j in range(2):
  x=72.88+u*1.87;y=58+23*j
  a=[(-.105,-2),(.105,-2),(.105,.38),(.56,.38),(0,2),(-.56,.38),(-.105,.38)]
  add([(x+u*dx,y+u*dy,grade(y+u*dy)+.027) for dx,dy in a],[tuple(range(7))],white)
for y in np.arange(55,89,4):ramp(72.88,y,y+2,.104,grade(y)+.018,grade(y+2)+.018,cream,1.54)
for i in range(13):
 box(81,64.88+i*.402,1.5,5.02,.409,2.35*(i+1)/13,stone)
for x in [78.5,83.5]:rail((x,64.7,1.54),(x,70,3.9))
for i in range(14):
 y=64.15+.43*i
 box(103.21,y,1.49,8.68,.44,.01+2.35*(i+1)/14,'999A96')
 box(103.21,y-.182,1.5+2.35*(i+1)/14,8.69,.07,.021,pale)
for x in [98.96,107.45]:rail((x,64,1.54),(x,70,3.88))
for x,w in [(91.2,14.73),(110.4,5.21)]:
 box(x,70,1.5,w,.39,2.39,'878883')
 box(x,70,3.89,w,.53,.1,white)
 rail((x-w/2,69.94,3.99),(x+w/2,69.94,3.99))
 for j in np.arange(-w/2+.3,w/2-.3,.67):patch(x+j,69.16,2.11,.62,.61,.62,random.choice(['3F652C','637930','52752E']),7)
flush('科技楼西侧 · 沥青车坡、石球、两组台阶','航拍 01:27–01:31，平台推定高出水庭 2.35 米')
# Forecourt and projecting glazed volume
place(48,71,1.5,-4)
box(0,0,0,32,13.9,7.03,tile)
box(0,-7.08,.19,29,.4,6.66,'366972')
for i in range(16):
 x=(i-7.5)*1.74
 for j in range(3):box(x,-7.28,.21+j*2.14,1.68,.15,2.08,random.choice(['497B8F','508E93','426677']))
for x in np.linspace(-13.92,13.92,17):box(x,-7.5,0,.29,.48,6.76,white)
box(0,-7.61,3.06,6.86,.43,3.63,'34383B')
box(0,-7.38,6.62,31.56,1.16,.53,tile)
box(0,0,7.03,32.25,14.36,.16,'AEAFAA')
for u in [-1,1]:
 box(12.49*u,3,7.08,6,5,2.39,cream)
 box(12.49*u,3,9.47,6.15,5.06,.12,shadow)
 palm(12.1*u,-8.29,.21,.74)
for j in range(3):box(0,-8.76+.38*j,.09*j,27,.389,.096,'A8A89B')
for i in range(-5,6):
 x=i*2.62
 box(x,-11.17,.0,2.37,.14,1.91,'427779')
 box(x,-11.29,.61,2.19,.12,1.18,white)
 box(x,-11.34,1.51,2.04,.14,.16,red)
 for m in range(4):box(x,-11.37,.77+.14*m,1.86,.06,.031,shadow)
 box(x,-11.16,1.92,2.63,.62,.13,metal)
for i in [-2,-1,0,1,2]:
 x=i*5.3;pole(x,-6,7.13,2.22,.034,metal)
 add([(x,-6,9.27),(x+.23,-6.19,9),(x+.59,-6.31,8.44),(x+.55,-6.24,7.91),(x,-6,8.37)],[(0,4,3,2,1)],red)
place()
flush('行政楼 · 蓝窗前厅、立柱和宣传栏')
place(106,78,3.85,-3)
for i in range(17):
 x=(i-8)*55/17
 for j in range(1,6):
  if (i+j)%3==1:continue
  z=3.68*j+1.32
  box(x+1.07,-6.27,z,.88,.57,.64,'B5BFC1')
  rod((x+1.12,-6.52,z+.31),(x+1.12,-6.572,z+.31),.231,'646F70',14)
  for k in range(5):box(x+.93+.089*k,-6.59,z+.088,.016,.024,.423,metal)
 if i%3==1:pole(x+1.48,-6.28,0,21,.073,pale)
for i in range(10):box(-7.02+i*.98,-8.26,4.38,.19,5.05,.31,metal)
for i in range(6):box(-2.62,-10.76+i,4.39,9.14,.19,.23,metal)
for x in [-6.98,1.76]:box(x,-9.04,0,.46,.46,4.4,tile)
box(-2.62,-8.26,4.27,9.12,5.12,.11,'65909A')
label('科 技 楼',-2.6,-10.89,4.56,3.81,.55,'B72F2C')
place()
flush('科技楼 · 入口格栅雨篷、空调与落水管')
G='14 ｜ 科技楼前水庭'
# Inset pool with a curved upper bay, reversed half-round and diagonal bank
edge=[(106,61.39),(91.4,61.39)]+arc(91.4,56.19,5.20,90,270,28)[1:]+arc(91.4,48.67,2.32,90,-90,18)[1:]+[(91.4,46.09),(106,34.58)]
water='345B58'
glazing.append(water)
slab(edge,1.5,.051,water)
for a,b in zip(edge,edge[1:]+edge[:1]):
 x,y=a;u,v=b;d=hypot(x-u,y-v)
 ang=math.degrees(atan2(v-y,u-x))
 box((x+u)/2,(y+v)/2,1.514,d+.029,.32,.145,'525654',ang)
 box((x+u)/2,(y+v)/2,1.659,d+.031,.35,.047,'878D86',ang)
# Slatted offset wooden bridge
for x,y,w,d,vert in [(95.95,48.69,6.44,2.15,0),(100.2425,47.49,2.145,4.55,1),(104.58,46.3,6.53,2.17,0)]:
 box(x,y,1.553,w,d,.104,'493E37')
 n=round((d if vert else w)/.202)
 for i in range(n):
  t=(i+.5)/n-.5
  box(x+(0 if vert else t*w),y+(t*d if vert else 0),1.657,w if vert else w/n-.009,d/n-.009 if vert else d,.091,random.choice(['936C52','805C47','704B37','805844','986950']))
for x,y in [(91.67,50.16),(96.49,42.27),(106.67,35),(106.67,41.35),(105.98,62.04),(86.4,60),(92.75,61.89),(106.69,51.55)]:lamp(x,y,1.5,3.08)
# Rock bank built up with overlapping ledges
rng=random.Random(927)
for i in range(6):
 for j in range(33-5*i):
  a=rng.uniform(0,6.29);r=(1-i*.145)*sqrt(rng.random())
  x=94.25+4.89*r*cos(a)+.21*i;y=56.3+2.37*r*sin(a)
  patch(x,y,1.61+i*.474+rng.uniform(0,.3),rng.uniform(.53,1.25),rng.uniform(.51,.95),rng.uniform(.38,.76),rng.choice(['53544C','696A64','7A796F','8D8E85','484D49']),7)
for i in range(19):
 x=90.36+rng.uniform(0,7.86);y=rng.choice([54.94,57.52])+rng.uniform(-.39,.39)
 patch(x,y,2.34,.46,.39,.35,rng.choice(['48722F','688047','869849']),6)
for i in range(170):
 x=rng.uniform(88.13,105.32);y=rng.uniform(51.58,59.77)
 box(x,y,1.554,rng.uniform(.084,.64),.026,.002,rng.choice(['4F736B','436D6C','325453']))
for x,y in [(85,58),(108.6,51.59),(107.83,39.93)]:palm(x,y,1.55,.65)
flush('科技楼水庭 · 弧岸、曲折栈桥、假山与路灯','航拍 01:31 的池沿、木栈道和假山。深度、石形与水色推测。')
