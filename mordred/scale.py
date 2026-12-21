import sys;sys.path.insert(0,'.')
import numpy as np,cv2
from cut import cut
from PIL import Image
D=sys.argv[1]+'/'  # thư mục chứa ảnh gốc mordred_*.png
idle=cut(D+'mordred_idle.png',6)[0];m=idle[...,3]>20;ys=np.where(m.any(1))[0];t=ys[0]
hh=int((ys[-1]-t)*.14);xs=np.where(m[t:t+hh].any(0))[0]
T=idle[t:t+hh,xs[0]:xs[-1]+1];Image.fromarray(T).save('head_t.png')
def best(f):
    img=cv2.cvtColor(np.ascontiguousarray(f[...,:3]),cv2.COLOR_RGB2GRAY);img[f[...,3]<20]=255;r=[]
    for s in np.arange(.6,1.1,.01):
        t=cv2.resize(T,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);g=cv2.cvtColor(np.ascontiguousarray(t[...,:3]),cv2.COLOR_RGB2GRAY);mk=(t[...,3]>20).astype(np.uint8)
        if g.shape[0]>=img.shape[0] or g.shape[1]>=img.shape[1]:break
        v=cv2.matchTemplate(img,g,cv2.TM_CCORR_NORMED,mask=mk).max();r.append((v,round(s,2)))
    return max(r)
if __name__=='__main__':
    for n,k in [('idle',6),('run1_v2',8),('run2',8),('atk1',6),('atk2',6),('atk3',8),('dash',6),('jump',6),('fall',4)]:
        fr=cut(D+f'mordred_{n}.png',k);b=[best(f) for f in fr];print(n,[x[1] for x in b],'median',np.median([x[1] for x in b]),'score',round(float(np.mean([x[0] for x in b])),3))
