def Sfloor(N,m):
    if N<0: return 0
    q,r=divmod(N,m); return m*q*(q-1)//2+q*(r+1)
def Sfact(N,p):
    s=0; pk=p
    while pk<=N: s+=Sfloor(N,pk); pk*=p
    return s
def vfact(N,p):
    s=0; pk=p
    while pk<=N: s+=N//pk; pk*=p
    return s
def E(n,p):
    h=n//2; c=(n+1)//2
    fl=2*Sfact(h,p)-(0 if n%2 else vfact(h,p))
    ce=2*Sfact(c,p)-(vfact(c,p) if n%2 else 0)
    return Sfact(n,p)-fl-ce
def D(p):
    e=p%3; return p**3+(4*p*p+(3+e)*p+3*e-17)//6
def icbrt(n):
    lo,hi=0,1<<(n.bit_length()//3+2)
    while lo<hi:
        m=(lo+hi+1)//2
        if m**3<=n: lo=m
        else: hi=m-1
    return lo
for p in (3,5,7,11,13,17,19,23,29,31,61,67,89,127,521):
    M=(1<<p)-1; n=D(M); asal = p in (3,5,7,13,17,19,31,61,89,127,521)
    print(p, "asal   " if asal else "bilesik", "E_M(n)=n:", E(n,M)==n, " 2^3p-n=(7M²+7M+10)/3:", (1<<3*p)-n==(7*M*M+7*M+10)//3, " ⌊∛n⌋=M:", icbrt(n)==M)
