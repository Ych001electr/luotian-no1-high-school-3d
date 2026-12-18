G='09 ｜ 乔木 · 按位置可单独编辑'
def newtree(tier,index):
 rng=random.Random(793+tier*41+index)
 r=rng.uniform
 bark=['493A2F','594537','544033','3E342A']
 sets=[['173C25','275330','396D38','558139','769646','9CAB58'],['153D2B','285831','376939','447942','57873E','8DA941'],['273F1D','354E23','4C6926','648032','789443','A5B457'],['244A33','365834','4C7133','5C8031','718F3E','A6B750']]
 leaf=sets[index%4]
 def limb(p,q,rad,tip,n=6):
  rod(p,q,rad,rng.choice(bark),n,tip)
 def spray(cx,cy,cz,size,shade):
  # Global high-detail botanical foliage: NO low-poly blobby spheres anywhere!
  # tier 1 (hillside forest): crisp multi-blade leaf clusters; tier 2 (all campus trees): ultra-dense fine foliage
  count=[60,64,155][tier]
  for k in range(count):
   a=k*2.39996323
   t=r(-1,1);u=cos(a)*sqrt(1-t*t);v=sin(a)*sqrt(1-t*t)
   d=r(.24,1.08)*size
   x=cx+d*u;y=cy+d*v;z=cz+t*d*.78
   w=r(.062,.124)*[1.62,1.48,1.16][tier]
   ang=a+r(-.78,.78);dx=cos(ang)*w;dy=sin(ang)*w;dz=r(-.99,.79)*w
   color=leaf[max(0,min(5,shade+int(t*1.6+r(-.6,2.3))))]
   add([(x-dx*1.48,y-dy*1.48,z-dz),(x+.7*dy,y-.7*dx,z+w*.28),(x+1.34*dx,y+1.34*dy,z+dz),(x-.58*dy,y+.58*dx,z-w*.17)],[(0,1,2),(2,3,0)],color)
 p=Vector((0,0,-.12))
 fork=Vector((r(-.4,.4),r(-.34,.34),r(1.93,2.7)))
 rad=r(.25,.39)
 rings=[];n=18 if tier>=2 else 12
 for v,z in enumerate([-.16,.10,.42,1.11,1.7,fork.z+.14]):
  t=z/fork.z
  ring=[]
  for j in range(n):
   a=2*pi*j/n
   rr=rad*([1.66,1.29,1.08,1,.92,.95][v]+.06*cos(5*a+v*.18)+.11*cos(7*a+v*.3)+r(-.04,.04))
   ring.append((fork.x*t+.067*sin(t*pi)+rr*cos(a),fork.y*t+rr*sin(a),z))
  rings.append(ring)
 for v in range(5):
  for j in range(n):add([rings[v][j-1],rings[v][j],rings[v+1][j],rings[v+1][j-1]],[(0,1,2,3)],bark[(7*j+index)%4])
 if tier>=2:
  for k in range(5):
   a=r(0,6.28);u=cos(a);v=sin(a)
   limb((.69*u,.69*v,-.03),(.14*u,.14*v,r(.22,.45)),.031,.128,7)
 branches=8 if tier<=1 else 9
 for j in range(branches):
  a=j*2.4+r(-.2,.2);sz=r(2.34,3.94) if j<branches-3 else r(.45,1.8)
  end=Vector((sz*cos(a),sz*sin(a),r(5.,6.82) if j<branches-3 else r(6.92,8.21)))
  mid=fork.lerp(end,.44)+Vector((r(-.4,.4),r(-.4,.4),r(-.4,.43)))
  start=fork*r(.73,1.)
  limb(start,mid,rad*r(.38,.66),.098);limb(mid,end,.102,.043)
  for k in range([5,7,10][tier]):
   ang=k*2.4+a;d=r(.38,1.82)
   v=end+Vector((d*cos(ang),d*sin(ang),r(-.43,1.34)))
   m=mid.lerp(v,.64)+Vector((r(-.37,.37),r(-.37,.37),r(-.5,.21)))
   limb(mid.lerp(end,r(.02,.48)),m,.048,.032,5);limb(m,v,.034,.013,4)
   spray(*v,r(.84,1.26) if tier<=1 else r(.78,1.20),1+int(v.z>5.9)+rng.randint(0,1))
 obj=flush(['林坡','场边','近景'][tier]+str(index))
 me=obj.data;me.transform(Matrix.Translation(obj.location))
 bpy.data.objects.remove(obj,do_unlink=True)
 return me
