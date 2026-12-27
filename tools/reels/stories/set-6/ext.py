import json,subprocess,os,sys,glob,collections
from concurrent.futures import ThreadPoolExecutor
RS=sys.argv[1:] or 'voyager sari petrov winton land onoda zeno wald beethoven maybe akhwari jo nachiketa semmelweis gandhi cave doss payeng ashoka hachiko'.split()
OWN=set('yr fo fc tr_ tr_r th wh m_today m_habits m_matrix m_pixels m_money m_list pgh pgv'.split());use=collections.defaultdict(set);jobs={}
for r in RS:
    p=json.loads(subprocess.check_output(['python3','cap.py',r,'plan']));EX=p['EX'];json.dump(p,open(f'plan_{r}.json','w'))
    print(r,round(p['END'],1),'s',len(p['PL']),'shots')
    L=[(x['n'],x['d'],x['o']) for x in p['PL']]+[(n,d,{}) for n,d in p['need']]
    c=collections.Counter(n for n,_,_ in L if n[0] not in '#')
    for n,k in c.items():
        if k>1: print('  repeated in reel',n)
    for n,d,o in L:
        if n[0] in '#@' or n in OWN:continue
        use[n].add(r);jobs[n]=(max(d,jobs.get(n,(0,))[0]),o,EX.get(n))
OWN2=0;ST=json.load(open('lic_state.json'))
for n in use:
    if n not in EX and 'Free' not in ST.get(n,''): print('NOT FREE',n,ST.get(n))
for n,s in use.items():
    if len(s)>1: print('SHARED',n,s)
old=json.load(open('v.json')) if os.path.exists('v.json') else {}
def SZ(f):
    w,h=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],text=True).strip().strip(',').split(',')[:2]);return '1080:1920' if h>=1600 else '810:1440'
def do(n):
    d,o,e=jobs[n];sig=json.dumps([round(d,2),o,e,1 if e and 'wright' in e[0] else 0]);f=f'v/{n}/sig'
    if os.path.exists(f) and open(f).read()==sig:return
    os.makedirs(f'v/{n}',exist_ok=True);[os.remove(x) for x in glob.glob(f'v/{n}/*')]
    T=d+.5
    if e:
        src,ss=e[0]+'.mp4',e[1];den='hqdn3d=2:2:5:5,'
        if e[3]=='win': vf=(f'crop={e[4][0]}:{e[4][1]}:{e[4][2]}:{e[4][3]},' if len(e)>4 else '')+den+'scale=1080:-2:flags=lanczos,'
        else: a,b,x,y=e[4];vf=f'crop={a}:{b}:{x}:{y},'+den+'scale=1080:1330:flags=lanczos,'
        vf+='format=gray,eq=contrast=%s,unsharp=5:5:0.5'%(('1.35:brightness=0.02' if 'billy' in e[0] else '1.2') if 'billy' in e[0] or 'glenn' in e[0] else '1.22')
    else:
        src=f'mx/{n}.mp4';D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]));ss=o.get('ss',1);ss=max(0,min(ss,D-T-.1));sl=''
        if D<T+.1: sl=f'setpts={T/(D-.1):.2f}*PTS,'
        vf=sl+f"crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':(iw-ow)*{o.get('x',.5)}:(ih-oh)/2,format=gray,eq=contrast={o.get('c',1.27)}:brightness={o.get('b',0.0)},scale={SZ(src)}:flags=lanczos,unsharp=5:5:0.45"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-t',str(T),'-vf',vf+',fps=30','-q:v','4',f'v/{n}/%03d.jpg'],check=True);open(f,'w').write(sig)
with ThreadPoolExecutor(2) as x:list(x.map(do,jobs))
for n in jobs:old[n]=len(glob.glob(f'v/{n}/*.jpg'))
old.update({n:len(glob.glob(f'v/{n}/*.jpg')) for n in OWN});json.dump(old,open('v.json','w'));print(sum(old.values()),'frames',min(old.items(),key=lambda a:a[1]))
