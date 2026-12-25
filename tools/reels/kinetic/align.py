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
T={x['id']:x['text'] for x in json.load(open('/home/claude/rf/assets-src/reel/vo.json'))}
def run(k,x):
    save(f'vo/{k}.wav',x);W=words(f'vo/{k}.wav');o[k]=dict(d=len(x)/SR,w=W);print(k,round(len(x)/SR,2),' '.join(f'{i}{a}@{b}' for i,(a,b,c) in enumerate(W)))
for k in T: run(k,tight(load(f'vo/{k}.mp3',SR)))
AF='highpass=f=110,afftdn=nr=16:nf=-30,equalizer=f=2600:t=q:w=1:g=4,lowpass=f=6500,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3'
SEG=json.load(open('jseg.json'))
for k,cuts in SEG.items():
    y=[]
    for a,b in cuts:
        s=load('sp/jfkmoon_0.mp3',SR,['-ss',str(a),'-t',str(b-a)],AF);f=np.linspace(0,1,900);s[:900]*=f;s[-900:]*=f[::-1];y.append(s)
    run(k,np.concatenate(y))
o['out']=dict(d=2.88,w=[]);json.dump(o,open('words.json','w'))
