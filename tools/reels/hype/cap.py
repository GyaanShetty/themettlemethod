import asyncio,sys,base64,subprocess,os
from playwright.async_api import async_playwright
async def page(p):
    b=await p.chromium.launch(args=['--allow-file-access-from-files']);g=await b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));await g.goto('http://localhost:8783/k2.html?r='+R+'');await g.evaluate('ready');return b,g
R=sys.argv.pop(1)
J="(f)=>{frame(f);return document.getElementById('c').toDataURL('image/jpeg',.94).slice(23)}"
async def main():
    async with async_playwright() as p:
        b,g=await page(p)
        if sys.argv[1]=='stills':
            for t in sys.argv[3:]: open(f'{sys.argv[2]}/{float(t):06.2f}.jpg','wb').write(base64.b64decode(await g.evaluate(J,round(float(t)*30))))
        elif sys.argv[1]=='cover': open(sys.argv[2],'wb').write(base64.b64decode(await g.evaluate('cover()')))
        elif sys.argv[1]=='info': print(await g.evaluate('JSON.stringify(T0)'))
        else:
            a,z,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-threads','1',out+'.tmp.mp4'],stdin=subprocess.PIPE)
            for f in range(a,z): x.stdin.write(base64.b64decode(await g.evaluate(J,f)))
            x.stdin.close()
            if x.wait()==0: os.rename(out+'.tmp.mp4',out)
        await b.close()
asyncio.run(main())
