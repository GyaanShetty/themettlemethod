# sheet of chosen scenes: python3 dvs.py reel:scene ...
import json,subprocess,os,glob,cv2,numpy as np,sys,collections
D=collections.defaultdict(list)
for a in sys.argv[1:]:
    r,s=a.split(':');p=json.load(open(f'plan_{r}.json'))
    for x in p['PL']:
        if x['n']==('#'+s):D[r]+=[round(x['t']+x['d']*f,2) for f in(.3,.92)]
ims=[]
for r,T in D.items():
    d=f'st/dvs_{r}';os.makedirs(d,exist_ok=True);[os.remove(f) for f in glob.glob(d+'/*')]
    e=subprocess.run(['python3','cap.py',r,'stills',d,*map(str,T)],capture_output=True,text=True).stderr
    if e:print(r,e[-400:])
    for f in sorted(glob.glob(d+'/*.jpg')):ims.append(cv2.resize(cv2.imread(f),(270,480),interpolation=cv2.INTER_AREA))
while len(ims)%8:ims.append(ims[0]*0)
cv2.imwrite('t/dvs.jpg',np.vstack([np.hstack(ims[i:i+8]) for i in range(0,len(ims),8)]))
