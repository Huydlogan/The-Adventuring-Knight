# đập đất trên không của mọi chiến binh HD: phải là khung k_down, không xoay, không vệt phủ
import base64,io
from PIL import Image,ImageDraw
out=[]
for h in ['knight','lady','kaito','bjorn','mordred']:
  await pg.evaluate("h=>{hideAll();S.hero=h;S.heroUnl=S.heroUnl||{};S.heroUnl[h]=1;S.heroOwn=S.heroOwn||{};S.heroOwn[h]=1;startLevel(4,true)}",h)
  await pg.wait_for_timeout(1500)
  await pg.evaluate("()=>{try{DLG=null}catch(e){}state='play';enemies.forEach(e=>{e.dead=true});P.atk=null;P.wp={k:{knight:'axe',lady:'spear',kaito:'xbow',bjorn:'spear',mordred:'axe'}[S.hero],n:99}}")
  await pg.wait_for_timeout(250)
  await pg.evaluate("()=>{P.y-=150;P.onGround=false;P.plunge=1;P.vy=-3.5;P.plT=0;P.plHit=new Set();P.inv=0}")
  for s in range(6):
    d=await pg.evaluate("()=>[ctx.canvas.toDataURL('image/png'),Math.round(P.x-cam),Math.round(P.y),knightAnim(P).map(v=>typeof v==='number'?+v.toFixed(1):v).join(':'),P.plunge?1:0,P.plT||0]")
    im=Image.open(io.BytesIO(base64.b64decode(d[0].split(',')[1])));sx=im.width/960;x=d[1]*sx;y=d[2]*sx
    c=im.crop((int(x-100*sx),int(y-80*sx),int(x+120*sx),int(y+80*sx))).resize((250,182));ImageDraw.Draw(c).text((3,3),f'{h} {d[3]} pl{d[4]} t{d[5]}',fill='yellow');out.append(c)
    await pg.wait_for_timeout(70)
W=Image.new('RGB',(1500,182*5))
for i,c in enumerate(out):W.paste(c,((i%6)*250,(i//6)*182))
W.save('md10w_%d.png'%(await pg.evaluate("()=>innerWidth")))
