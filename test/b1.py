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
await pg.evaluate("()=>{hideAll();S.hero='bjorn';S.heroUnl=S.heroUnl||{};S.heroUnl.bjorn=1;S.heroOwn=S.heroOwn||{};S.heroOwn.bjorn=1;startLevel(4,true)}")
await pg.wait_for_timeout(900)
for k in range(12):
  await pg.keyboard.press('Enter');await pg.wait_for_timeout(60)
await pg.evaluate("()=>{if(state!=='play')state='play'}")
await pg.wait_for_timeout(800)

await pg.evaluate("()=>{enemies.length=0;P.x+=250;P.inv=0;P.mp=999;P.maxmp=999}")
await pg.wait_for_timeout(500)
await pg.evaluate("()=>{P.cdQ=0;pressed.q=1}")
for s in range(3):
  await pg.wait_for_timeout(160);await cap('Q')
await pg.wait_for_timeout(1800)
await pg.evaluate("()=>{P.cdE=0;pressed.e=1}")
for s in range(5):
  await pg.wait_for_timeout(110);await cap('E')
await pg.wait_for_timeout(1500)
await pg.evaluate("()=>{P.ult=0;P.mp=999;pressed.r=1}")
for s in range(5):
  await pg.wait_for_timeout(110);await cap('R')
await pg.wait_for_timeout(900);await cap('R')
await pg.evaluate("()=>{P.ult=0}");await pg.wait_for_timeout(500)
await pg.evaluate("()=>{keys.block=1}");await pg.wait_for_timeout(300);await cap('blk')
await pg.evaluate("()=>{P.gong=(P.gong||0)+40}");await pg.wait_for_timeout(80);await cap('blkhit');await pg.wait_for_timeout(100);await cap('blkhit')
await pg.evaluate("()=>{keys.block=0}");await pg.wait_for_timeout(600)
for wk in ['xbow']:
  await pg.evaluate("(wk)=>{P.wp={k:wk,t:999,n:99,dur:9999};P.inv=0}",wk)
  await pg.wait_for_timeout(300);await cap(wk)
  await pg.keyboard.down('d');await pg.wait_for_timeout(300);await cap(wk);await pg.keyboard.up('d')
  await pg.keyboard.press('j');await pg.wait_for_timeout(150);await cap(wk)
  await pg.wait_for_timeout(500)
  await pg.evaluate("()=>{P.vy=-12;P.onGround=false;P.y-=4}");await pg.wait_for_timeout(150);await cap(wk);await pg.wait_for_timeout(300);await cap(wk)
W=Image.new('RGB',(5*300,((len(out)+4)//5)*188))
for i,im in enumerate(out):W.paste(im,((i%5)*300,(i//5)*188))
W.save('/tmp/b1.png');print(len(out))
