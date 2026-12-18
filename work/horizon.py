G='20 ｜ 远景塔山与周边城区'
place()
# Smooth continuous 360-degree terrain mesh (r = 0..2100 m) with per-vertex transition colors!
# Zero ground discontinuities, zero rectangular slab seams, zero empty white sky gaps from any camera angle!
def smoothstep(a,b,x):
 t=max(0.,min(1.,(x-a)/max(1e-6,b-a)))
 return t*t*(3.-2.*t)

def lerp_rgb(c1,c2,t):
 t=max(0.,min(1.,t))
 return (c1[0]+(c2[0]-c1[0])*t,c1[1]+(c2[1]-c1[1])*t,c1[2]+(c2[2]-c1[2])*t)

def srgb_to_lin(c):
 return tuple(((v/255.+.055)/1.055)**2.4 for v in c)

def world_h(x,y):
 # Flat basin under campus + immediate town footprint (z=-2.62, cleanly below campus street -2.40)
 dist_c=hypot(x-15.,y-10.)
 # 1. Distant surrounding mountain range (starts smoothly outside town radius ~440 m)
 h_far=0.
 # Iconic Tashan (塔山) ESE at (760, -540), rising smoothly to ~82 m
 d_main=hypot((x-760.)/255.,(y+540.)/210.)
 h_far+=82.*math.exp(-d_main*d_main)
 # Flanking 360-degree rolling Luotian ridges (E, SE, S, SW, W, NW, NE)
 for cx,cy,rx,ry,amp in [
  (1020,-240,280,240,46),
  (500,-820,290,235,44),
  (120,-960,320,235,40),
  (-340,-920,340,235,44),
  (-760,-680,320,245,48),
  (-960,-180,310,270,42),
  (-860,360,330,270,46),
  (-380,680,350,270,54),
  (180,740,360,280,58),
  (720,540,340,260,50),
  (980,180,290,250,40),
  (560,-390,180,135,18),
 ]:
  d=hypot((x-cx)/rx,(y-cy)/ry)
  h_far+=amp*math.exp(-d*d)
 h_far+=3.0*sin(x/78.)*cos(y/70.)+1.5*sin((x*1.1-y*.8)/46.)
 fade_in=smoothstep(410.,680.,dist_c)
 fade_out=1.-.55*smoothstep(1480.,2100.,dist_c)
 h=max(0.,h_far)*fade_in*fade_out
 # 2. North Fengshan (凤山) natural hill continuation directly behind campus north slope (y > 148)
 # Smoothly cradles the back of site.py's 凤山林坡 without touching any NW/NE city buildings!
 if y>138.:
  fy=smoothstep(142.,195.,y)*(1.-smoothstep(540.,980.,y))
  fx=smoothstep(-125.,-68.,x)*(1.-smoothstep(142.,215.,x))
  # Match west-higher slope of Fengshan behind Yifu/Hall, rolling smoothly northward
  west_boost=12.*(1.-smoothstep(-60.,45.,x))*smoothstep(142.,168.,y)*(1.-smoothstep(230.,460.,y))
  h_north=(26.+16.*math.exp(-((x-20.)/165.)**2)+west_boost+4.*sin(x/42.)*cos(y/48.))*fy*fx
  h=max(h,h_north)
 return -2.62+h

def vertex_color_lin(x,y,z):
 dist_c=hypot(x-15.,y-10.)
 elev=max(0.,z+2.62)
 # Smooth palette stops (sRGB) for continuous, band-free transition across basin -> greenbelt -> hills -> distant mountains -> mist
 c_urban=(162,160,152)     # warm light gray-earth under campus & town
 c_suburb=(142,149,134)    # soft muted sage-concrete transition
 c_valley=(116,136,106)    # gentle valley grass-green
 c_hill=(96,126,85)        # lush Fengshan / foothill forest green
 c_mid=(84,112,102)        # atmospheric mid-slope pine-teal
 c_high=(88,113,125)       # misty upper ridge blue-green
 c_peak=(102,126,140)      # hazy Tashan summit blue-gray
 c_mist=(134,152,162)      # far horizon atmospheric blend
 # Radial transition from urban center to suburban greenbelt
 t_sub=smoothstep(210.,385.,dist_c)
 col=lerp_rgb(c_urban,c_suburb,t_sub)
 t_val=smoothstep(340.,520.,dist_c)
 col=lerp_rgb(col,c_valley,t_val)
 # Elevation-driven smooth transition (foothill -> mid-slope -> summit)
 if elev>0.1:
  # Blend quickly into lush hill green on north Fengshan & mountain feet
  col=lerp_rgb(col,c_hill,smoothstep(0.5,14.,elev))
  col=lerp_rgb(col,c_mid,smoothstep(16.,38.,elev))
  col=lerp_rgb(col,c_high,smoothstep(36.,62.,elev))
  col=lerp_rgb(col,c_peak,smoothstep(60.,84.,elev))
 # Subtle organic tonal variation so terrain feels alive without hard bands
 jitter=3.5*sin(x/65.)*cos(y/61.)+2.0*sin((x+y)/37.)
 col=tuple(max(0.,min(255.,v+jitter)) for v in col)
 # Gently dissolve far outer rim into atmospheric horizon haze
 col=lerp_rgb(col,c_mist,smoothstep(1380.,2080.,dist_c)*.78)
 return (*srgb_to_lin(col),1.0)

