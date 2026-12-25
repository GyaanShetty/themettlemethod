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
last=-9
for t,k,g in sorted(I['EV'],key=lambda e:e[0]):
    if k=='boom':
        if t-last<.16:g*=.45
        last=t;G(t,B,g)
    elif k=='whoosh':G(t,whoosh(),g)
    elif k=='riser':G(t,riser(),g)
    elif k=='glass':G(t,glass(1.2),g);G(t,rip(.6),g*.4)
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
    elif k=='mont':
        for j in range(int(g)):
            G(t+j*.165,boom(.32,120,46),.95 if j%4==0 else .5)
            if j%4==2:G(t+j*.165,clap(),.6)
            G(t+j*.165+.0825,tick(),.3)
        n=int(g*.165*SR);G(t,bp(n,400,6000)*np.linspace(0,1,n)**2.5,.3)
G(TR+.5,B,1.1)
'''
clap=src[src.index('def clap():'):src.index("for k,i,g in [")] if 'def clap' in src else ''
exec(head+body+src[c:])
