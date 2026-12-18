from collections import defaultdict
out={'asset':{'version':'2.0','generator':'Luotian | Blender 5.2'},'scene':0,'scenes':[{'nodes':[]}],'materials':[{'name':'Daylight','doubleSided':True,'pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':.81}}],'nodes':[],'meshes':[],'bufferViews':[],'accessors':[]}
buf=bytearray()
def accessor(a,typ,ct,bounds=False):
 assert len(buf)%4==0
 n=len(out['bufferViews'])
 out['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=a.nbytes,target=(34963 if typ=='SCALAR' else 34962)))
 buf.extend(a.tobytes())
 item=dict(bufferView=n,componentType=ct,type=typ,count=len(a))
 if bounds:item.update(min=a.min(0).tolist(),max=a.max(0).tolist())
 if ct==5121:item['normalized']=True
 out['accessors'].append(item);return n
seen={}
S.frame_set(1)
bpy.context.view_layer.update()
for ob in S.objects:
 if ob.type!='MESH':continue
 me=ob.data
 if me.name not in seen:
  ix=len(seen);seen[me.name]=ix
  vs=np.empty((len(me.vertices),3),np.float32)
  me.vertices.foreach_get('co',vs.ravel())
  vs=vs[:,[0,2,1]].copy();vs[:,2]*=-1
  me.calc_loop_triangles()
  fs=np.empty((len(me.loop_triangles),3),np.uint32)
  me.loop_triangles.foreach_get('vertices',fs.ravel())
  ci=np.empty(len(fs),np.int32)
  me.loop_triangles.foreach_get('material_index',ci)
  if len(me.color_attributes) and me.color_attributes[0].domain=='POINT':
   vc=np.empty((len(vs),4),np.float32)
   me.color_attributes[0].data.foreach_get('color',vc.ravel())
   cc=np.clip(np.round(vc*255),0,255).astype('uint8')
  else:
   col=np.array([tuple(m.diffuse_color) for m in me.materials])
   cc=np.ones((len(vs),4),np.uint8)*255
   cc[fs[:,0]]=cc[fs[:,1]]=cc[fs[:,2]]=np.clip(np.round(col[ci]*255),0,255).astype('uint8')
  prim=dict(attributes=dict(POSITION=accessor(vs,'VEC3',5126,True),COLOR_0=accessor(cc,'VEC4',5121)),indices=accessor(fs.ravel(),'SCALAR',5125),material=0)
  out['meshes'].append(dict(name=me.name,primitives=[prim]))
 x,y,z=ob.location;sx,sy,sz=ob.scale;quat=ob.rotation_euler.to_quaternion()
 out['scenes'][0]['nodes'].append(len(out['nodes']))
 out['nodes'].append(dict(name=ob.name,mesh=seen[me.name],translation=[x,z,-y],scale=[sx,sz,sy],rotation=[quat.x,quat.z,-quat.y,quat.w]))
out['buffers']=[{'byteLength':len(buf)}]
head=json.dumps(out,ensure_ascii=False,separators=(',',':')).encode()
head+=b' '*(-len(head)%4)
binary=struct.pack('<4sIII4s',b'glTF',2,len(head)+len(buf)+28,len(head),b'JSON')+head+struct.pack('<I4s',len(buf),b'BIN\0')+buf
(O/'Luotian_v4.glb').write_bytes(binary)
print('GLB',len(binary),len(seen))

