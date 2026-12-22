import sys,subprocess,textwrap
from PIL import Image,ImageDraw,ImageFont,ImageFilter
def overlay(lines,out,y=1380,size=76,kicker=None):
    o=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(o)
    F=ImageFont.truetype('marcellus-latin-400-normal.ttf',size);K=ImageFont.truetype('marcellus-sc-latin-400-normal.ttf',34)
    sh=Image.new('RGBA',o.size,(0,0,0,0));ds=ImageDraw.Draw(sh)
    for i,l in enumerate(lines): ds.text((540,y+i*int(size*1.25)),l,font=F,fill=(0,0,0,210),anchor='mm')
    sh=sh.filter(ImageFilter.GaussianBlur(14))
    o=Image.alpha_composite(o,sh);d=ImageDraw.Draw(o)
    for i,l in enumerate(lines): d.text((540,y+i*int(size*1.25)),l,font=F,fill=(250,250,247,255),anchor='mm')
    if kicker: d.text((540,y-110),kicker,font=K,fill=(216,106,95,255),anchor='mm')
    d.text((540,1850),'THE METTLE METHOD',font=K,fill=(250,250,247,190),anchor='mm')
    o.save(out)
def seg(src,ss,dur,lines,out,tint=False,kicker=None,speed=1.0):
    overlay(lines,'/tmp/ov.png',kicker=kicker)
    g="hue=s=0,eq=contrast=1.18:brightness=-0.07" if not tint else "hue=s=0,eq=contrast=1.2:brightness=-0.05,colorchannelmixer=rr=1.0:gg=0.55:bb=0.5"
    vf=f"[0:v]setpts=PTS/{speed},scale=-2:1920,crop=1080:1920,{g},noise=alls=9:allf=t,vignette=PI/4.5,fps=30,trim=duration={dur},setpts=PTS-STARTPTS[v];[v][1:v]overlay,format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-i','/tmp/ov.png','-filter_complex',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','18','-t',str(dur),out],check=True)
if __name__=='__main__':
    M='mx/'
    # first principles
    seg(M+'crowd_0.mp4',1,2.6,['Most men think','by copying.'],'seg_fpA.mp4')
    seg(M+'crowd_2.mp4',1,3.6,['They do what others did,','with small changes.'],'seg_fpB.mp4')
    seg(M+'writing_1.mp4',1,4.5,['A student believes he needs','expensive coaching.'],'seg_fpF.mp4',kicker='FOR EXAMPLE')
    # intro
    seg(M+'statue_0.mp4',0.5,2.9,['Every man stands','on four pillars.'],'seg_inA.mp4')
    seg(M+'writing_3.mp4',1,1.4,['One lesson a day'],'seg_inC1.mp4')
    seg(M+'gym_3.mp4',1,1.3,['to rebuild'],'seg_inC2.mp4')
    seg(M+'mountain_0.mp4',1,1.3,['all four.'],'seg_inC3.mp4')
    seg(M+'running_0.mp4',0.5,2.0,['Free.'],'seg_inD1.mp4')
    seg(M+'fire_1.mp4',0.5,1.8,['Daily.'],'seg_inD2.mp4',tint=True)
    seg(M+'ocean_0.mp4',0.5,2.2,['For men who','refuse to drift.'],'seg_inD3.mp4')
