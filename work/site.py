G='01 ｜ 场地与标高'
# Main level, street below, northeast garden on the raised terrace
outline=[(-128,-78),(-108,-97),(-45,-97),(-41,-108),(18,-108),(33,-90),(81,-90),(100,-55),(160,-51),(171,19),(165,130),(138,155),(-43,155),(-89,109),(-109,57),(-128,30)]
slab(outline,-7,4.5,'AFAD99')
slab(outline,-2.5,.1,'B9B9AB')
slab([(-128,-43),(86,-43),(100,-40),(160,-42),(171,19),(165,130),(138,155),(-43,155),(-89,109),(-109,57),(-128,30)],-2.412,2.412,'D2CFC1')
box(-9,-50,-2.42,92,14,2.42,'CBC9BD')
box(-95,-56,-2.42,66,26.1,2.42,'C5C6B7')
box(71,-56,-2.42,34,26.1,2.42,'C8C6BA')
# Gate entry court (asphalt) + immediate left & right ascending asphalt slopes behind the gate
box(-12,-79.5,-2.405,17,11,.025,'4A5054')
# Left (west) ascending asphalt slope: from gate court (-19.5, -78.3, z=-2.39) rising west to (-58.5, z=-1.20)
place(-19.5,-78.3,0,90)
ramp(0,0,39.0,7.4,-2.39,-1.20,'4A5054',-2.55)
for u in [-3.58,3.58]:
 ramp(u,0,39.0,.22,-2.27,-1.08,cream,-2.52)
 for y in np.arange(1.2,38.0,3.8):
  z=-2.39+(y/39.0)*1.19
  box(0,y,z+.015,.11,1.6,.012,white)
place()
# Left corner landing & north ascending asphalt slope to track level (z=-1.20 -> +0.01)
box(-58.5,-78.3,-2.55,8.2,7.6,1.35,'4A5054')
ramp(-58.5,-74.8,-43,7.6,-1.20,.01,'4A5054',-2.55)
for u in [-58.5-3.68,-58.5+3.68]:
 rod((u,-74.8,-1.14),(u,-43,.065),.13,cream)
# Right (east) ascending asphalt slope: from gate court (-4.5, -78.3, z=-2.39) rising east to (+45.5, z=-1.20)
place(-4.5,-78.3,0,-90)
ramp(0,0,50.0,7.4,-2.39,-1.20,'4A5054',-2.55)
for u in [-3.58,3.58]:
 ramp(u,0,50.0,.22,-2.27,-1.08,cream,-2.52)
 for y in np.arange(1.2,49.0,3.8):
  z=-2.39+(y/50.0)*1.19
  box(0,y,z+.015,.11,1.6,.012,white)
place()
# Right corner landing & north ascending asphalt slope to track level (z=-1.20 -> +0.01)
box(45.5,-78.3,-2.55,14.6,7.6,1.35,'4A5054')
ramp(45.5,-74.8,-43,14.6,-1.20,.01,'4A5054',-2.55)
for u in [45.5-7.14,45.5+7.14]:
 rod((u,-74.8,-1.14),(u,-43,.065),.13,cream)
box(-11,-101,-2.4,46,14,.03,'81878A')
for i in range(8):box(-32+i*6,-102,-2.36,2.8,.14,.02,white)
for x in range(-22,-9):box(x,-101,-2.365,.55,5,.016,white)
flush('南侧街面与双侧上坡 · −2.40 → 0.00','校门相对位置、路宽和坡度推定')
# North raised terrace (+1.50 m): follows the NE track-concentric inner road curb (center (38,0), r=50.8) smoothly to the Y-fork apron
slab([(-103,48),(38,48)]+arc(38,0,50.8,90,18,24)+[(106.5,15.7),(116.5,25),(157,25),(164,125),(139,154),(-43,154),(-85,110)],-.08,1.58,'C3C0B6')
for a,b in [(-80,-16),(6,38)]:
 box((a+b)/2,47.89,0,b-a,.35,1.55,'D8BB85')
 box((a+b)/2,47.89,1.55,b-a,.46,.12,white)
