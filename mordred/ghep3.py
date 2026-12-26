# ghep3.py <thư mục ảnh> <ảnh 3 ô đã sửa> [ghi]: khớp từng ô sửa với ô gốc (cỡ + vị trí) rồi thay vào sheet; không có "ghi" thì chỉ đo và làm ảnh xem thử
import sys,os,shutil,numpy as np,cv2
from PIL import Image
D=sys.argv[1]+'/';new=Image.open(sys.argv[2]).convert('RGB');ghi=len(sys.argv)>3
print('co anh sua',new.size)
if new.size!=(1992,664):new=new.resize((1992,664),Image.LANCZOS)
new=np.array(new);xem=[]
def fg(c):return (abs(c.astype(int)-np.median(c[20:60,20:-20].reshape(-1,3),0)).max(2)>40).astype(np.float32)
for i,(n,x,y) in enumerate([('down',1328,664),('q',1328,0),('atk2',1328,664)]):
    p=D+f'mordred_{n}.png';bk=D+f'mordred_{n}_v1.png';im=np.array(Image.open(bk if os.path.exists(bk) else p).convert('RGB'))
    old=im[y:y+664,x:x+664].copy();c=new[:,i*664:i*664+664].copy()
    bg=np.median(old[20:60,20:-20].reshape(-1,3),0);bn=np.median(c[20:60,20:-20].reshape(-1,3),0)
    for q,b in ((c,bn),(old,bg)):  # bỏ đường kẻ ô ở mép
        q[:6]=b;q[-6:]=b;q[:,:6]=b;q[:,-6:]=b
    best=None;a=fg(old)
    for s in np.arange(.9,1.101,.01):
        g=cv2.resize(fg(c),None,fx=s,fy=s,interpolation=cv2.INTER_AREA);k=np.zeros((664+160,664+160),np.float32);w=g.shape[0];o=(824-w)//2;k[o:o+w,o:o+w]=g
        r=cv2.matchTemplate(k,a,cv2.TM_CCORR_NORMED);_,v,_,l=cv2.minMaxLoc(r)
        if best is None or v>best[0]:best=(v,s,o-l[0],o-l[1])
    v,s,dx,dy=best;print(n,'khop %.4f co %.2f lech %d,%d nen %s->%s'%(v,s,dx,dy,bn,bg))
    M=np.float32([[s,0,dx],[0,s,dy]]) if (abs(s-1)>.011 or max(abs(dx),abs(dy))>1) else np.float32([[1,0,0],[0,1,0]])
    c=cv2.warpAffine(c,M,(664,664),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4,borderValue=tuple(map(float,bn)))
    m=abs(c.astype(int)-bn).max(2)<=12;c[m]=bg.astype(np.uint8)
    xem+=[np.concatenate([old,c],1)]
    if ghi:
        if not os.path.exists(bk):shutil.copy2(p,bk)
        im[y+3:y+661,x+3:x+661]=c[3:661,3:661];Image.fromarray(im).save(p)
Image.fromarray(np.concatenate(xem,1)).save('ghep3_xem.png')
