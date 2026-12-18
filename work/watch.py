exec(open('work/thumb.py',encoding='utf-8-sig').read().split('targets=')[0])
import urllib.parse
print('bitrate',str(v['bit_rate'])[:150])
for n in range(1,3):
 s=open(f'work/mobile{n}.html',encoding='utf8').read()
 print(s[s.find('"play_addr"'):][:254])
url=open('work/loc').read().replace('http://','https://')
r=requests.get(url,timeout=50,stream=True,headers={'Range':'bytes=0-','Referer':'https://www.iesdouyin.com/','User-Agent':j['ua']})
print(r.status_code,r.headers.get('Content-Type'),r.headers.get('Content-Range'),flush=True)
if r.ok:open('work/refvvid.mp4','wb').write(r.content)
