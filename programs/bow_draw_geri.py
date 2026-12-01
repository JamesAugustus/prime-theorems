from math import isqrt
def isp(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def Sfloor(N,m):  # sum_{j=0}^{N} floor(j/m)
    if N<0: return 0
    q,r=divmod(N,m); return m*q*(q-1)//2+q*(r+1)
def Sfact(N,p):   # sum_{j=0}^{N} v_p(j!)
    s=0; pk=p
    while pk<=N: s+=Sfloor(N,pk); pk*=p
    return s
def E(n,p):  # v_p(core{n,0}) = sum_{k=1}^n [v_p(k!) - v_p(floor(k/2)!) - v_p(ceil(k/2)!)]
    a=Sfact(n,p)
    # floor(k/2), k=1..n : j appears for k=2j,2j+1
    h=n//2
    fl = 2*Sfact(h,p) - (0 if n%2 else vfact(h,p))   # j=h appears once if n even
    # ceil(k/2), k=1..n : j=1..ceil(n/2), j appears for k=2j-1,2j
    c=(n+1)//2
    ce = 2*Sfact(c,p) - (vfact(c,p) if n%2 else 0)
    return a-fl-ce
def vfact(N,p):
    s=0; pk=p
    while pk<=N: s+=N//pk; pk*=p
    return s
# kucuk kontrol: dogrudan
from math import comb
def Edir(n,p):
    t=0
    for k in range(1,n+1):
        x=comb(k,k//2)
        while x%p==0: x//=p; t+=1
    return t
assert all(E(n,p)==Edir(n,p) for p in (2,3,5,7) for n in range(1,400))
def D(p):
    e=p%3
    return p**3+(4*p*p+(3+e)*p+3*e-17)//6
# 1. geri donus: floor(cbrt(n(p))) = p
def icbrt(n):
    x=round(n**(1/3))
    while x**3>n: x-=1
    while (x+1)**3<=n: x+=1
    return x
P=[p for p in range(5,200000) if isp(p)]
print("1. her asal icin E(D(p),p)=D(p):", all(E(D(p),p)==D(p) for p in P[:3000]))
print("1b. kup kok geri donusu floor(cbrt(n(p)))=p, 5<=p<200000:", all(icbrt(D(p))==p for p in P), len(P))
# 2. bilesik m: v_m(core{D(m)}) = D(m) olur mu?
def fac(m):
    f={};d=2
    while d*d<=m:
        while m%d==0: f[d]=f.get(d,0)+1; m//=d
        d+=1
    if m>1: f[m]=f.get(m,0)+1
    return f
def vm(n,m): return min(E(n,q)//e for q,e in fac(m).items())
bad=[]
for m in range(5,20001):
    if m%3==0: continue
    ok = vm(D(m),m)==D(m)
    if ok!=isp(m): bad.append(m)
print("2. m asal <=> v_m(core{D(m)})=D(m), 5..20000 (3'un katlari haric):", len(bad)==0, bad[:10])
# 3. carpansiz: m tabaninda elde sayisi (E'yi m asal degilmis gibi, ayni formulle)
bad=[]
for m in range(5,20001):
    if m%3==0: continue
    if (E(D(m),m)==D(m)) != isp(m): bad.append(m)
print("3. m asal <=> E_m(D(m))=D(m) (m tabaninda elde, carpansiz), 5..20000:", len(bad)==0, len(bad), bad[:15])
