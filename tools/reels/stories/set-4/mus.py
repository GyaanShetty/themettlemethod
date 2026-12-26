# mix each finished reel with two licence-free tracks: python3 mus.py reel...
import subprocess,sys,json,os,librosa,numpy as np
N={**json.load(open('../k6/as/assets.json')).get('names',{}),**json.load(open('as/assets.json'))['names'],'516':['Hope and Kindness','Folk','Diego Nava','PT2M0S']}
M=dict(enough=(957,545),goggins=(126,552),braille=(595,613),wiseman=(148,657),fog=(140,612),gold=(738,1183),viv=(580,130),emperor=(281,471),father=(443,617),rubio=(682,162),young=(23,49),wait=(973,113),coleman=(872,288),walk=(135,801),kim=(51,124),marks=(519,1117),dyson=(47,989),ten=(516,691),seneca=(671,871),ambedkar=(706,623))
F=dict(enough='31-you-did-enough',goggins='32-mile-75',braille='33-six-dots',wiseman='34-he-showed-up',fog='35-keep-swimming',gold='36-the-gold-rate',viv='37-five-words',emperor='38-get-up-emperor',father='39-reached',rubio='40-the-nervous-kid',young='41-the-farmer',wait='42-press-start',coleman='43-she-learned-french',walk='44-go-for-a-walk',kim='45-chapter-one',marks='46-not-the-number',dyson='47-attempt-5127',ten='48-ten-years',seneca='49-three-am',ambedkar='50-the-boy-with-the-sack')
TP=dict(goggins=['gt1','gt2'],wiseman=['wt0','wt1'],rubio=['ut1','ut2'],kim=['kt1'])
def src(i):
    for d in('as','../k6/as'):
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
