# Formulas

James Augustus · ORCID 0009-0002-7286-7730

Only the formulas that hold. Under each, what every term is and what it does. In brackets the statement that proves it.

Notation. 11_x = x + 1. M_p = 2^p − 1. [x] = 1 if x holds, else 0.

---

## Threshold and gate

**(1)**  [T5]

```
11_u + 11_v − 1 = 11_(u+v)
```

- `11_x`  the successor of x, x + 1
- `− 1`  removes the second threshold, two parts joined keep one +1

**(2)**  [T6]

```
g ≥ 2,  g | A,  g | B   ⇒   A + B − 1 ≡ −1 (mod g)
```

- `g`  a gear shared by A and B
- `A + B − 1`  the gate of the two parts, see (1)
- `≡ −1`  the shared gear never lands on zero at the gate, so it drops out

**(3)**  [T10]

```
11a² + a = [11] 1 0 _a,      a + a/(a² + a) = 111_a / 11_a
```

- `[11] 1 0 _a`  the number written in base a, digits by Horner (exponents 2 1 0), the bracket is one digit
- `111_a / 11_a`  the same block one level up divided by the block below

**(4)**  [T7]

```
P( A + B − 1 prime ) ≈ Π_(p | A, p | B) p/(p − 1) · 1/ln(A + B − 1)
```

- `1/ln(A + B − 1)`  the chance of an ordinary number of that size
- `Π p/(p − 1)`  the gain from the gears dropped by (2)

**(5)**  [T8]

```
n odd:   ∃ n = u + v with 11_u, 11_v prime   ⇔   n prime,   and then u = n − 1, v = 1
```

- `u, v`  the two parts of n
- `11_u, 11_v`  the successors of the parts, both asked to be prime

**(6)**  [T9]

```
n even:   #{ n = u + v : 11_u, 11_v prime }  =  #{ n + 2 = a + b : a, b prime }
```

- `#{ … }`  the number of ways
- `n + 2 = a + b`  the Goldbach splits of n + 2

---

## Next prime

**(7)**  [T1]

```
k odd ≥ 3:   Gate(k) = 0   ⇔   k prime,      Gate(k) = 1 − Π_(G prime, G² ≤ k) ⌈ (k mod G)/G ⌉
```

- `Gate(k)`  the gate at k, 1 if some gear is at zero at k (k is a copy), 0 if no gear is (k is prime)
- `G`  a gear, a prime with G² ≤ k
- `⌈ (k mod G)/G ⌉`  0 if G divides k (gear at zero), 1 otherwise

**(8)**  [T3]

```
next(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) Gate(p + 2j)
```

- `p + 2j`  the odd candidates after p
- `Π_(j=1)^(m)`  stays 1 while all candidates so far are copies, turns 0 at the first prime
- `Σ`  counts the odd copies between p and the next prime
- `2 · Σ`  each copy is one step of 2

**(9)**  [T3]

```
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1),    x_(n+1) = x_n + 2 z_(n+1),    y_(n+1) = 11_(x_(n+1))
```

- `y_n`  the n-th prime
- `x_n`  the floor under it, y_n − 1
- `z_(n+1)`  the plateau, half the gap to the next prime

**(10)**  [T3b]

```
next(x) = x + 1 + Σ_(j=x+1)^(2x−1) Π_(n=x+1)^(j) ( 1 − χ(n) ),    χ(n) = [ n ∤ Π_(k=1)^(n−1) C(k, ⌊k/2⌋) ]      (x ≥ 4)
```

- `C(k, ⌊k/2⌋)`  the middle number of Pascal row k
- `Π_(k=1)^(n−1) C(k, ⌊k/2⌋)`  the core up to row n − 1
- `χ(n)`  1 if n is absent from the core before it (n prime), 0 if it is already there (a copy)
- `2x − 1`  the upper limit, a prime exists below 2x (Bertrand)

**(11)**  [T4]

```
y_n = 1 + Σ_(k ≥ 1) [ Σ_(i=2)^(k) (1 − Gate(i)) < n ]
```

- `Σ_(i=2)^(k) (1 − Gate(i))`  the number of primes up to k
- `[ … < n ]`  1 while fewer than n primes are counted

**(12)**  [T12]

```
next(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(⌊(√(p+2j) − 1)/2⌋) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ )
```