# Build radial 360-degree mesh with center hub + smooth denser rings behind Fengshan out to r=2100 m
N_TH=144
radii=[45,105,140,158,176,195,215,238,265,295,330,365,400,435,470,505,545,590,640,695,755,820,890,965,1045,1130,1220,1315,1420,1535,1665,1800,1950,2100]
# Also add a denser north-Fengshan transition ring set around y=145..260 cleanly via radial spacing
t_verts=[(15.,10.,world_h(15.,10.))]
t_vcols=[vertex_color_lin(15.,10.,t_verts[0][2])]
for r in radii:
 for i in range(N_TH):
  a=2.*pi*i/N_TH
  x=15.+r*cos(a); y=10.+r*sin(a)
  z=world_h(x,y)
  t_verts.append((x,y,z))
  t_vcols.append(vertex_color_lin(x,y,z))
t_faces=[]
# Center fan
for i in range(N_TH):
 j=(i+1)%N_TH
 t_faces.append((0,1+i,1+j))
# Concentric quads
for k in range(len(radii)-1):
 b0=1+k*N_TH; b1=1+(k+1)*N_TH
 for i in range(N_TH):
  j=(i+1)%N_TH
  t_faces.append((b0+i,b1+i,b1+j,b0+j))

me_ter=bpy.data.meshes.new('远景 · 连续地形与塔山')
me_ter.from_pydata(t_verts,[],t_faces); me_ter.update()
me_ter.polygons.foreach_set('use_smooth',[True]*len(me_ter.polygons))
ca=me_ter.color_attributes.new('Col','FLOAT_COLOR','POINT')
ca.data.foreach_set('color',np.array(t_vcols,dtype=np.float32).ravel())
# Dedicated vertex-color material so Blender Cycles renders the exact smooth transition gradient
mat_ter=bpy.data.materials.new('饰面 · 连续地形渐变')
mat_ter.use_nodes=True
nt=mat_ter.node_tree; ns=nt.nodes; lk=nt.links
bsdf=ns.get('Principled BSDF')
bsdf.inputs['Roughness'].default_value=.92
vc_node=ns.new('ShaderNodeVertexColor'); vc_node.layer_name='Col'
lk.new(vc_node.outputs['Color'],bsdf.inputs['Base Color'])
me_ter.materials.append(mat_ter)
ob_ter=bpy.data.objects.new('远景 · 连续地形与塔山',me_ter)
collection(G).objects.link(ob_ter)
ob_ter['还原依据']='360度无缝连续地形网格（平地→绿带→凤山与远山→塔山→远雾），顶点色平滑过渡。'

# Delicate true-to-scale Tashan Pagoda (塔山古塔) crowning the summit at (760, -540)
px,py=760,-540
from mathutils.bvhtree import BVHTree
me_ter.calc_loop_triangles()
summit_bvh=BVHTree.FromPolygons(t_verts,[p.vertices[:] for p in me_ter.loop_triangles],all_triangles=True)
def summit(x,y):
 return summit_bvh.ray_cast(Vector((x,y,250)),Vector((0,0,-1)))[0].z
footprint=[summit(x,y) for x,y in arc(px,py,4.2,n=16)]
pz=min(footprint)-.32
skirt=max(footprint)-pz+1.36
place(px,py,pz)
pole(0,0,0,skirt,4.2,'B9B1A3',8)
cur_z=skirt
for k in range(7):
 r_wall=2.7-k*.21
 h_story=1.85-k*.08
 pole(0,0,cur_z,h_story,r_wall,'D6C7AE' if k%2==0 else 'CBBCA3',8)
 rod((0,0,cur_z+h_story-.2),(0,0,cur_z+h_story+.24),r_wall+.95,'455259',8,r_wall+.28)
 cur_z+=h_story+.12
