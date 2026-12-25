import asyncio,sys,base64,subprocess,os
from playwright.async_api import async_playwright
R=sys.argv.pop(1);PLAN='&plan=1' if sys.argv[1]=='plan' else ''
async def page(p):
    b=await p.chromium.launch();g=await b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e,file=sys.stderr));await g.goto('http://localhost:8784/e.html?r='+R+PLAN);r=await g.evaluate('ready');return b,g,r
J="(f)=>{frame(f);return document.getElementById('c').toDataURL('image/jpeg',.93).slice(23)}"
async def main():
    async with async_playwright() as p:
        b,g,r=await page(p);m=sys.argv[1]
        if m=='stills':
            for t in sys.argv[3:]: open(f'{sys.argv[2]}/{float(t):06.2f}.jpg','wb').write(base64.b64decode(await g.evaluate(J,round(float(t)*30))))
        elif m=='cover': open(sys.argv[2],'wb').write(base64.b64decode(await g.evaluate('cover()')))
        elif m in('info','plan'): print(r)
        else:
            a,z,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','23','-maxrate','14M','-bufsize','28M','-preset','veryfast','-threads','1',out+'.tmp.mp4'],stdin=subprocess.PIPE)
            for f in range(a,z): x.stdin.write(base64.b64decode(await g.evaluate(J,f)))
            x.stdin.close()
            if x.wait()==0: os.rename(out+'.tmp.mp4',out)
        await b.close()
asyncio.run(main())
