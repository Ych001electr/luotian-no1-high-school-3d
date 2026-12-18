def noise(nodes,edges,vector,scale,detail=4):
 n=nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=.68
 edges.new(vector,n.inputs['Vector']);return n.outputs['Fac']
def grad(nodes,edges,f,items):
 n=nodes.new('ShaderNodeValToRGB');e=n.color_ramp.elements
 e.remove(e[1])
 for j,(pos,col) in enumerate(items):
  pt=e[0] if j==0 else e.new(pos)
  pt.position=pos;pt.color=(*col,1)
 edges.new(f,n.inputs['Fac']);return n.outputs['Color']
def mix(nodes,edges,t,a,b):
 n=nodes.new('ShaderNodeMixRGB')
 for i,data in enumerate([t,a,b]):
  if isinstance(data,(list,tuple,float)):n.inputs[i].default_value=data
  else:edges.new(data,n.inputs[i])
 return n.outputs[0]
N=world.node_tree.nodes;E=world.node_tree.links
coord=N.new('ShaderNodeTexCoord')
v=N.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs['Scale'].default_value=-1
E.new(coord.outputs['Normal'],v.inputs[0])
sep=N.new('ShaderNodeSeparateXYZ');E.new(v.outputs[0],sep.inputs[0])
sky=grad(N,E,sep.outputs['Z'],[(0,(.61,.774,.894)),(.14,(.32,.57,.87)),(.55,(.082,.263,.58)),(1,(.04,.1,.3))])
co=N.new('ShaderNodeVectorMath');co.operation='MULTIPLY';co.inputs[1].default_value=(1.4,1.4,2.65);E.new(v.outputs[0],co.inputs[0])
density=noise(N,E,co.outputs[0],3.15,7)
cloud=grad(N,E,density,[(.465,(0,0,0)),(.54,(.18,.18,.18)),(.586,(.86,.86,.86)),(.671,(1,1,1))])
result=mix(N,E,cloud,sky,(1.26,1.28,1.32,1))
lp=N.new('ShaderNodeLightPath')
combine=N.new('ShaderNodeMath');combine.operation='MAXIMUM';E.new(lp.outputs['Is Camera Ray'],combine.inputs[0]);E.new(lp.outputs['Is Glossy Ray'],combine.inputs[1])
E.new(mix(N,E,combine.outputs[0],(.51,.62,.71,1),result),bg.inputs[0]);bg.inputs[1].default_value=.84
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.06
sun.energy=3.85;sun.angle=.056
so.rotation_euler=Vector((-.79,.44,-.85)).to_track_quat('-Z','Y').to_euler()
S.cycles.samples=32
for code,m in mats.items():
 n=m.node_tree.nodes;e=m.node_tree.links;sh=n.get('Principled BSDF')
 glassy=code in glazing+['5E7F8B','52717C','63808B','486572','548C86']
 if code in ['173C25','275330','396D38','558139','769646','9CAB58','153D2B','285831','376939','447942','57873E','8DA941','273F1D','354E23','4C6926','648032','789443','A5B457','244A33','365834','4C7133','5C8031','718F3E','A6B750','3C6121','648939','406026','7F9E41','496E28']:
  trans=n.new('ShaderNodeBsdfTranslucent')
  trans.inputs[0].default_value=(*(x*2.3 for x in m.diffuse_color[:3]),1)
  mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=.29
  e.new(sh.outputs[0],mx.inputs[1]);e.new(trans.outputs[0],mx.inputs[2]);e.new(mx.outputs[0],n.get('Material Output').inputs[0]);continue
 if code=='345B58':
  sh.inputs['Roughness'].default_value=.142
  sh.inputs['Metallic'].default_value=.51
  vec=n.new('ShaderNodeTexCoord').outputs['Object']
  bump=n.new('ShaderNodeBump')
  bump.inputs['Strength'].default_value=.27
  bump.inputs['Distance'].default_value=.028
  e.new(noise(n,e,vec,3.6,4),bump.inputs['Height'])
  e.new(bump.outputs[0],sh.inputs['Normal'])
  continue
 if glassy:
  sh.inputs['Roughness'].default_value=.118
  sh.inputs['Metallic'].default_value=.6
  sh.inputs['Coat Weight'].default_value=.55
  sh.inputs['Coat Roughness'].default_value=.105
  sh.inputs['Base Color'].default_value=(*(x*.72 for x in m.diffuse_color[:3]),1)
  continue
 road=code in ['4A5054','888C8E','81878A','A2A4A1','B8513E','B5B3A6','B9B9AB','C3C0B6','B2AEA4','CBC9BD','D2CFC1']
 lawn=code in ['397B47','4D8C4F','578E78','508F78']
 rock=code in ['777568','7D796F','817E72','7B786A','787465','8A887C','767369','958E83','A0998C','9B9688','948D81','A19A8C','DEDAD0','53544C','696A64','7A796F','8D8E85','484D49',stone,shadow,'A7A493','656964','B2A690','AAA9A3']
 wood=code in ['936C52','805C47','704B37','805844','986950','493A2F','594537','544033','3E342A']
 if not (road or lawn or rock or wood or code in [tile,cream,white,warm,pale,brick,'CBA587','BB9D80','C5A981','CDBDA6','D9DEDC','966046','91604D','D8BB85','879898']):continue
 coord=n.new('ShaderNodeTexCoord').outputs['Object']
 a=noise(n,e,coord,.64 if road else 1.9,6)
 b=noise(n,e,coord,32 if road else 67 if lawn else 15,4)
 intensity=mix(n,e,.56,a,b)
 variation=.78 if road or wood else .62 if rock or lawn else .24
 base=m.diffuse_color[:3]
 tones=grad(n,e,intensity,[(.28,tuple(x*(1-variation) for x in base)),(.61,tuple(x*(1+.31*variation) for x in base)),(.76,tuple(x*(1+.59*variation) for x in base))])
 e.new(tones,sh.inputs['Base Color'])
 bn=n.new('ShaderNodeBump');bn.inputs['Strength'].default_value=.64 if road or wood or lawn else .29
 bn.inputs['Distance'].default_value=.048 if rock or wood else .018 if road or lawn else .004
 e.new(b,bn.inputs['Height']);e.new(bn.outputs[0],sh.inputs['Normal'])
 sh.inputs['Roughness'].default_value=.65

# Readable layout for editing shader networks
for tree in [world.node_tree]+[m.node_tree for m in mats.values()]:
 slots={}
 def position(node,x):
  if node in slots and slots[node]<=x:return
  slots[node]=x
  for inp in node.inputs:
   for ln in inp.links:position(ln.from_node,x-1)
 for nd in tree.nodes:
  if nd.type in {'OUTPUT_MATERIAL','OUTPUT_WORLD'}:position(nd,0)
 lines={}
 for node,col in slots.items():
  node.location=(col*340,lines.get(col,0));lines[col]=node.location.y-(840 if node.type=='BSDF_PRINCIPLED' else 520)

