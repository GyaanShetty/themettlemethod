import json,random,sys,datetime as D
from playwright.sync_api import sync_playwright
random.seed(5)
k=lambda d:d.isoformat()
def demo(day):
  t=D.date.fromisoformat(day[:10]);days=[(D.date(2027,1,1)+D.timedelta(i)) for i in range((t-D.date(2027,1,1)).days+1)]
  fl=[];tl=[]
  for i,d in enumerate(days):
    for _ in range(random.choice([0,2,3,4,5,6,6,7]) if d!=t else 5): fl.append(dict(d=k(d),m=random.choice([25,25,50]),t=random.choices(['Work','Study','Make','Life'],[5,4,3,1])[0],n=''))
    if random.random()<.62: tl.append(dict(d=k(d),p=random.choice(['Push','Pull','Legs']),s=14,kg=3200,m=random.choice([35,45,50,60]),e=[['Squat',5,60+i//5],['Bench press',6,45+i//8],['Deadlift',5,80+i//4],['Row',10,40],['Overhead press',6,30]]))
  return dict(mm27y=dict(w='Relentless',c=[dict(n='Half marathon',d='2027-08-15'),dict(n='Final exams',d='2027-06-07')]),mm27f=dict(p=0,g=6,snd=1,tag='Study',log=fl),mm27t=dict(p='Push',pl={},log=tl,rest=90,iv=[40,20,8]),mm27w=dict(v=[8,7,6,4,7,8,6,5],h={'2027-%02d'%m:[max(1,min(10,v+random.randint(-2,1)-(4-m)//2)) for v in [8,7,6,4,7,8,6,5]] for m in range(1,t.month)}))
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,day,dk,w in [('year','2026-12-27T11:50:00',0,1000),('year2','2027-05-08T09:12:33',0,1000),('focus','2027-05-08T09:12:33',0,1000),('train','2027-05-08T09:12:33',0,1000),('wheel','2027-05-08T09:12:33',1,1000),('train3','2027-05-08T09:12:33',0,1000),('focusm','2027-05-08T09:12:33',0,380),('yearm','2027-05-08T09:12:33',1,380)]:
      c=b.new_context(viewport=dict(width=w,height=700),color_scheme='dark' if dk else 'light');pg=c.new_page();pg.clock.install(time=D.datetime.fromisoformat(day))
      f=nm.rstrip('23m') if nm!='wheel' else nm
      errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      pg.goto('file://n27/out-%s.html'%f)
      if day>'2027':
        pg.evaluate('s=>{for(const k in s)localStorage.setItem(k,JSON.stringify(s[k]))}',demo(day));pg.reload()
      if nm=='train3': pg.click('text=History')
      if nm=='train':
        for i in range(5): pg.locator('.st').nth(i).click()
      if nm=='focus': pg.click('#go');pg.clock.run_for(520000)
      pg.wait_for_timeout(200);pg.screenshot(path='s-%s.png'%nm,full_page=True);print(nm,errs);c.close()
