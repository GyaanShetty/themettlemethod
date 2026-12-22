import json,subprocess,sys
def run(spec,out):
    segs=spec['segs'];music=spec.get('music','music.wav')
    starts=[];t=0
    for s in segs:
        d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',s['f']]));starts.append(t);t+=d
    total=t
    open('/tmp/l.txt','w').write(''.join(f"file '{__import__('os').path.abspath(s['f'])}'\n" for s in segs))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/l.txt','-c','copy','/tmp/cat.mp4'],check=True)
    # transitions overlay at cuts
    trs=[starts[i]-0.5 for i,s in enumerate(segs) if s.get('tr')]
    inputs=['-i','/tmp/cat.mp4'];fc='';last='0:v'
    for k,ts in enumerate(trs):
        inputs+=['-itsoffset',f'{ts:.3f}','-i','transition.mov'];fc+=f"[{last}][{k+1}:v]overlay=eof_action=pass[v{k}];";last=f'v{k}'
    # audio
    ai=len(trs)+1;amix=[]
    for i,s in enumerate(segs):
        for v,off in s.get('vo',[]):
            inputs+=['-i',v];ms=int((starts[i]+off)*1000);fc+=f"[{ai}:a]aresample=44100,adelay={ms}|{ms}[a{ai}];";amix.append(f'[a{ai}]');ai+=1
    for ts in trs:
        inputs+=['-i','thud.wav'];ms=int(ts*1000);fc+=f"[{ai}:a]aresample=44100,volume=0.55,adelay={ms}|{ms}[a{ai}];";amix.append(f'[a{ai}]');ai+=1
    inputs+=['-i',music];fc+=f"[{ai}:a]aresample=44100,atrim=0:{total:.2f},volume=0.13,afade=t=out:st={total-2:.2f}:d=2[a{ai}];";amix.append(f'[a{ai}]')
    fc+=''.join(amix)+f"amix=inputs={len(amix)}:normalize=0,alimiter=limit=0.95[aout]"
    subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc,'-map',f'[{last}]','-map','[aout]','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','192k','-t',f'{total:.2f}','-movflags','+faststart',out],check=True)
    print(out,round(total,2))
if __name__=='__main__': run(json.load(open(sys.argv[1])),sys.argv[2])
