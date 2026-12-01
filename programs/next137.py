from math import comb, isqrt
def chi(c):
    pr=1
    for k in range(1,c): pr=pr*comb(k,k//2)%c
    return pr%c!=0
def flow(q,h,m):          # Resolver, sekizlik: bas hane (h=1 -> 1, h=2 -> 3), sonra m tane 7
    r=(1<<h)-1
    for _ in range(m): r=(8*r+7)%q
    return r
def D(c):
    B=min(10**6,isqrt((1<<c)-1)); out=[]; k=1
    while 2*k*c+1<=B:
        if k%4 in (0,(-c)%4): out.append(2*k*c+1)
        k+=1
    return out
def seal(c):
    M=(1<<c)-1;S=4
    for _ in range(c-3): S=(S*S-2)%M
    h=pow(2,(c+1)//2,M); return S in (h,M-h)
def next137(h,m):
    c0=3*m+h
    for c in range(c0+1,10**6):
        hh=c%3
        if hh==0: continue          # bas hane 7, c 3'un kati
        mm=(c-hh)//3
        assert 3*mm+hh==c and oct((1<<c)-1)[2:]==str((1<<hh)-1)+'7'*mm
        if not chi(c): continue
        if any(flow(q,hh,mm)==0 for q in D(c)): continue   # NOR
        if seal(c): return c
c=7; yol=[c]
while c<600:
    c=next137(c%3,(c-c%3)//3); yol.append(c)
print(yol)
