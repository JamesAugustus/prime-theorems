# esik_bolmeler.py (30 Kasım 2026).
# Sayfa 09 deneyi. Çift n = u + v bölmelerinde iki parçanın sonrakisi de asal mı (11_u ve 11_v asal)?
# Eşik kuralı 11_u + 11_v − 1 = 11_(u+v) ile bu, m = n + 2'nin iki asalın toplamı olarak yazılışları (Goldbach).
# r(n) = bu bölmelerin sayısı (u ≥ v). Asal listesi bizim elekten, sayım asal dizisinin kendisiyle evrişimi (FFT).
import sys, math, numpy as np
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**7
M = N + 2
e = np.ones(M + 1, dtype=bool); e[:2] = False
for i in range(2, int(M**0.5) + 1):
    if e[i]: e[i*i::i] = False
a = e.astype(np.float64); L = 1 << (2 * M + 1).bit_length()
c = np.rint(np.fft.irfft(np.fft.rfft(a, L) ** 2, L)[:M + 1]).astype(np.int64)
m = np.arange(M + 1)
r = (c + np.where(m % 2 == 0, e[np.minimum(m // 2, M)], False)) // 2     # sırasız: u ≥ v
C2 = 0.6601618158468696                                                    # ikiz asal sabiti
def tahmin(mm):                                                            # Hardy–Littlewood tahmini (sırasız, integralli)
    f, k, x = 1.0, 3, mm
    while x % 2 == 0: x //= 2
    p = 3
    while p * p <= x:
        if x % p == 0:
            f *= (p - 1) / (p - 2)
            while x % p == 0: x //= p
        p += 2
    if x > 2: f *= (x - 1) / (x - 2)
    t = np.linspace(2.0, mm - 2.0, 4001); g = 1.0 / (np.log(t) * np.log(mm - t))       # ∫ dt / (ln t · ln(m − t))
    return C2 * f * float(np.sum((g[1:] + g[:-1]) / 2 * np.diff(t)))                   # sırasız bölmeler için
ev = m[6::2]                                                               # m = n + 2 çift, n ≥ 4
sifir = int((r[ev] == 0).sum())
print(f"n = 4 … {N}, çift n sayısı {len(ev)}, hiç bölmesi olmayan n sayısı {sifir}")
print(f"{'n':>10} {'m = n+2':>10} {'r(n)':>8} {'tahmin':>9} {'oran':>6}   örnek bölme (u + v, 11_u ve 11_v)")
for n in [4, 16, 22, 100, 1000, 10**4, 10**5, 10**6, 10**7 - 2]:
    if n > N: continue
    mm = n + 2; t = tahmin(mm)
    q = next(q for q in range(2, mm) if e[q] and e[mm - q]); u, v = mm - q - 1, q - 1
    print(f"{n:>10} {mm:>10} {r[mm]:>8} {t:>9.1f} {r[mm]/t:>6.3f}   {u} + {v}  ({u+1} ve {v+1})")
print("\nOn katlık aralıklarda (her aralıkta) en az bölme ve ortalama oran r / tahmin")
lo = 6
while lo <= N:
    hi = min(lo * 10, N + 2); s = np.arange(lo + (lo % 2), hi + 1, 2); s = s[s >= 6]
    rr = r[s]; i = int(np.argmin(rr)); oran = np.mean([rr[k] / tahmin(int(s[k])) for k in range(0, len(s), max(1, len(s) // 2000))])
    print(f"  n {lo-2:>9} … {hi-2:<9} en az {rr[i]:>6} (n = {s[i]-2})   ortalama oran {oran:.3f}")
    lo = hi
taban = min(10**6, (N - 2000) // 2 * 2)
print(f"\n3'e bölünme etkisi (n = {taban} civarı, 1000 çift sayı)")
s = np.arange(taban, taban + 2000, 2)
for k in range(3):
    t = s[(s % 3) == k]; print(f"  m ≡ {k} (mod 3)   ortalama r = {r[t].mean():.0f}")
