# md8.py: màn đấu tay đôi (duel_*) và ảnh hội thoại của các chiến binh HD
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
for t in ['duel_mordred','duel_bjorn','duel_kaito']:
  print(t,await pg.evaluate("t=>{enemies.length=0;window.__x0=window.__x0||P.x;P.x=window.__x0;P.vx=0;P.knock=0;/* trận trước đẩy người chơi sát mép trái: đưa về chỗ cũ, không thì địch sinh ra ngoài bản đồ */const e=mkEnemy({t,x:P.x-140,feet:P.y+P.h},LEVELS[curId]);window.__e=e;enemies.push(e);P.hp=P.maxhp=99999;return JSON.stringify({w:e.w,h:e.h,k:ESPR[t].idle,fw:ESPR[t].fw})}",t))
  for s in range(14):
    await pg.wait_for_timeout(230);await pg.evaluate("()=>{if(DLG)dlgClose();if(state!=='play')state='play'}");await cap(t[5:])
  await pg.evaluate("()=>{const e=window.__e;e.flash=8;e.hitStun=12}");await pg.wait_for_timeout(50);await cap(t[5:]+' hurt')
  await pg.evaluate("()=>{const e=window.__e;if(!e.dead){e.dead=true;e.deadT=40;e.flash=0}}")
  for s in range(5):
    await pg.wait_for_timeout(90);await cap(t[5:]+' die')
W=Image.new('RGB',(1500,187*((len(out)+4)//5)))
for i,c in enumerate(out):W.paste(c,((i%5)*300,(i//5)*187))
w=await pg.evaluate("()=>innerWidth");W.save('md8_%d.png'%w)
