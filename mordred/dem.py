import sys,glob
from concurrent.futures import ProcessPoolExecutor as P
from cut import cut
K8='run1_v2 run2 atk3 death walk up down r runaxe runaxe2 runspear runspear2 runxbow runxbow2 wpaxe jfaxe jfspear jfxbow'.split()
def f(p):
    n=p.replace('\\','/').split('/')[-1][8:-4];cut(p,8 if n in K8 else 4 if n in('fall','hurt') else 6)
if __name__=='__main__':
    fs=[p for p in glob.glob(sys.argv[1]+'/mordred_*.png') if not p.endswith(('_v1.png','can_dau.png','run1.png'))]
    with P(6) as e:list(e.map(f,fs))
    print(len(fs),'sheet')
