import asyncio,os
from playwright.async_api import async_playwright
async def main():
    os.makedirs('tr',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files']);pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/gen/kit/transition.html');await pg.evaluate('window.ready')
        for f in range(30):
            await pg.evaluate(f'setF({f})');await pg.screenshot(path=f'tr/{f:03d}.png',omit_background=True)
        await b.close()
asyncio.run(main())
