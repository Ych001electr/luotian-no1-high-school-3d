G='03 ｜ 逸夫楼与北侧建筑'
def window(x,y,z,w,h,s=-1,ac=False,detail=1):
 c=random.choice([glass,'5E7F8B','52717C','63808B','486572'])
 box(x,y+s*.044,z,w,.089,h,c)
 box(x,y+s*.10,z-.09,w+.19,.23,.105,white)
 if detail:
  box(x,y+s*.1,z+h*.72,w,.09,.067,white)
  for i in [1,2]:box(x+w*(i/3-.5),y+s*.10,z,.073,.095,h,white)
 if ac:
  for t in range(6):box(x+w*.44-.205+.082*t,y+s*.6,z-.21,.012,.017,.39,metal)
  box(x+w*.44,y+s*.29,z-.5,.88,.56,.58,'C5C8C4')
  rod((x+w*.44,y+s*.56,z-.21),(x+w*.44,y+s*.59,z-.21),.212,shadow,10)
def roof(w,d,h):
 box(0,0,h,w+.65,d+.68,.25,white);box(0,0,h+.25,w,d,.046,'868F91')
 for s in [-1,1]:
  box(0,s*(d/2-.09),h+.26,w,.22,.76,cream)
  box(s*(w/2-.1),0,h+.26,.22,d,.76,cream)
def wing(name,x,y,z,a,w,d,n,k,kind='std',height=3.68):
 place(x,y,z,a);h=n*height;f=-d/2;bay=(w-2)/k
 box(0,0,-.04,w,d,h+.04,'D9DEDC' if kind=='south' else tile)
 box(0,0,0,w+.26,d+.26,.55,'ABB1AD')
 roof(w,d,h)
 for j in range(n):
  base=j*height
  for m in range(k):
   u=bay*(m-(k-1)/2)
   if kind=='main' and abs(u)<5:continue
   if j==0 and kind=='south':
    window(u,f,2.74,bay*.8,.94,-1,False)
    continue
   window(u,f,base+.94,bay*(.76 if kind=='main' else .83),2.11,-1,kind=='main' or (kind in ('north','west') and (m+j)%3==1))
  for m in range(k):
   u=bay*(m-(k-1)/2)
   window(u,-f,base+1,bay*.77,1.94,1,False,kind=='south')
  if kind in ('south','west','north','class'):
   for s in [-1,1]:
    box(0,f*s,base+.67,w+.25,.45,.18,'6D8BA0' if kind=='south' else 'B4C6C7')
    box(0,f*s,base+.48,w+.5,.58,.18,white)
  for s in [-1,1]:
   for off in (-2.4,2.4):
    if kind=='main' and s==-1 and j in [1,4] and off>0:continue
    box(s*(w/2+.03),off,base+1,.09,1.05,1.95,glass)
    box(s*(w/2+.09),off,base+2,.1,1.05,.075,tile)
   box(s*(w/2+.035),0,base+.42,.1,d,.1,shadow)
  if kind=='walk':
   box(0,f-1,base,w,2.2,.25,white)
   box(0,f-2,base+.21,w,.22,.94,cream)
   box(0,f-2,base+1.27,w,.09,.07,metal)
   for m in range(k):
    if m%2==0:box((m-k/2)*bay,f-1.92,base,.36,.36,height,white)
 if kind in ('west','south','north','class'):
  for u in np.linspace(1-w/2,w/2-1,k+1)[::2]:
   box(u,f-.28,0,.61,.74,h+.8,white)
 if kind!='main':
  box(0,f-.56,.01,5.5,1.31,3.2,deep)
  for i in range(-2,3):box(i,f-1.25,.05,.077,.09,3.02,metal)
  box(0,f-1.4,3.11,7.9,3,.33,pale)
  box(0,1,h+.26,min(8,w*.29),4,2.49,cream)
  box(0,1,h+2.75,min(8,w*.29)+.48,4.5,.26,white)
 flush(name+' · 窗带与屋面')
 return h
H=wing('逸夫楼',1,78,4.4,-8.5,49,11,5,16,'main',3.8)
for sign in (-1,1):
 box(sign*23.6,-5.45,0,2.3,2,H+2.3,white)
 box(sign*23.6,-6.5,1.9,1.54,.12,17.9,red)
 words='六月试锋芒四方英才书壮志' if sign<0 else '百日竞渡一中学子赛气吞云梦'
 for j,ch in enumerate(words):label(ch,sign*23.6,-6.59,18.5-j*1.26,.83,.89,white)
