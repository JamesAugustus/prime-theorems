# Programs

James Augustus · ORCID [0009-0002-7286-7730](https://orcid.org/0009-0002-7286-7730) · December 2026

The programs behind the counts. Every number quoted as COUNT in the theorems and formulas comes out of one of these. Each program is one file and runs on its own. Python 3, and gcc for the C files. Program comments and outputs are in Turkish.

| program | for | what it checks | run | expect |
|---|---|---|---|---|
| [`test_disli.py`](test_disli.py) | T1 … T4, (7) (8) (9) (11) | the gear chain feeds itself, the next prime formula, the plateau, the direct index | `python3 test_disli.py` | chain equal to the primes below 10⁶, formula true for n = 1 … 2000 |
| [`core_kapi_sina.py`](core_kapi_sina.py) | T3b, (10) | n is prime exactly when n does not divide the core before it (needs sympy) | `python3 core_kapi_sina.py 3000` | 0 mismatches |
| [`t07_kapi_sansi.py`](t07_kapi_sansi.py) | T7, (4) | how often A + B − 1 is prime when A and B share a level | `python3 t07_kapi_sansi.py` | ratios near 2, 3, 3.75, 4.375 |
| [`esik_bolmeler.py`](esik_bolmeler.py) | T8, T9, (5) (6) | the splits of even n and the Hardy and Littlewood estimate (needs numpy) | `python3 esik_bolmeler.py` | no even n up to 10⁷ without a split, ratio 0.996 |
| [`kanal.c`](kanal.c) | T11, (15) | one channel as prime counter and as Resolver | `gcc -O2 kanal.c -o kanal && ./kanal` | 168 primes below 1000, the factor 193 707 721 of 2⁶⁷ − 1 |
| [`t12_nihai_formul.py`](t12_nihai_formul.py) | T12, (12) | the closed formula for the next prime, evaluated as written | `python3 t12_nihai_formul.py` | 17 983 odd primes below 200 000, 0 wrong |
| [`sonraki_asal_buyuk.py`](sonraki_asal_buyuk.py) | (14) | the wheel form with the phase read once, against Miller and Rabin | `python3 sonraki_asal_buyuk.py 1000000000000 100` | 100 consecutive primes after 10¹², 0 wrong |
| [`t13_pascal_np.py`](t13_pascal_np.py) | T13, (20) | N(c) ≥ c + 2 and the range of N(p) − p − ½ log₂(πp/2) | `python3 t13_pascal_np.py` | true for 7 ≤ c ≤ 20 000, 2 259 primes, maximum 0.2706 at p = 7 |
| [`t14_muhur_ve_kokler.py`](t14_muhur_ve_kokler.py) | T14, (18) (19) | the seal with its sign, and the 2^k roots of P_k | `python3 t14_muhur_ve_kokler.py` | no errors for prime p ≤ 640, signs as listed in T14 |
| [`t15_fold_ve_k.py`](t15_fold_ve_k.py) | T15, (16) (17) (22) | two folds are enough, the k progression, the trial bound below M_c | `python3 t15_fold_ve_k.py` | a fixed bound loses 7, 13, 17, 19, the bound below M_c gives all |
| [`t15_darbogaz.py`](t15_darbogaz.py) | T15 | the bottleneck, square against fold against plain mod | `python3 t15_darbogaz.py` | almost all of the time in the square |
| [`mersenne_formul_kosu.py`](mersenne_formul_kosu.py) | T15, (22) | the next Mersenne exponent formula, walked from 17 | `python3 mersenne_formul_kosu.py 10000 1000000` | 17 → 19 → … → 9941 → 11213, none missed |
| [`next137.py`](next137.py) | (23) | the same search written on the 1-3-7 stack | `python3 next137.py` | 7 → 13 → … → 607 |
| [`kanal_ikili_m67.c`](kanal_ikili_m67.c) | (15) (23) | the binary channel on 2⁶⁷ − 1, 67 steps per channel | `gcc -O2 kanal_ikili_m67.c -o k2 && ./k2` | factor 193 707 721 at channel 722 790 |
| [`kanal_sekizlik_m67.c`](kanal_sekizlik_m67.c) | (15) (23) | the octal flow r ← 8r + 7, 22 steps per channel | `gcc -O2 kanal_sekizlik_m67.c -o k8 && ./k8` | the same factor in a third of the steps |
| [`yigin_oklari.c`](yigin_oklari.c) | (21) (23) | every channel throws one arrow onto a stack height | `gcc -O2 yigin_oklari.c -o oklar && ./oklar` | no arrow on a Mersenne prime exponent up to 2000 |
| [`yigin_tam_test.c`](yigin_tam_test.c) | (22) (23) | stage 1 of the full stack test, arrows from 1 270 606 channels | `gcc -O2 -fopenmp yigin_tam_test.c -o tam && ./tam 20000000 25000 > bos.txt` | 1 598 heights left empty |
| [`yigin_muhur.py`](yigin_muhur.py) | (18) (22) | stage 2, the seal on the empty heights (needs gmpy2) | `python3 yigin_muhur.py bos.txt` | exactly the 25 Mersenne exponents from 3 to 23 209 |
| [`phi11.py`](phi11.py) | T16, (21) | Φ₁₁ as written, one short, and with the root limit | `python3 phi11.py` | as written always 0, one short equals M_p prime for odd p |
| [`phi11_tum.c`](phi11_tum.c) | T16, (21) | the channels of Φ₁₁ for every prime exponent up to 136 279 841 | `gcc -O3 -fopenmp phi11_tum.c -o tum && ./tum 36` | 7 713 643 exponents, no channel at zero on a known Mersenne exponent |
| [`phi11_aralik.c`](phi11_aralik.c) | T16, (21) | the same for a range, writing the exponents with and without a gear | `gcc -O3 -fopenmp phi11_aralik.c -o aralik -lm && ./aralik 136279842 220000000 40` | 1 245 840 with a gear, 3 163 056 without |
| [`t17_zincir.c`](t17_zincir.c) | T17, (24) … (27) | the doubling gear and the chains | `gcc -O3 t17_zincir.c -o zincir && ./zincir 136279842 220000000` | 148 004 exponents caught, a chain of 9 from 198 479 579 |
| [`bow_draw_geri.py`](bow_draw_geri.py) | (28) (29) (30) | the arrow lands at n(p), the cube root returns p, the arrow alone is no test | `python3 bow_draw_geri.py` | true for 17 982 primes below 200 000 |
| [`bow_draw_mersenne_kup.py`](bow_draw_mersenne_kup.py) | (31) | the arrow of a Mersenne number lands just below 2^(3p) | `python3 bow_draw_mersenne_kup.py` | true for p = 3 … 127 and 521 |

The long runs take minutes on 16 threads (`phi11_tum.c` with 36 takes about 40 seconds, the seal up to 25 000 about 3 minutes). The others finish in seconds.

## License

The programs are under the MIT License (see `LICENSE-MIT` in the root). Copyright (c) 2026 James Augustus.
