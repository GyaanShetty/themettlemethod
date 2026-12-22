import numpy as np, wave, sys
sr=44100; dur=float(sys.argv[1]) if len(sys.argv)>1 else 40
t=np.arange(int(sr*dur))/sr
def tone(f,amp,lfo=0.07,ph=0):
    v=np.zeros_like(t)
    for h,a in [(1,1),(2,.35),(3,.15),(4,.06)]:
        det=1+0.0015*np.sin(2*np.pi*0.05*t+h)
        v+=a*np.sin(2*np.pi*f*h*det*t+ph)
    return amp*v*(0.75+0.25*np.sin(2*np.pi*lfo*t+ph))
# D minor: chords change every 8s: Dm, Bb, F, C (pad), low D drone throughout
chords=[[146.83,174.61,220.0],[116.54,146.83,174.61],[130.81,174.61,220.0],[130.81,164.81,196.0]]
x=tone(73.42,0.5,0.05)
seg=8.0
for i,c in enumerate(chords*int(dur//32+1)):
    s=i*seg
    if s>=dur: break
    env=np.clip((t-s)/3,0,1)*np.clip((s+seg+3-t)/3,0,1)
    for j,f in enumerate(c): x+=env*tone(f,0.22,0.09+j*0.02,j)
# soft noise air
x+=np.convolve(np.random.randn(len(t)),np.ones(200)/200,'same')*0.02
# simple reverb: multi-tap feedback
y=x.copy()
for d,g in [(0.137,.35),(0.211,.3),(0.329,.25),(0.517,.2),(0.79,.15)]:
    n=int(d*sr); y[n:]+=g*x[:-n]
y*=np.clip(t/3,0,1)*np.clip((dur-t)/4,0,1)
y=y/np.max(np.abs(y))*0.8
st=np.stack([y,np.roll(y,300)],1)
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
