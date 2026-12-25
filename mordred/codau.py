# codau.py <thư mục ảnh> <sheet:số khung ...>: cỡ đầu trung vị so với Idle, dùng để đặt KW trong build.py
import sys;D,*A=sys.argv[1:];sys.argv=['x',D]
import numpy as np,scale
from cut import cut
for a in A:
    n,c=a.split(':');b=[scale.best(f) for f in cut(D+f'/mordred_{n}.png',int(c))]
    print(n,'trung vi',round(float(np.median([x[1] for x in b])),2),[round(float(x[1]),2) for x in b],'khop',round(float(np.mean([x[0] for x in b])),3))
