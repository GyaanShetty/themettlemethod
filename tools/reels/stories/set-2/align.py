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
P='ci1_1 ci2_1 ci3_2 ci4_2 ci5_1 ha1_0 ha2_1 ha3_1 ha4_0 ha5_0 ha6_1 ka2_0 ka3_0 ka4_1 ka5_1 ka6_0 na1_0 na2_0 na3_1 na4_1 na5_1 pa1_1 pa2_1 pa3_1 pa4_1 pa5_0 pa6_0 ph1_2 ph2_1 ph3_0 ph4_0 ph5_1 sh1_0 sh2_2 sh3_0 sh4_1 sh5_1 su1_1 su2_1 su3_0 su4_2 su5_0 su6_0 tw1_0 tw2_1 tw3_1 tw4_1 tw5_0 tw6_1 tw7_2 vo1_1 vo2_0 vo3_1 vo5_0 vo6_2'.split()
for f in P: run(f[:3],tight(load(f'vo/{f}.mp3',SR)))
run('out',tight(load('../k3/vo/b6_00.mp3',SR)))
C=lambda hp,lp,nr:f'highpass=f={hp},afftdn=nr={nr}:nf=-30,equalizer=f=2600:t=q:w=1:g=3,lowpass=f={lp},acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3'
SEG=dict(nt1=('sp/night',C(280,3400,20),[[30.15,33.2],[34.0,35.7],[37.1,39.3]]),
 nt2=('sp/night',C(280,3400,20),[[40.3,43.3],[44.2,46.0],[46.4,48.5],[48.7,50.2]]),
 sk=('sp/shack',C(220,4500,16),[[205.2,208.0],[208.75,210.9],[211.2,214.2]]),
 pi1=('sp/pichai',C(90,8000,5),[[15.7,22.0]]),pi2=('sp/pichai',C(90,8000,5),[[27.0,34.75]]),
 kt=('sp/kalam',C(250,3600,14),[[160.8,168.3]]),
 hk=('sp/hawk',C(100,7000,10),[[226.9,229.2]]),
 su=('sp/suni',C(90,9000,5),[[238.75,241.2],[247.75,251.12],[251.78,252.35],[253.12,254.32]]))
for k,(f,af,cuts) in SEG.items():
    y=[]
    for a,b in cuts:
        z=load(f+'.mp3',SR,['-ss',str(a),'-t',str(b-a)],af);q=np.linspace(0,1,700);z[:700]*=q;z[-700:]*=q[::-1];y.append(z)
    run(k,np.concatenate(y))
json.dump(o,open('words.json','w'))
