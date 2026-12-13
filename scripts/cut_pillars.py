"""Cut each generated column into 11 stages: 0 = broken base, 1-9 = drums laid, 10 = whole.
Above the break the rest of the column stays as a faint ghost of what is still to build."""
import numpy as np
from PIL import Image, ImageFilter
import random, sys
# per pillar: top of the base moulding (yb) and bottom of the capital (yt), in source pixels
GEO={"mind":(1150,205),"body":(1232,150),"faith":(1205,240),"relationships":(1150,155)}
CROP=(232,0,792,1536)          # same box for all four
OUT_H=600
def jag_line(w,y,seed,amp=16,step=18):
    """A fracture: a slow tilt, sharp teeth every few pixels, and one or two deep chips."""
    r=random.Random(seed); x=np.arange(w,dtype=np.float32)
    tilt=(x-w/2)/w*r.uniform(-amp,amp)*1.4
    xs=[0.0]
    while xs[-1]<w: xs.append(xs[-1]+r.choice([3,5,8,11,16,22,30]))
    vals=[];v=0.0
    for _ in xs: v=v*.55+r.gauss(0,amp*.35); vals.append(v)
    teeth=np.interp(x,xs,vals)
    line=y+tilt+teeth
    for _ in range(r.randint(1,2)):
        c=r.uniform(.25,.75)*w; wd=r.uniform(.06,.14)*w; dp=r.uniform(.8,1.6)*amp
        line+=dp*np.clip(1-np.abs(x-c)/wd,0,1)**1.5
    return line
def stage(src,name,k):
    yb,yt=GEO[name]; a=np.asarray(src).astype(np.float32); H,W=a.shape[:2]
    a=np.clip((a-18)*255/237,0,255)   # true black ground, so it matches the page
    if k==10: out=a
    else:
        y=yb-38 if k==0 else yb-(yb-yt)*k/9
        edge=jag_line(W,y,hash((name,k))%10_000,amp=12 if k==0 else 20)
        Y=np.arange(H)[:,None]
        solid=(Y>=edge[None,:]).astype(np.float32)
        solid=np.asarray(Image.fromarray((solid*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)/255
        ghost=a*0.07
        out=a*solid[...,None]+ghost*(1-solid[...,None])
        # the broken face: a lit rim on the edge, a soft shadow just below it
        d=Y-edge[None,:]
        rim=np.clip(1-np.abs(d-1.0)/1.6,0,1)
        shade=np.clip(1-np.abs(d-7)/6,0,1)*0.45
        lit=(a.mean(axis=2,keepdims=True)>40).astype(np.float32)  # only on stone, not the black ground
        out=out*(1-shade[...,None]*lit)+np.minimum(255,out+90)*rim[...,None]*lit*0.0+(255-out)*rim[...,None]*lit*0.45
    im=Image.fromarray(np.clip(out,0,255).astype(np.uint8)).crop(CROP)
    w=round(im.width*OUT_H/im.height)
    return im.resize((w,OUT_H),Image.LANCZOS)
for name in GEO:
    src=Image.open(f"art/pillars/{name}-whole.webp").convert("RGB")
    for k in range(11):
        stage(src,name,k).save(f"web/assets/pillars/{name}-{k:02d}.webp",quality=80,method=6)
print("done")
