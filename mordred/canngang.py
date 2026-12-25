# canngang.py <thư mục dải>: tâm đầu và chân của mỗi khung trong dải 300x300, để soát căn ngang (đứng/đánh phải gần bằng Idle)
import sys,glob,os,numpy as np,cv2
from PIL import Image
O=sys.argv[1];ref=np.array(Image.open(O+'/md_idle.png').convert('RGBA'))[:,:300]
ys,xs=np.where(ref[...,3]>20);t=ys.min();h=ref[t:t+21];xx=np.where(h[...,3].any(0))[0];T=h[:,xx[0]:xx[-1]+1]
def comp(f):a=f[...,3:]/255.;return (f[...,:3]*a+np.array([20,60,30])*(1-a)).astype(np.float32)
mk=np.repeat((T[...,3:]>200).astype(np.float32),3,2)
def dau(f):
    r=cv2.matchTemplate(comp(f),comp(T),cv2.TM_SQDIFF,mask=mk);v,_,p,_=cv2.minMaxLoc(r);return p[0]+T.shape[1]/2,p[1],(v/mk.sum())**.5
for p in sorted(glob.glob(O+'/md_*.png')):
    n=os.path.basename(p)[3:-4]
    if n=='soat':continue
    im=np.array(Image.open(p).convert('RGBA'));R=[]
    for i in range(im.shape[1]//300):
        f=im[:,i*300:i*300+300];x,y,e=dau(f);b=np.where((f[...,3]>20).any(1))[0][-1];fx=np.where((f[max(0,b-12):b+1,:,3]>20).any(0))[0];R.append(f'{x:.0f}/{(fx[0]+fx[-1])/2:.0f}'+('?' if e>45 else ''))
    print(f'{n:10}',' '.join(R))
