# Dựng dải khung Mordred HD 300x300, neo chân (150,286), người cao 150 px như các chiến binh HD khác
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from cut import cut
from PIL import Image,ImageDraw
D=sys.argv[1]+'/';O=sys.argv[2]+'/';os.makedirs(O,exist_ok=True);FW,FH,AX,AY=300,300,150,286  # khung cao hơn chiến binh khác để không cắt mũi kiếm khi giơ thẳng lên (chém lên, đập đất)
def src(n,k,hx=None):
    fr=cut(D+f'mordred_{n}.png',k)
    if n in K and n not in DX:DX[n]=headx([fr[i] for i in hx] if hx else fr,n)
    return fr
idle=cut(D+'mordred_idle.png',6);m=idle[0][...,3]>20;ys=np.where(m.any(1))[0];S0=150/(ys[-1]-ys[0])
# K = cỡ nhân vật của sheet so với Idle (đo bằng khớp đầu + diện tích thân); DX = lệch hông so với giữa ô (px của ô)
K={'idle':1,'run1_v2':.85,'run2':.88,'atk1':.78,'atk2':.70,'atk3':.70,'dash':.72,'jump':.70,'fall':.66}
# đợt 2 (21/12): cùng cỡ, đo bằng khung đứng thẳng (cao 308 px so với Idle 464 px)
for n in ['block','hurt','death','walk','up','down','q','e','r']:K[n]=.67
NF={'block':6,'hurt':4,'death':8,'walk':8,'up':8,'down':8,'q':6,'e':6,'r':8}
import scale
def headx(fr,n):  # tâm đầu (khớp khuôn đầu Idle ở đúng cỡ sheet), trung vị qua các khung. So màu trên nền tối: so xám kiểu CCORR hay bắt nhầm giáp vai, áo choàng
    T=cv2.resize(scale.T,None,fx=K[n],fy=K[n],interpolation=cv2.INTER_AREA);mk=np.repeat((T[...,3:]>200).astype(np.float32),3,2);xs=[]
    dark=lambda f:(f[...,:3]*(f[...,3:]/255.)+np.float32([20,60,30])*(1-f[...,3:]/255.)).astype(np.float32)
    for f in fr:xs.append(cv2.minMaxLoc(cv2.matchTemplate(dark(f),dark(T),cv2.TM_SQDIFF,mask=mk))[2][0]+T.shape[1]/2)
    return float(np.median(xs))
HEAD=8  # đầu đặt hơi trước tâm khung (nhân vật quay phải)
DX={'dash':340,'block':340,'up':340,'r':335,'atk2':350,'atk3':326,'death':325,**{k+w+t:v for w in ('axe','spear','xbow') for k,t,v in (('run','',372),('run','2',372),('jf','',345))},'runxbow':368,'runxbow2':376}  # đỡ, chém lên, chém 2, chém 3, chết: người khom hoặc ngửa nên căn theo bàn chân  # lướt: đầu lao về trước ở 4/6 khung nên đặt tay (gần giữa ô)
KW={'idlespear':.703,'idlexbow':.73,'runxbow':.76,'runxbow2':.76,'wpxbow':.79,'jfxbow':.75,'wpspear':.703,'runspear':.74,'runspear2':.74,'jfspear':.75,'runaxe':.74,'runaxe2':.74}  # cỡ riêng của sheet vũ khí nếu khác .67 (đo bằng codau.py; hai nửa chạy phải cùng cỡ)
clip={}
def place(f,n,dy=None):
    s=S0/K[n];a=f[...,3:].astype(np.float32)/255  # nhân alpha trước khi thu nhỏ, nếu không màu nền xám lẫn vào mép thành viền sáng
    g=cv2.resize(np.dstack([f[...,:3]*a,a*255]),(round(f.shape[1]*s),round(f.shape[0]*s)),interpolation=cv2.INTER_AREA)
    g[...,:3]/=np.maximum(g[...,3:]/255,1e-3);g=np.clip(np.rint(g),0,255).astype(np.uint8)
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
# đợt 2: chân mỗi khung tự chạm đất; chém lên / đập đất giữ một vạch đất chung (khung trên không vẫn nằm đúng chỗ so với thân)
for n in ['block','hurt','walk','q','e']:R[n]=[place(f,n) for f in src(n,NF[n],[3] if n=='hurt' else None)]   # trúng đòn: căn theo khung đứng thẳng cuối
R['death']=[place(f,'death') for f in src('death',8,[0,1,2,3])]   # đầu khi nằm ở xa: căn theo 4 khung còn đứng
for n,gi in [('up',0),('down',3)]:
    fr=src(n,8,[0,1,2,3] if n=='up' else [3,4,5,6,7]);g0=np.where(fr[gi][...,3].any(1))[0][-1];R[n]=[place(f,n,g0) for f in fr]
