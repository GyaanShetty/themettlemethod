import sys,glob,subprocess,re,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
for f in sorted([f for a in sys.argv[1:] for f in glob.glob(f"final/{a}*/*.mp4")]):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1];P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1]
    d=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration,nb_frames,width,height','-of','csv=p=0',f],text=True).strip()
    print(f.split('/')[-1],d,'LUFS',I,'peak',P)
    if 'music-A' in f:
        x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-']),np.float32)
        print('   ',' '.join(s.text.strip() for s in m.transcribe(x,beam_size=1)[0]))
