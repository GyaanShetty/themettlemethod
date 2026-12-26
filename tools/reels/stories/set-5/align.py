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
P=open('picked.txt').read().split()
for f in P: run(f.split('_')[0][:3],tight(load('vo/'+f+'.mp3',SR)))
run('out',tight(load('vo/ou3_1.mp3',SR)))
C=lambda hp,lp,nr:f'highpass=f={hp},afftdn=nr={nr}:nf=-30,equalizer=f=2600:t=q:w=1:g=3,lowpass=f={lp},acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3'
SEG=dict(gt1=('ia/gandhi',C(110,6500,14),[[203.34,206.2],[206.7,209.72],[210.15,213.2]]),
 er1=('ia/eleanor',C(90,7000,12),[[191.42,197.62],[199.2,201.68]]),
 jt1=('ia/jfkau',C(90,8000,8),[[840.92,843.6],[844.46,846.06],[846.66,848.92],[849.5,850.76]]),
 vt1=('ia/voyg',C(90,8000,4),[[65.84,72.3]]))
for k,(f,af,cuts) in SEG.items():
    y=[]
    for a,b in cuts:
        z=load(f+'.mp3',SR,['-ss',str(a),'-t',str(b-a)],af);q=np.linspace(0,1,700);z[:700]*=q;z[-700:]*=q[::-1];y.append(z)
    run(k,np.concatenate(y))
json.dump(o,open('words.json','w'))

env={}
for k in o:
    x=load(f'wav/{k}.wav',SR);h=SR//30;r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x),h)]);env[k]=[round(float(v),2) for v in r/r.max()]
json.dump(env,open('env.json','w'))
