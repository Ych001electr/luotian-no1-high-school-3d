G='18 ｜ 逸夫楼靠山步廊'
place()
# Both galleries terminate on the cliff, clear of the hall on the lower terrace.
line=[(-55,81.5),(-51,79.3),(-46,77.81),(-40.5,77.25),(-36.4,77.5),(-32.53,78.35),(-29.57,79.98),(-26.4,83.58),(-24.92,84.29),(-22.79,84.29)]
def edgePt(i,w):
 x,y=line[i];u,v=line[min(i+1,len(line)-1)];a,b=line[max(i-1,0)]
 h=hypot(u-a,v-b)
 return (x+w*(v-b)/h,y-w*(u-a)/h)
def ledge(start,end,inside,outside,z,d,c):
 slab([edgePt(i,outside) for i in range(start,end+1)]+[edgePt(i,inside) for i in range(end,start-1,-1)],z,d,c)
def fence(A,B):
 n=max(1,round((Vector(B)-Vector(A)).length/.142))
 for j in range(n+1):
  x,y,z=Vector(A)+(Vector(B)-Vector(A))*j/n
  pole(x,y,z,1.023,.029 if not j%8 else .043,metal,6)
 for h in [.15,.84,1.025]:rod((*A[:2],A[2]+h),(*B[:2],B[2]+h),.041 if h==1.025 else .029,'A9ADA9')
for level,off in [(8.2,.18),(19.6,-2.8)]:
 inside=off-1.22
 out=off+1.26
 if level>10:
  # Turn from a recessed upper terrace onto the west end of floor five
  line=[(-55,84.2),(-51,82),(-46,80.52),(-40.5,80),(-36.4,80.24),(-32.53,81.22),(-29.57,83.28),(-26.4,84.53),(-24.92,84.58),(-22.77,84.58)]
  inside=-1.21;out=1.26
 ledge(0,9,inside,out,level-.44,.44,'E4DFD4')
 ledge(0,9,inside+.03,out-.03,level,.042,'878983')
 for i in range(9):
  fence((*edgePt(i,out-.068),level+.04),(*edgePt(i+1,out-.068),level+.04))
  if i>=7:fence((*edgePt(i,inside+.068),level+.04),(*edgePt(i+1,inside+.068),level+.04))
 fence((*edgePt(0,inside),level+.04),(*edgePt(0,out),level+.04))
 if level<10:
  lower=line[:]
  ledge(0,8,inside,out+.051,11.17,.39,tile)
  ledge(0,8,inside,out+.051,11.56,.058,'757473')
  for i in range(9):
   x,y=edgePt(i,out-.177)
   box(x,y,level,.39,.41,3.13,tile)
  # lower gallery sits on continuous masonry with variable setback
  edge=[edgePt(i,out-.211) for i in range(8)]
  plinth=edge+[(-26,103),(-73,103),(-76.7,75.2),(-64,78.5)]
  slab(plinth,1.49,6.32,'8A887C')
  ledge(7,9,inside,out,11.17,.39,tile)
  box(-24.58,84.56,4.4,.39,.41,3.42,cream)
 else:
  edge=[edgePt(i,out-.23) for i in range(7)]
  hill=edge+[(-27.9,103),(-74.9,103),(-76.5,76.73),(-64.02,78.67)]
  slab(hill,7.79,11.38,'767369')
  upper=[edgePt(i,inside-.06) for i in range(7)]+[(-28.44,103),(-74.95,103),(-76.5,76.76),(-64.04,78.82)]
  slab(upper,19.16,.5,'697644')
  for a,b in zip(edge,edge[1:]):
   x,y=a;u,v=b;d=hypot(u-x,v-y)
   ang=math.degrees(atan2(v-y,u-x))
   for k in range(11):
    l=0
    while l<d-.03:
     w=min(random.uniform(.71,1.49),d-l);t=(l+w/2)/d
     offset=.035+random.uniform(.02,.06)
     box(x+t*(u-x)+(v-y)/d*offset,y+t*(v-y)-(u-x)/d*offset,11.63+k*.681,w-.008,.12,.67,random.choice(['777568','7D796F','817E72','7B786A','787465']),ang)
     l+=w
   for k in range(int(d*5)):
    t=(k+.5)/(d*5);xp=x+t*(u-x);yp=y+t*(v-y)
    for m in range(random.choice([0,0,0,1,1,2,3])):
     patch(xp,yp-.18,19.19-m*.33,.165,.12,.32,random.choice(['3F602A','65823F','718C3C']),6)
  for i in range(6):
   a=edgePt(i,-1.64);b=edgePt(i+1,-1.64)
   for t in np.linspace(0,1,11):
    patch(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,19.91,.45,.39,random.uniform(.28,.67),random.choice(['466830','68803A','66883E']),7)
  for i in [0,3,5]:
   x,y=edgePt(i,-1.19)
   pole(x,y,19.61,2.51,.049,metal)
   patch(x,y,22.22,.19,.19,.22,'FFE8B7',9)
 place(1,78,4.4,-8.5)
 for j in [-1,1]:box(-24.59,2.91+.42*j,level-4.351,.103,.82,2.48,'394D4C')
 for j in [-1,0,1]:box(-24.693,2.91+.84*j,level-4.36,.054,.066,2.52,metal)
 box(-24.657,2.91,level-1.84,.18,1.84,.126,tile)
 place()
 flush('逸夫楼西侧 · '+('二层白柱步廊' if level<10 else '五层临崖步廊')+'与金属栏杆','用户补图。沿崖独立止步，和报告厅之间保留空隙。')
# North slope and small forest pond. Terrain is level at the waterline.
G='19 ｜ 后山池塘'
cx=17;cy=137
zpond=5.36
shore=[]
for j in range(78):
 a=j*2*pi/78;r=1+.06*cos(3*a)+.055*sin(5*a)
 shore.append((cx+7.1*r*cos(a),cy+8*r*sin(a)))
slab(shore,zpond-.18,.18,'345B58')
for i,(x,y) in enumerate(shore):
 patch(x,y,zpond+.032,.52,.52,.28,random.choice(['635F54','717164','81837B']),7)
 if i%4==0:
  for k in range(20):
   u=x+random.uniform(-.51,.51);v=y+random.uniform(-.51,.51)
   rod((u,v,zpond-.1),(u+random.uniform(-.34,.34),v+.09,zpond+random.uniform(.32,.93)),.031,random.choice(['526638','6A8933','5D7822']),4,.002)
for j in range(41):
 x=random.uniform(-70,-33);y=random.uniform(84,102)
 if x>-38 and y<87:continue
 tree(x,y,19.65,random.uniform(6,11),False)
for j in range(52):
 a=random.uniform(0,2*pi);r=random.uniform(14.2,18.5)
 x=cx+r*cos(a);y=cy+.86*r*sin(a)
 tree(x,y,terrain(x,y),random.uniform(6.5,10.5),False)
flush('逸夫楼后方 · 林坡与塘岸','后楼后的林间暗区作池塘。岸线和标高未经实测。')

for j in range(66):
 x=random.uniform(-26,-10);y=random.uniform(111,147)
 if y>118 or x<-18:tree(x,y,terrain(x,y),random.uniform(6.1,9.3),False)
for x in [-68,-64,-62,-57,-53,-49]:
 tree(x,81.79,19.65,random.uniform(6.7,10.7),False)
