import os,hashlib,tempfile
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
        # nền sót luôn bị viền tối của nhân vật bao quanh; ánh sáng trên vai giáp, lưỡi giáo, lưỡi rìu, tóc thì xung quanh vẫn sáng -> giữ
        c=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
        ring=(cv2.dilate(c,np.ones((9,9),np.uint8))>0)&(cv2.dilate(c,np.ones((5,5),np.uint8))==0)
        # khe nỏ có viền vàng/thép sáng nhưng phẳng tuyệt đối như nền (98% điểm lệch <5; ánh thép cao nhất 91%)
        if (np.median(a.mean(2)[ring])<88 and not(st3[i,4]<60 and (np.median(d[m])>10 or .7<np.mean(d[m]<5)<.85))) or (st3[i,4]>=150 and np.mean(d[m]<5)>.95):bg|=m
    # đường trắng sáng hơn nền chạy sát viền tối (ảnh AI bị làm nét): xoá phần nối liền với nền; lưỡi thép, tóc sáng không sát viền tối nên giữ
    trang=(a.min(2)>bm.min()-tol)&(a.max(2)-a.min(2)<20)&(cv2.dilate((a.mean(2)<75).astype(np.uint8),np.ones((9,9),np.uint8))>0)&~bg
    n4,l4=cv2.connectedComponents((trang|bg).astype(np.uint8),connectivity=4)
    bg|=trang&np.isin(l4,np.unique(l4[bg]))
    fg=(~bg).astype(np.uint8)
    n2,l2,st,_=cv2.connectedComponentsWithStats(fg,8)
    if n2>1:
        big=st[1:,4].max();keep=np.zeros_like(fg)
        for i in range(1,n2):
            if st[i,4]>=max(40,big*.01):keep[l2==i]=1
        fg=keep
    return fg
def defringe(cell,a):  # điểm mép là pha trộn nền sáng + viền tối: đổi về màu viền, độ đục theo tỉ lệ pha
    im=cell.astype(np.float32);al=a.astype(np.float32);bg=np.median(im[a==0],0);K=np.ones((3,3),np.uint8)
    for _ in range(2):
        band=(al>0)&(cv2.dilate((al<.35).astype(np.uint8),K)>0);L=np.where(al>0,im.mean(2),999).astype(np.float32)
        ys,xs=np.where(band);src=im.copy()
        for y,x in zip(ys,xs):
            y0,x0=max(0,y-2),max(0,x-2);w=L[y0:y+3,x0:x+3];j=np.unravel_index(w.argmin(),w.shape);o=src[y0+j[0],x0+j[1]];v=o-bg;q=float(v@v)
            if q<3600:continue   # quanh đó không có viền tối (lưỡi thép sáng): để nguyên
            t=float(np.clip((src[y,x]-bg)@v/q,0,1))
            if t<.9 and np.abs(src[y,x]-(bg+t*v)).max()<30:im[y,x]=o;al[y,x]=min(al[y,x],t)
    al[al<.12]=0
    return np.dstack([im,al*255]).round().astype(np.uint8)
def cat(path,nf):
    im=np.array(Image.open(path).convert('RGB'));H,W=im.shape[:2];c,r={8:(4,2),6:(3,2),4:(2,2)}[nf];out=[]
    for i in range(nf):
        x0,y0=int((i%c)*W/c),int((i//c)*H/r);x1,y1=int((i%c+1)*W/c),int((i//c+1)*H/r)
        m=6;cell=im[y0+m:y1-m,x0+m:x1-m];a=alpha(cell)
        out.append(defringe(cell,a))
    return out
def cut(path,nf):  # nhớ kết quả vào thư mục tạm (khoá = nội dung ảnh + file cut.py) để dựng lại chỉ mất vài giây
    d=os.path.join(tempfile.gettempdir(),'cut_nho');os.makedirs(d,exist_ok=True)
    k=hashlib.md5(open(path,'rb').read()+open(os.path.abspath(__file__),'rb').read()+bytes([nf])).hexdigest();p=os.path.join(d,k+'.npz')
    if os.path.exists(p):return list(np.load(p).values())
    r=cat(path,nf);t=p+str(os.getpid())+'.npz';np.savez_compressed(t,*r);os.replace(t,p);return r
def meas(f):
    m=f[...,3]>20;ys=np.where(m.any(1))[0];b=ys[-1];fx=np.where(m[max(0,b-10):b+1].any(0))[0]
    return ys[0],b,(fx.min()+fx.max())/2
