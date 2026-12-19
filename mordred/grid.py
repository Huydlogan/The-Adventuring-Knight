# Đo lưới sprite sheet: python grid.py <ảnh> <số cột> <số hàng> <ảnh xem thử>
import sys,numpy as np
from PIL import Image
src,cols,rows,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
a=np.asarray(Image.open(src).convert('RGB')).astype(int);H,W=a.shape[:2];cw,ch=W/cols,H/rows
print(W,H,'nen',np.median(a.reshape(-1,3),0));T=[]
for i in range(cols*rows):
    c,r=i%cols,i//cols
    f=a[round(r*ch)+5:round((r+1)*ch)-5,round(c*cw)+5:round((c+1)*cw)-5]
    bg=np.median(f[:20].reshape(-1,3),0);m=abs(f-bg).max(2)>40
    ys=np.where(m.sum(1)>1)[0];xs=np.where(m.sum(0)>1)[0]
    sk=m.sum(); print(i+1,'tren',ys[0]+5,'day',ys[-1]+5,'trai',xs[0]+5,'phai',xs[-1]+5,'dientich',sk,'le phai',round(cw-xs[-1]-5))
    T.append(Image.fromarray(f.astype('uint8')).resize((360,360)))
o=Image.new('RGB',(360*4,360*((len(T)+3)//4)))
for i,t in enumerate(T):o.paste(t,(i%4*360,i//4*360))
o.save(out)
