import cv2,numpy as np
from rembg import new_session,remove
S=new_session('u2net_human_seg');S2=new_session('u2net')
J=dict(bes=('as/img/bessie-coleman-first-african-american-pilot-gpn-2004-00027.jpg',None,S),bee=('as/img/beethoven.jpg',(.0,.05,1,1),S),dar=('as/img/charles-darwin-by-julia-margaret-cameron-2.jpg',None,S),
amb=('as/img/dr-bhimrao-ambedkar.jpg',None,S),amy=('as/img/young-ambedkar.jpg',(.02,.01,.97,1),S),bra=('as/img/louis-braille-portrait_3.jpg',(.12,.2,.88,.84),S),marc=('as/img/marcus-aurelius-metropolitan-museum.jpg',None,S2),marh=('as/img/marcus-aurelius-bust-marble_0.jpg',None,S2),
viv=('as/img/swami-vivekananda-jaipur.jpg',None,S),viv2=('as/img/swami-vivekananda-1893-scanned-image.jpg',(.02,0,1,.97),S))
for k,(f,c,s) in J.items():
    i=cv2.imread(f)
    if c: h,w=i.shape[:2];i=i[int(c[1]*h):int(c[3]*h),int(c[0]*w):int(c[2]*w)]
    m=remove(i,session=s,only_mask=True,post_process_mask=True)
    sc=1500/i.shape[0];i=cv2.resize(i,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC if sc>1 else cv2.INTER_AREA);m=cv2.resize(m,(i.shape[1],i.shape[0]),interpolation=cv2.INTER_CUBIC);m=cv2.GaussianBlur(m,(0,0),2.2);m=np.clip((m.astype(np.float32)-110)*6,0,255).astype(np.uint8)
    g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY);lo,hi=np.percentile(g[m>200],(1,99));g=np.clip((g.astype(np.float32)-lo)/(hi-lo),0,1);g=np.power(g,.95)
    # soft newspaper dots, 45 degrees
    H,W=g.shape;y,x=np.mgrid[0:H,0:W].astype(np.float32);p=7.;u=(x+y)/p;v=(x-y)/p;d=(np.cos(u*np.pi)*np.cos(v*np.pi)+1)/2
    ht=np.clip((g-.5+(d-.5)*.55)*2.3+.5,0,1);o=g*.62+ht*.38
    P=26;m=cv2.copyMakeBorder(m,P,P,P,P,cv2.BORDER_CONSTANT);o=cv2.copyMakeBorder(o,P,P,P,P,cv2.BORDER_CONSTANT)
    # keyline: slightly irregular paper edge
    ed=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));n=cv2.GaussianBlur(np.random.default_rng(3).random(ed.shape).astype(np.float32),(0,0),14);n=(n-n.min())/(n.max()-n.min());ed=cv2.GaussianBlur(ed,(0,0),4).astype(np.float32)/255;ed=np.clip((ed-(.3+n*.4))*9,0,1)
    a=m.astype(np.float32)/255;c=np.clip(.965*(1-a)+(o*.93+.035)*a,0,1);A=np.maximum(ed,a)
    # flat cut at the photo's own bottom
    cv2.imwrite(f'cut/{k}.png',np.dstack([c*255]*3+[A*255]).astype(np.uint8));print(k,o.shape,round(a.mean(),2))
