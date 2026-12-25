import numpy as np,json,wave,subprocess
SR=44100;N=33*SR;R=np.random.default_rng(4);WD=json.load(open('words.json'));S=[0,.2,1.65,4.45,13.15,19.65,23.9,28.75]
w=lambda k,i:S[k]+WD[f'k{k}']['w'][i][1]
fx=np.zeros(N);vo=np.zeros(N)
def add(b,x,t,g=1):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:N-i];b[i:i+len(x)]+=x*g
def bp(n,lo,hi):
    X=np.fft.rfft(R.standard_normal(n));f=np.fft.rfftfreq(n,1/SR);X*=np.exp(-(f/hi)**4)*(1-np.exp(-(f/lo)**4));x=np.fft.irfft(X,n);return x/np.abs(x).max()
def boom(d=.7,f0=95,f1=38):
    t=np.arange(int(d*SR))/SR;f=f1+(f0-f1)*np.exp(-t*18);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5.5);c=bp(len(t),900,4000)*np.exp(-t*90)*.35;return x+c
def tick():
    n=int(.07*SR);t=np.arange(n)/SR;return bp(n,1500,7000)*np.exp(-t*85)
def whoosh(d=.34):
    n=int(d*SR);u=np.linspace(0,1,n);return (bp(n,300,1400)*(1-u)+bp(n,900,5000)*u)*np.sin(np.pi*u**1.8)**2
def glass(d=1.0):
    n=int(d*SR);t=np.arange(n)/SR;x=bp(n,2500,11000)*np.exp(-t*14)
    for _ in range(38):
        o=R.random()**2*.6;f=R.uniform(2200,8200);k=np.clip(t-o,0,None);x+=.16*np.sin(2*np.pi*f*k)*np.exp(-k*R.uniform(18,45))*(t>=o)
    return x
def rip(d=.5):
    n=int(d*SR);u=np.linspace(0,1,n);am=np.repeat(R.random(n//220+1),220)[:n];return bp(n,1200,8000)*am*np.sin(np.pi*u)**.5
def riser(d=.6):
    n=int(d*SR);u=np.linspace(0,1,n);return bp(n,500,5000)*u**3
for k in range(1,8):
    a=wave.open(f'vo/t{k}.wav');add(vo,np.frombuffer(a.readframes(a.getnframes()),'<i2')/32768,S[k])
B=boom()
for t,g in[(w(1,3),.55),(w(2,6),.8),(w(3,13),.55),(w(3,21),.5),(w(4,3),.45),(w(4,4),.95),(w(4,8),.9),(w(4,14),.5),(w(5,4),1.),(w(6,6),.55),(w(6,8),.6),(28.2,.9)]:add(fx,B,t,g)
for t in[1.58,w(2,3)-.04,4.4,w(3,5)-.04,w(3,8)-.05,w(3,10)-.03,w(3,12)-.05,w(3,14)-.05,13.1,19.6,w(5,5)-.05,23.82,w(6,4)-.05,w(6,7)-.06]:add(fx,whoosh(),t-.22,.16)
T=[w(1,0),w(1,2),w(2,2),w(2,5),w(3,1),w(3,6),w(3,9),w(3,11),w(3,12),w(3,16),w(3,17),w(4,0),w(4,6),w(4,10),w(5,2),w(5,3),w(5,7),w(6,0),w(6,4),w(7,0),w(7,3)]
for t in T:add(fx,tick(),t,.22)
for i in range(24):add(fx,tick(),w(5,8)+.02+i*.026,.13)
for i in range(6):add(fx,boom(.25,140,70),w(6,7)+.1+i*.075,.28)
add(fx,glass(),w(4,4),.42);add(fx,glass(.8),w(4,8),.34)
for i in range(6):add(fx,rip(.4),w(6,3)+.4+i*.04,.12)
for t in[w(2,6),w(4,4),w(5,4)]:add(fx,riser(),t-.6,.14)
mu=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss','3','-i','../kit/music.wav','-t','33','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)[:N];mu=np.pad(mu,(0,N-len(mu)))
t=np.arange(N)/SR;mu*=np.clip(t/.4,0,1)*np.clip((33-t)/1.6,0,1)
def rms(x):return np.sqrt((x[np.abs(x)>.02]**2).mean())
vo*=.16/rms(vo)
dl=int(.045*SR);ro=vo.copy()
for d,g in[(.061,.10),(.113,.07),(.19,.045)]:n=int(d*SR);ro[n:]+=g*vo[:-n]
MUSIC=0  # no music bed: a popular audio is added in Instagram
x=ro+fx*.5+mu*.13*MUSIC;x=np.tanh(x*1.15)*.9
a=wave.open('mix.wav','wb');a.setparams((1,2,SR,0,'NONE',''));a.writeframes((x*32767).astype('<i2').tobytes());a.close()
