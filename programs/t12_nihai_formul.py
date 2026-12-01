# T12, formula (12). The next prime, closed and self-contained, evaluated exactly as written.
# next(p) = p + 2 + 2 * SUM_(m=1..p-2) PROD_(j=1..m) ( 1 - PROD_(k=1..K_j) ceil( ((p+2j) mod (2k+1)) / (2k+1) ) )
# Run     python3 t12_nihai_formul.py [limit]        (default 200000)
# Expect  17983 odd primes below 200000, 0 wrong
import sys
from math import isqrt
L = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
def tavan_kalan(n, d): return 0 if n % d == 0 else 1          # ceil((n mod d)/d)
def ic_carpim(n):                                             # hicbir tek cark n'yi bolmuyorsa 1
    K = (isqrt(n) - 1) // 2
    for k in range(1, K + 1):
        if tavan_kalan(n, 2 * k + 1) == 0: return 0
    return 1
def sonraki(p):
    toplam = 0; carpim = 1
    for m in range(1, p - 1):                                 # m = 1 .. p - 2
        carpim *= 1 - ic_carpim(p + 2 * m)                    # PROD_(j=1..m), bir kez 0 olunca hep 0
        if carpim == 0: break                                 # kalan terimler 0, toplam degismez
        toplam += carpim
    return p + 2 + 2 * toplam
elek = bytearray([1]) * (2 * L + 10); elek[0] = elek[1] = 0
for i in range(2, isqrt(2 * L + 10) + 1):
    if elek[i]: elek[i*i::i] = bytearray(len(elek[i*i::i]))
say = yanlis = 0
for p in range(3, L, 2):
    if not elek[p]: continue
    q = p + 2
    while not elek[q]: q += 2
    say += 1; yanlis += sonraki(p) != q
print(f"{L} altinda {say} tek asal, yanlis {yanlis}")
print("ornek", sonraki(23), sonraki(113), " p = 2 icin formul", 2 + 2, "verir (formul tek asallar icindir)")