- `2k + 1`  the odd wheels 3, 5, 7, … up to the root of the candidate
- `inner Π`  1 when no wheel divides the candidate, so 1 − Π is the gate of (8)
- `whole`  (8) with nothing outside it, no earlier primes needed

**(13)**  [T12]

```
⌈ (n mod d)/d ⌉  =  ⌈ n/d − ⌊n/d⌋ ⌉  =  ⌈ |sin(π n/d)| ⌉
```

- `left`  the remainder form
- `middle`  the fraction form, needs exact arithmetic
- `right`  the wave form, needs exact sine or the angle cut to the last turn

**(14)**  [T15]

```
next(p) = p + min { δ ∈ ΔW_v(p) | Π_(q ∈ G_v, q ≤ √(p+δ)) ⌈ ((r_(q,0) + δ) mod q)/q ⌉ = 1 },    r_(q,0) = p mod q      (p ≥ q_(v+1))
```

- `W_v`  the universe, numbers with no factor among the first v primes (30, 30 030)
- `ΔW_v(p)`  the distances from p to the free places of the universe
- `G_v`  the gears outside the universe
- `r_(q,0)`  the phase of gear q, read from p once, after that only δ is added

**(15)**  [T11]

```
r ← a·r + d (mod q),    Gate = NOR_q (r = 0):    a = 1, d = 2  ⇒  Σ_(k ≤ x) Gate = π(x);    a = 8, d = octal digits of N  ⇒  r = 0 ⇔ q | N
```

- `r`  the counter of channel q
- `NOR`  open only when no channel is at zero
- `a = 1, d = 2`  the number flows, the machine counts primes
- `a = 8, d = digit`  N flows through the channels, a channel at zero is a factor (Resolver)

---

## Mersenne

**(16)**  [T13]

```
q prime,  q | M_p   ⇒   q = 11_(2kp),   q ≡ ±1 (mod 8),   k mod 4 ∈ {0, −p mod 4}
```

- `M_p`  2^p − 1
- `11_(2kp)`  the successor of 2kp, the only shape a factor of M_p can have
- `k mod 4`  the same as q ≡ ±1 (mod 8), read from k without building q

**(17)**  [T13, T15]

```
Fold(x) = (x ≫ p) + (x ∧ M_p),    S_0 = 4,    S_(i+1) = Fold⁽²⁾(S_i² − 2),    Fold(−1) = M_p − 1
```

- `Fold`  cut the word at p bits and add the halves, the same as mod M_p, no division
- `Fold⁽²⁾`  two folds are always enough
- `S_i`  the Lucas–Lehmer crank, the angle doubles each step
- `Fold(−1)`  the borrow rule when S_i = 1

**(18)**  [T13, T14]

```
M_p prime   ⇔   Fold(S_(p−2)) = M_p   ⇔   S_(p−3) ≡ ±2^((p+1)/2) (mod M_p)
```

- `Fold(S_(p−2)) = M_p`  the folded zero, all ones, never the word 0
- `S_(p−3)`  one step before zero, the seal
- `±2^((p+1)/2)`  the two square roots of 2 when M_p is prime

**(19)**  [T14]

```
P_0(x) = x,   P_k(x) = P_(k−1)(x² − 2):    P_k(S_m) ≡ S_(m+k),    #{ x : P_k(x) ≡ 0 (mod M_p) } = 2^k      (M_p prime, k ≤ p − 2)
```

- `P_k`  k crank steps bundled in one polynomial
- `2^k`  all backward paths into zero

**(20)**  [T13]

```
(M_p + 1)^n = 2^(pn) reads C(n, 0), …, C(n, n) as base M_p digits   ⇔   n ≤ N(p) = max { n : C(n, ⌊n/2⌋) < M_p },     N(p) ≥ p + 2      (p ≥ 7)
```

- `base M_p`  Pascal rows written without carries
- `N(p)`  the last row that still fits

**(21)**  [T16]

```
Φ₁₁(p) = Π_(k=1)^((2^p − 2)/(2p) − 1) ⌈ (M_p mod 11_(2kp)) / 11_(2kp) ⌉ = 1   ⇔   M_p prime      (p odd prime)
```

- `11_(2kp)`  every gear that could divide M_p
- `⌈ … ⌉`  0 if the gear divides M_p, 1 otherwise
- `− 1 in the limit`  stops one short, the last gear would be M_p itself