if os.path.exists(D+'mordred_r.png'):R['r']=[place(f,'r') for f in src('r',8)]
# đợt 3: cầm vũ khí. run+run2 ghép 16 khung; jf: khung 1 nhún (bỏ), 2-4 nhảy, 5-6 chuyển, 7-8 rơi
def gr(fr):return max(np.where(f[...,3].any(1))[0][-1] for f in fr)
def has(n):return os.path.exists(D+f'mordred_{n}.png')
for w in ['axe','spear','xbow']:
    for n in ['idle','run','run2','wp','jf']:
        k=(f'run{w}2' if n=='run2' else n+w);K[k]=KW.get(k,.67);NF[k]=6 if n=='idle' or (n=='wp' and w!='axe') else 8
    if has('idle'+w):R['idle'+w]=[place(f,'idle'+w) for f in src('idle'+w,6)]
    if has('run'+w) and has(f'run{w}2'):R['run'+w]=[place(f,k,gr(fr)) for k in ('run'+w,f'run{w}2') for fr in [src(k,8)] for f in fr]  # giữ vạch đất chung: khung bay không bị kéo xuống, đầu không giật
    if has('wp'+w):R['wp'+w]=[place(f,'wp'+w) for f in src('wp'+w,NF['wp'+w],[0])]
    if has('jf'+w):
        j=src('jf'+w,8);g0=np.where(j[0][...,3].any(1))[0][-1]
        for n,ix in (('jump',(1,2,3)),('jtr',(4,5)),('fall',(6,7))):R[n+w]=[place(j[i],'jf'+w,g0) for i in ix]
for k,v in R.items():Image.fromarray(np.concatenate(v,1)).save(O+f'md_{k}.png')
print('DX',{k:round(v) for k,v in DX.items()});print('S0',round(S0,4),'bi cat khung (ti le diem anh):',{k:round(float(v),3) for k,v in clip.items()})
# ảnh soát: khung đại diện, vạch chân 196, vạch đầu 46, vạch giữa 130
pick=[('idle',0),('run',0),('atk1',0),('atk3',7),('walk',0),('block',1),('hurt',1),('death',0),('death',7),('up',3),('up',6),('down',0),('down',4),('q',3),('e',3)]+([('r',4)] if 'r' in R else [])+[(k,i) for w in ('axe','spear','xbow') for k,i in (('idle'+w,0),('run'+w,0),('run'+w,8),('wp'+w,1),('wp'+w,2),('wp'+w,3),('wp'+w,5),('jump'+w,1),('jtr'+w,0),('fall'+w,1)) if k in R]
o=Image.new('RGBA',(FW*10,FH*((len(pick)+9)//10)),(60,60,70,255));d=ImageDraw.Draw(o)
for i,(k,f) in enumerate(pick):
    X,Y=i%10*FW,i//10*FH
    o.alpha_composite(Image.fromarray(R[k][f]),(X,Y));d.line([(X,Y+AY),(X+FW,Y+AY)],fill='yellow');d.line([(X,Y+AY-150),(X+FW,Y+AY-150)],fill='cyan');d.line([(X+AX,Y),(X+AX,Y+FH)],fill='lime');d.text((X+4,Y+4),k+str(f),fill='white')
o.save(O+'md_soat.png')
