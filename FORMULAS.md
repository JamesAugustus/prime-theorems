# Formulas

James Augustus · ORCID 0009-0002-7286-7730

Only the formulas that hold. Each formula is followed by its terms and what they do. The bracket points to the statement with the proof and the checks, the line after it says whether the result is known. Heuristic estimates are marked. Most formulas restate known results in the language of gears and gates. As computations they are not faster than trial division.

Notation. A digit string with a subscript is read in that base, so 11_x = x + 1 and 111_x = x² + x + 1. M_p = 2^p − 1. [x] = 1 if x holds, else 0. Gate(k) = 1 if k is a copy (some gear at zero), 0 if k is prime. Open = 1 − Gate.

---

## Threshold and gate

**(1)**  [T5]  elementary

```
11_u + 11_v − 1 = 11_(u+v)
```

- `11_x`  the successor of x, x + 1
- `− 1`  removes the second threshold, two parts joined keep one +1

**(2)**  [T6]  elementary

```
g ≥ 2,  g | A,  g | B   ⇒   A + B − 1 ≡ −1 (mod g)
```

- `g`  a gear shared by A and B
- `A + B − 1`  the gate of the two parts, see (1)
- `≡ −1`  the shared gear never lands on zero at the gate, so it drops out

**(3)**  [T10]  elementary

```
11a² + a = [11] 1 0 _a
a + a/(a² + a) = 111_a / 11_a
```

- `11a²`  eleven times a²
- `[11] 1 0 _a`  the digits [11], 1, 0 read in base a (Horner, exponents 2 1 0), [11] is one digit worth eleven
- `111_a / 11_a`  (a² + a + 1)/(a + 1), the block one level up divided by the block below

**(4)**  [T7, HEURISTIC]  heuristic, the usual local density factor

```
P( A + B − 1 prime )  ≈  Π_(p | A, p | B) p/(p − 1)  ·  1/ln(A + B − 1)
```

- `≈`  a heuristic estimate, measured (1.99, 3.00, 3.75, 4.37 for levels 2, 6, 30, 210), not proved
- `1/ln(A + B − 1)`  the chance of an ordinary number of that size
- `Π p/(p − 1)`  the gain from the gears dropped by (2)

**(5)**  [T8]  elementary

```
n odd,  n ≥ 3
n = u + v,  u ≥ v ≥ 1,  11_u and 11_v prime     exists   ⇔   n prime
then   u = n − 1,  v = 1
```

- `u, v`  the two parts of n
- `11_u, 11_v`  the successors of the parts, both asked to be prime

**(6)**  [T9]  elementary, the splits are the Goldbach splits of n + 2

```
n even
#{ n = u + v,  11_u and 11_v prime }  =  #{ n + 2 = a + b,  a and b prime }
```

- `#{ … }`  the number of ways
- `n + 2 = a + b`  the Goldbach splits of n + 2

---

## Next prime

**(7)**  [T1]  classical, trial division, Eratosthenes

```
Gate(k) = 1 − Π_(G prime, G² ≤ k) ⌈ (k mod G)/G ⌉
Gate(k) = 0   ⇔   k prime            (k ≥ 2)
```

- `Gate(k)`  the gate at k, 1 if some gear is at zero at k (k is a copy), 0 if no gear is (k is prime)
- `G`  a gear, a prime with G² ≤ k
- `⌈ (k mod G)/G ⌉`  0 if G divides k (gear at zero), 1 otherwise

**(8)**  [T3]  known, the Willans type sum of products, here with the gate from gears and odd steps only

```
next(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) Gate(p + 2j)            (p odd prime)
```

- `p + 2j`  the odd candidates after p
- `Π_(j=1)^(m)`  stays 1 while all candidates so far are copies, turns 0 at the first prime
- `Σ`  counts the odd copies between p and the next prime
- `2 · Σ`  each copy is one step of 2
- `p − 2`  the upper limit, a prime exists below 2p (Bertrand)

**(9)**  [T3]  the same as (8), in state form

