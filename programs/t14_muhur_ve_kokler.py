# T14, formulas (18) and (19). The seal one step before zero, and the bundled backward polynomial P_k.
# 1. For every prime p from 3 to 640: M_p is prime exactly when S_(p-3) = +-2^((p+1)/2) (mod M_p). Prints the sign.
# 2. For p = 5, 7, 13, 17 and every k <= p - 2: P_k has exactly 2^k roots mod M_p.
# Run     python3 t14_muhur_ve_kokler.py
# Expect  no errors, signs + for 3 5 13 31 61 127 and - for 7 17 19 89 107 521 607, root counts all 2^k
from math import isqrt
asal = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
MERSENNE = {3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607}
arti, eksi, yanlis = [], [], 0
for p in range(3, 641):
    if not asal(p): continue
    M = (1 << p) - 1; S = 4
    for _ in range(p - 3): S = (S * S - 2) % M
    h = pow(2, (p + 1) // 2, M)
    muhur = S in (h, M - h)
    yanlis += muhur != (p in MERSENNE)
    if muhur: (arti if S == h else eksi).append(p)
print("muhur, 3..640 asal p, yanlis", yanlis)
print("isaret +", arti); print("isaret -", eksi)
for p in (5, 7, 13, 17):
    M = (1 << p) - 1; tamam = True
    deger = list(range(M))                              # P_0(x) = x
    for k in range(1, p - 1):
        deger = [(v * v - 2) % M for v in deger]        # P_k(x) = P_(k-1)(x)^2 - 2, ileri adimla ayni
        tamam &= deger.count(0) == 2 ** k
    print(f"p = {p}, k = 1 .. {p - 2}, kok sayisi hep 2^k :", tamam)
