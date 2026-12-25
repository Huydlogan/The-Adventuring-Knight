import asyncio,sys
from playwright.async_api import async_playwright
async def main(page,script,w,h):
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg=await b.new_page(viewport={'width':w,'height':h})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.route(lambda u:not u.startswith(('http://localhost:8765','data:','blob:','https://www.gstatic.com/firebasejs/')),lambda r:r.abort())   # chỉ cho tải thư viện Firebase (bản điện thoại cần để chạy), chặn mọi mạng ngoài khác: bài thử không được tạo tài khoản khách hay ghi gì lên Firebase thật
        await pg.goto('http://localhost:8765/'+page)
        await pg.wait_for_function("()=>typeof assetsReady!=='undefined'&&assetsReady&&Object.values(A).every(i=>!i||i.complete!==false)",timeout=40000)
        try:await pg.locator('#langOv .lb',has_text='Việt').first.click(timeout=6000)   # bảng chọn ngôn ngữ lần đầu che nút chơi khách
        except Exception:print('khong co bang ngon ngu')
        await pg.add_style_tag(content='#authOv{display:none!important}')
        await pg.wait_for_timeout(400)
        code=open(script).read();g={'pg':pg}
        exec('async def __t():\n'+'\n'.join('  '+l for l in code.split('\n')),g);await g['__t']()
        print('ERR',errs[:5]);await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])))