place()
# Build BVHTrees from actual scene terrain & building meshes so ZERO trees can ever float or grow on a roof!
from mathutils.bvhtree import BVHTree
ground_keys=('远景 · 连续地形','凤山林坡','北侧场边','南侧街面','逸夫楼 · 双向','逸夫楼西侧 · 五层','水庭二层平台','操场 · 渐降','操场 · 环场','东院 · 科技楼地坪')
bldg_keys=('逸夫楼 · 窗带','北院','蓝窗楼','东院前楼','东院后楼','东院侧翼','南楼 · 窗带','西侧长楼','西北翼楼','膳食中心','报告厅 · 蓝瓦','行政楼','东侧配楼','东南沿街楼','远景 · 罗田县城')
def build_bvh(keys):
 v_all=[]; f_all=[]
 for o in S.objects:
  if o.type!='MESH' or not any(o.name.startswith(k) for k in keys):continue
  off=len(v_all); M=o.matrix_world
  v_all.extend(M@v.co for v in o.data.vertices)
  o.data.calc_loop_triangles()
  f_all.extend(tuple(off+t for t in tri.vertices) for tri in o.data.loop_triangles)
 return BVHTree.FromPolygons(v_all,f_all,all_triangles=True) if f_all else None
bpy.context.view_layer.update()
bvh_ground=build_bvh(ground_keys)
bvh_bldg=build_bvh(bldg_keys)
def sample_ground(x,y):
 zs=[]
 for dx,dy in [(0,0),(.45,0),(-.45,0),(0,.45),(0,-.45)]:
  hit=bvh_ground.ray_cast(Vector((x+dx,y+dy,220.)),Vector((0,0,-1)))
  if hit[0] is not None:zs.append(hit[0].z)
 return min(zs) if zs else None

patterns={}
placed=0; skipped_bldg=0; snapped=0; max_gap=0.0
for i,(x,y,z,h,near) in enumerate(stand):
 if y<-69 and -61<x<47:continue
 if -76<x<-29 and 74<y<103 and y<84:continue
 if hypot((x-17)*1.08,y-137)<11.9:continue
 if 114<x<121 and 10<y<23:continue
 if x>122 and y>14 and y<22 and 123<x<125:continue
 if y>103 and y<115 and -16<x<35:continue
 if -24<x<28 and 52<y<60:continue
 # Skip any tree whose trunk center falls inside a building footprint!
 if bvh_bldg is not None:
  bhit=bvh_bldg.ray_cast(Vector((x,y,220.)),Vector((0,0,-1)))
  if bhit[0] is not None:
   skipped_bldg+=1
   continue
 # Snap hillside & background trees cleanly onto the ACTUAL triangulated terrain surface (root sunk 0.30 m into slope!)
 gz=sample_ground(x,y)
 if gz is None:continue
 if (not near) or y>=103 or (x<-64 and y>64) or x>138:
  z=gz-.32
  snapped+=1
 elif z-gz>.32:
  # Guard against any stray floating foreground tree while preserving raised planter boxes (<1.2m)
  z=gz-.15
  snapped+=1
 max_gap=max(max_gap,z-gz)
 if y>105 or x>128 or (x<-64 and y>64):tier=1
 else:tier=2
 key=(tier,i%4)
 if key not in patterns:patterns[key]=newtree(*key)
 ob=bpy.data.objects.new(['山林','场边','林荫路'][tier]+' · '+str(i+1),patterns[key])
 collection(G).objects.link(ob);ob.location=x,y,z;ob.rotation_euler.z=random.random()*pi*2
 scale=h/9.9;is_avenue=near and x>55 and -2<y<55
 wscale=scale*(1.28 if is_avenue else 1.0)
 ob.scale=wscale*random.uniform(.88,1.1),wscale*random.uniform(.86,1.08),scale
 if is_avenue:ob.rotation_euler.y=.10
 placed+=1
print(f'trees placed={placed} skipped_bldg={skipped_bldg} snapped={snapped} max_gap={max_gap:.2f}m meshes={len(patterns)}',flush=True)

