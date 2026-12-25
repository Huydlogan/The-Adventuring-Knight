# md9.py: ảnh hội thoại của các chiến binh HD
import base64,io
from PIL import Image,ImageDraw
out=[]
async def cap(t):
  d=await pg.evaluate("()=>{const e=window.__e;return [ctx.canvas.toDataURL('image/png'),Math.round(e.x+e.w/2-cam),Math.round(e.y+e.h),enemyFrame(e,ESPR[e.t]).join(':'),e.state]}")
  im=Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1])));sx=im.width/960;x=d[1]*sx;y=d[2]*sx
  c=im.crop((int(x-150*sx),int(y-120*sx),int(x+110*sx),int(y+42*sx))).resize((300,187));ImageDraw.Draw(c).text((3,3),t+' '+d[3]+' '+d[4],fill='yellow');out.append(c)
await pg.evaluate("()=>{hideAll();S.hero='mordred';S.heroUnl=S.heroUnl||{};S.heroUnl.mordred=1;S.heroOwn=S.heroOwn||{};S.heroOwn.mordred=1;startLevel(4,true)}")
await pg.wait_for_timeout(900)
for k in range(12):
  await pg.keyboard.press('Enter');await pg.wait_for_timeout(60)
await pg.evaluate("()=>{if(state!=='play')state='play';enemies.length=0;P.x+=250;P.hp=P.maxhp=99999}")
await pg.wait_for_timeout(500)
w=await pg.evaluate("()=>innerWidth")
await pg.evaluate("()=>{enemies.length=0}")
ps=[]
for h in ['mordred','bjorn','kaito','ignis','sylva']:
  await pg.evaluate("h=>dialog([['hero','Chào '+h+'.'],[h,'Đây là câu nói thử của '+h+' để xem ảnh hội thoại.']],null,()=>{})",h)
  await pg.wait_for_timeout(500);await pg.evaluate("()=>{dlgNext();dlgNext()}");await pg.wait_for_timeout(900)
  ps.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').resize((640,int(640*pg.viewport_size['height']/pg.viewport_size['width']))))
  await pg.evaluate("()=>{try{dlgClose()}catch(e){}state='play'}");await pg.wait_for_timeout(200)
o=Image.new('RGB',(1280,ps[0].height*3))
for i,c in enumerate(ps):o.paste(c,((i%2)*640,(i//2)*c.height))
o.save('md8_hoithoai_%d.png'%w)
