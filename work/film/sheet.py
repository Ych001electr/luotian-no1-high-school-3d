from pathlib import Path
import cv2,numpy as np,sys
W=Path('work')
def save(name,files,columns,w):
 imgs=[cv2.resize(cv2.imread(str(f)),(w,round(w*9/16)),interpolation=cv2.INTER_AREA) for f in files]
 out=np.vstack([np.hstack(imgs[i:i+columns]) for i in range(0,len(imgs),columns)])
 cv2.imwrite(str(W/(name+'.jpg')),out)
save('first',sorted(W.glob('p01w???.jpg')),3,420)
for start in [2,5,8]:
 save('preview'+str(start),[W/('p%02d%s%03d.jpg'%(i,m,j)) for i in range(start,start+3) for m in 'ds' for j in [0,50,100]],3,400)
