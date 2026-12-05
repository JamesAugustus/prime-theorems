# Theorems

James Augustus · ORCID 0009-0002-7286-7730

Statements only, one after another. Labels follow the thesis.
**PROOF** proven. **PROOF (elementary)** proven in a line of basic arithmetic. **CLASSICAL** known result, written in this language. **COUNT** checked by computer in the given range, not a proof.

Notation. 11_x = x + 1 (the successor of x). a·b is a product, read as column a, level b. On the handwritten pages it is written a.b, so 5.1 there means 5 × 1, not five point one.

Ordered by how strongly each statement is supported. The numbers T1 … T17 stay as they were, so references between theorems still hold. The formulas alone, with every term explained, are in [FORMULAS.md](FORMULAS.md).

| | theorem |
|---|---|
| I. Proved and run on the computer | T9, T11, T12, T13, T14, T15, T16, T17 |
| II. Proved | T2, T3, T3b, T8 |
| III. Proved in one line of arithmetic | T5, T6, T10 |
| IV. Known results, written in this language | T1, T4, T7 |

---

## I. Proved and run on the computer

**T9. Even splits and Goldbach.** PROOF (equivalence) and COUNT
For even n, the splits n = u + v with 11_u and 11_v both prime are exactly the ways of writing n + 2 as a sum of two primes.
No even n from 4 to 10⁷ is without such a split. Goldbach's conjecture has already been verified up to 4 · 10¹⁸ (Oliveira e Silva, Herzog and Pardi, 2014) and remains unproven. The value of the count here is that the number of splits approaches the Hardy–Littlewood estimate (ratio 0.996 at 10⁷).

**T11. One channel, two machines.** PROOF (elementary) and COUNT
A CTCPU channel r ← a·r + d (mod q), using only addition and taking back, with the gate NOR(r = 0) over all channels.
With a = 1, d = 2 the number flows and the channels are the chain's own primes, the gate is open exactly at the odd primes (T1), and the open gates up to x, together with the prime 2, count π(x). The channel of a found prime q joins the gate at k = q², where its counter starts at r = 0, and from then on it steps with the number.
With a = 8, d = octal digit the channels flow over a fixed N, a channel at zero is a factor of N (Resolver).
Measured 168 primes below 1000 in the first mode, and the factor 193 707 721 of 2^67 − 1 at the 10 749 691st channel in the second (1.87 s).
The idea of gears and one detector goes back to Eratosthenes and to D. H. Lehmer's chain sieve (1926) and photoelectric sieve (1932). The form here, where the machine grows its own gears and shares one unit with the Resolver, was not found in the sources read. It may be known.

**T12. Final formula, closed and self-contained.** PROOF (via T1 and Bertrand) and COUNT
For every odd prime p ≥ 3,
p_next = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(⌊(√(p+2j) − 1)/2⌋) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ ).
As a wave, ⌈ |sin(π (p + 2j)/(2k + 1))| ⌉ (exact sine, or the angle reduced to the remaining arc, plain floating point fails at once since sin(3π) ≈ 3.7·10⁻¹⁶). Equivalently without a remainder, ⌈ (p + 2j)/(2k + 1) − ⌊(p + 2j)/(2k + 1)⌋ ⌉, the ceiling of the fractional part (exact arithmetic needed, floating point loses the fraction near 10¹⁷). The ceiling term is 0 when the odd wheel 2k + 1 divides the candidate p + 2j and 1 otherwise. No earlier primes are needed. Checked for all 17 983 odd primes below 200 000. It belongs to the family of trial division and Willans type closed formulas. T3 is the same skeleton with the chain's own primes as wheels (three times less work near 10⁶).

