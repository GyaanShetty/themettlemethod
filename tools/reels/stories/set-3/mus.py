# mix each finished reel with two licence-free tracks: python3 mus.py reel...
import subprocess,sys,json,os,librosa,numpy as np
N=json.load(open('../k4/as2/assets.json'))['names']
M=dict(mountain=(565,606),barefoot=(349,963),helen=(714,520),numbers=(621,33),letter=(588,493),visits=(1073,839),sixty=(283,1000),domino=(607,282),arena=(1091,369),doubt=(605,292))
F=dict(mountain='21-the-mountain-man',barefoot='22-barefoot',helen='23-her-hand-on-her-face',numbers='24-get-the-girl',letter='25-one-letter',visits='26-forty-visits',sixty='27-sixty-days',domino='28-then-what',arena='29-the-arena',doubt='30-doubt-is-a-passenger')
TP=dict(barefoot=['nb'],helen=['an1','an2','hk1'],numbers=['gf'],doubt=['gv1','gv2'])
def src(i):
    for d in('as','as2','../k4/as4','../k4/as2','../k4/as'):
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
            fc=(f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,asplit[v][k];[2:a]atrim={s}:{s+T},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-19:TP=-3:LRA=9,aresample=48000,afade=t=in:d=0.5,afade=t=out:st={T-1.6}:d=1.6{dk}[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=320[d];[v][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.85:level=false[a]")
            subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',f'mix_{r}.wav','-i',f,'-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(T),'-movflags','+faststart',f'{o}/{F[r]}-music-{L}.mp4'],check=True)
