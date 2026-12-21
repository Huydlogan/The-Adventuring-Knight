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
await pg.evaluate("()=>{enemies.length=0;P.x+=250;P.inv=0;P.hp=P.maxhp=99999}")
await pg.wait_for_timeout(500);print('spr',await pg.evaluate("()=>[curSpr(),!!HSPR.mordredhd,A.mordredhd_idle&&A.mordredhd_idle.complete]"))
await cap('idle');await pg.wait_for_timeout(300);await cap('idle')
await pg.evaluate("()=>{keys.right=1}")
for s in range(4):
  await pg.wait_for_timeout(120);await cap('run')
await pg.evaluate("()=>{keys.right=0}");await pg.wait_for_timeout(400)
await pg.evaluate("()=>{pressed.jump=1;keys.jump=1}")
for s in range(6):
  await pg.wait_for_timeout(110);await cap('jump')
await pg.wait_for_timeout(800)
await pg.evaluate("()=>{keys.jump=0;pressed.dash=1}")
for s in range(2):
  await pg.wait_for_timeout(60);await cap('dash')
await pg.wait_for_timeout(700)
for st in range(3):
  await pg.evaluate("()=>{pressed.atk=1}")
  for s in range(2):
    await pg.wait_for_timeout(110);await cap('atk')
await pg.wait_for_timeout(900);await pg.evaluate("()=>{keys.block=1}");await pg.wait_for_timeout(250);await cap('block');await pg.evaluate("()=>{keys.block=0}")
W=Image.new('RGB',(1500,188*((len(out)+4)//5)))
for i,c in enumerate(out):W.paste(c,((i%5)*300,(i//5)*188))
W.save('md1.png')