```
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1)
x_(n+1) = x_n + 2 z_(n+1)
y_(n+1) = 11_(x_(n+1))                                    (y_n ≥ 3)
```

- `y_n`  the n-th prime
- `x_n`  the floor under it, y_n − 1
- `z_(n+1)`  the plateau, half the gap to the next prime

**(10)**  [T3b]  not found in the sources read, may be known. The classical counterpart is Wilson, the nearest relatives are the binomial criteria of Babbage and of Mann and Shanks  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/09_core_form.png)

```
χ(n) = [ n ∤ Π_(k=1)^(n−1) C(k, ⌊k/2⌋) ]
next(x) = x + 1 + Σ_(j=x+1)^(2x−1) Π_(n=x+1)^(j) ( 1 − χ(n) )            (x ≥ 4)
```

- `C(k, ⌊k/2⌋)`  the middle number of Pascal row k
- `Π_(k=1)^(n−1) C(k, ⌊k/2⌋)`  the core up to row n − 1
- `χ(n)`  1 if n is absent from the core before it (n prime), 0 if it is already there (a copy). The only exception is n = 4, kept out by x ≥ 4
- `2x − 1`  the upper limit, a prime exists below 2x (Bertrand)

**(11)**  [T4]  classical, the Willans family

```
y_n = 1 + Σ_(k ≥ 1) [ Σ_(i=2)^(k) (1 − Gate(i)) < n ]
```

- `Σ_(i=2)^(k) (1 − Gate(i))`  the number of primes up to k
- `[ … < n ]`  1 while fewer than n primes are counted

**(12)**  [T12]  known, trial division written as one closed formula, the Willans family  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/05_next_prime_closed.png)

```
next(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(K_j) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ )
K_j = ⌊ (√(p + 2j) − 1)/2 ⌋                                    (p odd prime)
```

- `2k + 1`  the odd wheels 3, 5, 7, … up to the root of the candidate
- `K_j`  the last wheel needed for the candidate p + 2j
- `Π_(k=1)^(K_j)`  1 when no wheel divides the candidate, so 1 − Π is the gate of (8)
- `next(p)`  (8) with nothing outside it, no earlier primes needed

**(13)**  [T12]  elementary

```
⌈ (n mod d)/d ⌉  =  ⌈ n/d − ⌊n/d⌋ ⌉  =  ⌈ |sin(π n/d)| ⌉            (n ≥ 0, d ≥ 1 integers)
```

- `⌈ (n mod d)/d ⌉`  the remainder form, 0 if d divides n, 1 otherwise
- `⌈ n/d − ⌊n/d⌋ ⌉`  the fraction form, needs exact arithmetic (floating point loses the fraction near 10¹⁷)
- `⌈ |sin(π n/d)| ⌉`  the wave form, needs exact sine or the angle cut to the last turn

**(14)**  [T15]  known, wheel and segmented sieve, here as distances with the phase read once

```
r_(q,0) = p mod q
next(p) = p + min { δ ∈ ΔW_v(p),  δ > 0  |  Π_(q ∈ G_v, q ≤ √(p+δ)) ⌈ ((r_(q,0) + δ) mod q)/q ⌉ = 1 }            (p ≥ q_(v+1))
```

- `W_v`  the wheel, the product of the first v primes q_1 … q_v (30, 30 030)
- `ΔW_v(p)`  the distances from p to the numbers with no factor in the wheel
- `G_v`  the gears, the primes not in the wheel
- `r_(q,0)`  the phase of gear q, read from p once, after that only δ is added

**(15)**  [T11]  one unit for both machines was not found in the sources read, may be known. Gears and one detector go back to Lehmer's sieves  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/06_one_counter_two_machines.png)

```
r_q ← a·r_q + d (mod q)
Open = NOR_q ( r_q = 0 ) = 1 − Gate
a = 1,  d = 2,  k odd              ⇒   Σ_(3 ≤ k ≤ x) Open(k) = π(x) − 1
a = 8,  d = octal digits of N      ⇒   r_q = 0  ⇔  q | N
```

