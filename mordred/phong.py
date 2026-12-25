# phong.py <thư mục sheet gốc> [tên sheet...]: phóng to từng khung (4 khung/ảnh, ra soat/) để soát tay chân
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image,ImageDraw
from cut import cut
D=sys.argv[1]+'/';os.makedirs('soat',exist_ok=True)
NF=dict(idle=6,run1_v2=8,run2=8,atk1=6,atk2=6,atk3=8,jump=6,fall=4,dash=6,block=6,hurt=4,death=8,walk=8,up=8,down=8,q=6,e=6,r=8,idleaxe=6,runaxe=8,runaxe2=8,wpaxe=8,jfaxe=8,idlespear=6,runspear=8,runspear2=8,wpspear=6,jfspear=8,idlexbow=6,runxbow=8,runxbow2=8,wpxbow=6,jfxbow=8)
for n in (sys.argv[2:] or NF):
    fr=cut(D+f'mordred_{n}.png',NF[n]);m=np.any([f[...,3]>20 for f in fr],0);ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0]
    x0,x1,y0,y1=max(0,xs[0]-6),xs[-1]+6,max(0,ys[0]-6),ys[-1]+6;s=min(2,500/(x1-x0),900/(y1-y0));per=4 if len(fr)!=6 else 3
    for p in range(0,len(fr),per):
        w,h=round((x1-x0)*s),round((y1-y0)*s);o=Image.new('RGB',(per*w,h+16),(217,217,217));d=ImageDraw.Draw(o)
        for i,f in enumerate(fr[p:p+per]):
            g=Image.fromarray(f).crop((x0,y0,x1,y1)).resize((w,h),Image.LANCZOS);o.paste(g,(i*w,16),g);d.text((i*w+4,2),f'{n} khung {p+i+1}',fill='red');d.line([(i*w,0),(i*w,h+16)],fill=(150,150,150))
        o.save(f'soat/{n}_{p//per+1}.png')
