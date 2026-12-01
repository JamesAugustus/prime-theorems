# Formüller

James Augustus · ORCID 0009-0002-7286-7730

Yalnız tutan formüller. Her birinin altında her terimin ne olduğu ve ne yaptığı. Köşeli parantezde onu kanıtlayan ifade.

Yazım. 11_x = x + 1. M_p = 2^p − 1. [x] = 1 eğer x doğruysa, yoksa 0.

---

## Eşik ve kapı

**(1)**  [T5]

```
11_u + 11_v − 1 = 11_(u+v)
```

- `11_x`  x'in bir sonrakisi, x + 1
- `− 1`  ikinci eşiği atar, birleşen iki parça tek +1 taşır

**(2)**  [T6]

```
g ≥ 2,  g | A,  g | B   ⇒   A + B − 1 ≡ −1 (mod g)
```

- `g`  A ile B'nin ortak dişlisi
- `A + B − 1`  iki parçanın kapısı, bak (1)
- `≡ −1`  ortak dişli kapıda hiç sıfıra düşmez, devreden çıkar

**(3)**  [T10]

```
11a² + a = [11] 1 0 _a,      a + a/(a² + a) = 111_a / 11_a
```

- `[11] 1 0 _a`  a tabanında yazılış, Horner ile haneler (üsler 2 1 0), köşeli parantez tek hane
- `111_a / 11_a`  bir kat üstteki blok bölü alttaki blok

**(4)**  [T7]

```
P( A + B − 1 prime ) ≈ Π_(p | A, p | B) p/(p − 1) · 1/ln(A + B − 1)
```

- `1/ln(A + B − 1)`  o büyüklükteki sıradan bir sayının şansı
- `Π p/(p − 1)`  (2)'nin attığı dişlilerden gelen kazanç

**(5)**  [T8]

```
n odd:   ∃ n = u + v with 11_u, 11_v prime   ⇔   n prime,   and then u = n − 1, v = 1
```

- `u, v`  n'nin iki parçası
- `11_u, 11_v`  parçaların bir sonrakileri, ikisinin de asal olması istenir

**(6)**  [T9]

```
n even:   #{ n = u + v : 11_u, 11_v prime }  =  #{ n + 2 = a + b : a, b prime }
```

- `#{ … }`  yolların sayısı
- `n + 2 = a + b`  n + 2'nin Goldbach bölmeleri

---

## Sonraki asal

**(7)**  [T1]

```
k odd ≥ 3:   Gate(k) = 0   ⇔   k prime,      Gate(k) = 1 − Π_(G prime, G² ≤ k) ⌈ (k mod G)/G ⌉
```

- `Gate(k)`  k'daki kapı, k'da bir dişli sıfırdaysa 1 (k bir kopya), hiçbiri değilse 0 (k asal)
- `G`  dişli, G² ≤ k olan bir asal
- `⌈ (k mod G)/G ⌉`  G, k'yı bölüyorsa 0 (dişli sıfırda), yoksa 1

**(8)**  [T3]

```
next(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) Gate(p + 2j)
```

- `p + 2j`  p'den sonraki tek adaylar
- `Π_(j=1)^(m)`  o ana kadarki adayların hepsi kopya iken 1 kalır, ilk asalda 0 olur
- `Σ`  p ile sonraki asal arasındaki tek kopyaları sayar
- `2 · Σ`  her kopya 2'lik bir adım

**(9)**  [T3]

```
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1),    x_(n+1) = x_n + 2 z_(n+1),    y_(n+1) = 11_(x_(n+1))
```

- `y_n`  n'inci asal
- `x_n`  altındaki zemin, y_n − 1
- `z_(n+1)`  plato, sonraki asala boşluğun yarısı

**(10)**  [T3b]

```
next(x) = x + 1 + Σ_(j=x+1)^(2x−1) Π_(n=x+1)^(j) ( 1 − χ(n) ),    χ(n) = [ n ∤ Π_(k=1)^(n−1) C(k, ⌊k/2⌋) ]      (x ≥ 4)
```

- `C(k, ⌊k/2⌋)`  Pascal'ın k'ıncı satırının ortası
- `Π_(k=1)^(n−1) C(k, ⌊k/2⌋)`  n − 1'inci satıra kadarki çekirdek
- `χ(n)`  n kendinden önceki çekirdekte yoksa 1 (asal), zaten varsa 0 (kopya)
- `2x − 1`  üst sınır, 2x'in altında bir asal vardır (Bertrand)

**(11)**  [T4]

```
y_n = 1 + Σ_(k ≥ 1) [ Σ_(i=2)^(k) (1 − Gate(i)) < n ]
```

- `Σ_(i=2)^(k) (1 − Gate(i))`  k'ya kadarki asal sayısı
- `[ … < n ]`  n'den az asal sayıldığı sürece 1

**(12)**  [T12]

