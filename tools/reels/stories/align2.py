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
P='a1_2 a2_0 a3_1 a4_2 a5_2 b1_0 b2_0 b3_0 b4_0 b5_2 b6_1 c1_1 c2_2 c3_0 c4_0 c5_2 c6_1 d1_1 d2_0 d3_1 e1_2 e2_0 e3_0 e4_1 e5_1 f1_2 f2_0 f3_1 f4_2 f5_0 g1_1 g2_1 g3_1 g4_2 g5_1 i1_2 i2_1 i3_1 i4_2 i5_2 j1_2 j2_0 j3_1 l1_0 l2_2 l3_2 l4_0 l4_1 l4_2 l5_0 l5_1 l5_2'.split()
for f in 'l4_r1 l5_r3'.split(): run(f[:2],tight(load(f'vo2/{f}.mp3',SR)))
for f in []: run(f if f[0]=='l' and f[1] in '45' else f[:2],tight(load(f'vo/{f}.mp3',SR)))
run('out',tight(load('../k3/vo/b6_00.mp3',SR)))
C=lambda hp,lp,nr:f'highpass=f={hp},afftdn=nr={nr}:nf=-30,equalizer=f=2600:t=q:w=1:g=3,lowpass=f={lp},acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3'
SEG_=dict(nh=('sp4/nehru',C(130,5200,10),[[154.0,155.12],[155.86,158.75]]),
 m1=('sp4/michelle',C(90,9000,6),[[141.05,143.3],[144.9,151.75]]),m2=('sp4/michelle',C(90,9000,6),[[259.38,260.45],[262.6,265.15],[266.55,267.3],[268.18,269.05],[269.98,270.95]]),
 wr=('sp5/wilma',C(120,6500,8),[[227.24,230.7],[230.9,233.72]]),
 r1=('sp5/apollo13',C(250,4200,8),[[27.0,32.1]]),r2=('sp5/apollo13',C(250,4200,8),[[261.6,263.7],[265.3,266.45],[268.2,270.2]]),
 k1=('sp4/chawla',C(90,8000,5),[[27.9,34.1],[34.7,36.85]]),
 o1=('sp4/oprah',C(80,10000,4),[[154.85,158.3],[158.36,165.45]]),o2=('sp4/oprah',C(80,10000,4),[[127.5,133.25]]))
for k,(f,af,cuts) in []:
    y=[]
    for a,b in cuts:
        z=load(f+'.mp3',SR,['-ss',str(a),'-t',str(b-a)],af);q=np.linspace(0,1,700);z[:700]*=q;z[-700:]*=q[::-1];y.append(z)
    run(k,np.concatenate(y))
d=json.load(open('words.json'));d.pop('out');d.update(o);[d.pop(k) for k in list(d) if '_' in k]
json.dump(d,open('words.json','w'))
env={}
for k in d:
    x=load(f'wav/{k}.wav',SR);h=SR//30;r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x),h)]);env[k]=[round(float(v),2) for v in r/r.max()]
json.dump(env,open('env.json','w'))
