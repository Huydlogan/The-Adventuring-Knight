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
await pg.evaluate("()=>{enemies.forEach(e=>{e.dead=true});P.x+=250;P.hp=P.maxhp=99999}")
await pg.wait_for_timeout(500)
await pg.evaluate("()=>{window.__x=P.x;window.__y=P.y;window.__home=()=>{P.x=__x;P.y=__y-4;P.vx=P.vy=0;P.inv=0;P.hp=P.maxhp;P.face=1}}")
print('strips',await pg.evaluate("()=>Object.keys(HSPR.mordredhd.n).filter(k=>/r$|axe|spear|xbow/.test(k)).map(k=>k+HSPR.mordredhd.n[k]+(A['mordredhd_'+k].naturalWidth===300*HSPR.mordredhd.n[k]?'':'!SAI')).join(' ')"))
await pg.evaluate("()=>{P.ultMax=300;P.ult=300}")
for s in range(5):
  await cap('R');await pg.wait_for_timeout(50)
await pg.evaluate("()=>{P.ult=0}")
for w in ['axe','spear','xbow']:
  if not await pg.evaluate("w=>!!HSPR.mordredhd.n['idle'+w]",w): continue
  await pg.evaluate("w=>{P.wp={k:w,n:99};P.atk=null;__home()}",w);await pg.wait_for_timeout(250);print(w,'HDWP',await pg.evaluate("()=>HDWP(P)"));await cap(w)
  await pg.evaluate("()=>{keys.right=1}")
  for s in range(3):
    await pg.wait_for_timeout(60);await cap(w+' run')
  await pg.evaluate("()=>{keys.right=0;__home();keys.left=1}");await pg.wait_for_timeout(300);await cap(w+' run trai');await pg.evaluate("()=>{keys.left=0;P.face=1}");await pg.wait_for_timeout(350)
  await pg.evaluate("()=>__home()");await pg.wait_for_timeout(250);await pg.evaluate("()=>{wpAttack(P)}")
  for s in range(5):
    await cap(w+' atk');await pg.wait_for_timeout(35)
  await pg.wait_for_timeout(700)
  await pg.evaluate("()=>{__home();P.y-=2;P.vy=-11;P.onGround=false}")
  for s in range(5):
    await pg.wait_for_timeout(95);await cap(w+' jump')
  await pg.wait_for_timeout(900)
W=Image.new('RGB',(1500,188*((len(out)+4)//5)))
for i,c in enumerate(out):W.paste(c,((i%5)*300,(i//5)*188))
W.save('md6_%d.png'%(await pg.evaluate("()=>innerWidth")))
