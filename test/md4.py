import base64,io
from PIL import Image,ImageDraw
out=[]
async def cap(t):
  d=await pg.evaluate("()=>[ctx.canvas.toDataURL('image/png'),Math.round(P.x-cam),Math.round(P.y),knightAnim(P).join(':')]")
  im=Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1])));sx=im.width/960;x=d[1]*sx;y=d[2]*sx
  c=im.crop((int(x-110*sx),int(y-90*sx),int(x+130*sx),int(y+60*sx))).resize((300,188));ImageDraw.Draw(c).text((3,3),t+' '+d[3],fill='yellow');out.append(c)
try:
  await pg.get_by_text('Chơi ngay (khách)').click(timeout=4000)
except Exception as e: print('noguest')
await pg.wait_for_timeout(1500)
await pg.evaluate("()=>{hideAll();S.hero='mordred';S.heroUnl=S.heroUnl||{};S.heroUnl.mordred=1;S.heroOwn=S.heroOwn||{};S.heroOwn.mordred=1;startLevel(4,true)}")
await pg.wait_for_timeout(900)
for k in range(12):
  await pg.keyboard.press('Enter');await pg.wait_for_timeout(60)
await pg.evaluate("()=>{if(state!=='play')state='play'}")
await pg.wait_for_timeout(800)
await pg.evaluate("()=>{enemies.forEach((e,i)=>{if(i>0)e.dead=true});P.x+=250;P.inv=0;P.hp=P.maxhp=99999}")
await pg.wait_for_timeout(500);print('spr',await pg.evaluate("()=>[curSpr(),!!HSPR.mordredhd,A.mordredhd_idle&&A.mordredhd_idle.complete]"))
await cap('idle')
await pg.evaluate("()=>{keys.block=1}");await pg.wait_for_timeout(250);await cap('block')
await pg.evaluate("()=>{P.blockFx=16}");await pg.wait_for_timeout(80);await cap('blockFx');await pg.evaluate("()=>{keys.block=0}");await pg.wait_for_timeout(500)
await pg.evaluate("()=>{P.cdQ=0;P.hp=P.maxhp;pressed.q=1}")
for s in range(3):
  await pg.wait_for_timeout(80);await cap('Q')
await pg.wait_for_timeout(900)
print('E target',await pg.evaluate("()=>{const e=enemies.find(e=>!e.dead&&!e.boss);if(!e)return 'none';e.x=P.x+260;e.y=P.y+P.h-e.h;e.active=true;e.vx=0;P.face=1;P.cdE=0;pressed.e=1;return e.t||1}"))
for s in range(3):
  await pg.wait_for_timeout(80);await cap('E')
await pg.wait_for_timeout(900)
await pg.evaluate("()=>{enemies.forEach(e=>e.dead=true);P.inv=0;hurtPlayer(10,{x:P.x+60,w:10})}")
for s in range(3):
  await pg.wait_for_timeout(90);await cap('hurt')
await pg.wait_for_timeout(1200)
await pg.evaluate("()=>{P.atk={stage:3,t:0,dur:24,hit:new Set(),queued:false,lau:1}}")
for s in range(4):
  await pg.wait_for_timeout(90);await cap('up')
await pg.wait_for_timeout(1200)
await pg.evaluate("()=>{P.atk=null;P.y-=160;P.onGround=false;P.plunge=1;P.vy=-3.5;P.plT=0;P.plHit=new Set()}")
for s in range(6):
  await pg.wait_for_timeout(110);await cap('down')
await pg.wait_for_timeout(1000)
await pg.evaluate("()=>{P.inv=0;P.hp=1;hurtPlayer(9999,{x:P.x+60,w:10})}")
for s in range(5):
  await pg.wait_for_timeout(300);await cap('death')
W=Image.new('RGB',(1500,188*((len(out)+4)//5)))
for i,c in enumerate(out):W.paste(c,((i%5)*300,(i//5)*188))
W.save('md4.png')
