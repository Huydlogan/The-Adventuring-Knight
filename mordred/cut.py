import numpy as np,cv2
from PIL import Image
def alpha(cell,tol=22):
    a=cell.astype(int)
    ring=np.concatenate([a[:3].reshape(-1,3),a[-3:].reshape(-1,3),a[:,:3].reshape(-1,3),a[:,-3:].reshape(-1,3)])
    bm=np.median(ring,0);d=np.abs(a-bm).max(2);bgl=(d<tol)
    n,lab=cv2.connectedComponents(bgl.astype(np.uint8),connectivity=4)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(edge))
    n3,l3,st3,_=cv2.connectedComponentsWithStats(bgl.astype(np.uint8),connectivity=4)
    for i in range(1,n3):
        if i in edge or st3[i,4]<40:continue
        m=l3==i
        # chỉ xoá lỗ đúng màu nền: chỗ giáp sáng gần màu nền thì loang lổ hơn (ít điểm sát màu, độ lệch lớn)
        if np.mean(d[m]<tol*.6)>.7 and np.mean(d[m]<5)>.3 and a[m].std(0).max()<8:bg|=m
    fg=(~bg).astype(np.uint8)
    n2,l2,st,_=cv2.connectedComponentsWithStats(fg,8)
    if n2>1:
        big=st[1:,4].max();keep=np.zeros_like(fg)
        for i in range(1,n2):
            if st[i,4]>=max(40,big*.01):keep[l2==i]=1
        fg=keep
    return fg
def cut(path,nf):
    im=np.array(Image.open(path).convert('RGB'));H,W=im.shape[:2];c,r={8:(4,2),6:(3,2),4:(2,2)}[nf];out=[]
    for i in range(nf):
        x0,y0=int((i%c)*W/c),int((i//c)*H/r);x1,y1=int((i%c+1)*W/c),int((i//c+1)*H/r)
        m=6;cell=im[y0+m:y1-m,x0+m:x1-m];a=alpha(cell)
        out.append(np.dstack([cell,a*255]).astype(np.uint8))
    return out
def meas(f):
    m=f[...,3]>20;ys=np.where(m.any(1))[0];b=ys[-1];fx=np.where(m[max(0,b-10):b+1].any(0))[0]
    return ys[0],b,(fx.min()+fx.max())/2
