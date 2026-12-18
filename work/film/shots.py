import numpy as np
from math import sin,cos,pi,radians
def blend(a,b,t):return np.array(a)*(1-t)+np.array(b)*t
def sm(a,b,t):
 f=np.clip((t-a)/(b-a),0.,1.)
 return f*f*(3.-2.*f)
def bez(t,*v):
 while len(v)>1:v=tuple(blend(a,b,t) for a,b in zip(v,v[1:]))
 return v[0]
names=['','Yifu','Gate','Canopy','Avenue','Blossom','Field','Tashan','Steps','Cliff','Bridge']
seconds=[0,24,8,9,9,8,8,9,8,9,8]
def shot(idx,t,mode):
 u=.67*t+.33*sm(0,1,t)
 v=t*seconds[idx]
 fov=54
 is_sunset=(mode=='sunset')
 # Dynamic light progression across ALL shots (02-10):
 # Daylight gently warms & sweeps sun shadows; Sunset glides from luminous golden hour into rosy twilight!
 late=(.66+.38*t) if is_sunset else (.02+.14*t)
 storm=0. if is_sunset else (.04*sin(pi*t))
 wet=.32 if is_sunset else .22
 rain=0.
 build=1.5
 if idx==1:
  # A single continuous descent, beginning over the southern half of the campus
  k=1-(1-t)**2.26
  eye=bez(k,(-43,-95,152),(-25,-71,106),(12,-33,31),(0,0,1.92))
  target=bez(sm(.0,.98,t),(0,14,.4),(1,29,0),(1,74,7),(1,77,11))
  fov=54.-12.*sm(.43,.98,t)
  build=.10+1.12*sm(-.034,.438,t)
  if mode=='sunlight':
   # Clean Day -> Golden Hour -> Sunset progression: ZERO rain, ZERO storm, ZERO heavy fog!
   storm=0.
   rain=0.
   wet=.10+.12*sm(.55,.95,t)
   late=sm(.38,.96,t)
  else:
   storm=sm(.453,.581,t)*(1.-sm(.686,.89,t))
   rain=sm(.509,.597,t)*(1.-sm(.67,.79,t))
   wet=sm(.51,.641,t)*(1.-.55*sm(.77,.99,t))
   late=sm(.669,.951,t)
 elif idx==2:
  eye=bez(u,(-14.8,-116.8,-.46),(-11.5,-109,-.28),(-11.99,-103.64,-.71))
  target=blend((-12,-84.4,7.78),(-12,-85,5.69),u)
  fov=46.5+8.5*u
 elif idx==3:
  angle=radians(5.2+24.*u)
  eye=(38+55*cos(angle),55*sin(angle),3.41+.72*u+.38*sin(pi*u))
  target=bez(u,(76,40,4.43),(77,52,5.2),(89.6,62,8.5))
  fov=63.5
 elif idx==4:
  eye=bez(u,(32.,54.21,3.17),(44,54.37,3.46),(56,50.91,3.31))
  target=bez(u,(82,53.35,5.6),(90,52,5.4),(96,49.1,6.3))
  fov=56
 elif idx==5:
  eye=bez(u,(81.55,39.51,3.26),(85,39.48,2.65),(91.51,39.6,2.67))
  target=bez(u,(93.7,56.31,7.36),(97.54,58,7.45),(103,59,8.7))
  fov=63.
 elif idx==6:
  eye=bez(u,(-16.,14.,2.03),(-12.,10.5,1.43),(4.,3.5,1.06))
  target=blend((-4,-65,7.01),(-10,-65,7.1),u)
  fov=50.
 elif idx==7:
  eye=bez(u,(-58.8,47.09,8.26),(-48.,41.,12.65),(-31.,37.,16.28))
  target=bez(u,(30,-31,1.),(43,-41,1.),(38,-50,5.7))
  fov=54.
 elif idx==8:
  eye=bez(u,(-16.99,70.77,6.31),(-9,69.75,7.31),(-.4,64.58,11.34))
  target=blend((-6,-48.,1.),(7,-58.,3.7),u)
  fov=54
 elif idx==9:
  eye=bez(u,(-39,10,20.9),(-23,21.,22.1),(-11,33.,23.9))
  target=bez(u,(-54,61,11.1),(-39,70,11.),(-17,72,13.41))
  fov=50.
 elif idx==10:
  eye=bez(u,(91.86,48.88,3.15),(94,48.75,3.78),(100.18,47.18,3.15))
  target=blend((111.8,47.5,3.48),(112.65,46.56,3.61),u)
  fov=43.
 else:raise ValueError(idx)
 if idx==1:
  if mode=='sunlight':
   # Smooth crisp sun descent & shadow sweep across the entire campus from sunny afternoon to golden sunset
   elev=blend(.86,.155,sm(.22,.98,t))
   az=blend(-.74,-1.56,sm(.18,.98,t))
  else:
   elev=blend(.83,.162,late)
   az=blend(-.81,-1.594,late)
 elif is_sunset:
  # Sunset sun sinks smoothly from golden hour (0.24 rad) to deep twilight (0.12 rad) while sweeping westward
  elev=.24-.12*t
  az=(-1.12-.16*t) if idx!=6 else (-.86-.14*t)
  if idx==6:elev=.26-.10*t
 else:
  # Daylight sun sweeps ~14 deg horizontally & climbs gently so architectural & tree shadows visibly glide
  elev=.72+.12*t
  az=-.92+.24*t
  if idx==6:elev=.68+.12*t;az=-.88+.22*t
 sun=np.array([np.cos(az)*np.cos(elev),np.sin(az)*np.cos(elev),np.sin(elev)])
 return np.array(eye),np.array(target),fov,sun,dict(dusk=float(min(1.,late)),storm=float(storm),rain=float(rain),wet=float(wet),wind=1.+1.4*storm+.18*sin(pi*t),build=float(build),secs=v,clearAir=float(mode=='sunlight'))


