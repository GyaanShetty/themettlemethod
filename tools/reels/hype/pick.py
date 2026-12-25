import numpy as np,glob,librosa,warnings,json,os,subprocess
warnings.filterwarnings('ignore')
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8')
def ft(f):
    y,sr=librosa.load(f,sr=16000);p,v,_=librosa.pyin(y,fmin=55,fmax=420,sr=sr,frame_length=1024);q=p[v&~np.isnan(p)];st=12*np.log2(q/np.median(q));r=librosa.feature.rms(y=y)[0];r=r[r>.01]
    c=librosa.feature.spectral_centroid(y=y,sr=sr)[0].mean();t=' '.join(s.text.strip() for s in m.transcribe(y.astype(np.float32))[0])
    return np.median(q),st.std(),np.percentile(st,95)-np.percentile(st,5),20*np.log10(np.percentile(r,95)/np.percentile(r,20)),c,len(y)/sr,t
for f in ['../k1/vo/k2.mp3','../k2/vo/m4.mp3']: print('OLD',os.path.basename(f),*[round(float(x),1) for x in ft(f)[:6]])
for f in sorted(glob.glob('vo/b*.mp3')):
    r=ft(f);print(os.path.basename(f)[:-4],*[round(float(x),1) for x in r[:6]],r[6])
