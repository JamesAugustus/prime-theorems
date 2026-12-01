# T7, formula (4). The gate A + B - 1 drops the gears shared by A and B.
# Measures how often A + B - 1 is prime against 1/ln(A + B - 1), for random A, B below 10^6 that are both multiples of a level.
# Run     python3 t07_kapi_sansi.py
# Expect  ratios near 2, 3, 3.75, 4.375 for the levels 2, 6, 30, 210 (a heuristic, measured, not proved)
import random, math
N = 2 * 10**6
elek = bytearray([1]) * (N + 1); elek[0] = elek[1] = 0
for i in range(2, int(N**0.5) + 1):
    if elek[i]: elek[i*i::i] = bytearray(len(elek[i*i::i]))
random.seed(1)
print("kat   olculen   beklenen")
for kat, beklenen in ((2, 2.0), (6, 3.0), (30, 3.75), (210, 4.375)):
    asal = 0; toplam = 0.0
    for _ in range(200000):
        A = kat * random.randint(1, 10**6 // kat); B = kat * random.randint(1, 10**6 // kat)
        k = A + B - 1
        asal += elek[k]; toplam += 1 / math.log(k)
    print(f"{kat:<5} {asal / toplam:<9.2f} {beklenen}")