**T13. Mersenne gate, folded zero, and carry-free Pascal rows.** PROOF (Euler, Lucas–Lehmer, binomial theorem) and COUNT
For an odd prime p let M_p = 2^p − 1, S_0 = 4 and S_(i+1) = Fold(S_i² − 2), where Fold(x) = (x ≫ p) + (x ∧ M_p) is repeated until x ≤ M_p (with explicit unsigned borrow Fold(−1) = M_p − 1 when S_i = 1). Fold uses no division and Fold(x) ≡ x (mod M_p).
1. Trial gears. Every prime divisor q of M_p has q = 2kp + 1 and q ≡ ±1 (mod 8). For such q, q divides M_p exactly when 2^p ≡ 1 (mod q). Trial gears must stay below √M_p, otherwise q = M_p itself rejects every Mersenne prime (measured, p = 3, 5, 7, 13, 17, 19 fail without the bound). Testing 2^p mod q directly is cheaper than isolating ord_q(2), which needs the factorization of q − 1.
2. Folded zero (strictly M_p). Because x > 0 implies Fold(x) > 0, S_i ≥ 2 gives S_i² − 2 > 0, and S_i = 1 gives x = −1 ↦ M_p − 1 > 0, the state remains strictly inside [1, M_p] at every step. The unique multiple of M_p in [1, M_p] is M_p itself (all-ones word 11…1), so folding never lands on 0 and the zero test reduces to a single equality:
M(p) = Π_(q = 2kp + 1, q ≡ ±1 (mod 8), q ≤ √M_p) [ 2^p mod q ≠ 1 ] · [ Fold(S_(p−2)) = M_p ].
Checked against the known Mersenne exponents for all prime p from 3 to 640, no errors. The trial stage found Cole's factor 193 707 721 of M_67 in 0.007 s.
3. Pascal rows without carries. In base b = M_p, (b + 1)^n = 2^(pn) has the digits C(n, 0), C(n, 1), …, C(n, n), exactly when n ≤ N(p) = max { n : C(n, ⌊n/2⌋) < 2^p − 1 }. Proof that N(p) ≥ p + 2 for every p ≥ 7: at p = 7, C(9, 4) = 126 < 127; by Pascal's identity C(n+1, k) = C(n, k) + C(n, k−1), the central coefficient at most doubles while the base becomes 2^(p+1) − 1 = 2(2^p − 1) + 1 > 2(2^p − 1), so C(p+3, ⌊(p+3)/2⌋) ≤ 2·C(p+2, ⌊(p+2)/2⌋) < 2^(p+1) − 1 by induction (boundary fails at p = 6 since C(8, 4) = 70 ≥ 63; N(3) = 4, N(5) = 6). Count: for every prime p with 7 ≤ p ≤ 20 000 (2 259 primes), N(p) − p − ½·log₂(πp/2) stays between −1.0 and 0.271 (attaining its maximum 2 − ½·log₂(7π/2) ≈ 0.2706 at the sole outlier p = 7, and remaining inside (−1.0, 0.006) with peak +0.00544 at p = 647 for all 7 < p ≤ 20 000); digits were checked directly for p ≤ 61. Reading a row without carries in a base larger than its central coefficient is in Islam, Islam, Hossan and Kibria ([Heliyon 8 (2022), e11651](https://doi.org/10.1016/j.heliyon.2022.e11651)). They fix the row and enlarge the base, here the base is fixed at M_p.

**T14. Bundled reverse Lucas–Lehmer gate and penultimate bit-shift seal.** PROOF and COUNT
For an odd prime p, let P_0(x) = x and P_k(x) = P_(k−1)(x² − 2) (mod M_p). For every m, P_k(S_m) ≡ S_(m+k) (mod M_p) (k-fold composition of S ↦ S² − 2), so [P_k(S_(p−2−k)) ≡ 0 (mod M_p)] is equivalent to the Lucas–Lehmer test. When M_p is prime and k ≤ p − 2, the roots of P_k modulo M_p are all 2^k backward preimages of 0, bundled into one polynomial of degree 2^k (measured degrees 2, 4, 8, 16, 32, 64; checked for 13 ≤ p ≤ 31, k = 1 … 5). Evaluating P_k at a point requires the same k squarings as stepping forward, while expanding P_k costs 2^k. The bundle is an algebraic notation, not a computational speed-up.
For k = 1, the gate is S_(p−3)² ≡ 2 (mod M_p). Since 2^(p+1) ≡ 2 (mod M_p), when M_p is prime the two square roots of 2 are ±2^((p+1)/2), whereas when M_p is composite S_(p−2) ≢ 0 (mod M_p). Hence:
M_p is prime ⇔ S_(p−3) ≡ ±2^((p+1)/2) (mod M_p).
Checked for all prime exponents 3 ≤ p ≤ 640 with no errors. Measured signs in that range: + for p = 3, 5, 13, 31, 61, 127 and − for p = 7, 17, 19, 89, 107, 521, 607. Which sign occurs is a known and studied question about the penultimate Lucas–Lehmer term, the Lehmer symbol (OEIS A123271). The tree of backward preimages of 0 under x ↦ x² − 2 over a Mersenne prime is Theorem 17 of Vasiga and Shallit, On the iteration of certain quadratic maps over GF(p) (Discrete Mathematics, 2004). What is written here is the same tree as one polynomial and the seal read from it.