```
next(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(⌊(√(p+2j) − 1)/2⌋) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ )
```

- `2k + 1`  adayın köküne kadar tek çarklar 3, 5, 7, …
- `içteki Π`  hiçbir çark adayı bölmüyorsa 1, yani 1 − Π (8)'in kapısı
- `bütünü`  (8)'in dışarıya hiç ihtiyaç duymayan hâli, önceki asallar gerekmez

**(13)**  [T12]

```
⌈ (n mod d)/d ⌉  =  ⌈ n/d − ⌊n/d⌋ ⌉  =  ⌈ |sin(π n/d)| ⌉
```

- `sol`  kalan biçimi
- `orta`  kesir biçimi, kesin aritmetik ister
- `sağ`  dalga biçimi, kesin sinüs ya da son tura indirilmiş açı ister

**(14)**  [T15]

```
next(p) = p + min { δ ∈ ΔW_v(p) | Π_(q ∈ G_v, q ≤ √(p+δ)) ⌈ ((r_(q,0) + δ) mod q)/q ⌉ = 1 },    r_(q,0) = p mod q      (p ≥ q_(v+1))
```

- `W_v`  evren, ilk v asaldan çarpanı olmayan sayılar (30, 30 030)
- `ΔW_v(p)`  p'den evrenin serbest yerlerine uzaklıklar
- `G_v`  evrenin dışındaki dişliler
- `r_(q,0)`  q dişlisinin fazı, p'den bir kez okunur, sonra yalnız δ eklenir

**(15)**  [T11]

```
r ← a·r + d (mod q),    Gate = NOR_q (r = 0):    a = 1, d = 2  ⇒  Σ_(k ≤ x) Gate = π(x);    a = 8, d = octal digits of N  ⇒  r = 0 ⇔ q | N
```

- `r`  q kanalının sayacı
- `NOR`  hiçbir kanal sıfırda değilken açılır
- `a = 1, d = 2`  sayı akar, makine asal sayar
- `a = 8, d = digit`  N kanallardan akar, sıfırdaki kanal çarpandır (Resolver)

---

## Mersenne

**(16)**  [T13]

```
q prime,  q | M_p   ⇒   q = 11_(2kp),   q ≡ ±1 (mod 8),   k mod 4 ∈ {0, −p mod 4}
```

- `M_p`  2^p − 1
- `11_(2kp)`  2kp'nin bir sonrakisi, M_p'nin çarpanının alabileceği tek biçim
- `k mod 4`  q ≡ ±1 (mod 8) ile aynı, q kurulmadan k'dan okunur

**(17)**  [T13, T15]

```
Fold(x) = (x ≫ p) + (x ∧ M_p),    S_0 = 4,    S_(i+1) = Fold⁽²⁾(S_i² − 2),    Fold(−1) = M_p − 1
```

- `Fold`  sözcüğü p bitte kesip yarıları toplar, mod M_p ile aynı, bölme yok
- `Fold⁽²⁾`  iki katlama her zaman yeter
- `S_i`  Lucas–Lehmer krankı, açı her adımda ikiye katlanır
- `Fold(−1)`  S_i = 1 iken ödünç kuralı

**(18)**  [T13, T14]

```
M_p prime   ⇔   Fold(S_(p−2)) = M_p   ⇔   S_(p−3) ≡ ±2^((p+1)/2) (mod M_p)
```

- `Fold(S_(p−2)) = M_p`  katlanmış sıfır, hepsi 1, hiçbir zaman 0 sözcüğü
- `S_(p−3)`  sıfırdan bir adım önce, mühür
- `±2^((p+1)/2)`  M_p asalken 2'nin iki karekökü

**(19)**  [T14]

```
P_0(x) = x,   P_k(x) = P_(k−1)(x² − 2):    P_k(S_m) ≡ S_(m+k),    #{ x : P_k(x) ≡ 0 (mod M_p) } = 2^k      (M_p prime, k ≤ p − 2)
```

- `P_k`  tek polinomda paketlenmiş k krank adımı
- `2^k`  sıfıra giden bütün geri yollar

**(20)**  [T13]

```
(M_p + 1)^n = 2^(pn) reads C(n, 0), …, C(n, n) as base M_p digits   ⇔   n ≤ N(p) = max { n : C(n, ⌊n/2⌋) < M_p },     N(p) ≥ p + 2      (p ≥ 7)
```

- `base M_p`  eldesiz yazılan Pascal satırları
- `N(p)`  hâlâ sığan son satır

**(21)**  [T16]

```
Φ₁₁(p) = Π_(k=1)^((2^p − 2)/(2p) − 1) ⌈ (M_p mod 11_(2kp)) / 11_(2kp) ⌉ = 1   ⇔   M_p prime      (p odd prime)
```

