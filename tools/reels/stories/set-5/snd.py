import re
src=open('../k3/snd.py').read()
a=src.index('import numpy');b=src.index('for k,i,g in [');c=src.index('ro=vo.copy()')
head=src[a:b].replace("if k[0]=='h' else 1","if k in I.get('NA',[]) else 1")
body=r'''
def crackle(d=2.0):
    n=int(d*SR);x=bp(n,80,900)*.35;k=R.integers(0,n-400,int(d*26))
    for i in k:x[i:i+300]+=bp(300,1500,9000)*np.exp(-np.arange(300)/50)*R.uniform(.3,1)
    e=np.ones(n);e[-SR//2:]=np.linspace(1,0,SR//2);return x*e
def wind(d=3.0):
    n=int(d*SR);u=np.linspace(0,1,n);return bp(n,90,700)*np.sin(np.pi*u)**1.5*(1+.3*np.sin(u*17))

def hammer():
    n=int(.55*SR);t=np.arange(n)/SR;x=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((2310,.32,16),(3470,.2,22),(5120,.13,30),(1180,.2,14)));return x+bp(n,400,5000)*np.exp(-t*60)*.7+np.sin(2*np.pi*88*t)*np.exp(-t*16)*.8
def clack():
    n=int(.16*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*720*t)*.5+np.sin(2*np.pi*1430*t)*.3)*np.exp(-t*48)+bp(n,900,5000)*np.exp(-t*70)*.6
def step():
    n=int(.13*SR);t=np.arange(n)/SR;return bp(n,120,1300)*np.exp(-t*38)
def water(d=2.0):
    n=int(d*SR);u=np.linspace(0,1,n);return bp(n,500,3800)*(.5+.5*np.sin(u*23+np.sin(u*9)*3))*np.sin(np.pi*u)**.6*.6
def crowd(d=2.4):
    n=int(d*SR);u=np.linspace(0,1,n);m=np.interp(np.arange(n),np.linspace(0,n,int(d*14)),R.random(int(d*14)));return bp(n,220,1500)*(.55+.45*m)*np.sin(np.pi*u)**.5
def bell():
    n=int(1.9*SR);t=np.arange(n)/SR;return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((523,.5,2.2),(1046,.25,3),(1571,.16,4),(2093,.1,6)))
last=-9
for t,k,g in sorted(I['EV'],key=lambda e:e[0]):
    if k=='boom':
        if t-last<.16:g*=.45
        last=t;G(t,B,g)
    elif k=='whoosh':G(t,whoosh(),g)
    elif k=='riser':G(t,riser(),g)
    elif k=='glass':G(t,glass(1.2),g);G(t,rip(.6),g*.4)
    elif k=='rip':G(t,rip(.45),g)
    elif k=='hammer':G(t,hammer(),g)
    elif k=='clack':G(t,clack(),g)
    elif k=='bell':G(t,bell(),g)
    elif k=='water':G(t,water(),g)
    elif k=='crowd':G(t,crowd(),g)
    elif k=='steps':
        for j in range(9):G(t+j*.27,step(),g*(1 if j%2 else .8))
    elif k=='crackle':G(t,crackle(),g)
    elif k=='pencil':
        n=int(.62*SR);u=np.linspace(0,1,n);am=np.abs(np.sin(2*np.pi*6.5*u*.62+R.random()))**.6*(.6+.4*np.repeat(R.random(n//400+1),400)[:n]);G(t,bp(n,1800,7500)*am*np.sin(np.pi*u)**.4,g)
    elif k=='wind':G(t,wind(),g)
    elif k=='rumble':G(t-.1,bp(int(3*SR),40,420)*np.exp(-np.linspace(0,2.6,int(3*SR))),g)
    elif k=='ticks':
        for j in range(12):G(t+j*.5,tick(),g*(1-j*.05))
    elif k=='heart':
        for j in range(5):
            for d,q in((0,.8),(.17,.5)):G(t+j*.8+d,boom(.3,70,42),q*g)
    elif k=='train':
        for j in range(16):G(t+j*.21,bp(int(.2*SR),90,900)*np.exp(-np.arange(int(.2*SR))/SR*16),g*(1 if j%4<2 else .4))
    elif k=='alarm':
        n=int(3.2*SR);u=np.arange(n)/SR;f=420+170*np.sin(2*np.pi*.45*u-1.4);G(t,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.linspace(0,1,n))**.4*.35,g)
    elif k=='rain':
        n=int(3.4*SR);G(t,bp(n,1200,7000)*np.sin(np.pi*np.linspace(0,1,n))**.5*.4,g)
    elif k=='mont':
        for j in range(int(g)):
            G(t+j*.165,boom(.32,120,46),.95 if j%4==0 else .5)
            if j%4==2:G(t+j*.165,clap(),.6)
            G(t+j*.165+.0825,tick(),.3)
        n=int(g*.165*SR);G(t,bp(n,400,6000)*np.linspace(0,1,n)**2.5,.3)
G(TR+.5,B,.5)
_n=int(1.1*SR);_t=np.arange(_n)/SR;_ir=R.standard_normal(_n)*np.exp(-_t*5.2);_ir=np.convolve(_ir,np.ones(6)/6,'same');_ir/=np.sqrt((_ir**2).sum());_L=1<<int(np.ceil(np.log2(len(fx)+_n)));fx=fx+.16*np.fft.irfft(np.fft.rfft(fx,_L)*np.fft.rfft(_ir,_L),_L)[:len(fx)]
'''
clap=src[src.index('def clap():'):src.index("for k,i,g in [")] if 'def clap' in src else ''
exec(head+body+src[c:])
