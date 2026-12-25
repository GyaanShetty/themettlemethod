import cv2,numpy as np
from rembg import new_session,remove
S=new_session('u2net_human_seg');S2=new_session('u2net')
J=dict(ram=('as3/img/srinivasa-ramanujan-opc-2-cleaned.jpg',None,S),ram1=('as3/img/srinivasa-ramanujan-opc-1.jpg',None,S),hardy=('as3/img/ghhardy-72.jpg',None,S),
hel=('as3/img/helen-kellera.jpg',None,S),hean=('as3/img/helen-keller-with-anne-sullivan-in-july-1888.jpg',None,S),bik=('as3/img/abebe-bikila-1960-olympics.jpg',(0,.0,.165,.85),S2),
kj=('as/img/katherine-johnson-nasa_1.jpg',None,S),kjd=('as/img/katherine-johnson-nasa_3.jpg',(.55,0,1,1),S),jg=('as/img/john-glenn-friendship-7_0.jpg',(.2,.35,.85,1),S),
tr=('../k5/as/img/theodore-roosevelt-speaking-1910_1.jpg',(.33,.1,.62,.98),S),tr4=('../k5/as/img/theodore-roosevelt-speaking-1910_4.jpg',(.12,.12,.68,.98),S))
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
