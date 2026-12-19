import numpy as np,cv2,json
from PIL import Image
out={}
def cells(path):
    im=np.array(Image.open(path).convert('RGB'));H,W=im.shape[:2];c,r=4,2;fs=[]
    for i in range(8):
        x0,y0=int((i%c)*W/c),int((i//c)*H/r);x1,y1=int((i%c+1)*W/c),int((i//c+1)*H/r);m=4
        fs.append(im[y0+m:y1-m,x0+m:x1-m])
    h=min(f.shape[0] for f in fs);w=min(f.shape[1] for f in fs);return [f[:h,:w] for f in fs]
def rgba(f):
    mx=f.max(2).astype(np.float32);a=np.clip((mx-14)*2.3,0,255)
    rgb=np.clip(f.astype(np.float32)*255/np.maximum(a,1)[...,None],0,255);rgb[a<1]=0
    return np.dstack([rgb,a]).astype(np.uint8)
def box(fs):
    m=np.zeros(fs[0].shape[:2],bool)
    for f in fs:m|=f.max(2)>24
    ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];return ys[0],ys[-1]+1,xs[0],xs[-1]+1
for k in ['q','e','r','block']:
    fs=cells(f'src/bjorn_vfx_{k}.png')
    groups=[list(range(8))] if k in('q','e') else [[0,1,2,3],[4,5,6,7]]
    for gi,g in enumerate(groups):
        sub=[fs[i] for i in g];y0,y1,x0,x1=box(sub)
        # symmetric horizontal crop around cell center
        cw=sub[0].shape[1];cx=cw//2;hw=max(cx-x0,x1-cx)+4;x0,x1=max(0,cx-hw),min(cw,cx+hw)
        st=np.concatenate([rgba(f[y0:y1,x0:x1]) for f in sub],1)
        name=f'{k}{gi}';Image.fromarray(st).save(f'vfx_{name}.png')
        out[name]={'n':len(g),'fw':int(x1-x0),'fh':int(y1-y0),'cell':[cw,sub[0].shape[0]],'box':[int(x0),int(y0),int(x1),int(y1)]}
        print(name,out[name])
json.dump(out,open('vfx.json','w'))
