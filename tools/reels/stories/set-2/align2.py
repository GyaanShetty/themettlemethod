import numpy as np,subprocess,json,wave,re
from faster_whisper import WhisperModel
SR=44100
def load(f,sr,a=[],af=None): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error',*a,'-i',f]+(['-af',af] if af else [])+['-ar',str(sr),'-ac','1','-f','f32le','-']),np.float32).copy()
def save(f,x): w=wave.open(f,'wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
def tight(x):
    h=441;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);q=e<0.012;out=[];i=0
    on=np.where(~q)[0];x=x[on[0]*h:(on[-1]+4)*h];q=q[on[0]:on[-1]+4]
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]:j+=1
        s=x[i*h:j*h]
        if q[i] and j-i>30:
            k=12*h;a,b=s[:k].copy(),s[-k:].copy();f=np.linspace(1,0,200);a[-200:]*=f;b[:200]*=f[::-1];s=np.concatenate([a,b])
        out.append(s);i=j
    return np.concatenate(out)
m=WhisperModel('small.en',device='cpu',compute_type='int8');o={}
def words(f):
    s,_=m.transcribe(load(f,16000),word_timestamps=True);return [[w.word.strip(),round(float(w.start),2),round(float(w.end),2)] for y in s for w in y.words]
def run(k,x):
    save(f'wav/{k}.wav',x);W=words(f'wav/{k}.wav');o[k]=dict(d=len(x)/SR,w=W);print(k,round(len(x)/SR,2),' '.join(f'{i}{a}@{b}' for i,(a,b,c) in enumerate(W)))
run('ka1',tight(load('vo2/ka1_r3.mp3',SR)));run('vo4',tight(load('vo2/vo4_r1.mp3',SR)));run('sh6',tight(load('vo2/sh6_r0.mp3',SR)))
C=lambda hp,lp,nr:f'highpass=f={hp},afftdn=nr={nr}:nf=-30,equalizer=f=2600:t=q:w=1:g=3,lowpass=f={lp},acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3'
SEG=dict(nt1=('sp/night',C(280,3400,20),[[29.7,33.4],[34.3,35.1],[37.0,38.5]]),
 nt2=('sp/night',C(280,3400,20),[[40.6,43.0],[43.9,45.0],[46.2,48.0],[48.3,50.2]]),
 kt=('sp/kalam',C(250,3600,14),[[161.85,164.95],[165.75,168.0]]),
 su=('sp/suni',C(90,9000,5),[[238.75,241.2],[247.75,251.42],[251.78,252.35],[253.12,254.32]]))
for k,(f,af,cuts) in SEG.items():
    y=[]
    for a,b in cuts:
        z=load(f+'.mp3',SR,['-ss',str(a),'-t',str(b-a)],af);q=np.linspace(0,1,700);z[:700]*=q;z[-700:]*=q[::-1];y.append(z)
    run(k,np.concatenate(y))

d=json.load(open('words.json'));d.update(o)
def setw(k,ws,ts): d[k]['w']=[[a,t,t+.2] for a,t in zip(ws.split(),ts)]
setw('nt1','When I am no longer even a memory just a name',[.2,.35,1.1,1.3,1.55,2.25,2.55,2.75,3.85,4.5,4.6])
setw('nt2','I hope my voice may perpetuate the great work of my life',[.1,.3,1.35,1.65,2.4,2.65,3.5,3.75,4.4,5.3,5.55,6.1])
for k,ws in dict(sk='I was helped by a party of men who were regardless of themselves and only thinking of the good of the expedition').items():
    W=ws.split();assert len(W)==len(d[k]['w']),len(d[k]['w'])
    for q,a in zip(d[k]['w'],W): q[0]=a
json.dump(d,open('words.json','w'));env={}
for k in d:
    x=load(f'wav/{k}.wav',SR);h=SR//30;r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x),h)]);env[k]=[round(float(v),2) for v in r/r.max()]
json.dump(env,open('env.json','w'))