rod((0,0,cur_z),(0,0,cur_z+2.4),1.55,'455259',8,.16)
pole(0,0,cur_z+2.3,2.2,.14,'E6B85C',8)
place()
flush('远景 · 塔山古塔','塔山山顶七层八角古塔远景比例轮廓。')

# Surrounding Luotian county-town urban blocks grounded in satellite map (zone.jpg) + user's photo + aerial frames!
rng=random.Random(3088)
def city_block(x,y,z,w,d,floors,a=0,wall='D7D2C6',roof_c='8C9194',pitched=False,pitch_c='A65A46',win_c='4A616E'):
 place(x,y,z,a)
 h=floors*3.15
 box(0,0,0,w,d,h,wall)
 if pitched:
  rh=min(3.8,min(w,d)*.26)
  hw,hd=w/2+.3,d/2+.3
  rw=max(0.,hw-hd)
  V=[(-hw,-hd,h),(hw,-hd,h),(hw,hd,h),(-hw,hd,h),(-rw,0,h+rh),(rw,0,h+rh)]
  if rw>.2:
   add(V,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],pitch_c)
  else:
   add(V[:4]+[(0,0,h+rh)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pitch_c)
 else:
  box(0,0,h,w+.25,d+.25,.35,roof_c)
  if floors>=5 and w>14:
   box(w*.18,0,h+.35,min(5.5,w*.25),min(4.5,d*.45),2.2,wall)
 for f in range(1 if floors>=4 else 0,floors):
  wz=f*3.15+1.1
  for s in [-1,1]:
   box(0,s*(d/2+.04),wz,w*.84,.08,1.35,win_c)
   box(s*(w/2+.04),0,wz,.08,d*.76,1.35,win_c)
 place()

# 1. EAST & SOUTHEAST SIGNATURE BUILDINGS
city_block(186,38,-2.62,44,14,6,-16,'D8CEBA','8B8F8E')
city_block(214,62,-2.62,34,13,6,-12,'D4CBB8','8A8E8C')
city_block(176,-12,-2.62,28,13,6,72,'D5C9B4','898B88')
city_block(206,-34,-2.62,30,14,6,68,'CEC2AC','878A89')
city_block(190,-62,-2.62,26,12,5,-14,'D6CEBE','8E918F')
city_block(242,-92,-2.62,19,17,7,-8,'DFD2BC','8A8E8C',True,'C46346')
city_block(164,-96,-2.62,34,13,6,-12,'DCE0E2','899297',False,'','557389')
city_block(224,-128,-2.62,30,13,5,-15,'D2CCC0','8A8D8B')
city_block(178,-146,-2.62,28,13,6,-8,'D8D5CE','8D9192')
for x,y,w,d,fl,a,wc,pi_flag in [
 (248,18,28,13,6,-15,'CFC7B8',False),(262,-18,26,13,6,75,'D6CEBF',False),
 (282,-54,28,14,6,-12,'CFC9BD',False),(298,-98,26,13,5,-10,'D8D1C2',True),
 (268,-158,30,14,6,-12,'CFD3D5',False),(316,-144,28,14,7,-18,'D5D0C6',False),
 (236,88,30,13,5,-10,'D4CEC2',True),(198,108,28,12,5,-6,'CFCAC0',False),
]:
 city_block(x,y,-2.62,w,d,fl,a,wc,'8B8F90',pi_flag,'B35D47')

# Far SSE modern high-rise residential towers
for x,y,w,d,fl,a,wc in [
 (335,-285,22,15,16,-10,'D2D6D9'),(372,-310,20,14,13,-10,'C8CDD1'),
 (398,-265,22,15,12,-14,'D5D0C7'),(295,-335,24,15,14,-8,'CFD3D6'),
 (438,-325,22,15,11,-12,'CFCBC2'),
]:
 city_block(x,y,-2.62,w,d,fl,a,wc,'8B9094')

# 2. SOUTH STREET-FRONT TOWN BLOCKS
for x,y,w,d,fl,a,wc,pi_flag,pc in [
 (-62,-128,26,13,5,4,'D6D1C6',False,''),(-28,-132,22,12,5,2,'CFC9BD',True,'9E5643'),
 (14,-130,28,13,6,-4,'D8D4CA',False,''),(54,-126,26,13,6,-6,'CFD3D6',True,'557996'),
 (96,-122,28,14,6,-10,'D5CEC0',False,''),(132,-124,24,13,5,-12,'CFC8BA',True,'A35B48'),
 (-82,-162,30,14,6,5,'D2CEC4',False,''),(-40,-168,28,14,6,0,'C8CCD0',False,''),
 (6,-170,30,14,7,-3,'D7D2C7',False,''),(48,-168,28,14,6,-6,'CFCBC1',True,'A85E49'),
 (92,-165,30,14,6,-8,'D4D7D9',False,''),(138,-168,28,14,6,-10,'CFC9BE',False,''),
 (-95,-215,32,15,7,4,'C6CACD',False,''),(-45,-220,30,15,8,0,'D2CEC4',False,''),
 (15,-225,34,15,7,-4,'CBCFD2',False,''),(72,-220,30,15,8,-8,'D5CFC2',False,''),
 (126,-222,32,15,7,-10,'CFD2D5',False,''),
]:
 city_block(x,y,-2.62,w,d,fl,a,wc,'8A8E91',pi_flag,pc if pc else 'A65A46')

# 3. SOUTHWEST ICONIC ARCHED-ROOF GYMNASIUM + HIGH-RISES
place(-136,-116,-2.62,10)
box(0,0,0,54,30,10.5,'D6D8DA')
n_arc=16
pts=[(-27,y,10.5+5.8*sin(pi*(y+15)/30)) for y in np.linspace(-15,15,n_arc+1)]
pts2=[(27,y,10.5+5.8*sin(pi*(y+15)/30)) for y in np.linspace(-15,15,n_arc+1)]
for i in range(n_arc):
 add([pts[i],pts[i+1],pts2[i+1],pts2[i]],[(0,1,2,3)],'6C8BA6')
add([(-27,-15,10.5)]+pts,[tuple(range(len(pts)+1))],'C5C8CA')
add([(27,-15,10.5)]+pts2,[tuple(reversed(range(len(pts2)+1)))],'C5C8CA')
place()
for x,y,w,d,fl,a,wc in [
 (-235,-96,28,15,16,8,'9E6B5E'),(-268,-68,26,15,15,8,'A87364'),
 (-212,-142,26,14,13,6,'A47062'),(-188,-168,24,14,10,4,'D2C6B8'),
 (-182,-74,24,13,7,12,'D6CFC2'),(-142,-58,22,12,6,14,'CFCAC0'),
]:
 city_block(x,y,-2.62,w,d,fl,a,wc,'86898C')

# 4. WEST & NORTHWEST TOWN BUILDINGS
for x,y,w,d,fl,a,wc,pi_flag,pc in [
 (-146,-18,22,12,5,16,'D5CFC4',True,'527898'),(-152,18,24,12,5,18,'D9D3C7',False,''),
 (-142,56,22,12,5,20,'D2CEC4',True,'4F7694'),(-168,86,26,13,6,15,'D6D0C4',False,''),
 (-192,-24,26,13,7,14,'D3CEC4',False,''),(-198,18,28,13,7,16,'CFCBC2',False,''),
 (-196,64,26,13,6,18,'D8D2C6',True,'9E5744'),(-224,116,28,14,9,10,'DDD6CA',False,''),
 (-175,148,26,14,10,6,'DFD5CB',False,''),(-132,162,24,13,8,8,'D7D2C8',False,''),
 (-238,24,26,14,8,12,'CFC9BE',False,''),(-248,-28,28,14,9,10,'D2C9BC',False,''),
]:
 city_block(x,y,-2.62,w,d,fl,a,wc,'8B8F91',pi_flag,pc if pc else '527898')

# Add north Fengshan hillside trees along the smooth north hill continuation behind the school!
# (forest.py will raycast-snap every hillside tree directly onto the actual terrain mesh & skip any over buildings!)
for i in range(95):
 tx=rng.uniform(-90,145); ty=rng.uniform(154,245)
 tz=world_h(tx,ty)
 if tz>2.5:
  tree(tx,ty,tz,rng.uniform(7.5,13.5),False)

flush('远景 · 罗田县城周边建筑群','按卫星图与实拍还原校园东西南北周边城市建筑群，完整坐落在无缝连续的360度地形盆地之上。')
