# T15, the measured bottleneck. One Lucas-Lehmer step in Python big integers, square against two folds against a plain mod.
# Run     python3 t15_darbogaz.py
# Expect  the fold far cheaper than the mod, and nearly all of the time in the square (times depend on the machine)
import time
for c in (9689, 86243, 1257787):
    M = (1 << c) - 1; S = pow(3, c, M); n = 50
    t = time.perf_counter()
    for _ in range(n): x = S * S - 2
    kare = time.perf_counter() - t
    t = time.perf_counter()
    for _ in range(n):
        y = (x >> c) + (x & M); y = (y >> c) + (y & M)
    katla = time.perf_counter() - t
    t = time.perf_counter()
    for _ in range(n): z = x % M
    bol = time.perf_counter() - t
    assert y % M == z
    print(f"c = {c}  kare {kare / n * 1e3:.3f} ms  iki katlama {katla / n * 1e3:.3f} ms  duz mod {bol / n * 1e3:.3f} ms  karenin payi %{100 * kare / (kare + katla):.1f}")
