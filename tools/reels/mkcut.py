import numpy as np,random,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
random.seed(5)
def torn_mask(w,h,j=10):
    m=Image.new('L',(w,h),0);d=ImageDraw.Draw(m);pts=[]
    for x in range(0,w,12):pts.append((x,random.randint(0,j)))
    for y in range(0,h,12):pts.append((w-random.randint(0,j),y))
    for x in range(w,0,-12):pts.append((x,h-random.randint(0,j)))
    for y in range(h,0,-12):pts.append((random.randint(0,j),y))
    d.polygon(pts,fill=255);return m
def halftone(g,cell=5):
    w,h=g.size;a=np.asarray(g.resize((w//cell,h//cell)),float)/255
    o=Image.new('L',(w,h),240);d=ImageDraw.Draw(o)
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            r=(1-a[y,x])*cell*0.75
            if r>0.35:d.ellipse((x*cell+cell/2-r,y*cell+cell/2-r,x*cell+cell/2+r,y*cell+cell/2+r),fill=25)
    return o
def cutout(src,box,out,size,mode,rot=0):
    """mode: news (halftone, inverted engraving), ink (inverted engraving), photo (grayscale)"""
    im=Image.open(src).convert('L').crop(box).resize(size)
    if mode=='news': g=halftone(ImageOps.autocontrast(ImageOps.invert(im),cutoff=2))
    elif mode=='ink': g=ImageOps.autocontrast(ImageOps.invert(im),cutoff=2)
    else: g=ImageOps.autocontrast(im)
    w,h=size;B=16
    paper=Image.new('L',(w+2*B,h+2*B),240);paper.paste(g,(B,B))
    m=torn_mask(w+2*B,h+2*B)
    rgba=Image.merge('RGBA',[paper,paper,paper,m])
    sh=Image.new('RGBA',(w+2*B+40,h+2*B+40),(0,0,0,0));sm=Image.new('L',sh.size,0);sm.paste(m,(26,30))
    sh.putalpha(sm.filter(ImageFilter.GaussianBlur(9)).point(lambda v:v*0.45));sh.alpha_composite(rgba,(20,20))
    sh.rotate(rot,expand=True,resample=Image.BICUBIC).save(out)
F=['marcellus-latin-400-normal.ttf','marcellus-sc-latin-400-normal.ttf','hanken-grotesk-latin-600-normal.ttf']
def ransom(word,out,size=54):
    tiles=[]
    for i,ch in enumerate(word):
        f=ImageFont.truetype(F[(i*2+len(word))%3],size+random.randint(-4,10));inv=random.random()<0.45
        bb=f.getbbox(ch);w=bb[2]-bb[0]+24;h=size+34
        t=Image.new('RGBA',(w,h),(20,20,20,255) if inv else (240,239,234,255));d=ImageDraw.Draw(t)
        d.text((w/2,h/2),ch,font=f,fill=(245,245,240) if inv else (17,17,17),anchor='mm')
        t.putalpha(torn_mask(w,h,4));tiles.append(t.rotate(random.uniform(-7,7),expand=True,resample=Image.BICUBIC))
    W=sum(t.width-4 for t in tiles)+20;H=max(t.height for t in tiles)+10
    o=Image.new('RGBA',(W,H),(0,0,0,0));x=10
    for t in tiles:o.alpha_composite(t,(x,(H-t.height)//2+random.randint(-4,4)));x+=t.width-4
    o.save(out)
if __name__=='__main__':
    L='/home/claude/tmm/web/assets/art/lessons/'
    cutout(L+'first-principles.webp',(120,20,1120,1040),'cut/mind.png',(400,410),'news',-6)
    cutout(L+'stillness.webp',(60,560,900,1090),'cut/faith.png',(420,265),'ink',4)
    cutout(L+'listen-to-understand.webp',(300,120,1600,1000),'cut/rel.png',(420,285),'ink',-4)