**T15. Consecutive Mersenne prime exponents, wheel-anchor jump.** PROOF (wheel sieve, T13, T14) and COUNT
Let q_1 < q_2 < … be the primes, W_v = Π_(i=1)^v q_i the wheel modulus, G_v = {q_i : i > v} the gears (the primes not in the wheel), and ΔW_v(p) the ordered offsets δ > 0 from p to integers coprime to W_v. Starting from a known prime exponent p ≥ q_(v+1) with initial phases r_(q,0) = p mod q, with trial-factor bound B < 2^c − 1 (such as B = min(B_max, ⌊√(2^c − 1)⌋)):
p_M,next = min { c = p + δ | δ ∈ ΔW_v(p), δ > 0, Π_(q ∈ G_v, q ≤ ⌊√c⌋) [ (r_(q,0) + δ) mod q ≠ 0 ] · Π_(j ≥ 0, k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 2kc + 1 ≤ B) [ 2^c mod (2kc + 1) ≠ 1 ] · [ S_(c−3) ≡ ±2^((c+1)/2) (mod 2^c − 1) ] = 1 }.
The wheel removes multiples of q_1, …, q_v and the gear product removes multiples of q_(v+1), …, ⌊√c⌋, so together they pass exactly the prime exponents c.
Step details and proof.
1. Arithmetic k-progression (memory–compute trade-off). Generating k ∈ {4j, 4j + (−c mod 4)} directly matches q ≡ ±1 (mod 8) for odd c without storing a bitmask or branching (checked for odd c < 3000), eliminating half of candidate k values at zero memory cost; composite q = 2kc + 1 not pre-filtered by small primes simply execute a redundant modular exponentiation without affecting correctness.
2. Two-pass fold and unsigned borrow. The Lucas–Lehmer step is S_(i+1) = Fold⁽²⁾(S_i² − 2) with canonical zero 2^c − 1 and unsigned borrow Fold(−1) = M_c − 1 when S_i = 1. If 1 ≤ S_i ≤ M_c, then either S_i = 1 (yielding M_c − 1 ≤ M_c) or 2 ≤ S_i ≤ M_c, giving S_i² − 2 < 2^(2c); the first fold is at most 2^(c+1) − 2 and the second is at most M_c (proved, and checked for all prime c from 7 to 640).
3. History of intermediate forms. Earlier formulations tested 2^c − 1 directly against all q ≤ √(2^c − 1) (~2^(c/2)/c candidates, intractable for large c) or used a fixed bound B = 10⁶ (which rejects c ∈ {13, 17, 19} because q = 2^c − 1 enters the trial range).
Count and bottleneck. Lands on every consecutive Mersenne prime exponent: 7 → 13 → 17 → 19 → 31 → 61 → 89 → 107 → 127 → 521 → 607 (W_3 = 30, p ≥ 7) and 17 → 19 → … → 607 (W_6 = 30 030, p ≥ 17). Follows the classical GIMPS order (exponent sieve, trial factoring, Lucas–Lehmer), not a shortcut. Today GIMPS also runs P−1 after trial factoring and tests with PRP instead of Lucas–Lehmer. Measured in Python big integers at c = 1 257 787: 50.5 ms per squaring, 0.063 ms for two folds, and 1314 ms for plain modulo. Once folding removes division, >99.8% of runtime sits in squaring; scaling to large exponents requires sub-quadratic squaring (FFT, IBDWT) rather than wheel or reduction changes. Carry-free Pascal rows (T13.3) remain a property of base 2^c − 1 outside this search.

