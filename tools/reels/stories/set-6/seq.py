import os,sys,datetime as D,math
from playwright.sync_api import sync_playwright
from shot import demo
O='k9/v/';ease=lambda x:1-(1-x)**2.2
def out(n):
  os.makedirs(O+n,exist_ok=True);[os.remove(O+n+'/'+f) for f in os.listdir(O+n)];return lambda i:f'{O}{n}/{i+1:03d}.jpg'
want=sys.argv[1:]
with sync_playwright() as p:
  b=p.chromium.launch()
  def pg(url,w,h,t='2027-12-30T09:00:00',s=2.2,data=None):
    c=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=s);g=c.new_page();g.clock.install(time=D.datetime.fromisoformat(t));g.goto('file://n27/'+url)
    if data: g.evaluate('s=>{for(const k in s)localStorage.setItem(k,JSON.stringify(s[k]))}',data);g.reload();g.wait_for_timeout(100)
    return g
  J=dict(type='jpeg',quality=92)
  def W(n):return not want or n in want
  if W('m_'):
    for k,N,H in [('today',45,700),('habits',45,760),('matrix',60,590),('pixels',50,560),('money',40,560),('list',45,640)]:
      g=pg('mock.html',460,H,s=2.2);g.evaluate(f"show('{k}')");g.wait_for_timeout(200);f=out('m_'+k)
      for i in range(N): g.evaluate(f"F.{k}({min(1,i/(N-6)):.4f})");g.screenshot(path=f(i),**J)
      print(k)
  if W('yr'):
    g=pg('out-year.html',520,540,data=demo('2027-05-08'));f=out('yr');g.add_style_tag(content='body{padding:0}.wrap{display:block;padding:10px}.wrap>div:last-child{display:none}')
    for i in range(66):
      d=D.datetime(2027,1,1,9)+D.timedelta(days=364*ease(min(1,i/60)));g.clock.set_fixed_time(d);g.evaluate("S.w='Relentless';dial()");g.screenshot(path=f(i),**J)
    print('yr')
  if W('fo'):
    g=pg('out-focus.html',420,700,'2027-05-08T09:00:00',2.4,demo('2027-05-08'));f=out('fo')
    g.evaluate("$('#t').value='Finish chapter four'")
    for i in range(75):
      if i<62: g.evaluate(f"run=1;left=1500*(1-{(i/61)**1.6 if i>8 else 0});$('#go').textContent='Pause';dial()")
      elif i==62: g.evaluate("run=0;left=1500;S.log.push({d:key(now()),m:25,t:'Study'});cyc=1;ui()")
      g.screenshot(path=f(i),clip=dict(x=0,y=0,width=420,height=690),**J)
    print('fo')
    g=pg('out-focus.html',420,700,'2027-05-08T09:00:00',2.4,demo('2027-05-08'));f=out('fc');bb=None
    for i in range(30):
      g.evaluate(f"document.querySelectorAll('#ch rect').forEach((r,j)=>{{const k=Math.max(0,Math.min(1,{i/18}-j*.05));r.style.transformOrigin='0 118px';r.style.transform='scaleY('+k+')'}});document.querySelectorAll('#sp rect').forEach((r,j)=>{{r.style.transformOrigin='56px 0';r.style.transform='scaleX('+Math.max(0,Math.min(1,{i/20}-j*.1))+')'}})")
      g.locator('.wrap > div:last-child').screenshot(path=f(i),**J)
    print('fc')
  if W('tr'):
    g=pg('out-train.html',460,820,'2027-05-08T09:00:00',2.2,demo('2027-05-08'));f=out('tr_');g.evaluate("t0=Date.now()-31*6e4")
    for i in range(60):
      if i%6==5 and i<50: g.locator('.st').nth(i//6).click()
      else: g.clock.run_for(900)
      g.screenshot(path=f(i),clip=dict(x=0,y=60,width=460,height=560),**J)
    f=out('tr_r');
    for i in range(40): g.clock.run_for(1500);g.locator('#A > div:last-child').screenshot(path=f(i),**J)
    g=pg('out-train.html',900,520,'2027-12-30T09:00:00',1.6,demo('2027-12-30'));g.click('text=History');g.evaluate("LG=S.log");f=out('th')
    for i in range(45): g.evaluate(f"S.log=LG.filter(l=>l.d<=key(add(new Date(2027,0,1),{int(364*min(1,i/38))})));hist()");g.locator('#ht').screenshot(path=f(i),**J)
    print('tr')
  if W('wh'):
    g=pg('out-wheel.html',460,480,'2027-05-08T09:00:00',2.2,demo('2027-05-08'));g.add_style_tag(content='.wrap>div:last-child{display:none}.wrap{display:block}');f=out('wh')
    for i in range(50):
      k=min(1,i/36);e=1-math.pow(2,-9*k)*math.cos(k*9)
      g.evaluate(f"S.v=[9,8,7,6,8,9,7,8].map((q,j)=>Math.max(1,3+(q-3)*{e:.4f}+(j%2?.5:-.5)*(1-{k:.3f})));draw()");g.screenshot(path=f(i),**J)
    print('wh')
