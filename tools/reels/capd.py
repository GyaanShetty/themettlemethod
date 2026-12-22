import asyncio,os,sys
from playwright.async_api import async_playwright
async def main(name,test):
    out=f'fr/{name}';os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files']);pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/gen/kit/draw.html')
        dur=await pg.evaluate(f"load('file:///home/claude/gen/kit/sc/{name}.js')")
        ts=[dur-0.25] if test else [i/30 for i in range(int(dur*30))]
        for i,t in enumerate(ts):
            await pg.evaluate(f'setT({t})');await pg.screenshot(path=f'{out}/{"test" if test else f"{i:05d}"}.jpg',type='jpeg',quality=90)
        await b.close()
for n in sys.argv[2:]: asyncio.run(main(n,sys.argv[1]=='test'))
