import cv2,numpy as np,glob
P=dict(bik=('as3/img/abebe-bikila-1960-olympics',None),kj0=('as/img/katherine-johnson-nasa_0',None),kj3=('as/img/katherine-johnson-nasa_3',None),gl0=('as/img/john-glenn-friendship-7_0',None),gl1=('as/img/john-glenn-friendship-7_1',None),
hka=('as3/img/helen-keller-with-anne-sullivan-in-july-1888',(.03,.02,.97,.98)),hkw=('as3/img/helen-keller13',(.03,.02,.97,.98)),hkp=('as3/img/helen-kellera',None),
ram1=('as3/img/srinivasa-ramanujan-opc-1',(.02,.02,.98,.98)),ramf=('as3/img/srinivasa-ramanujan-opc-2-cleaned',None),har=('as3/img/ghhardy-72',(.03,.02,.97,.97)),
tr1=('../k5/as/img/theodore-roosevelt-speaking-1910_1',(.08,.08,.93,.85)),tr3=('../k5/as/img/theodore-roosevelt-speaking-1910_3',(.03,.06,.94,.95)),tr0=('../k5/as/img/theodore-roosevelt-speaking-1910_0',(.03,.05,.95,.93)),tr2=('../k5/as/img/theodore-roosevelt-speaking-1910_2',(.03,.1,.95,.95)))
for k,(f,c) in P.items():
    f=glob.glob(f+'.*')
    if not f:print('MISSING',k);continue
    i=cv2.imread(f[0],0);h,w=i.shape
    if c:a,b,e,d=c;i=i[int(b*h):int(d*h),int(a*w):int(e*w)]
    s=2100/i.shape[0]
    if s>2.5:i=cv2.fastNlMeansDenoising(i,None,5,5,15)
    i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4)
    if s>1.5:i=cv2.addWeighted(i,1.6,cv2.GaussianBlur(i,(0,0),3+s/2),-.6,0)
    lo,hi=np.percentile(i,(1,99));i=np.clip((i.astype(np.float32)-lo)/(hi-lo)*245+4,0,255).astype(np.uint8);cv2.imwrite(f'ph/{k}.jpg',i,[1,92]);print(k,i.shape,w,h)