**(22)**  [T15]

```
p_M,next = min { c = p + δ | δ ∈ ΔW_v(p),  Π_(q ∈ G_v, q ≤ √c) [ (r_(q,0) + δ) mod q ≠ 0 ] · Π_(k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 11_(2kc) ≤ B) [ 2^c mod 11_(2kc) ≠ 1 ] · [ S_(c−3) ≡ ±2^((c+1)/2) (mod M_c) ] = 1 }      (B < M_c)
```

- `first Π`  the exponent gate, c must be prime (14)
- `second Π`  the factor gate, no small gear 11_(2kc) at zero (16)
- `last bracket`  the seal (18)
- `B < M_c`  the trial must stop below M_c, or M_c catches itself

**(23)**  [T15, T11]

```
M_next(h, m) = argmin_(h′[11]^(m′)) { 3m′ + h′ > 3m + h  |  χ(3m′ + h′) · NOR_q [ Flow_q(h′, [11]^(m′)) = 0 ] · [ S_(3m′+h′−3) ≡ ±2^((3m′+h′+1)/2) (mod h′[11]^(m′)) ] = 1 }
```

- `h′[11]^(m′)`  the stack, M_c written as a head [0] or [1] and m′ blocks [11]
- `[0], [1], [11]`  1, 3, 7 in octal, 1, 2, 3 bits
- `Flow_q`  the Resolver channel (15) reading the stack block by block, r ← 8r + 7
- `argmin`  returns the stack itself, no number is built

---

## 1-3-7

**(24)**  [T17]

```
M_p = h·7^m  (octal, m sevens),    p = 3m + 1 + (m mod 2),    h = 1 (m even),  h = 3 (m odd)
```

- `h·7^m`  the head digit and m sevens side by side, not a power
- `m mod 2`  the head switches 1 ↔ 3 with the parity of m

**(25)**  [T17]

```
p, 11_(2p) prime   ⇒   3·7^m  →  3·7^(11_(2m))
```

- `11_(2p)`  the doubling gear
- `11_(2m)`  the sevens double the same way

**(26)**  [T17]

```
p ≡ 3 (mod 4),  11_(2p) prime   ⇒   11_(2p) | M_p;        p ≡ 1 (mod 4),  11_(2p) prime   ⇒   2^p ≡ −1 (mod 11_(2p))
```

- `p ≡ 3 (mod 4)`  the doubling gear is at zero, M_p is composite
- `p ≡ 1 (mod 4)`  the gear lands on −1 and lets p pass

**(27)**  [T17]

```
p_i = 2^i (p_0 + 1) − 1,    m_i = 2^i (m_0 + 1) − 1      (along a chain of primes p_(i+1) = 11_(2p_i))
```

- `p_i`  the i-th member of the chain
- `chain`  every member after the first is ≡ 3 (mod 4) and is caught by the next

---

## Bow Draw

**(28)**  [Bow Draw]

```
E(n, p) = Σ_(k=1)^(n) v_p( C(k, ⌊k/2⌋) ):    E(p − 1, p) = 0,    E(p, p) = 1,    E(n(p), p) = n(p)
```

- `v_p`  how many times p divides
- `E(n, p)`  the carries of p in the core up to row n
- `E(p, p) = 1`  the prime is born at its own row with exactly 1
- `E(n(p), p) = n(p)`  the arrow, carries catch up with the rows once

**(29)**  [Bow Draw]

```
n(p) = p³ + ( 4p² + (3 + ε)p + 3ε − 17 ) / 6,    ε = p mod 3      (p ≥ 5)
```

- `n(p)`  where the arrow of p lands

**(30)**  [Bow Draw]

```
p = ⌊ ∛n(p) ⌋
```

- `∛`  the way back from the arrow to the prime

**(31)**  [Bow Draw]

```
n(M_p) = M_p³ + (2M_p² + 2M_p − 7)/3,        2^(3p) − n(M_p) = (7M_p² + 7M_p + 10)/3
```

- `2^(3p)`  (M_p + 1)³, one octal digit boundary
- `difference`  the arrow of a Mersenne number lands just below 2^(3p)

---

Statements, proofs and checks: [THEOREMS.md](THEOREMS.md), [TEOREMLER.md](TEOREMLER.md).
