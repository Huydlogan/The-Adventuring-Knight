# suavfx.py <thư mục repo>: xoá đường kẻ ô xám còn sót trong 3 tấm hiệu ứng vũ khí (vfx_imp, vfx_shock, vfx_pierce) ở index.html và mobile.html; chạy lại được
import re,base64,io,sys,numpy as np
from PIL import Image
for fn in ('index.html','mobile.html'):
    p=sys.argv[1]+'/'+fn;s=open(p,encoding='utf-8',newline='').read()
    for k in ('vfx_imp','vfx_shock','vfx_pierce'):
        m=list(re.finditer('"'+k+'":"data:image/webp;base64,([^"]+)"',s));assert len(m)==1,(fn,k,len(m));m=m[0]
        a=np.array(Image.open(io.BytesIO(base64.b64decode(m[1]))).convert('RGB')).astype(float)
        x=np.arange(a.shape[1]);o=a.shape[1]/6;bien=(np.abs(x-np.round(x/o)*o)<=5)&(x>5)&(x<a.shape[1]-6)   # chỉ quanh ranh giới 6 ô: tia sáng dọc ở giữa ô cũng xám trắng, không được đụng
        ke=(np.median(a.min(2),0)>4)&bien   # cột xám suốt chiều cao = đường kẻ
        if not ke.any():print(fn,k,'sach');continue
        ke=np.convolve(ke,[1,1,1],'same')>0
        for y in range(a.shape[0]):
            for c in range(3):a[y,ke,c]=np.interp(x[ke],x[~ke],a[y,~ke,c])
        assert not ((np.median(a.min(2),0)>4)&bien).any();b=io.BytesIO();Image.fromarray(a.round().astype(np.uint8)).save(b,'WEBP',quality=95,method=6)
        s=s[:m.start(1)]+base64.b64encode(b.getvalue()).decode()+s[m.end(1):];print(fn,k,'xoa',int(ke.sum()),'cot',len(b.getvalue()))
    open(p,'w',encoding='utf-8',newline='').write(s)