- `r_q`  the counter of channel q, only addition and taking back
- `Open`  1 when no channel is at zero, the opposite of Gate
- `a = 1, d = 2`  k runs over the odd numbers, the channels are the primes the machine has found with q² ≤ k, each found prime q adds its own channel, which joins at k = q² with r_q = 0, the open gates count the odd primes (measured to 10⁵)
- `a = 8, d = digit`  N flows through the channels digit by digit, a channel at zero is a factor (Resolver)

---

## Mersenne

**(16)**  [T13]  classical, Fermat and Euler

```
q prime,  q | M_p   ⇒   q = 11_(2kp),   q ≡ ±1 (mod 8),   k mod 4 ∈ {0, −p mod 4}            (p odd prime)
```

- `M_p`  2^p − 1
- `11_(2kp)`  the successor of 2kp, the only shape a factor of M_p can have
- `k mod 4`  the same as q ≡ ±1 (mod 8), read from k without building q

**(17)**  [T13, T15]  known, reduction mod 2^p − 1 by shift and add, here with the two fold bound and the borrow rule

```
Fold(x) = (x ≫ p) + (x ∧ M_p)
S_0 = 4,    S_(i+1) = Fold⁽²⁾( S_i² − 2 ),    Fold(−1) = M_p − 1
```

- `Fold`  cut the word at p bits and add the halves, the same as mod M_p, no division
- `Fold⁽²⁾`  two folds are always enough
- `S_i`  the Lucas–Lehmer crank, the angle doubles each step
- `Fold(−1)`  the borrow rule when S_i = 1

**(18)**  [T13, T14]  classical, Lucas–Lehmer. The sign is the Lehmer symbol (OEIS A123271)

```
M_p prime   ⇔   Fold(S_(p−2)) = M_p   ⇔   S_(p−3) ≡ ±2^((p+1)/2) (mod M_p)            (p odd prime)
```

- `Fold(S_(p−2)) = M_p`  the folded zero, all ones, never the word 0
- `S_(p−3)`  one step before zero, the seal
- `±2^((p+1)/2)`  the two square roots of 2 when M_p is prime, both signs occur (+ for 3, 5, 13, 31, 61, 127, − for 7, 17, 19, 89, 107, 521, 607)

**(19)**  [T14]  known, Vasiga and Shallit 2004, Theorem 17 (the tree of x ↦ x² − 2 over a Mersenne prime)

```
P_0(x) = x,    P_k(x) = P_(k−1)(x² − 2)
P_k(S_m) ≡ S_(m+k) (mod M_p)
#{ x mod M_p  |  P_k(x) ≡ 0 } = 2^k            (M_p prime,  k ≤ p − 2)
```

- `P_k`  k crank steps bundled in one polynomial of degree 2^k
- `2^k`  all backward paths into zero, k steps deep

