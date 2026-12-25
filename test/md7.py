# vũ khí chưa đủ sheet HD (giáo, nỏ) phải vẽ như cũ, không lỗi
await pg.wait_for_timeout(1500)
await pg.evaluate("()=>{hideAll();S.hero='mordred';S.heroUnl=S.heroUnl||{};S.heroUnl.mordred=1;S.heroOwn=S.heroOwn||{};S.heroOwn.mordred=1;startLevel(4,true)}")
await pg.wait_for_timeout(900)
for k in range(12):
  await pg.keyboard.press('Enter');await pg.wait_for_timeout(60)
await pg.evaluate("()=>{if(state!=='play')state='play';enemies.forEach(e=>{e.dead=true});P.x+=250;P.hp=P.maxhp=99999}")
await pg.wait_for_timeout(600)
import base64,io
from PIL import Image
out=[]
for w in ['spear','xbow',None]:
  await pg.evaluate("w=>{P.wp=w?{k:w,n:99}:null;P.atk=null}",w)
  for act in ['','atk']:
    if act and w: await pg.evaluate("()=>wpAttack(P)")
    await pg.wait_for_timeout(180)
    d=await pg.evaluate("()=>[ctx.canvas.toDataURL('image/png'),P.x-cam,P.y,!!HDWP(P)]");im=Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1])));s=im.width/960;x,y=d[1]*s,d[2]*s
    out.append(im.crop((int(x-110*s),int(y-90*s),int(x+130*s),int(y+60*s))).resize((300,188)));print(w,act,'HDWP',d[3])
  await pg.wait_for_timeout(600)
W=Image.new('RGB',(1800,188))
for i,c in enumerate(out):W.paste(c,(i*300,0))
W.save('md7_%d.png'%(await pg.evaluate("()=>innerWidth")))
