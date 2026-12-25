import numpy as np,subprocess,json,wave
from faster_whisper import WhisperModel
SR=44100
def load(f,sr): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ar',str(sr),'-ac','1','-f','f32le','-']),np.float32).copy()
# tighten: shorten internal silences >0.30s to 0.24s
def tight(x):
    h=441;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);q=e<0.012
    out=[];i=0;n=len(q)
    while i<n:
        j=i
        while j<n and q[j]==q[i]: j+=1
        seg=x[i*h:j*h]
        if q[i] and (j-i)>30:
            k=12*h; a,b=seg[:k].copy(),seg[-k:].copy(); f=np.linspace(1,0,200);a[-200:]*=f;b[:200]*=f[::-1];seg=np.concatenate([a,b])
        out.append(seg);i=j
    return np.concatenate(out)
m=WhisperModel('base.en',device='cpu',compute_type='int8');o={}
for i in range(1,8):
    x=tight(load(f'vo/k{i}.wav',SR));w=wave.open(f'vo/t{i}.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
    s,_=m.transcribe(load(f'vo/t{i}.wav',16000),word_timestamps=True)
    W=[[w.word.strip(),round(float(w.start),2),round(float(w.end),2)] for y in s for w in y.words]
    o[f'k{i}']=dict(d=len(x)/SR,w=W);print(i,round(len(x)/SR,2),' '.join(f'{a}@{b}' for a,b,c in W))
json.dump(o,open('words.json','w'))
