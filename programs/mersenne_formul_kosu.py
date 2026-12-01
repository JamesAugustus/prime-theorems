import math, time, sys
from math import isqrt, gcd
def isp(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
v=6; W=30030; WP=[2,3,5,7,11,13]
free=[r for r in range(W) if gcd(r,W)==1]
gears=[q for q in range(17,2000) if isp(q)]   # G_v, evren disi
def offsets(p):
    # Delta W_v(p): p'den serbest capalara uzakliklar
    base=p-(p%W); i=0
    while True:
        for r in free:
            c=base+r+i*W
            if c>p: yield c-p
        i+=1
def tfkapi(c,B):
    r=(-c)%4; j=0
    while True:
        for k in (4*j,4*j+r):
            if k>=1 and 2*k*c+1<=B and pow(2,c,2*k*c+1)==1: return 0,k
        if 2*(4*j)*c+1>B: return 1,0
        j+=1
def muhur(c):
    M=(1<<c)-1; S=4
    for _ in range(c-3):
        x=S*S-2
        if x<0: x+=M
        x=(x>>c)+(x&M); S=(x>>c)+(x&M)
    h=pow(2,(c+1)//2,M); return S==h or S==M-h
def sonraki(p,Bmax,stat):
    r0={q:p%q for q in gears}
    for d in offsets(p):
        c=p+d
        if any((r0[q]+d)%q==0 for q in gears if q*q<=c): continue
        stat['us']+=1
        ok,_=tfkapi(c,min(Bmax,isqrt((1<<c)-1)))
        if not ok: stat['tf']+=1; continue
        stat['ll']+=1
        if muhur(c): return c
LIM=int(sys.argv[1]); Bmax=int(sys.argv[2])
p=int(sys.argv[3]) if len(sys.argv)>3 else 17; yol=[p]; stat=dict(us=0,tf=0,ll=0); t=time.time()
while True:
    p=sonraki(p,Bmax,stat)
    yol.append(p); print(p, f"{time.time()-t:.1f}s", flush=True)
    if p>LIM: break
print("yol",yol); print(stat)
