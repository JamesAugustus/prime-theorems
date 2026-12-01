from math import isqrt
def isp(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def phi(p, ust):
    M=(1<<p)-1
    for k in range(1,ust+1):
        q=2*k*p+1
        if M%q==0: return 0, k, q          # tavan(0/q) = 0, carpim 0
    return 1, None, None
print("p  Mp_asal | yazildigi gibi (K=floor((2^p-2)/2p)) | K-1 ile (q<Mp) | kok siniri")
for p in range(2,32):
    M=(1<<p)-1; K=(2**p-2)//(2*p)
    a=phi(p,K); b=phi(p,K-1); c=phi(p,(isqrt(M)-1)//(2*p))
    print(f"{p:2d} {'asal ' if isp(p) else 'bil. '} {'E' if isp(M) else 'H'} | K={K:<9d} son q={2*K*p+1:<11d} Phi={a[0]} (k={a[1]}) | Phi={b[0]} | Phi={c[0]}")
