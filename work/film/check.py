from pathlib import Path
import cv2,time,sys,json,numpy as np,subprocess as sp
import imageio_ffmpeg as ff
from shots import names,seconds
D=Path(__file__).resolve().parent
W=D.parent
O=W.parent/'outputs'/'Promo'
P=O/'preview'
P.mkdir(exist_ok=True)
def handle(f,i):
 print('CHECK',f.name,flush=True)
 cap=cv2.VideoCapture(str(f))
 framecount=round(cap.get(7));duration=framecount/cap.get(5)
 assert (cap.get(3),cap.get(4),cap.get(5),framecount)==(3840.,2160.,30.,seconds[i]*30)
 cap.release()
 tmp=W/('preview_'+f.name)
 cmd=[ff.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-xerror','-y','-threads','4','-i',str(f),'-vf','scale=1920:1080:flags=lanczos','-c:v','libx264','-preset','veryfast','-threads','6','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(tmp)]
 sp.run(cmd,check=True)
 tmp.replace(P/f.name)
 cap=cv2.VideoCapture(str(P/f.name));n=0;diff=[];img=[];prev=None;lums=[]
 times=np.round(np.linspace(1,framecount-2,12 if i==1 else 6)).astype(int)
 while True:
  ok,a=cap.read()
  if not ok:break
  if n==round(framecount*.5) or (i==1 and n in [23,110,246,446,700]):
   label=f.stem+('' if n==round(framecount*.5) else '_'+str(n))
   cv2.imwrite(str(P/(label+'.jpg')),a,[cv2.IMWRITE_JPEG_QUALITY,93])
  b=cv2.resize(a,(384,216),interpolation=cv2.INTER_AREA)
  if n in times:img.append(b)
  if prev is not None:diff.append(cv2.absdiff(b,prev).mean())
  lums.append(b.mean())
  prev=b
  n+=1
 cap.release()
 assert n==framecount
 cv2.imwrite(str(W/('proof_'+f.stem+'.jpg')),np.vstack([np.hstack(img[j:j+3]) for j in range(0,len(img),3)]),[cv2.IMWRITE_JPEG_QUALITY,93])
 result=dict(file=f.name,frames=n,seconds=duration,mean_diff=round(float(np.mean(diff)),2),max_diff=round(float(np.max(diff)),2),at=int(np.argmax(diff)+1),min_luma=round(float(min(lums)),2),max_luma=round(float(max(lums)),2),freeze=int(np.sum(np.array(diff)<.003)),size=f.stat().st_size)
 print(json.dumps(result),flush=True)
 (D/(f.stem+'.json')).write_text(json.dumps(result))
def main():
 for i in list(map(int,sys.argv[1:])) or list(range(1,11)):
  for m in (['weather'] if i==1 else ['day','sunset']):
   f=O/('%02d_%s_%s.mp4'%(i,names[i],m))
   st=time.time()
   while not f.is_file():
    if time.time()-st>350:raise TimeoutError(f)
    time.sleep(3)
   rec=D/(f.stem+'.json')
   if not rec.exists() or rec.stat().st_mtime<f.stat().st_mtime:handle(f,i)
if __name__=='__main__':main()
