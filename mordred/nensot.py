# nensot.py <thư mục ảnh> [sheet...]: liệt kê mảng sáng nằm kín mà cut.py đang GIỮ, để soát nền sót (mọi sheet)
import sys,numpy as np,cv2
from PIL import Image,ImageDraw
from cut import alpha
D=sys.argv[1]+'/'
NF=dict(idle=6,run1_v2=8,run2=8,atk1=6,atk2=6,atk3=8,jump=6,fall=4,dash=6,block=6,hurt=4,death=8,walk=8,up=8,down=8,q=6,e=6,r=8,idleaxe=6,runaxe=8,runaxe2=8,wpaxe=8,jfaxe=8,idlespear=6,runspear=8,runspear2=8,wpspear=6,jfspear=8,idlexbow=6,runxbow=8,runxbow2=8,wpxbow=6,jfxbow=8)
T=[]
for n in sys.argv[2:] or NF:
    nf=NF[n];im=np.array(Image.open(D+f'mordred_{n}.png').convert('RGB'));H,W=im.shape[:2];c,r={8:(4,2),6:(3,2),4:(2,2)}[nf]
    for i in range(nf):
        a=im[int((i//c)*H/r)+6:int((i//c+1)*H/r)-6,int((i%c)*W/c)+6:int((i%c+1)*W/c)-6];fg=alpha(a)>0;e=a.astype(int)
        bm=np.median(e[~fg],0);dd=np.abs(e-bm).max(2)
        k,l,st,_=cv2.connectedComponentsWithStats(((dd<22)&fg).astype(np.uint8),connectivity=4)
        for j in range(1,k):
            if st[j,4]<40:continue
            m=l==j;phang=float(np.mean(dd[m]<5));s=max(40,st[j,2]//2+14,st[j,3]//2+14);cx,cy=st[j,0]+st[j,2]//2,st[j,1]+st[j,3]//2;b=a.copy();b[m]=(0,255,0)
            T.append((phang,st[j,4],n,i+1,[Image.fromarray(g).crop((cx-s,cy-s,cx+s,cy+s)).resize((90,90)) for g in (a,b)]))
T.sort(key=lambda t:-t[0]);print(len(T))
for t in T:print(f'{t[2]} {t[3]} dt{t[1]} phang{t[0]:.2f}',end=' | ')
C=8;T=T[:80];o=Image.new('RGB',(C*186,((len(T)+C-1)//C)*106));d=ImageDraw.Draw(o)
for q,t in enumerate(T):
    X,Y=q%C*186,q//C*106;o.paste(t[4][0],(X,Y+14));o.paste(t[4][1],(X+91,Y+14));d.text((X+1,Y+1),f'{t[2]} {t[3]} dt{t[1]} ph{t[0]:.2f}',fill='yellow')
o.save('nensot.png')