- `11_(2kp)`  M_p'yi bölebilecek her dişli
- `⌈ … ⌉`  dişli M_p'yi bölüyorsa 0, yoksa 1
- `sınırdaki − 1`  bir eksik durur, son dişli M_p'nin kendisi olurdu

**(22)**  [T15]

```
p_M,next = min { c = p + δ | δ ∈ ΔW_v(p),  Π_(q ∈ G_v, q ≤ √c) [ (r_(q,0) + δ) mod q ≠ 0 ] · Π_(k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 11_(2kc) ≤ B) [ 2^c mod 11_(2kc) ≠ 1 ] · [ S_(c−3) ≡ ±2^((c+1)/2) (mod M_c) ] = 1 }      (B < M_c)
```

- `ilk Π`  üs kapısı, c asal olmalı (14)
- `ikinci Π`  çarpan kapısı, küçük 11_(2kc) dişlisi sıfırda değil (16)
- `son köşeli parantez`  mühür (18)
- `B < M_c`  deneme M_c'nin altında durmalı, yoksa M_c kendini yakalar

**(23)**  [T15, T11]

```
M_next(h, m) = argmin_(h′[11]^(m′)) { 3m′ + h′ > 3m + h  |  χ(3m′ + h′) · NOR_q [ Flow_q(h′, [11]^(m′)) = 0 ] · [ S_(3m′+h′−3) ≡ ±2^((3m′+h′+1)/2) (mod h′[11]^(m′)) ] = 1 }
```

- `h′[11]^(m′)`  yığın, M_c bir baş [0] ya da [1] ve m′ tane [11] bloğu olarak
- `[0], [1], [11]`  sekizlikte 1, 3, 7, yani 1, 2, 3 bit
- `Flow_q`  yığını blok blok okuyan Resolver kanalı (15), r ← 8r + 7
- `argmin`  yığının kendisini döndürür, sayı kurulmaz

---

## 1-3-7

**(24)**  [T17]

```
M_p = h·7^m  (octal, m sevens),    p = 3m + 1 + (m mod 2),    h = 1 (m even),  h = 3 (m odd)
```

- `h·7^m`  baş hane ve yan yana m tane 7, üs değil
- `m mod 2`  baş hane m'nin teklik çiftliğiyle 1 ↔ 3 değişir

**(25)**  [T17]

```
p, 11_(2p) prime   ⇒   3·7^m  →  3·7^(11_(2m))
```

- `11_(2p)`  ikiye katlayan dişli
- `11_(2m)`  7'ler de aynı biçimde ikiye katlanır

**(26)**  [T17]

```
p ≡ 3 (mod 4),  11_(2p) prime   ⇒   11_(2p) | M_p;        p ≡ 1 (mod 4),  11_(2p) prime   ⇒   2^p ≡ −1 (mod 11_(2p))
```

- `p ≡ 3 (mod 4)`  ikiye katlayan dişli sıfırda, M_p bileşik
- `p ≡ 1 (mod 4)`  dişli −1'e düşer ve p'yi geçirir

**(27)**  [T17]

```
p_i = 2^i (p_0 + 1) − 1,    m_i = 2^i (m_0 + 1) − 1      (along a chain of primes p_(i+1) = 11_(2p_i))
```

- `p_i`  zincirin i'inci üyesi
- `zincir`  ilkinden sonraki her üye ≡ 3 (mod 4) ve bir sonrakine yakalanır

---

## Bow Draw

**(28)**  [Bow Draw]

```
E(n, p) = Σ_(k=1)^(n) v_p( C(k, ⌊k/2⌋) ):    E(p − 1, p) = 0,    E(p, p) = 1,    E(n(p), p) = n(p)
```

- `v_p`  p'nin kaç kez böldüğü
- `E(n, p)`  n'inci satıra kadar çekirdekte p'nin eldeleri
- `E(p, p) = 1`  asal kendi satırında tam 1 ile doğar
- `E(n(p), p) = n(p)`  ok, eldeler satırlara bir kez yetişir

**(29)**  [Bow Draw]

```
n(p) = p³ + ( 4p² + (3 + ε)p + 3ε − 17 ) / 6,    ε = p mod 3      (p ≥ 5)
```

- `n(p)`  p'nin okunun düştüğü yer

**(30)**  [Bow Draw]

```
p = ⌊ ∛n(p) ⌋
```

- `∛`  oktan asala dönüş yolu

**(31)**  [Bow Draw]

```
n(M_p) = M_p³ + (2M_p² + 2M_p − 7)/3,        2^(3p) − n(M_p) = (7M_p² + 7M_p + 10)/3
```

- `2^(3p)`  (M_p + 1)³, bir sekizlik hane sınırı
- `fark`  Mersenne sayısının oku 2^(3p)'nin hemen altına düşer

---

İfadeler, kanıtlar ve sınamalar için [TEOREMLER.md](TEOREMLER.md), [THEOREMS.md](THEOREMS.md).
