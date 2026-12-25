import numpy as np,json,wave,subprocess,sys
SR=44100;RID=sys.argv[1];I=json.loads(subprocess.check_output(['python3','cap.py',RID,'info']));S=I['S'];WD=json.load(open('words.json'));END=I['END'];TR=I['TR0']/30;N=int(END*SR);R=np.random.default_rng(4)
w=lambda k,i:S[k]+WD[k]['w'][i][1]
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

def rd(f):a=wave.open(f);return np.frombuffer(a.readframes(a.getnframes()),'<i2')/32768
def lev(x):return x*.16/np.sqrt((x[np.abs(x)>.02]**2).mean())
for k in S:add(vo,lev(rd(f'wav/{k}.wav'))*(1.08 if k[0]=='h' else 1),S[k])
add(vo,lev(rd('wav/out.wav')),I['OUT'])
B=boom();G=lambda t,x,g:add(fx,x,t,g)
def clap():
    n=int(.18*SR);t=np.arange(n)/SR;return bp(n,900,5200)*np.exp(-t*26)
for k,i,g in [('h1',11,.9),('f1',7,.8),('f1',10,.5),('h2',3,.7),('h2',10,.9),('r1',2,.8),('r1',3,.8),('r1',5,1.1),('h3',0,.7),('h3',9,.6),('o1',4,.45),('o1',13,.8),('o1',17,.9),('o1',21,.6),('h4',4,.5),('h4',8,.8),('h4',9,.9),('n1',2,.5),('n1',7,.7),('n1',8,.9),('n1',10,.7),('h5',1,.9),('h5',4,1.25)]:
    G(w(k,i)-.02,B,g)
    if g>=.9:G(w(k,i)-.62,riser(),.16)
for k,i in [('h1',3),('h1',5),('h1',7),('h1',9),('f1',0),('f1',5),('f1',9),('h2',0),('h2',5),('h2',8),('r1',0),('r1',4),('h3',0),('h3',2),('h3',3),('h3',7),('o1',0),('o1',8),('o1',11),('o1',14),('o1',19),('h4',0),('h4',6),('n1',0),('n1',4),('n1',6),('h5',0),('h5',3)]:G(w(k,i)-.26,whoosh(),.17)
for j in range(5):  # heartbeat
    for d,g in((0,.7),(.16,.45)):G(.05+j*.78+d,boom(.3,70,42),g)
G(w('r1',2),glass(1.1),.28);G(w('r1',5),glass(1.2),.32);G(w('r1',2),rip(.7),.16)
# the real Berlin crowd, from the same recording
c=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss','2062.7','-t','3.2','-i','sp/reagan.mp3','-ar',str(SR),'-ac','1','-f','f32le','-']),np.float32).astype(float)
c=c/np.sqrt((c**2).mean())*.075*np.clip(np.linspace(0,8,len(c)),0,1)*np.clip(np.linspace(3,0,len(c)),0,1);add(vo,c,S['r1']+4.05)
G(S['n1']-.1,bp(int(2.2*SR),40,420)*np.exp(-np.linspace(0,2.4,int(2.2*SR))),.55)  # launch rumble
M0=S['h5']+WD['h5']['d']-.1;MS=.165
for j in range(14):
    G(M0+j*MS,boom(.32,120,46),.95 if j%4==0 else .5)
    if j%4==2:G(M0+j*MS,clap(),.6)
    G(M0+j*MS+MS/2,tick(),.3)
n=int(2.2*SR);G(M0,bp(n,400,6000)*np.linspace(0,1,n)**2.5,.3)
G(TR+.5,B,1.1)
ro=vo.copy()
for z in [1]:
    for d,g in[(.061,.10),(.113,.07),(.19,.045)]:n=int(d*SR);ro[n:]+=g*vo[:-n]
x=np.tanh((ro+fx*.5)*1.15)*.9;f=int(.4*SR);x[-f:]*=np.linspace(1,0,f)
a=wave.open(f'mix_{RID}.wav','wb');a.setparams((1,2,SR,0,'NONE',''));a.writeframes((x*32767).astype('<i2').tobytes());a.close();print(round(END*30))