box(0,-5.85,4.38,10.14,1.38,15.7,'265F58')
for i in range(8):
 for j in range(10):
  box((i-3.5)*1.26,-6.58,4.47+j*1.55,1.231,.095,1.516,random.choice(['428F80','328878','3F8979','418575']))
  if i in (1,3,4,6) and j in (2,5,8):
   box((i-3.5)*1.26,-6.76,4.46+j*1.55,1.21,.45,.12,'256860')
box(0,-5.55,0,9,.3,4.1,deep)
for x in [-4.5,-1.48,1.48,4.5]:pole(x,-7.85,.3,3.8,.36,'AD5441',18)
slab(arc(0,-4,6.07,192,348),4,.24,blue)
slab(arc(0,-4,6.04,192,348),4.23,1.16,white)
label('逸 夫 楼',0,-10.09,4.88,4.05,.79,'633B19',0,True)
box(0,-.7,H+.27,13,5,2.96,'91999C')
for x in [-6.4,6.4]:box(x,-4.6,H+.04,.75,2,3.84,white)
box(0,-4.64,H+3.3,14.2,2.9,1.15,white)
add([(-2.55,-5.87,19.88),(2.55,-5.87,19.88),(0,-5.87,22.65)],[(0,1,2)],'3F8979')
flush('逸夫楼 · 绿玻璃幕墙、题字与入口')
wing('北院后楼',8,109,4.4,-8.5,44,10,5,13,'walk')
wing('北院连廊',4,94,4.4,81.5,23,7,5,6,'walk')
wing('北院东翼',29,109,4.4,94,36,8,5,9,'walk')
wing('蓝窗楼',48,87,1.5,-4,37,11,6,11,'class')
box(0,-6.1,0,36,1.6,6.9,'528994')
for u in np.linspace(-18,18,17):box(u,-7.05,0,.32,.54,7.1,white)
box(0,-6.3,6.97,36.5,2.82,.38,white)
box(0,-7.46,3.35,10,.3,3.49,'465659')
for u in [-15,15]:box(u,-6,0,1.2,2.68,21.1,white)
flush('蓝窗楼 · 入口门廊')
wing('东院前楼',106,78,3.85,-3,57,11.5,6,17,'north')
# Rooftop horizontal banner cleanly mounted on the roof parapet (z=22.08..23.40) above 6th-floor windows
box(0,-6.55,22.08,55.8,.22,1.32,'B82B2E')
label('打造“政风清明 校风清净 教风清正 学风清新”四位一体清廉学校',0,-6.705,22.74,51.5,.84,white)
# Vertical banners mounted cleanly on white pilasters strictly below the rooftop banner (z=4.8..21.6)
for ux,txt in [(-14.56,'得心应手妙笔生花有佳音'),(4.85,'沉着冷静从容应考创佳绩')]:
 box(ux,-6.73,4.8,.94,.14,16.8,'C42C2C')
 for j,ch in enumerate(txt):label(ch,ux,-6.85,20.35-j*1.42,.68,.78,'FCE694')
for u in np.arange(-27,28,3):
 box(u,-6.071,22.09,.096,.86,1.17,metal)
for u in [-14.56,4.85]:
 for v in np.arange(4.94,21.62,2.55):box(u,-6.35,v,.12,.644,.083,metal)
flush('东院 · 屋顶横幅与立面竖幅')
wing('东院后楼',109,123,3.85,-6,55,11,6,16,'walk')
wing('东院侧翼',143,105,3.85,95,61,12,6,18,'walk')
place()
box(116,101,1.49,77,62,2.36,'BBB7AB')
flush('东院 · 科技楼地坪')
G='04 ｜ 操场南侧与老校门'
h=wing('南楼',-8,-65,-2.4,180,91,12.5,5,27,'south',4.12)
for u in [-43,-15,15,43]:
 box(u,-6.65,0,1.7,1.58,h+2.6,cream)
 box(u,0,h,3.4,13.2,2.5,cream)
box(0,-7.5,h+2,92,.59,.42,pale)
for u in range(-45,46,3):box(u,-3.55,h+2,.22,8.4,.36,metal)
box(0,-6.38,2.4,16,.7,2.64,deep)
box(0,-7.47,5,16.8,3.37,.49,'4A5354')
box(0,-8.96,5.41,16.81,.28,1.15,'362F2B')
label('知识报国',0,-9.14,5.96,6.6,.85,'E85731')
for ux in [-12,-8,-4,0,4,8,12]:box(ux,-6.48,h+.09,.1,.91,1.18,metal)
box(0,-7.,h+.08,28.24,.16,1.22,red)
label('弘 扬 清 风 正 气　 建 设 清 廉 校 园',0,-7.12,h+.69,26,.81,white)
for u in [-43,-14,14,43]:box(u,6.55,0,1.47,1.3,h+2,white)
flush('南楼 · 顶部格栅、入口及横幅','操场侧与临街侧有高差，层高为估计')
place()
box(-8,-57.83,-2.4,91,2.44,2.4,stone)
for k in range(3):box(-8,-56-.41*k,0,14,.42,.16*(k+1),stone)
box(-8,-57.98,0,14,1.96,.48,stone)
for n in range(-51,37,3):
 if -16<n<1:continue
 box(n,-55,.005,.065,4.6,.015,white)
