import asyncio,sys
from playwright.async_api import async_playwright
async def main(page,script,w,h):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg=await b.new_page(viewport={'width':w,'height':h})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('http://localhost:8765/'+page);await pg.wait_for_timeout(6000)
        code=open(script).read();g={'pg':pg}
        exec('async def __t():\n'+'\n'.join('  '+l for l in code.split('\n')),g);await g['__t']()
        print('ERR',errs[:5]);await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])))
