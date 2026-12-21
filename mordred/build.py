# Dựng dải khung Mordred HD 260x210, neo chân (130,196), người cao 150 px như các chiến binh HD khác
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from cut import cut
from PIL import Image,ImageDraw
D=sys.argv[1]+'/';O=sys.argv[2]+'/';FW,FH,AX,AY=260,210,130,196
def src(n,k):
    fr=cut(D+f'mordred_{n}.png',k)
    if n in K and n not in DX:DX[n]=headx(fr,n)
    return fr
idle=cut(D+'mordred_idle.png',6);m=idle[0][...,3]>20;ys=np.where(m.any(1))[0];S0=150/(ys[-1]-ys[0])
# K = cỡ nhân vật của sheet so với Idle (đo bằng khớp đầu + diện tích thân); DX = lệch hông so với giữa ô (px của ô)
K={'idle':1,'run1_v2':.85,'run2':.88,'atk1':.78,'atk2':.70,'atk3':.70,'dash':.72,'jump':.70,'fall':.66}
import scale
def headx(fr,n):  # tâm đầu (khớp khuôn đầu Idle ở đúng cỡ sheet), trung vị qua các khung
    T=cv2.resize(scale.T,None,fx=K[n],fy=K[n],interpolation=cv2.INTER_AREA);g=cv2.cvtColor(np.ascontiguousarray(T[...,:3]),cv2.COLOR_RGB2GRAY);mk=(T[...,3]>20).astype(np.uint8);xs=[]
    for f in fr:
        img=cv2.cvtColor(np.ascontiguousarray(f[...,:3]),cv2.COLOR_RGB2GRAY);img[f[...,3]<20]=255
        xs.append(cv2.minMaxLoc(cv2.matchTemplate(img,g,cv2.TM_CCORR_NORMED,mask=mk))[3][0]+g.shape[1]/2)
    return float(np.median(xs))
HEAD=8  # đầu đặt hơi trước tâm khung (nhân vật quay phải)
DX={'dash':340}  # lướt: đầu lao về trước ở 4/6 khung nên đặt tay (gần giữa ô)
clip={}
def place(f,n,dy=None):
    s=S0/K[n];g=cv2.resize(f,(round(f.shape[1]*s),round(f.shape[0]*s)),interpolation=cv2.INTER_AREA)
    al=g[...,3]>20;bot=np.where(al.any(1))[0][-1] if dy is None else dy*s
    ox=round(AX+HEAD-DX[n]*s);oy=round(AY-bot);out=np.zeros((FH,FW,4),np.uint8)
    H,W=g.shape[:2];x0,y0=max(0,ox),max(0,oy);x1,y1=min(FW,ox+W),min(FH,oy+H)
    out[y0:y1,x0:x1]=g[y0-oy:y1-oy,x0-ox:x1-ox]
    clip[n]=max(clip.get(n,0),1-(out[...,3]>20).sum()/max(1,al.sum()));return out
R={}
DX['idle']=headx(idle,'idle');R['idle']=[place(f,'idle') for f in idle]
R['run']=[place(f,'run1_v2') for f in src('run1_v2',8)]+[place(f,'run2') for f in src('run2',8)]
j=src('jump',6);g0=np.where(j[0][...,3].any(1))[0][-1]   # mặt đất của sheet nhảy = chân khung nhún
R['jump']=[place(j[i],'jump',g0) for i in (1,2,3)];R['jtr']=[place(j[i],'jump',g0) for i in (4,5)]
R['fall']=[place(f,'fall') for f in src('fall',4)]
R['dash']=[place(f,'dash') for f in src('dash',6)]
a1=[place(f,'atk1') for f in src('atk1',6)];a1[5]=a1[0];R['atk1']=a1   # khung 6 kiếm cong -> dùng lại khung 1
R['atk2']=[place(f,'atk2') for f in src('atk2',6)];R['atk3']=[place(f,'atk3') for f in src('atk3',8)]
for k,v in R.items():Image.fromarray(np.concatenate(v,1)).save(O+f'md_{k}.png')
print('DX',{k:round(v) for k,v in DX.items()});print('S0',round(S0,4),'bi cat khung (ti le diem anh):',{k:round(float(v),3) for k,v in clip.items()})
# ảnh soát: khung đại diện, vạch chân 196, vạch đầu 46, vạch giữa 130
pick=[('idle',0),('run',0),('run',9),('atk1',0),('atk2',5),('atk3',7),('dash',5),('jump',0),('fall',0)]
o=Image.new('RGBA',(FW*len(pick),FH),(60,60,70,255));d=ImageDraw.Draw(o)
for i,(k,f) in enumerate(pick):
    o.alpha_composite(Image.fromarray(R[k][f]),(i*FW,0));d.line([(i*FW,AY),(i*FW+FW,AY)],fill='yellow');d.line([(i*FW,AY-150),(i*FW+FW,AY-150)],fill='cyan');d.line([(i*FW+AX,0),(i*FW+AX,FH)],fill='lime');d.text((i*FW+4,4),k,fill='white')
o.save(O+'md_soat.png')
