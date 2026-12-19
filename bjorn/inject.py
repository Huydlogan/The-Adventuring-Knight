import json,base64,io,sys
from PIL import Image
m=json.load(open('vfx.json'));img={}
for k in m:
    im=Image.open(f'vfx_{k}.png');im=im.resize((im.width//2,im.height//2),Image.LANCZOS)
    m[k]['fw']//=2;m[k]['fh']=im.height
    b=io.BytesIO();im.save(b,'WEBP',quality=88,method=4);img[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
js=open('bjvfx.js').read().replace('__BJVFX__',json.dumps({'m':m,'img':img,'s':2}))
NEW={}
for k in ['idlexbow','runxbow','wpxbow','jumpxbow','jtrxbow','fallxbow']:
    b=io.BytesIO();Image.open(f'new_{k}.png').save(b,'WEBP',quality=90,method=4);NEW[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
for fn in ['index.html','mobile.html']:
    p='/home/claude/the-adventuring-knight/'+fn;s=open(p,encoding='utf8').read()
    i=s.find('BJORN HD: sprite mới');k=s.find('const D={',i)+8
    D,end=json.JSONDecoder().raw_decode(s[k:])
    for a,u in NEW.items():assert a in D['img'];D['img'][a]=u
    s=s[:k]+json.dumps(D,separators=(',',':'))+s[k+end:]
    if 'BJORN VFX MỚI' in s:
        a=s.find('<script>\n/* ================= BJORN VFX MỚI');b=s.find('</script>',a)+9;s=s[:a]+s[b:]
    j=s.rfind('</body>');s=s[:j]+'<script>\n'+js+'\n</script>\n'+s[j:]
    open(p,'w',encoding='utf8').write(s);print(fn,len(s))
