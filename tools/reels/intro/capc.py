import asyncio,os,sys
from playwright.async_api import async_playwright
async def main(test):
    os.makedirs('coin',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files']);pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/gen/v3/coin.html');dur=await pg.evaluate('window.ready')
        ts=[1.2,4.0,7.5,11.5,15.0,18.5,22.0,25.5,28.0,31.5] if test else [i/30 for i in range(int(dur*30))]
        for i,t in enumerate(ts):
            await pg.evaluate(f'setT({t})');await pg.screenshot(path=f'coin/{"t" if test else ""}{i:05d}.jpg',type='jpeg',quality=90)
        await b.close()
asyncio.run(main(sys.argv[1]=='test'))
