import cv2,numpy as np
P=dict(na0='as/img/florence-nightingale-photograph_0',na1='as/img/florence-nightingale-photograph_1',na2='as/img/florence-nightingale-photograph_2',na4='as/img/florence-nightingale-photograph_4',
crush='as/img/endurance-crushed-ice-shackleton_1',ghost='as/img/endurance-crushed-ice-shackleton_0',icef='as/img/endurance-ship-ice-hurley-1915_4',sail='as/img/endurance-ship-ice-hurley-1915_1',sh2='as/img/ernest-shackleton-portrait_2',sh4='as/img/ernest-shackleton-portrait_4',hurley='as/img/endurance-ship-ice-hurley-1915_2',
wave='as3/img/james-caird-elephant-island_2',launch='as3/img/james-caird-elephant-island_3',island='as/img/endurance-crushed-ice-shackleton_5',
g0='as/img/wright-brothers-glider-1902_0',g2='as/img/wright-brothers-glider-1902_2',g3='as/img/wright-brothers-glider-1902_3',g4='as/img/wright-brothers-glider-1902_4',g5='as/img/wright-brothers-glider-1902_5',ff='as2/img/first-flight-wright-flyer-1903-kitty-hawk_3')
crop=dict(crush=(.03,.03,.97,.97),wave=(.03,.05,.97,.95),hurley=(.04,.05,.9,.96))
import glob
for k,f in P.items():
    f=glob.glob(f+'.*')
    if not f:print('MISSING',k);continue
    i=cv2.imread(f[0],0);h,w=i.shape
    if k in crop:a,b,c,d=crop[k];i=i[int(b*h):int(d*h),int(a*w):int(c*w)]
    s=2100/i.shape[0];i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    lo,hi=np.percentile(i,(1,99));i=np.clip((i.astype(np.float32)-lo)/(hi-lo)*245+4,0,255).astype(np.uint8);cv2.imwrite(f'ph/{k}.jpg',i,[1,92]);print(k,i.shape,w,h)
