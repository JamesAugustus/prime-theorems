# T15, formulas (16), (17), (22). Two folds are enough, the k progression equals q = +-1 (mod 8), and the trial bound must stay below M_c.
# Run     python3 t15_fold_ve_k.py
# Expect  k rule equal for every odd c < 3000, fold never above M_c, a fixed bound 10^6 loses 7 13 17 19, the bound below M_c gives all
from math import isqrt
asal = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
def k_dizisi(c, B):                                   # k = 4j ve 4j + (-c mod 4), k >= 1, 2kc + 1 <= B
    r = (-c) % 4; j = 0; out = []
    while 2 * (4 * j) * c + 1 <= B or j == 0:
        for k in (4 * j, 4 * j + r):
            if k >= 1 and 2 * k * c + 1 <= B: out.append(k)
        j += 1
    return sorted(out)
fark = 0
for c in range(3, 3000, 2):
    for B in (10**4, 10**6):
        mod8 = [k for k in range(1, (B - 1) // (2 * c) + 1) if (2 * k * c + 1) % 8 in (1, 7)]
        fark += k_dizisi(c, B) != mod8
print("k dizisi ile q = +-1 (mod 8) ayni, tek c < 3000, fark", fark)
def muhur(c):
    M = (1 << c) - 1; S = 4; tasan = 0
    for _ in range(c - 3):
        x = S * S - 2
        if x < 0: x = M - 1                           # odunc kurali, S = 1 iken
        x = (x >> c) + (x & M); S = (x >> c) + (x & M)  # Fold iki kez
        tasan += S > M
    h = pow(2, (c + 1) // 2, M)
    return S in (h, M - h), tasan
def yol(sinir):
    out = []; tasan = 0
    for c in range(7, 641):
        if not asal(c): continue
        B = sinir(c)
        if any(pow(2, c, 2 * k * c + 1) == 1 for k in k_dizisi(c, B)): continue
        m, t = muhur(c); tasan += t
        if m: out.append(c)
    return out, tasan
for ad, sinir in (("sabit B = 10^6", lambda c: 10**6), ("B < M_c", lambda c: min(10**6, (1 << c) - 2)), ("B <= kok(M_c)", lambda c: min(10**6, isqrt((1 << c) - 1)))):
    y, t = yol(sinir)
    print(f"{ad:<16} {y}   iki katlamadan sonra M_c'yi asan {t}")
