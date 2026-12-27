# mix each finished reel with two licence-free tracks: python3 mus.py reel...
import subprocess,sys,json,os,librosa,numpy as np
N=json.load(open('as/assets.json'))['names']
M=dict(year27=(126,369),voyager=(570,633),sari=(21,806),petrov=(890,563),winton=(845,592),land=(716,615),onoda=(538,122),zeno=(717,571),wald=(609,464),beethoven=(688,577),maybe=(863,138),akhwari=(955,566),jo=(542,712),nachiketa=(18,109),semmelweis=(715,585),gandhi=(681,593),cave=(540,584),doss=(1081,573),payeng=(594,139),ashoka=(625,525),hachiko=(649,586))
F=dict(year27='71-the-whole-year-free',voyager='51-keep-sending',sari='52-the-second-sari',petrov='53-five-missiles',winton='54-the-attic',land='55-one-more-field',onoda='56-the-war-is-over',zeno='57-the-shipwreck',wald='58-who-is-missing',beethoven='59-make-it-anyway',maybe='60-maybe',akhwari='61-he-came-last',jo='62-she-kept-them',nachiketa='63-one-question',semmelweis='64-wash-your-hands',gandhi='65-the-cold-platform',cave='66-only-shadows',doss='67-one-more',payeng='68-one-tree',ashoka='69-the-king-who-stopped',hachiko='70-he-waited')
TP=dict(voyager=['vt1'],petrov=['jt1'],gandhi=['gt1'],ashoka=['er1'])
def src(i):
    for d in('as',):
        f=f'{d}/music/{i}.mp3'
        if os.path.exists(f):return f
def off(f,T,pk):
    y,sr=librosa.load(f,sr=8000);r=librosa.feature.rms(y=y,frame_length=8000,hop_length=8000,center=False)[0];n=int(T)+1
    if len(r)<n+2:return 0
    u=np.arange(n)/n;tg=np.where(u<pk,.45+.55*(u/pk)**2,1);tg[-3:]=.6;b=(-9,0)
    for o in range(0,len(r)-n-1):
        s=r[o:o+n];sc=float(np.corrcoef(s,tg)[0,1])+.7*float(s.mean()/r.max())-(1 if s.min()<.12*r.max() else 0);b=max(b,(sc,o))
    return b[1]
if __name__=='__main__':
    for r in sys.argv[1:]:
        p=json.load(open(f'plan_{r}.json'));T=p['END'];pk=(p['TR0']/30-2.5)/T;o=f'final/{F[r]}';os.makedirs(o,exist_ok=True);v=f'seg/{r}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',f'mix_{r}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','-ac','2','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{o}/{F[r]}-no-music.mp4'],check=True)
        WD=json.load(open('words.json'));dk=','.join(f"volume=.35:enable='between(t,{p['S'][k]-.1:.2f},{p['S'][k]+WD[k]['d']+.05:.2f})'" for k in TP.get(r,[]))
        dk=dk and ','+dk
        for L,i in zip('AB',M[r]):
            f=src(i);s=off(f,T,pk);nm=N[str(i)];print(r,L,i,nm[0],'by',nm[2],'from',s,'s')
            fc=(f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,asplit[v][k];[2:a]atrim={s}:{s+T},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-19:TP=-3:LRA=9,aresample=48000,afade=t=in:d=0.5,afade=t=out:st={T-1.6}:d=1.6{dk}[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=320[d];[v][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit={os.environ.get("LIM","0.85")}:level=false[a]")
            subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',f'mix_{r}.wav','-i',f,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(T),'-movflags','+faststart',f'{o}/{F[r]}-music-{L}.mp4'],check=True)
