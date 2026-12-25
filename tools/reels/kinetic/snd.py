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
for k in S:add(vo,lev(rd(f'vo/{k}.wav')),S[k])
add(vo,lev(rd('vo/out.wav')),I['OUT'])
# (hits, scene cuts, ticks) by line and word
P=dict(
inversion=dict(hit=[('i1',4,.5),('i2',4,.9),('i3',4,.6),('i3',19,.5),('i4',12,1),('i5',2,.7),('i5',6,.5),('i5',10,.6),('i5',13,.95),('i6',2,.6),('i6',5,.5)],cut=[('i2',0),('i3',0),('i3',7),('i3',11),('i3',14),('i3',18),('i4',0),('i5',0),('i5',3),('i5',8),('i5',12),('i6',0),('i6',3)],tick=[('i1',0),('i1',2),('i2',2),('i3',2),('i3',9),('i3',10),('i4',2),('i4',10),('i5',5),('i6',6)]),
circle=dict(hit=[('c1',6,.7),('c2',2,.5),('c2',5,.6),('c2',8,.6),('c3',4,.8),('c3',10,.6),('c3',14,.45),('c3',20,.9),('c5',1,1),('c5',6,.8)],cut=[('c2',0),('c2',3),('c2',6),('c3',0),('c3',5),('c3',9),('c3',11),('c3',17),('c4',0),('c5',0),('c5',4)],tick=[('c1',0),('c1',2),('c1',7),('c3',1),('c3',7),('c4',0),('c4',3),('c4',7),('c4',9),('c4',11)]),
memento=dict(hit=[('m1',4,1),('m2',4,.45),('m2',10,.85),('m3',0,.4),('m3',7,.6),('m4',4,.5),('m4',8,.5),('m4',11,.8),('m5',0,.5),('m5',1,.5),('m5',6,.7),('m5',8,1)],cut=[('m2',0),('m2',3),('m2',7),('m3',0),('m3',3),('m3',12),('m4',0),('m4',6),('m4',9),('m4',12),('m5',0),('m5',2),('m5',7)],tick=[('m1',0),('m1',2),('m2',1),('m2',5),('m3',1),('m3',6),('m3',14),('m4',5),('m4',14),('m5',4),('m5',9)]),
moon=dict(hit=[('j1',5,.5),('j2',4,.5),('j3',1,.5),('j3',5,.7),('j3',19,.5),('j3',24,1),('j4',2,.4),('j4',9,.6),('j4',15,.6),('j4',21,1)],cut=[('j2',0),('j3',3),('j3',7),('j3',10),('j3',15),('j3',20),('j4',3),('j4',10),('j4',16)],tick=[('j1',0),('j1',2),('j2',2),('j3',9),('j3',13),('j4',7),('j4',13),('j4',19)]))[RID]
B=boom()
for k,i,g in P['hit']:
    add(fx,B,w(k,i),g)
    if g>=.9:add(fx,riser(),w(k,i)-.6,.14)
for k,i in P['cut']:add(fx,whoosh(),w(k,i)-.27,.16)
for k,i in P['tick']:add(fx,tick(),w(k,i),.22)
add(fx,B,TR+.5,.9)
if RID=='inversion':
    for i in range(4):add(fx,tick(),w('i4',5)+i*.2,.35)
    for i in range(12):add(fx,tick(),w('i3',11)+i*.11,.16)
    add(fx,glass(.9),w('i5',10),.3);add(fx,boom(.5,120,45),w('i3',14)+1.0,.8);add(fx,rip(.4),w('i3',19),.2)
if RID=='circle':
    n=int(.75*SR);u=np.linspace(0,1,n);add(fx,bp(n,700,3800)*np.sin(np.pi*u)**.4*(.6+.4*R.random(n//400+1).repeat(400)[:n]),w('c4',2),.12)
    for i in range(7):add(fx,tick(),w('c4',13)+i*.13,.14)
    add(fx,boom(1.2,60,28),w('c2',6)+.1,.6)
if RID=='memento':
    a,b=w('m3',3),w('m3',7)
    for i in range(46):add(fx,tick(),a+(b-a-.12)*i/46,.10)
    for i in range(5):add(fx,tick(),w('m4',0)+i*.36,.3)
    add(fx,boom(.4,300,90),w('m4',11),.4);add(fx,whoosh(.5),w('m5',6)-.1,.3)
if RID=='moon':
    a,b=S['j1'],S['j4']+WD['j4']['d'];n=int((b-a+.5)*SR);x=bp(n,200,2600)*.02;f=int(.25*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);add(vo,x,a-.1)
ro=vo.copy()
if RID!='moon':
    for d,g in[(.061,.10),(.113,.07),(.19,.045)]:n=int(d*SR);ro[n:]+=g*vo[:-n]
x=np.tanh((ro+fx*.5)*1.15)*.9;f=int(.4*SR);x[-f:]*=np.linspace(1,0,f)
a=wave.open(f'mix_{RID}.wav','wb');a.setparams((1,2,SR,0,'NONE',''));a.writeframes((x*32767).astype('<i2').tobytes());a.close();print(round(END*30))
