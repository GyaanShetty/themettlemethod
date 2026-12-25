import asyncio,base64
from playwright.async_api import async_playwright
JS="""async()=>{await ready;g.setTransform(1,0,0,1,0,0);g.filter='none';g.globalAlpha=1;bgF(BK);circ(600,960,390,9,0);pic('mind',560,2080,1200,{ay:1,sh:.6});shade(960,.96);
T('You are',90,430,130,0,9,{c:WH});T('not',580,430,160,0,9,{c:WH,f:'P'});T('STUCK',540,1380,fit('STUCK',900),0,9,{al:'center',c:WH,sh:1});wob([[60,1285],[1020,1270]],1,24,OX,5);
T('FIRST PRINCIPLES',540,1530,54,0,9,{al:'center',f:'SC',ls:10,c:'#D9D6CC'});
return cv.toDataURL('image/jpeg',.94).slice(23)}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':1080,'height':1920});await g.goto('http://localhost:8781/k.html');open('out/first-principles-kinetic-cover.jpg','wb').write(base64.b64decode(await g.evaluate(JS)));await b.close()
asyncio.run(m())
