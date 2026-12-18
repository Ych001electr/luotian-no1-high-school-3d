import numpy as np
from pathlib import Path
A=np.fromfile(str(Path(__file__).parent/'nav.bin'),'<i2').reshape(2700,3050)
def h(x,y):return A[round((y+110)*10),round((x+130)*10)]*.01
def test(route):
 for a,b in zip(route,route[1:]):
  failed=[]
  prev=h(*a)
  for t in np.linspace(a,b,round(np.linalg.norm(np.subtract(a,b))/.05)):
   z=h(*t)
   if z<-4 or abs(z-prev)>.315:failed.append(np.round(t,2))
   prev=z
  if failed:print(a,b,'blocked',failed[0],failed[-1])
# Gate -> left ascending asphalt slope -> track -> Yifu
route=[[-12,-105],[-12,-92],[-12,-79],[-19,-78.3],[-58.5,-78.3],[-58.5,-40],[-49,-32],[-28,-23],[-5,-10],[-5,31],[-5,43],[-5,52],[-2,58]]
test(route)
# Gate -> right ascending asphalt slope -> track -> east lane -> concentric NE curve
test([[-12,-79],[-4.5,-78.3],[45.5,-78.3],[45.5,-40],[55,-41],[82,-41],[92.5,-32],[92.5,5],[89.0,22],[78.0,39],[62.0,49],[38.0,54.5]])
# Main east road -> Y-fork -> straight NNE light-gray concrete ramp -> 2nd-level platform
test([[92.5,5.0],[96.5,15.5],[103.0,17.5],[109.75,27.15],[116.5,36.8],[119.0,41.0],[121.0,48.5]])
# Tech building asphalt ramp -> courtyard -> north 2nd-level ramp -> platform beside giant tree
test([[72.88,52],[72.88,91],[75.0,114.5],[84.94,114.06],[93.4,113.17],[101.85,112.28],[118.0,110.6]])
test([[92,48.7],[100.2,48.7],[100.2,46.3],[108,46.3]])
test([[106.2,46.3],[111.6,46.3]])
for pt in [[-12,-105],[-12,-82],[-38,-78.3],[20,-78.3],[-58.5,-60],[45.5,-60],[93.5,5.0],[96,48.62],[85.5,45.5],[121,48.5],[109.75,27.15],[103.5,102.0],[118.0,110.6],[-51,53]]:
 print(pt,h(*pt))
