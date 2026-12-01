# core_kapi_sina.py: delta_core'un (k, core{k-1,0}'ı böler mi) asallıkla aynı olduğunu büyük k'da sınar.
# Çarpımı kurmadan, Kummer ile: p'nin core{k-1,0} içindeki üssü = 1..k-1 satırlarındaki eldelerin toplamı.
import sys
from sympy import factorint, isprime
def E(n, p):                      # p'nin c(1)…c(n) çarpımındaki üssü (elde toplamı)
    t = 0
    for m in range(1, n + 1):
        a, b, c, s = m // 2, m - m // 2, 0, 0
        while a or b or c:
            u = a % p + b % p + c; c = 1 if u >= p else 0; s += c; a //= p; b //= p
        t += s
    return t
N = int(sys.argv[1]); bozuk = []
for k in range(5, N + 1, 2):
    bolur = all(E(k - 1, p) >= a for p, a in factorint(k).items())
    if bolur == isprime(k): bozuk.append(k)
print(f"tek k, 5 ≤ k ≤ {N}: {len(range(5, N + 1, 2))} sayı, uyuşmayan {len(bozuk)} {bozuk[:10]}")
