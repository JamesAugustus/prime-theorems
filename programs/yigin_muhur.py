import sys, gmpy2, time
from gmpy2 import mpz
def muhur(c):
    M=(mpz(1)<<c)-1; S=mpz(4)
    for _ in range(c-3):
        x=S*S-2
        x=(x>>c)+(x&M); S=(x>>c)+(x&M)
    h=pow(mpz(2),(c+1)//2,M); return S==h or S==M-h
t=time.time(); bul=[]
adaylar=[int(l) for l in open(sys.argv[1])]
for c in adaylar:
    if muhur(c): bul.append(c)
print("aday",len(adaylar),"muhurden gecen",bul, f"{time.time()-t:.1f}s")
