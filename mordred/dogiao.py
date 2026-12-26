# Đo chiều dài cây giáo trong từng khung (phải bằng nhau giữa các sheet). Dùng: dogiao.py <thư mục ảnh>
import sys;D=sys.argv[1]+'/'
import numpy as np
from cut import cut
def vang(f):
    r,g,b,a=[f[...,i].astype(int) for i in range(4)];return (a>200)&(r>150)&(g>95)&(b<100)&(r-b>90)&(g-b>40)&(r-g<110)
def toc(f):  # tóc: điểm sáng ấm ở phần trên thân
    a=f[...,3]>200;s=f[...,:3].astype(int);m=a&(s.min(2)>150)&(s[...,0]>=s[...,2]);return m
for n,c in (('idlespear',6),('runspear',8),('runspear2',8),('jfspear',8),('wpspear',6)):
    o=[]
    for f in cut(D+f'mordred_{n}.png',c):
        g=vang(f);ys,xs=np.where(g);
        # đuôi vàng -> cổ vàng: khoảng cách hai cụm vàng xa nhau nhất (không tính mũi thép)
        i,j=np.argmin(xs),np.argmax(xs);L=float(np.hypot(xs[j]-xs[i],ys[j]-ys[i]))
        t=toc(f);yy,xx=np.where(t);top=yy.min() if len(yy) else 0
        sel=yy<top+60;w=np.ptp(xx[sel&(abs(xx-np.median(xx[sel]))<45)]) if sel.any() else 0
        m=f[...,3]>20;o.append((round(L),int(w)))
    print(n,'(giao vang-vang, rong toc)',o)
