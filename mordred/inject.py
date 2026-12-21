# Chèn module MORDRED HD vào index.html và mobile.html (chạy lại được: tự xoá bản chèn cũ)
import json,base64,io,sys,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];REPO=sys.argv[2]
N={'idle':6,'run':16,'jump':3,'jtr':2,'fall':4,'dash':6,'atk1':6,'atk2':6,'atk3':8}
img={}
for k,n in N.items():
    im=Image.open(f'{O}/md_{k}.png');assert im.size==(260*n,210),(k,im.size)
    b=io.BytesIO();im.save(b,'WEBP',quality=90,method=4);img[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
D={'fw':260,'fh':210,'ax':130,'ay':196,'sc':.46,'n':N,'img':img}
js=open(H+'/mdhd.js',encoding='utf8').read().replace('__MDHD__',json.dumps(D,separators=(',',':')))
TAG='<script>\n/* ================= MORDRED HD (thử)'
for fn in ['index.html','mobile.html']:
    p=REPO+'/'+fn;s=open(p,encoding='utf8').read()
    if TAG in s:a=s.find(TAG);b=s.find('</script>',a)+10;s=s[:a]+s[b:]
    j=s.rfind('</body>');s=s[:j]+'<script>\n'+js+'\n</script>\n'+s[j:]
    open(p,'w',encoding='utf8',newline='').write(s);print(fn,len(s.encode()))
