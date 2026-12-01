# T13.3, formula (20). Pascal rows without carries in base 2^p - 1.
# N(p) = max { n : C(n, floor(n/2)) < 2^p - 1 }.  Checks N(c) >= c + 2 for every c from 7 to the limit,
# the sharp boundary at c = 6, and the range of N(p) - p - (1/2) log2(pi p / 2) over the primes.
# Run     python3 t13_pascal_np.py [limit]        (default 20000)
# Expect  N(c) >= c + 2 for all 7 <= c <= 20000, 2259 primes, maximum 0.2706 at p = 7, minimum above -1
import sys
from math import comb, log2, pi, isqrt
L = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
asal = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
n = 1; orta = 1                                    # orta = C(n, floor(n/2))
def ilerlet(n, orta):                              # C(n+1, floor((n+1)/2))
    return (n + 1, orta * (n + 1) // (n // 2 + 1)) if n % 2 == 0 else (n + 1, orta * 2)
N = {}
for c in range(3, L + 1):
    M = (1 << c) - 1
    while True:
        n2, o2 = ilerlet(n, orta)
        if o2 < M: n, orta = n2, o2
        else: break
    N[c] = n
print("N(3), N(5), N(6), N(7) =", N[3], N[5], N[6], N[7], "  C(8,4) =", comb(8, 4), ">= 63, C(9,4) =", comb(9, 4), "< 127")
print("her 7 <= c <=", L, "icin N(c) >= c + 2 :", all(N[c] >= c + 2 for c in range(7, L + 1)))
P = [p for p in range(7, L + 1) if asal(p)]
E = {p: N[p] - p - 0.5 * log2(pi * p / 2) for p in P}
enb = max(E, key=E.get); enk = min(E, key=E.get); ikinci = max((p for p in P if p > 7), key=E.get)
print(len(P), "asal.  en buyuk E(%d) = %.5f,  7'den sonra en buyuk E(%d) = %.5f,  en kucuk E(%d) = %.5f" % (enb, E[enb], ikinci, E[ikinci], enk, E[enk]))
