G='10 ｜ 立面、铺装与花池'
place()
# Red-brick curb, low hedge & blue picket fence hugging strictly outside the single NE tree row (concentric around (38,0), r=50.85)
for t in np.arange(.5,89.99,1.15):
 a=radians(t)
 xh=38+50.2*cos(a);yh=50.2*sin(a);zh=roadlevel(yh)
 patch(xh,yh,zh+.44,.58,.64,.52,random.choice(['395D26','627F3A','516E25','638037']),7)
 xb=38+50.85*cos(a);yb=50.85*sin(a);zb=roadlevel(yb)
 box(xb,yb,zb+.01,1.08,.38,.24,brick,t+90)
 for dt in [-.42,-.14,.14,.42]:
  u=radians(t+dt);xp=38+50.82*cos(u);yp=50.82*sin(u)
  pole(xp,yp,roadlevel(yp)+.23,.55,.024,'325C7C',6)
for dh in (.38,.65):
 path([(x,y,roadlevel(y)+dh) for x,y in arc(38,0,50.82,0,90,48)],.038,'335775')
flush('东庭 · 路缘花池、护栏与地砖')
place(1,78,4.4,-8.5)
for k in range(27):
 z=.71*k
 for x in [-14.11,14.11]:box(x,-5.509,z,17.32,.019,.016,'B8B9B3')
for x in np.arange(-22.3,22.3,1.035):
 if abs(x)<5.16:continue
 box(x,-5.505,0,.017,.016,19,'BBBCB5')
for x in np.arange(-19.7,20.7,3.08):
 if abs(x)<5.5:continue
 for j in range(9):box(x-1+j*.233,-5.71,1,.025,.058,2.06,pale)
for j in range(-6,7):
 box(j*.68,-5.76,.69,.052,.13,3.3,'ACBAC1')
for u in (-1,1):
 for j in range(5):
  box(21*u,-10.505,.32+j*.12,4,.032,.015,'C7C8BA')
box(0,-10.557,-1.84,4,.11,1.1,'736357')
label('知识报国',0,-10.64,-1.29,2.99,.6,gold,0,True)
flush('逸夫楼 · 面砖、玻璃门与防护栏')
place(-12,-85,-2.4)
for k in np.arange(-7.29,7.4,1.26):box(k,-2.264,5.84,.012,.014,1.5,'C5A981')
for k in (6.47,7.23):box(0,-2.264,k,14.86,.014,.015,'CCB38C')
for k in [-1,1]:
 for j in range(12):box(k*8.95,-1.961,j*.36,2.15,.034,.014,'BB9D80')
 for j in range(14):box(k*6.62,-2.272,.27+j*.41,1.6,.024,.014,'AD987C')
for j in range(-17,18):box(j*1.22,-6,.012,.017,7,.012,'988E7E')
for j in range(6):box(0,-3.02-j*1.22,.012,42,.018,.012,'988E7E')
box(-3.73,-2.23,0,.3,.31,1.21,'C39D63')
box(-3.73,-2.23,1.21,.44,.42,.31,deep)
flush('老校门 · 石缝与路面拼缝')
place()
for j in range(15):
 x=23+j*3.42
 if x<56:tree(x,134,terrain(x,134),14,False)
for i in range(16):
 x=81.8+random.random()*3; y=-26+i*1.6
 if (x-38)**2+y*y>44.8**2 and y<-1.5:patch(x,y,.47,.98,.87,.79,'4E793C',7)
flush('东侧灌木带')