**(20)**  [T13]  reading Pascal rows as digits is classical. Reading a row in a base larger than its middle number is in Islam et al. ([Heliyon 8 (2022), e11651](https://doi.org/10.1016/j.heliyon.2022.e11651)). They fix the row and enlarge the base, here the base is fixed at 2^p − 1. The bound N(p) ≥ p + 2 was not found in the sources read, may be known  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/07_pascal_rows_without_carries.png)

```
N(p) = max { n  |  C(n, ⌊n/2⌋) < M_p }
the base M_p digits of (M_p + 1)^n = 2^(pn) are C(n, 0), …, C(n, n)   ⇔   n ≤ N(p)
N(p) ≥ p + 2            (p ≥ 7)
```

- `base M_p`  Pascal rows written without carries
- `N(p)`  the last row that still fits

**(21)**  [T16]  known, Euler's divisor form (16) written as one closed counter  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/03_phi11.png)

```
Φ₁₁(p) = Π_(k=1)^(K) ⌈ (M_p mod 11_(2kp)) / 11_(2kp) ⌉,    K = (2^p − 2)/(2p) − 1
Φ₁₁(p) = 1   ⇔   M_p prime            (p odd prime)
```

- `11_(2kp)`  every gear that could divide M_p
- `⌈ … ⌉`  0 if the gear divides M_p, 1 otherwise
- `K`  stops one short, the next gear would be M_p itself. The number of terms grows like 2^p/(2p), this is a definition, not a fast test

**(22)**  [T15]  known, the classical order of GIMPS (exponent sieve, trial factoring, Lucas–Lehmer) written as one formula. Today GIMPS also runs P−1 and tests with PRP  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/08_next_mersenne_exponent.png)

```
p_M,next = min { c = p + δ,  δ ∈ ΔW_v(p),  δ > 0  |  Γ₁(c) · Γ₂(c) · Γ₃(c) = 1 }
Γ₁(c) = Π_(q ∈ G_v, q ≤ √c) [ (r_(q,0) + δ) mod q ≠ 0 ]
Γ₂(c) = Π_(k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 11_(2kc) ≤ B) [ 2^c mod 11_(2kc) ≠ 1 ]
Γ₃(c) = [ S_(c−3) ≡ ±2^((c+1)/2) (mod M_c) ]            (p ≥ q_(v+1),  B < M_c)
```

- `Γ₁`  the exponent gate, c must be prime (14)
- `Γ₂`  the factor gate, no small gear 11_(2kc) at zero (16)
- `Γ₃`  the seal (18)
- `B < M_c`  the trial must stop below M_c, or M_c catches itself

**(23)**  [T15, T11]  the same search as (22), written on the stack

```
M_next(h, m) = argmin_(h′[11]^(m′)) { c = 3m′ + |h′| > 3m + |h|  |  χ(c) · NOR_(q ∈ D(c)) [ Flow_q(h′, [11]^(m′)) = 0 ] · Γ₃(c) = 1 }
D(c) = { 11_(2kc) ≤ B  |  k ∈ {4j, 4j + (−c mod 4)},  k ≥ 1 }            (h′ ∈ {[0], [1]},  m′ ≥ 0,  B < M_c)
```

- `h′[11]^(m′)`  the stack, M_c written as a head [0] or [1] and m′ blocks [11]
- `[0], [1], [11]`  1, 3, 7 in octal
- `|h′|`  the bit length of the head, 1 for [0], 2 for [1]
- `c`  the exponent, the number of ones in the stack
- `χ(c)`  c is prime, as in (10)
- `Flow_q`  the Resolver channel (15) reading the stack block by block, r starts at the head and each [11] does r ← 8r + 7
- `Γ₃(c)`  the seal of (22), taken mod the stack
- `argmin`  returns the stack itself, no number is built

---

## 1-3-7

**(24)**  [T17]  elementary  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/04_doubling_gear.png)

```
M_p = h[7]^m  (octal)  =  (h + 1)·8^m − 1
p = 3m + 1 + (m mod 2)
h = 1 (m even),    h = 3 (m odd)            (p prime ≥ 5)
```

- `h[7]^m`  the head digit h and m sevens side by side
- `(h + 1)·8^m − 1`  the same number in arithmetic
- `m mod 2`  the head switches 1 ↔ 3 with the parity of m, so m alone carries p

**(25)**  [T17]  elementary, written in 1-3-7  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/04_doubling_gear.png)

```
p > 3,  p and 11_(2p) prime   ⇒   M_p = 3[7]^m   and   M_(11_(2p)) = 3[7]^(11_(2m))
```

- `11_(2p)`  the doubling gear, 2p + 1
- `11_(2m)`  the sevens double the same way, and the head stays 3

**(26)**  [T17]  classical, Euler, proof by Lagrange  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/04_doubling_gear.png)

```
p > 3,  p and 11_(2p) prime
p ≡ 3 (mod 4)   ⇒   11_(2p) | M_p
p ≡ 1 (mod 4)   ⇒   2^p ≡ −1 (mod 11_(2p))
```

- `p ≡ 3 (mod 4)`  the doubling gear is at zero, M_p is composite
- `p ≡ 1 (mod 4)`  the gear lands on −1 and lets p pass

**(27)**  [T17]  classical, a Cunningham chain of the first kind, with m following the same rule  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/04_doubling_gear.png)

