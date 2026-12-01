import time, sys
from math import isqrt, gcd
def mr(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
W=30030; free=[r for r in range(W) if gcd(r,W)==1]
def kucuk_asallar(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
start=int(sys.argv[1]); adet=int(sys.argv[2])
G=[q for q in kucuk_asallar(isqrt(start*2)+1) if q>13]
def offs(p):
    b=p-p%W; i=0
    while True:
        for r in free:
            c=b+r+i*W
            if c>p: yield c-p
        i+=1
# baslangic asali: start'tan sonraki ilk asal (MR ile), sonra formul yurur
p=start
while not mr(p): p+=1
t=time.time(); yanlis=0; n=0
while n<adet:
    r0=[p%q for q in G]
    for d in offs(p):
        c=p+d; lim=isqrt(c)
        if all((r+d)%q for q,r in zip(G,r0) if q<=lim): break
    # dogru cevap
    e=p+1
    while not mr(e): e+=1
    if c!=e: yanlis+=1
    p=c; n+=1
print(f"baslangic {start}, {adet} ardisik asal, yanlis {yanlis}, son {p}, {time.time()-t:.1f} s, disli {len(G)}")
