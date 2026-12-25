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
P='ar1_2 ar2_1 ar3_1 ar4_1 ar5_0 bf1_0 bf2_2 bf3_2 bf4_2 bf5_2 bf6_0 db1_1 db2_0 db3_0 db4_0 db5_1 db6_2 do1_1 do2_1 do3_2 do4_0 do5_0 do6_1 he1_0 he2_0 he3_1 he4_0 he5_2 kj1_2 kj2_1 kj3_1 kj4_1 kj5_2 kj6_1 mo1_2 mo2_2 mo3_0 mo4_1 mo5_1 mo6_2 ra1_0 ra2_0 ra3_2 ra4_0 ra5_0 ra6_1 si1_2 si2_0 si3_2 si4_0 si5_1 si6_1 vi1_0 vi2_0 vi3_2 vi4_1 vi5_1 vi6_0'.split()
for f in P: run(f[:3],tight(load(f'vo/{f}.mp3',SR)))
run('out',tight(load('../k3/vo/b6_00.mp3',SR)))
C=lambda hp,lp,nr:f'highpass=f={hp},afftdn=nr={nr}:nf=-30,equalizer=f=2600:t=q:w=1:g=3,lowpass=f={lp},acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3'
SEG=dict(an1=('sp/keller',C(120,6000,14),[[53.25,57.4],[57.7,60.35],[61.75,65.6]]),an2=('sp/keller',C(120,6000,14),[[66.5,71.45]]),
 hk1=('sp/keller',C(120,6000,14),[[180.9,186.7]]),
 nb=('sp/billy',C(180,5200,12),[[105.2,109.9],[110.2,113.0]]),
 gf=('sp/glenn',C(250,4600,10),[[150.6,152.8],[155.3,157.4]]),
 gv1=('sp/glover2',C(70,12000,3),[[107.3,109.68],[109.72,111.0]]),gv2=('sp/glover2',C(70,12000,3),[[114.75,117.4]]))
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
