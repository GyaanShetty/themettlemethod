# close-up sheet of every drawn scene: 2 moments each
import json,subprocess,os,glob,cv2,numpy as np,sys
R=sys.argv[1:];ims=[]
for r in R:
    p=json.load(open(f'plan_{r}.json'));T=[]
    for x in p['PL']:
        if x['n'][0]=='#' and x['n'] not in('#y26','#zoom','#same','#split','#dup','#final37','#medals','#list','#curve','#decay','#peg'):
            T+=[round(x['t']+x['d']*.35,2),round(x['t']+x['d']*.9,2)]
    d=f'st/dv_{r}';os.makedirs(d,exist_ok=True);[os.remove(f) for f in glob.glob(d+'/*')]
    e=subprocess.run(['python3','cap.py',r,'stills',d,*map(str,T)],capture_output=True,text=True).stderr
    if e:print(r,e[-400:])
    for f in sorted(glob.glob(d+'/*.jpg')):
        i=cv2.resize(cv2.imread(f),(243,432),interpolation=cv2.INTER_AREA);cv2.putText(i,r[:4]+' '+os.path.basename(f)[1:-4],(4,14),0,.42,(0,0,255),1);ims.append(i)
while len(ims)%8:ims.append(ims[0]*0)
n=len(ims)//2//8*8 if len(ims)>32 else len(ims)
for k,c in enumerate([ims[:n],ims[n:]]):
    if c:cv2.imwrite(f't/dv{k}.jpg',np.vstack([np.hstack(c[i:i+8]) for i in range(0,len(c),8)]))
print(len(ims))