```
p_(i+1) = 11_(2p_i)  all prime   ⇒   p_i = 2^i (p_0 + 1) − 1,    m_i = 2^i (m_0 + 1) − 1
```

- `p_i`  the i-th member of the chain
- `m_i`  its count of sevens
- `⇒`  holds only while every step is prime. Every member after the first is ≡ 3 (mod 4). A member is caught by the next one (26) when it is ≡ 3 (mod 4) and is not the last. In 89 → 179 → 359 → 719 → 1439 → 2879 the head 89 and the end 2879 are not caught

---

## Bow Draw

Proof status of (28) … (31). The birth E(p, p) = 1 is in the thesis. That the arrow lands at n(p) is proved for p ≥ 7 with computer checked polynomial certificates, and directly for 2, 3, 5. That it lands only once is proved by hand and has not yet been read by an independent reader. (30) and (31) follow from (29) in one line. The full text is in [bow-draw](https://github.com/JamesAugustus/bow-draw), DOI 10.5281/zenodo.24451375.

**(28)**  [Bow Draw]  not found in the sources read, may be known  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/01_bow_draw.png)

```
E(n, p) = Σ_(k=1)^(n) v_p( C(k, ⌊k/2⌋) )
E(p − 1, p) = 0,    E(p, p) = 1
E(n, p) = n   ⇔   n = n(p)            (n ≥ 1,  p prime)
```

- `v_p`  how many times p divides
- `E(n, p)`  the carries of p in the core up to row n (Kummer)
- `E(p, p) = 1`  the prime is born at its own row with exactly 1
- `E(n, p) = n`  the arrow, the carries catch up with the rows exactly once

**(29)**  [Bow Draw]  not found in the sources read, may be known  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/01_bow_draw.png)

```
n(p) = p³ + ( 4p² + (3 + ε)p + 3ε − 17 ) / 6,    ε = p mod 3            (p prime ≥ 5)
n(2) = 12,    n(3) = 33
```

- `n(p)`  where the arrow of p lands, just past the cube
- `ε`  1 or 2, the remainder of p by 3

**(30)**  [Bow Draw]  not found in the sources read, may be known  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/01_bow_draw.png)

```
p = ⌊ ∛n(p) ⌋            (p prime)
```

- `∛`  the way back from the arrow to the prime

**(31)**  [Bow Draw]  not found in the sources read, may be known  ·  [card](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/EN/02_mersenne_arrow.png)

```
n(M_p) = M_p³ + ( 2M_p² + 2M_p − 7 ) / 3
2^(3p) − n(M_p) = ( 7M_p² + 7M_p + 10 ) / 3            (p odd,  M_p prime)
```

- `2^(3p)`  (M_p + 1)³, an octal digit boundary, 1 followed by p zeros
- `2^(3p) − n(M_p)`  the arrow of a Mersenne prime lands just below 2^(3p)

---

## What is known and what is not

Not found in the sources read. They may be known.

- (28) … (31)  Bow Draw. The carries of a prime catch up with the rows exactly once, just past the cube, and the cube root brings the arrow back.
- (10)  The core form. A prime is absent from the product of middle Pascal numbers before its own row and enters there with exactly 1.
- (15)  One counter unit serving both the prime counter and the Resolver.
- (20)  The bound N(p) ≥ p + 2 for carry free Pascal rows in base 2^p − 1.

Own writing of known results. (1) … (3), (5), (6), (8), (9), (12) … (14), (17), (21) … (25). The content is elementary or classical, the language of 11_x, gears, gates and the 1-3-7 stack is ours.

Known by name. (7) Eratosthenes, (11) Willans, (16) Fermat and Euler, (18) Lucas and Lehmer, the sign is OEIS A123271, (19) Vasiga and Shallit 2004, (26) Euler and Lagrange, (27) Cunningham chains. (4) is a heuristic.

---

Statements, proofs and checks are in [THEOREMS.md](THEOREMS.md). The cards linked above are kept in [prime-numbers/figures/cards](https://github.com/JamesAugustus/prime-numbers/tree/main/figures/cards).
