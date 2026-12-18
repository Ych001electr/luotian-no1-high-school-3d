G='07 ｜ 灯光与取景'
def camera(name,p,target,lens=40,ortho=None):
 cam=bpy.data.cameras.new(name)
 obj=bpy.data.objects.new(name,cam);collection(G).objects.link(obj)
 obj.location=p;obj.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 cam.lens=lens;cam.clip_end=3500
 if ortho:cam.type='ORTHO';cam.ortho_scale=ortho
 return obj
S.camera=camera('01 鸟瞰',(-139,-308,245),(14,22,2),36,376)
camera('02 跑道看逸夫楼',(-18,-3,4.8),(3,76,12.6),34)
camera('03 老校门',(-12.65,-105.6,-.72),(-12,-85,5.7),23)
camera('04 东庭树荫',(91.5,24.5,3.5),(79,54,4.8),24)
camera('05 西南角',(8,25,6),(-59,-60,7),36)
camera('07 林荫回望',(45,33,2.1),(-3,75,13),30)
camera('08 暮色球场',(-16,71,19),(3,-13,4),24)
camera('06 俯视平面',(15,22,380),(15,22,0),40,493)
camera('09 西侧二楼连廊',(-26,13,15),(-38,70,9.7),33)
camera('10 报告厅',(-26,12,23),(-52,60,10),39)
camera('11 濒水平台与沥青坡',(89,15,57),(85,61,3),30)
camera('12 校门题字及校名石',(-12,-101,-.66),(-12,-85,1.4),25)
camera('13 操场北全貌',(-1,-64,32),(-1,68,8),31)
camera('14 校名石',(-12,-84,-.73),(-12,-74,-1.08),30)
camera('15 水池栈桥南岸',(105.6,34.17,4.2),(95,58,3.25),21)
camera('16 行政楼上坡',(74.06,48.5,3.25),(73,80,7),22)
camera('17 操场西弯道',(-39,-14,9),(-57,53,9.8),30)
camera('18 木桥与题墙',(93.42,48.61,3.41),(112.52,46.37,3.2),31)
camera('19 海棠与假山',(81.58,44.48,3.32),(92.96,53.1,3.98),26)
camera('20 二层平台及坡道',(89,7,45),(113,50,2.8),31)
camera('21 两层临崖走廊',(-24,20,32),(-34,80,12.75),39)
camera('22 报告厅东入口',(-10,55.68,4.42),(-43.74,62.44,9.73),32)
camera('23 逸夫楼后池塘',(41,159,104),(7,118,6),40)
camera('24 夕阳塔山',(-48,52,14),(760,-540,42),35)
camera('25 西弯道沙坑',(-52,-18,52),(-52,2,0),32)
camera('26 校门双坡',(-12,-102,16),(-12,-66,-1),26)
camera('27 街拍浅灰斜坡',(93.0,2.5,2.25),(109.0,46.0,7.2),26)
camera('28 北楼平台巨树',(92.0,91.0,14.0),(119.0,113.0,12.5),22)
camera('29 东北弯道俯视',(78.0,32.0,96.0),(78.0,32.0,2.0),34)
camera('30 北院俯视',(110.0,101.0,78.0),(110.0,101.0,4.0),32)
camera('31 后山核验',(65.0,260.0,72.0),(-95.0,95.0,18.0),28)
sun=bpy.data.lights.new('午后阳光','SUN');sun.energy=3.4;sun.angle=radians(5);sun.color=(1,.875,.72)
so=bpy.data.objects.new('午后阳光',sun);collection(G).objects.link(so)
so.rotation_euler=Vector((-.55,.5,-1)).to_track_quat('-Z','Y').to_euler()
world=bpy.data.worlds.new('日光');S.world=world;world.use_nodes=True
bg=world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.61,.77,1,1);bg.inputs[1].default_value=.74
S.render.engine='CYCLES';S.cycles.samples=20;S.cycles.use_denoising=True;S.cycles.max_bounces=3
S.render.resolution_x=1920;S.render.resolution_y=1200;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.film_transparent=False
S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except:pass
S.render.filepath='//Luotian_render.png'
S['校区']='罗田县第一中学 · 凤山老校区 | 2024 前后外观'
S['测量说明']='操场为 ±0.00 m。街道 −2.40、停车平台 +1.50、逸夫楼 +4.40、东院 +3.85 均为推估值。'
S['范围']='仅外观。按 2024.02.14 航拍校正。入口路线及外围建筑相对位置、楼高与后山起伏待核实。未使用一方山水、塔山湖。'
S['定向']='长直跑道沿 X 轴，+Y 指向北偏西约 8 度。'
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   sp=area.spaces.active;sp.overlay.show_overlays=False
   sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
   sp.clip_end=3000;sp.region_3d.view_distance=365;sp.region_3d.view_location=(13,20,0)
   sp.region_3d.view_rotation=S.camera.rotation_euler.to_quaternion();sp.region_3d.view_perspective='ORTHO'
for f in fonts:
 if f.users==0:bpy.data.fonts.remove(f)
run('surface.py')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(O/'Luotian_v4.blend'),compress=True)
print('SAVED',len(S.objects),sum(len(m.polygons) for m in bpy.data.meshes),flush=True)
run('glb.py')