**T16. Mersenne exponent gate, closed counter form.** PROOF (Euler's divisor form, Fermat) and COUNT
For an odd prime p, with 11_(2kp) = 2kp + 1,
Φ_11(p) = Π_(k=1)^((2^p − 2)/(2p) − 1) ⌈ ((2^p − 1) mod 11_(2kp)) / 11_(2kp) ⌉.
Φ_11(p) = 1 exactly when 2^p − 1 is prime. The ceiling term is 0 when the gear 2kp + 1 divides 2^p − 1 and 1 otherwise.
Proof. For prime p every prime divisor of 2^p − 1 is ≡ 1 (mod 2p) (T13.1), so every divisor is, and the product runs over every candidate 1 < 2kp + 1 < 2^p − 1. The upper limit is an integer because 2p divides 2^p − 2 (Fermat). It must stop one short: at k = (2^p − 2)/(2p) the gear is 2^p − 1 itself and the product would be 0 for every prime p. The limit may be lowered to ⌊(⌊√(2^p − 1)⌋ − 1)/(2p)⌋ without changing the value.
2^p − 1 is never built. Each term needs only one channel of T11, r ← 2r (mod 2kp + 1) stepped p times from r = 1, using addition and taking back; the gear is at zero exactly when the channel ends at r = 1. The formula is a counter over the gears of p, not a factoring method.
It is a gate on p, not a fast test. A prime p can still give a composite 2^p − 1 (p = 11, gear 23 at k = 1), and the number of terms grows like 2^p/(2p). It is the Mersenne counterpart of T12, in the family of trial division and Willans type closed formulas; the seal of T14 answers the same question in p steps.
Checked against the known Mersenne exponents for every prime p from 3 to 31 with the full limit and from 3 to 61 with the root limit, no errors.

**T17. The doubling gear in 1-3-7 form.** PROOF (Euler, quadratic character of 2) and COUNT
Writing. For a prime p > 3, 2^p − 1 in octal is one head digit h followed by m sevens, written h[7]^m. As a number it is (h + 1)·8^m − 1. p = 3m + 1 gives h = 1, p = 3m + 2 gives h = 3, and since p is odd, h = 1 exactly when m is even and h = 3 exactly when m is odd. So p = 3m + 1 + (m mod 2), and m alone carries p.
Statement. Let p > 3 be prime and let the doubling gear q = 11_(2p) = 2p + 1 be prime.
1. p ≡ 2 (mod 3), so 2^p − 1 = 3[7]^m with m odd, and 2^q − 1 = 3[7]^(m′) with m′ = 11_(2m) = 2m + 1. The gear doubles p and the count of sevens in the same way, p → 11_(2p), m → 11_(2m), and the head stays 3.
2. If p ≡ 3 (mod 4), then q divides 2^p − 1 and 2^p − 1 is composite (the gear is at zero at k = 1).
3. If p ≡ 1 (mod 4), then 2^p ≡ −1 (mod q) and q does not divide 2^p − 1.
Proof. 1. If p ≡ 1 (mod 3) then 3 divides 2p + 1, so p ≡ 2 (mod 3). Then q = 2p + 1 = 6m + 5 = 3(2m + 1) + 2. 2. and 3. 2^p = 2^((q−1)/2) ≡ (2/q) (mod q). For p ≡ 3 (mod 4), q ≡ 7 (mod 8) and (2/q) = 1. For p ≡ 1 (mod 4), q ≡ 3 (mod 8) and (2/q) = −1.
Chains. Repeating the gear gives p_i = 2^i (p_0 + 1) − 1 and m_i = 2^i (m_0 + 1) − 1, and in binary every step appends one 1 on the right (11 = 1011, 23 = 10111, 47 = 101111). Every member after the first is ≡ 3 (mod 4), so each member except the last has its own gear, the next member, at zero. The head of the chain is caught only if p_0 ≡ 3 (mod 4). Example 89 → 179 → 359 → 719 → 1439 → 2879 with m = 29, 59, 119, 239, 479, 959. 89 ≡ 1 (mod 4) is not caught and 2^89 − 1 is a Mersenne prime, 179, 359, 719 and 1439 are caught by the next member. Spacing doubles too, 419, 431, 443 (gap 12) go to 839, 863, 887 (gap 24).
Checked for all 2 056 primes p < 200 000 with 2p + 1 prime, head 3 and m → 2m + 1 in every case, q | 2^p − 1 exactly when p ≡ 3 (mod 4) and 2^p ≡ −1 (mod q) exactly when p ≡ 1 (mod 4), no exceptions. Part 2 is Euler's classical rule. The 1-3-7 writing, where the same 11 rule moves both p and m, was not found in the sources read. It may be known.

---

## II. Proved

**T2. The chain feeds itself.** PROOF (uses Bertrand, CLASSICAL)
The next candidate after y_n is below 2y_n, so every gear it needs (G ≤ √k ≤ y_n) has already been found by the chain. No outside primality information is used.

**T3. Next prime, gear form.** PROOF
For an odd prime p, with Gate(k) = 1 when some gear is at zero at k (k is a copy) and 0 when the gate is open,
next(p) = p + 2 + 2 · Σ_(m=1)^(p − 2) Π_(j=1)^(m) Gate(p + 2j).
The product stays 1 over the copies after p and turns 0 at the next prime, so the sum counts the odd copies in between. Checked for every odd prime below 10⁶.
In the notation of page 05, where A "+" A is the pairing that gives the next one, p + 2 = 11_p "+" 11_p, so next(p) = (11_p "+" 11_p) + 2 · (closed gates). Page 05 reads 11_19 + 11_19 = 11_20 = 21, the gate at 21 is closed by 3, + 2 = 23.
The same in state form (plateau):
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1),  x_(n+1) = x_n + 2 z_(n+1),  y_(n+1) = 11_(x_(n+1)).
z_(n+1) is half the gap between consecutive primes.

