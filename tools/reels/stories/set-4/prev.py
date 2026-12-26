import json,subprocess,sys,os,glob,cv2,numpy as np
step=float(os.environ.get('STEP','1.05'))
def one(r):
    p=json.load(open(f'plan_{r}.json'));E=p['TR0']/30+.1;t=[];x=.75
    while x<E:t.append(round(x,2));x+=step
    d=f'st/{r}';os.makedirs(d,exist_ok=True);[os.remove(f) for f in glob.glob(d+'/*')]
    q=subprocess.run(['python3','cap.py',r,'stills',d,*map(str,t)],capture_output=True,text=True);print(r,q.stderr[-600:])
    ims=[]
    for f in sorted(glob.glob(d+'/*.jpg')):
        i=cv2.resize(cv2.imread(f),(198,352),interpolation=cv2.INTER_AREA);cv2.putText(i,os.path.basename(f)[1:-4],(4,14),0,.42,(0,255,255),1);ims.append(i)
    while len(ims)%10:ims.append(ims[0]*0)
    cv2.imwrite(f't/p_{r}.jpg',np.vstack([np.hstack(ims[i:i+10]) for i in range(0,len(ims),10)]))
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as x:list(x.map(one,sys.argv[1:]))