for x1,x2 in [(-53,-16),(0,37)]:
 box((x1+x2)/2,-45,.01,x2-x1,.07,.08,metal)
 for x in np.arange(x1,x2,.26):pole(x,-45,0,1.02,.025,metal,5)
 box((x1+x2)/2,-45,1.02,x2-x1,.054,.083,metal)
flush('南楼 · 跑道旁栏杆及车位')
place(-12,-85,-2.4)
for k in [-1,1]:
 box(9*k,0,0,2.28,3.55,3.74,'CBA587')
 box(9*k,-1.8,0,2.05,.29,3.81,warm)
 pole(3.52*k,-.84,0,6.15,.38,'F1DFBD',24)
 box(15*k,0,0,10,1.31,3.57,'CDBDA6')
 box(15*k,0,3.54,10.4,1.63,.26,warm)
 for i in range(5):
  box(9*k,-2.0,4.42+i*.38,2.48,.3,.33,'966046')
box(-8,-1.6,0,3.8,3.69,3.55,cream)
box(-8,-3.46,1.26,2.99,.07,1.85,glass)
for x in [-8.5,-7.5]:box(x,-3.51,1.26,.09,.1,1.85,cream)
box(-8,-3.52,2.61,3,.09,.09,cream)



box(-8,-1.6,3.5,4,4,.25,warm)
for h0,w0,c0 in [(5.81,18.9,warm),(7.92,20.66,'91604D'),(8.27,20.82,'AE7055')]:
 if h0==5.81:
  box(0,-1.2,h0,14.89,2.12,1.54,warm)
  for side in [-1,1]:
   box(6.65*side,-1.21,0,1.62,2.11,5.85,warm)
   box(side*9.36,0,0,1.66,3.55,8.61,'94624D')
   for j in range(4):box(9.37*side,-1.79,3.87+j*.36,1.81,.22,.15,'774734')
   box(8.89*side,0,0,2.79,3.62,3.84,warm)
   box(8.89*side,0,3.81,2.89,3.97,.31,cream)
   box(8.91*side,0,7.12,2.61,3.54,1.05,'85533C')
  box(0,.31,7.26,19.3,2.59,1.34,'8C5545')
 else:box(0,.19,h0+.51,w0,3.96,.36,c0)

for k in [-1,1]:
 for i in range(10):
  box(k*(5.55-.21*i),0,0,.09,.18,1.79,'455056')
 for z in (.16,1.41):box(k*4.62,0,z,2,.17,.09,'455056')
flush('校门 · 石材门楣与门柱')
for i,c in enumerate(['F3532F','FFE036','E42777','52C480','DA2226','27B8A6','EF3889','FFD529','EE462C']):
 x=(i-4)*2.37
 h=10.83+(.43 if i==4 else .09*cos(4*i))
 pole(x,-1,9.04,.14,.097,metal)
 pole(x,-1,9.08,h-9.08,.027,'D7DEDF')
 pole(x,-1,h,.053,.042,gold)
 # The cloth hangs over itself. Model the folds, hem and both faces.
 def cloth(u,v):
  t=.73*u+.12*v
  fold=sin(10*t+2.6*v+i*.72)
  return (x+u*(.23*cos(i*.8+2)-.41*v-.21+.115*fold),-1-u*(.54+.15*fold+.1*v),h-.14-1.14*v-u*(.42+.09*sin(6*t+i)+.18*v))
 V=[cloth(u/12,v/10) for v in range(11) for u in range(13)]
 F=[f for j in range(10) for k in range(12) for n in [j*13+k] for f in [(n,n+1,n+14),(n+14,n+13,n)]]
 add(V,F,c)
 path([cloth(u/12,1) for u in range(13)],.009,c,5)
 for z in [h-.15,h-1.25]:pole(x,-1,z,.045,.043,white)
flush('门楣 · 九面垂褶彩旗','按正面照由左至右橙、黄、玫红、绿、红、青绿、玫红、黄、橙。旗形取静态。')
place()