**T3b. Next prime, core form.** PROOF (thesis, Theorem 25. CLASSICAL counterpart Wilson)
χ(n) = 1 if n does not divide core{n − 1, 0}, otherwise 0. core{n, 0} = Π_(k=1)^(n) C(k, ⌊k/2⌋).
next(x) = x + 1 + Σ_(j=x+1)^(2x − 1) Π_(n=x+1)^(j) (1 − χ(n))   (x ≥ 4).
A prime is absent from the core before it and enters at its own row with exactly 1. T3 has the same shape. It replaces χ (divisibility of a very large product) with the gate (ring counters that only add), and steps over odd numbers only, so it has half the terms.

**T8. Odd numbers, one split exactly for primes.** PROOF
For odd n ≥ 3, a split n = u + v (u ≥ v ≥ 1) with 11_u and 11_v both prime exists if and only if n is prime. Then it is unique, u = n − 1, v = 1.
Proof. (u + 1) + (v + 1) = n + 2 is odd, so one of the two primes is 2, so v = 1 and u + 1 = n.
This is not a fast test, since asking whether 11_u is prime is still inside it.

---

## III. Proved in one line of arithmetic

**T5. Threshold rule.** PROOF (elementary)
11_u + 11_v − 1 = 11_(u+v). Each part brings its own +1, the sum has one threshold.
Example 5·1 + 5·2 → 7·2 (4 + 9 = 13). Example 2·2 + 7·2 → 17 (3 + 13 = 16).

**T6. The gate drops shared gears.** PROOF (elementary)
If g ≥ 2 divides both A and B, then g does not divide A + B − 1, because A + B − 1 ≡ −1 (mod g).

**T10. Base a blocks.** PROOF (elementary)
11a² + a = [11] 1 0 _a (Horner, exponents 2 1 0, the bracket is one digit).
a + a/(a² + a) = 111_a / 11_a.

---

## IV. Known results, written in this language

**T1. Gear gate.** CLASSICAL (trial division, Eratosthenes)
Let the gears be all primes G with G² ≤ k. For odd k ≥ 3, the gate is open (no gear at zero) exactly when k is prime. T2 shows the chain always has all these gears.

**T4. Direct index.** CLASSICAL (Willans family, gate from gears instead of Wilson)
y_n = 1 + Σ_(k ≥ 1) 1( Σ_(i=2)^(k) (1 − Gate(i)) < n ).

**T7. Gate prime chance.** CLASSICAL (heuristic) and COUNT
If A and B share the primes p, the chance that A + B − 1 is prime is Π p/(p − 1) times that of an ordinary number of the same size.
Measured with 200 000 random pairs A, B below 10⁶, both multiples of the level, against 1/ln(A + B − 1). Measured 1.99 (level 2), 3.00 (level 6), 3.75 (level 30), 4.37 (level 210). Expected 2, 3, 3.75, 4.375.

---

![a·b plane and the gate A + B − 1](https://raw.githubusercontent.com/JamesAugustus/prime-numbers/main/manuscripts/gate_plane.png)

Handwritten pages and programs are in [prime-numbers/manuscripts](https://github.com/JamesAugustus/prime-numbers/tree/main/manuscripts).
