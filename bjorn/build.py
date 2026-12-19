import numpy as np,cv2,sys;sys.path.insert(0,'.')
from cut import *
from PIL import Image
FW,FH,AX,AY=260,210,130,196
def place(f,s,dy=0):
    h,w=f.shape[:2];g=cv2.resize(f,(max(1,int(w*s)),max(1,int(h*s))),interpolation=cv2.INTER_AREA)
    t,b,fx=meas(g);out=np.zeros((FH,FW,4),np.uint8)
    ox=int(round(AX-fx));oy=int(round(AY-b-dy))
    H,W=g.shape[:2];x0,y0=max(0,ox),max(0,oy);x1,y1=min(FW,ox+W),min(FH,oy+H)
    out[y0:y1,x0:x1]=g[y0-oy:y1-oy,x0-ox:x1-ox];return out
def strip(frames):return np.concatenate(frames,1)
K=float(sys.argv[1]) if len(sys.argv)>1 else .8
R={}
fr=cut('src/bjorn_idlexbow.png',6);R['idlexbow']=strip([place(f,.328*K) for f in fr])
a=cut('src/bjorn_runxbow.png',8)+cut('src/bjorn_runxbow2.png',8);R['runxbow']=strip([place(f,.39*K) for f in a])
fr=cut('src/bjorn_wpxbow.png',6);R['wpxbow']=strip([place(f,.328*K) for f in fr])
fr=cut('src/bjorn_jfxbow.png',8)
# ground line per row = max bottom in that row
bots=[meas(f)[1] for f in fr];g1=max(bots[:4]);g2=max(bots[4:])
def pj(i):
    g=g1 if i<4 else g2;return place(fr[i],.363*K,dy=(g-bots[i])*.363*K)
R['jumpxbow']=strip([pj(i) for i in [1,2,3]]);R['jtrxbow']=strip([pj(i) for i in [4,5]]);R['fallxbow']=strip([pj(i) for i in [6,7]])
for k,v in R.items():Image.fromarray(v).save(f'new_{k}.png');print(k,v.shape)
