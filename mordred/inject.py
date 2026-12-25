# Chèn module MORDRED HD vào index.html và mobile.html (chạy lại được: tự xoá bản chèn cũ)
import json,base64,io,sys,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];REPO=sys.argv[2]
N={'idle':6,'run':16,'jump':3,'jtr':2,'fall':4,'dash':6,'atk1':6,'atk2':6,'atk3':8,'walk':8,'block':6,'hurt':4,'death':8,'up':8,'down':8,'q':6,'e':6,'r':8}
for w in ('axe','spear','xbow'):N.update({'idle'+w:6,'run'+w:16,'wp'+w:8 if w=='axe' else 6,'jump'+w:3,'jtr'+w:2,'fall'+w:2})
co=lambda k:os.path.exists(f'{O}/md_{k}.png')
du=[w for w in ('axe','spear','xbow') if all(co(a+w) for a in ('idle','run','wp','jump','jtr','fall'))]  # chỉ đưa vào game vũ khí đã đủ bộ sheet
N={k:v for k,v in N.items() if co(k) and not any(k.endswith(w) and w not in du for w in ('axe','spear','xbow'))};print('vu khi du bo:',du)
img={}
for k,n in N.items():
    im=Image.open(f'{O}/md_{k}.png');assert im.size==(300*n,300),(k,im.size)
    b=io.BytesIO();im.save(b,'WEBP',quality=90,method=4);img[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
D={'fw':300,'fh':300,'ax':150,'ay':286,'sc':.46,'n':N,'img':img}
js=open(H+'/mdhd.js',encoding='utf8').read().replace('__MDHD__',json.dumps(D,separators=(',',':')))
TAG='<script>\n/* ================= MORDRED HD (thử)'
for fn in ['index.html','mobile.html']:
    p=REPO+'/'+fn;s=open(p,encoding='utf8').read()
    if TAG in s:a=s.find(TAG);b=s.find('</script>',a)+10;s=s[:a]+s[b:]
    s=s.replace('bjornhd:1};','bjornhd:1,mordredhd:1};',1) if 'mordredhd:1}' not in s else s   # module chém lên / đập đất
    q="(S.hero==='bjorn'&&curSpr()==='bjornhd'))"   # module vũ khí HD (isAren)
    M0="||(S.hero==='mordred'&&curSpr()==='mordredhd'))";M1="||(S.hero==='mordred'&&curSpr()==='mordredhd'&&(!p.wp||HSPR.mordredhd.n['idle'+p.wp.k])))"  # vũ khí chưa có sheet: vẽ như cũ
    s=s.replace(M0,M1,1)
    if q in s:s=s.replace(q,q[:-1]+M1,1)
    assert s.count(M1)==1
    j=s.rfind('</body>');s=s[:j]+'<script>\n'+js+'\n</script>\n'+s[j:]
    open(p,'w',encoding='utf8',newline='').write(s);print(fn,len(s.encode()))