for j in range(10):
 box(-5,44.2+.38*j,0,22,.382,.15*(j+1),stone)
 box(-5,44.035+.38*j,.15*(j+1),22,.059,.009,cream)
box(-5,47.93,0,22,.30,1.50,stone)
box(-4.5,54,1.5,63,11.7,.015,'A2A4A1')
for j in range(20):
 x=-32+j*2.9
 if x<-16 or x>8:box(x,56.8,1.52,.085,5,.014,cream)
for x in (-30,-20,12,22):
 box(x,47.68,.16,4,.08,1.15,white)
# Sub-base ramp strictly beneath the straight climbing east road (y=-5..16) to avoid any z-fighting sliver
ramp(93.8,-5,16,9.2,-.05,1.38,'C5BFB1')
flush('北侧场边宽阶与停车平台 · +1.50','操场上行宽阶及挡墙依据航拍，级数估算')
slab([(-26,73),(-25,72),(25,64.8),(33,86),(42,123),(-23,120)],1.47,2.93,'B9B8AE')
# Facade apron ahead of raised block
place(1,78,4.4,-8.5)
box(0,-8,-2.9,49,5,2.9,brick)
box(0,-8,0,49.4,5,.105,'D4CFBD')
for side in [-1,1]:
 box(side*9,-11.68,-2.9,3.2,2.45,1.45,brick)
 for j in range(10):
  x=side*(2.75+j*.52)
  box(x,-11.68,-2.9,.525,2.46,.145*(j+1),brick)
  box(x,-11.68,-2.9+.145*(j+1),.52,2.48,.065,pale)
  x=side*(10.82+j*.5)
  box(x,-11.68,-2.9,.505,2.46,1.45+.145*(j+1),brick)
  box(x,-11.68,-1.45+.145*(j+1),.5,2.48,.065,pale)
 box(side*17.12,-11.68,-2.9,3.16,2.48,2.96,brick)
 box(side*17.12,-11.68,.05,3.16,2.48,.06,cream)
 for u,v,z1,z2 in [(2.49,7.7,-2.83,-1.38),(7.7,10.55,-1.38,-1.38),(10.55,15.6,-1.38,.09),(15.6,18.6,.09,.09)]:
  for t in np.linspace(0,1,int((v-u)*3)+1):
   box(side*(u+(v-u)*t),-12.83,z1+(z2-z1)*t,.095,.12,.88,white)
  rod((side*u,-12.83,z1+.88),(side*v,-12.83,z2+.88),.083,white)
 for a,b in [(0,15.6),(18.6,24.5)]:
  for x in np.arange(a,b,.32):box(side*x,-10.44,.09,.105,.11,.89,white)
  box(side*(a+b)/2,-10.44,.94,b-a,.16,.11,white)
for i in range(4):pole(0,-5.65,.10+i*.145,.15,5.2-.4*i,cream,48)
place()
flush('逸夫楼 · 双向折梯及红色基座 · +4.40','位置与扶栏参考 2023 百日宣誓 00:28，平台高度及踏步为估值')
# Rising contour behind classrooms
def terrain(x,y):
 ybias=max(0,y-123-10*sin(x/33))
 west=18.1*min(1,max(0,(-x-14)/15))
 valley=max(0,min(1,(hypot((x-17)*1.08,y-137)-9.14)/9))
 high=1.54+west+ybias*.49+max(0,y-133)*.23
 if x>47 and y<132:high=min(3.7,high)
 return 5.30+(high-5.30)*valley
for j in range(25):
 y=103+j*2
 for i in range(106):
  x=-75+i*2
  points=[(x,y),(x+2,y),(x+2,y+2),(x,y+2)]
  corners=[(a,b,terrain(a,b)) for a,b in points]
  add(corners,[(0,1,2),(0,2,3)],random.choice(['6E914F','769155','668953']))
  for k,test in enumerate([j==0,i==105,j==24,i==0]):
   if test:
    a,b=corners[k],corners[(k+1)%4]
    add([a,b,(*b[:2],1.5),(*a[:2],1.5)],[(3,2,1,0)],'879968')
flush('凤山林坡 · 示意','依据林冠与背景走势塑形，非 DEM 数据')



