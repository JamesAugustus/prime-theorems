# Formüller

James Augustus · ORCID 0009-0002-7286-7730

Yalnız tutan formüller. Her formülün altında terimleri ve ne yaptıkları. Köşeli parantez kanıtı ve sınamaları olan ifadeyi gösterir, ardındaki satır sonucun bilinen olup olmadığını söyler. Sezgisel tahminler işaretlidir. Formüllerin çoğu bilinen sonuçların dişli ve kapı diliyle yeniden yazılışıdır. Hesap olarak deneme bölmesinden hızlı değildir.

Yazım. Alt indisli bir hane dizisi o tabanda okunur, yani 11_x = x + 1 ve 111_x = x² + x + 1. M_p = 2^p − 1. [x] = 1 eğer x doğruysa, yoksa 0. Gate(k) = 1 eğer k bir kopyaysa (bir dişli sıfırda), k asalsa 0. Open = 1 − Gate.

---

## Eşik ve kapı

**(1)**  [T5]  temel aritmetik

```
11_u + 11_v − 1 = 11_(u+v)
```

- `11_x`  x'in bir sonrakisi, x + 1
- `− 1`  ikinci eşiği atar, birleşen iki parça tek +1 taşır

**(2)**  [T6]  temel aritmetik

```
g ≥ 2,  g | A,  g | B   ⇒   A + B − 1 ≡ −1 (mod g)
```

- `g`  A ile B'nin ortak dişlisi
- `A + B − 1`  iki parçanın kapısı, bak (1)
- `≡ −1`  ortak dişli kapıda hiç sıfıra düşmez, devreden çıkar

**(3)**  [T10]  temel aritmetik

```
11a² + a = [11] 1 0 _a
a + a/(a² + a) = 111_a / 11_a
```

- `11a²`  on bir kere a²
- `[11] 1 0 _a`  a tabanında okunan [11], 1, 0 haneleri (Horner, üsler 2 1 0), [11] değeri on bir olan tek hane
- `111_a / 11_a`  (a² + a + 1)/(a + 1), bir kat üstteki blok bölü alttaki blok

**(4)**  [T7, SEZGİSEL]  sezgisel, bilinen yerel yoğunluk çarpanı

```
P( A + B − 1 asal )  ≈  Π_(p | A, p | B) p/(p − 1)  ·  1/ln(A + B − 1)
```

- `≈`  sezgisel tahmin, ölçüldü (kat 2, 6, 30, 210 için 1,99, 3,00, 3,75, 4,37), kanıt değil
- `1/ln(A + B − 1)`  o büyüklükteki sıradan bir sayının şansı
- `Π p/(p − 1)`  (2)'nin attığı dişlilerden gelen kazanç

**(5)**  [T8]  temel aritmetik

```
n tek,  n ≥ 3
n = u + v,  u ≥ v ≥ 1,  11_u ve 11_v asal     vardır   ⇔   n asal
o zaman   u = n − 1,  v = 1
```

- `u, v`  n'nin iki parçası
- `11_u, 11_v`  parçaların bir sonrakileri, ikisinin de asal olması istenir

**(6)**  [T9]  temel aritmetik, bölmeler n + 2'nin Goldbach bölmeleridir

```
n çift
#{ n = u + v,  11_u ve 11_v asal }  =  #{ n + 2 = a + b,  a ve b asal }
```

- `#{ … }`  yolların sayısı
- `n + 2 = a + b`  n + 2'nin Goldbach bölmeleri

---

## Sonraki asal

**(7)**  [T1]  klasik, deneme bölmesi, Eratosthenes

```
Gate(k) = 1 − Π_(G asal, G² ≤ k) ⌈ (k mod G)/G ⌉
Gate(k) = 0   ⇔   k asal            (k ≥ 2)
```

- `Gate(k)`  k'daki kapı, k'da bir dişli sıfırdaysa 1 (k bir kopya), hiçbiri değilse 0 (k asal)
- `G`  dişli, G² ≤ k olan bir asal
- `⌈ (k mod G)/G ⌉`  G, k'yı bölüyorsa 0 (dişli sıfırda), yoksa 1

**(8)**  [T3]  bilinen, Willans türü çarpımların toplamı, burada kapı dişlilerden ve yalnız tek adımlarla

```
sonraki(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) Gate(p + 2j)            (p tek asal)
```

- `p + 2j`  p'den sonraki tek adaylar
- `Π_(j=1)^(m)`  o ana kadarki adayların hepsi kopya iken 1 kalır, ilk asalda 0 olur
- `Σ`  p ile sonraki asal arasındaki tek kopyaları sayar
- `2 · Σ`  her kopya 2'lik bir adım
- `p − 2`  üst sınır, 2p'nin altında bir asal vardır (Bertrand)

**(9)**  [T3]  (8)'in durum biçimi

```
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1)
x_(n+1) = x_n + 2 z_(n+1)
y_(n+1) = 11_(x_(n+1))                                    (y_n ≥ 3)
```

- `y_n`  n'inci asal
- `x_n`  altındaki zemin, y_n − 1
- `z_(n+1)`  plato, sonraki asala boşluğun yarısı

**(10)**  [T3b]  okunan kaynaklarda bulunmadı, bilinen olabilir. Klasik karşılığı Wilson, en yakın akrabaları Babbage ile Mann ve Shanks'in binom ölçütleri  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/09_cekirdek_bicimi.png)

```
χ(n) = [ n ∤ Π_(k=1)^(n−1) C(k, ⌊k/2⌋) ]
sonraki(x) = x + 1 + Σ_(j=x+1)^(2x−1) Π_(n=x+1)^(j) ( 1 − χ(n) )            (x ≥ 4)
```

- `C(k, ⌊k/2⌋)`  Pascal'ın k'ıncı satırının ortası
- `Π_(k=1)^(n−1) C(k, ⌊k/2⌋)`  n − 1'inci satıra kadarki çekirdek
- `χ(n)`  n kendinden önceki çekirdekte yoksa 1 (asal), zaten varsa 0 (kopya). Tek istisna n = 4, x ≥ 4 onu dışarıda tutar
- `2x − 1`  üst sınır, 2x'in altında bir asal vardır (Bertrand)

**(11)**  [T4]  klasik, Willans ailesi

```
y_n = 1 + Σ_(k ≥ 1) [ Σ_(i=2)^(k) (1 − Gate(i)) < n ]
```

- `Σ_(i=2)^(k) (1 − Gate(i))`  k'ya kadarki asal sayısı
- `[ … < n ]`  n'den az asal sayıldığı sürece 1

**(12)**  [T12]  bilinen, tek kapalı formül olarak deneme bölmesi, Willans ailesi  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/05_sonraki_asal_kapali.png)

```
sonraki(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(K_j) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ )
K_j = ⌊ (√(p + 2j) − 1)/2 ⌋                                    (p tek asal)
```

- `2k + 1`  adayın köküne kadar tek çarklar 3, 5, 7, …
- `K_j`  p + 2j adayı için gereken son çark
- `Π_(k=1)^(K_j)`  hiçbir çark adayı bölmüyorsa 1, yani 1 − Π (8)'in kapısı
- `next(p)`  (8)'in dışarıya hiç ihtiyaç duymayan hâli, önceki asallar gerekmez

**(13)**  [T12]  temel aritmetik

```
⌈ (n mod d)/d ⌉  =  ⌈ n/d − ⌊n/d⌋ ⌉  =  ⌈ |sin(π n/d)| ⌉            (n ≥ 0, d ≥ 1 tam sayı)
```

- `⌈ (n mod d)/d ⌉`  kalan biçimi, d, n'yi bölüyorsa 0, yoksa 1
- `⌈ n/d − ⌊n/d⌋ ⌉`  kesir biçimi, kesin aritmetik ister (kayan nokta 10¹⁷ civarında kesri kaybeder)
- `⌈ |sin(π n/d)| ⌉`  dalga biçimi, kesin sinüs ya da son tura indirilmiş açı ister

**(14)**  [T15]  bilinen, çark ve parçalı elek, burada fazı bir kez okunan uzaklıklarla

```
r_(q,0) = p mod q
sonraki(p) = p + min { δ ∈ ΔW_v(p),  δ > 0  |  Π_(q ∈ G_v, q ≤ √(p+δ)) ⌈ ((r_(q,0) + δ) mod q)/q ⌉ = 1 }            (p ≥ q_(v+1))
```

- `W_v`  evren, ilk v asalın q_1 … q_v çarpımı (30, 30 030)
- `ΔW_v(p)`  p'den evrenle ortak çarpanı olmayan sayılara uzaklıklar
- `G_v`  dişliler, evrende olmayan asallar
- `r_(q,0)`  q dişlisinin fazı, p'den bir kez okunur, sonra yalnız δ eklenir

**(15)**  [T11]  iki makine için tek birim okunan kaynaklarda bulunmadı, bilinen olabilir. Dişliler ve tek algılayıcı Lehmer'in eleklerine uzanır  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/06_tek_sayac_iki_makine.png)

```
r_q ← a·r_q + d (mod q)
Open = NOR_q ( r_q = 0 ) = 1 − Gate
a = 1,  d = 2,  k tek                     ⇒   Σ_(3 ≤ k ≤ x) Open(k) = π(x) − 1
a = 8,  d = N'nin sekizlik haneleri       ⇒   r_q = 0  ⇔  q | N
```

- `r_q`  q kanalının sayacı, yalnız toplama ve geri alma
- `Open`  hiçbir kanal sıfırda değilken 1, Gate'in tersi
- `a = 1, d = 2`  k tek sayılar üstünde yürür, kanallar makinenin bulduğu q² ≤ k asallardır, her bulunan q asalı kendi kanalını ekler, kanal k = q²'de r_q = 0 ile katılır, açık kapılar tek asalları sayar (10⁵'e kadar ölçüldü)
- `a = 8, d = digit`  N kanallardan hane hane akar, sıfırdaki kanal çarpandır (Resolver)

---

## Mersenne

**(16)**  [T13]  klasik, Fermat ve Euler

```
q asal,  q | M_p   ⇒   q = 11_(2kp),   q ≡ ±1 (mod 8),   k mod 4 ∈ {0, −p mod 4}            (p tek asal)
```

- `M_p`  2^p − 1
- `11_(2kp)`  2kp'nin bir sonrakisi, M_p'nin çarpanının alabileceği tek biçim
- `k mod 4`  q ≡ ±1 (mod 8) ile aynı, q kurulmadan k'dan okunur

**(17)**  [T13, T15]  bilinen, kaydır ve topla ile mod 2^p − 1, burada iki katlama sınırı ve ödünç kuralıyla

```
Fold(x) = (x ≫ p) + (x ∧ M_p)
S_0 = 4,    S_(i+1) = Fold⁽²⁾( S_i² − 2 ),    Fold(−1) = M_p − 1
```

- `Fold`  sözcüğü p bitte kesip yarıları toplar, mod M_p ile aynı, bölme yok
- `Fold⁽²⁾`  iki katlama her zaman yeter
- `S_i`  Lucas–Lehmer krankı, açı her adımda ikiye katlanır
- `Fold(−1)`  S_i = 1 iken ödünç kuralı

**(18)**  [T13, T14]  klasik, Lucas–Lehmer. İşaret Lehmer simgesidir (OEIS A123271)

```
M_p asal   ⇔   Fold(S_(p−2)) = M_p   ⇔   S_(p−3) ≡ ±2^((p+1)/2) (mod M_p)            (p tek asal)
```

- `Fold(S_(p−2)) = M_p`  katlanmış sıfır, hepsi 1, hiçbir zaman 0 sözcüğü
- `S_(p−3)`  sıfırdan bir adım önce, mühür
- `±2^((p+1)/2)`  M_p asalken 2'nin iki karekökü, iki işaret de çıkar (3, 5, 13, 31, 61, 127 için +, 7, 17, 19, 89, 107, 521, 607 için −)

**(19)**  [T14]  bilinen, Vasiga ve Shallit 2004, Teorem 17 (bir Mersenne asalı üstünde x ↦ x² − 2 ağacı)

```
P_0(x) = x,    P_k(x) = P_(k−1)(x² − 2)
P_k(S_m) ≡ S_(m+k) (mod M_p)
#{ x mod M_p  |  P_k(x) ≡ 0 } = 2^k            (M_p asal,  k ≤ p − 2)
```

- `P_k`  2^k dereceli tek polinomda paketlenmiş k krank adımı
- `2^k`  sıfıra giden bütün geri yollar, k adım derinlikte

**(20)**  [T13]  Pascal satırlarını hane olarak okumak klasik. Satırı orta sayısından büyük bir tabanda okumak Islam ve arkadaşlarında var ([Heliyon 8 (2022), e11651](https://doi.org/10.1016/j.heliyon.2022.e11651)). Onlar satırı sabitleyip tabanı büyütür, burada taban 2^p − 1'de sabittir. N(p) ≥ p + 2 sınırı okunan kaynaklarda bulunmadı, bilinen olabilir  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/07_eldesiz_pascal.png)

```
N(p) = max { n  |  C(n, ⌊n/2⌋) < M_p }
(M_p + 1)^n = 2^(pn) sayısının M_p tabanındaki haneleri C(n, 0), …, C(n, n)   ⇔   n ≤ N(p)
N(p) ≥ p + 2            (p ≥ 7)
```

- `base M_p`  eldesiz yazılan Pascal satırları
- `N(p)`  hâlâ sığan son satır

**(21)**  [T16]  bilinen, Euler'in bölen biçimi (16), tek kapalı sayaç olarak  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/03_phi11.png)

```
Φ₁₁(p) = Π_(k=1)^(K) ⌈ (M_p mod 11_(2kp)) / 11_(2kp) ⌉,    K = (2^p − 2)/(2p) − 1
Φ₁₁(p) = 1   ⇔   M_p asal            (p tek asal)
```

- `11_(2kp)`  M_p'yi bölebilecek her dişli
- `⌈ … ⌉`  dişli M_p'yi bölüyorsa 0, yoksa 1
- `K`  bir eksik durur, sonraki dişli M_p'nin kendisi olurdu. Terim sayısı 2^p/(2p) gibi büyür, bu bir tanımdır, hızlı bir sınama değil

**(22)**  [T15]  bilinen, GIMPS'in klasik düzeni (üs eleği, deneme çarpanı, Lucas–Lehmer), tek formül olarak. GIMPS bugün P−1 de koşar ve PRP ile sınar  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/08_sonraki_mersenne_ussu.png)

```
p_M,sonraki = min { c = p + δ,  δ ∈ ΔW_v(p),  δ > 0  |  Γ₁(c) · Γ₂(c) · Γ₃(c) = 1 }
Γ₁(c) = Π_(q ∈ G_v, q ≤ √c) [ (r_(q,0) + δ) mod q ≠ 0 ]
Γ₂(c) = Π_(k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 11_(2kc) ≤ B) [ 2^c mod 11_(2kc) ≠ 1 ]
Γ₃(c) = [ S_(c−3) ≡ ±2^((c+1)/2) (mod M_c) ]            (p ≥ q_(v+1),  B < M_c)
```

- `Γ₁`  üs kapısı, c asal olmalı (14)
- `Γ₂`  çarpan kapısı, küçük 11_(2kc) dişlisi sıfırda değil (16)
- `Γ₃`  mühür (18)
- `B < M_c`  deneme M_c'nin altında durmalı, yoksa M_c kendini yakalar

**(23)**  [T15, T11]  (22) ile aynı arama, yığın üstünde yazılmış

```
M_next(h, m) = argmin_(h′[11]^(m′)) { c = 3m′ + |h′| > 3m + |h|  |  χ(c) · NOR_(q ∈ D(c)) [ Flow_q(h′, [11]^(m′)) = 0 ] · Γ₃(c) = 1 }
D(c) = { 11_(2kc) ≤ B  |  k ∈ {4j, 4j + (−c mod 4)},  k ≥ 1 }            (h′ ∈ {[0], [1]},  m′ ≥ 0,  B < M_c)
```

- `h′[11]^(m′)`  yığın, M_c bir baş [0] ya da [1] ve m′ tane [11] bloğu olarak
- `[0], [1], [11]`  sekizlikte 1, 3, 7
- `|h′|`  başın bit uzunluğu, [0] için 1, [1] için 2
- `c`  üs, yığındaki birlerin sayısı
- `χ(c)`  c asal, (10)'daki gibi
- `Flow_q`  yığını blok blok okuyan Resolver kanalı (15), r baştan başlar ve her [11] r ← 8r + 7 yapar
- `Γ₃(c)`  (22)'nin mührü, yığına göre mod alınır
- `argmin`  yığının kendisini döndürür, sayı kurulmaz

---

## 1-3-7

**(24)**  [T17]  temel aritmetik  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/04_ikiye_katlayan_disli.png)

```
M_p = h[7]^m  (sekizlik)  =  (h + 1)·8^m − 1
p = 3m + 1 + (m mod 2)
h = 1 (m çift),    h = 3 (m tek)            (p asal ≥ 5)
```

- `h[7]^m`  baş hane h ve yan yana m tane 7
- `(h + 1)·8^m − 1`  aynı sayının aritmetik yazılışı
- `m mod 2`  baş hane m'nin teklik çiftliğiyle 1 ↔ 3 değişir, yani m tek başına p'yi taşır

**(25)**  [T17]  temel aritmetik, 1-3-7 yazımıyla  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/04_ikiye_katlayan_disli.png)

```
p > 3,  p ve 11_(2p) asal   ⇒   M_p = 3[7]^m   ve   M_(11_(2p)) = 3[7]^(11_(2m))
```

- `11_(2p)`  ikiye katlayan dişli, 2p + 1
- `11_(2m)`  7'ler de aynı biçimde ikiye katlanır, baş hane 3 kalır

**(26)**  [T17]  klasik, Euler, kanıtı Lagrange  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/04_ikiye_katlayan_disli.png)

```
p > 3,  p ve 11_(2p) asal
p ≡ 3 (mod 4)   ⇒   11_(2p) | M_p
p ≡ 1 (mod 4)   ⇒   2^p ≡ −1 (mod 11_(2p))
```

- `p ≡ 3 (mod 4)`  ikiye katlayan dişli sıfırda, M_p bileşik
- `p ≡ 1 (mod 4)`  dişli −1'e düşer ve p'yi geçirir

**(27)**  [T17]  klasik, birinci tür Cunningham zinciri, m de aynı kuralla  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/04_ikiye_katlayan_disli.png)

```
p_(i+1) = 11_(2p_i)  hepsi asal   ⇒   p_i = 2^i (p_0 + 1) − 1,    m_i = 2^i (m_0 + 1) − 1
```

- `p_i`  zincirin i'inci üyesi
- `m_i`  onun 7 sayısı
- `⇒`  yalnız her adım asal olduğu sürece geçerli. İlkinden sonraki her üye ≡ 3 (mod 4). Bir üye, ≡ 3 (mod 4) ise ve sonuncu değilse, bir sonraki üye tarafından yakalanır (26). 89 → 179 → 359 → 719 → 1439 → 2879 zincirinde baş 89 ve son 2879 yakalanmaz

---

## Bow Draw

(28) … (31) için kanıt durumu. Doğuş E(p, p) = 1 tezde. Okun n(p)'ye düştüğü p ≥ 7 için bilgisayarla denetlenen polinom sertifikalarıyla, 2, 3, 5 için doğrudan kanıtlı. Okun yalnız bir kez düştüğü elle kanıtlı, henüz bağımsız bir okurdan geçmedi. (30) ve (31), (29)'dan tek satırda çıkar. Tam metin [bow-draw](https://github.com/JamesAugustus/bow-draw) içinde, DOI 10.5281/zenodo.24451375.

**(28)**  [Bow Draw]  okunan kaynaklarda bulunmadı, bilinen olabilir  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/01_bow_draw.png)

```
E(n, p) = Σ_(k=1)^(n) v_p( C(k, ⌊k/2⌋) )
E(p − 1, p) = 0,    E(p, p) = 1
E(n, p) = n   ⇔   n = n(p)            (n ≥ 1,  p asal)
```

- `v_p`  p'nin kaç kez böldüğü
- `E(n, p)`  n'inci satıra kadar çekirdekte p'nin eldeleri (Kummer)
- `E(p, p) = 1`  asal kendi satırında tam 1 ile doğar
- `E(n, p) = n`  ok, eldeler satırlara tam bir kez yetişir

**(29)**  [Bow Draw]  okunan kaynaklarda bulunmadı, bilinen olabilir  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/01_bow_draw.png)

```
n(p) = p³ + ( 4p² + (3 + ε)p + 3ε − 17 ) / 6,    ε = p mod 3            (p asal ≥ 5)
n(2) = 12,    n(3) = 33
```

- `n(p)`  p'nin okunun düştüğü yer, küpün hemen ötesi
- `ε`  1 ya da 2, p'nin 3'e bölümünden kalan

**(30)**  [Bow Draw]  okunan kaynaklarda bulunmadı, bilinen olabilir  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/01_bow_draw.png)

```
p = ⌊ ∛n(p) ⌋            (p asal)
```

- `∛`  oktan asala dönüş yolu

**(31)**  [Bow Draw]  okunan kaynaklarda bulunmadı, bilinen olabilir  ·  [kart](https://github.com/JamesAugustus/prime-numbers/blob/main/figures/cards/TR/02_mersenne_oku.png)

```
n(M_p) = M_p³ + ( 2M_p² + 2M_p − 7 ) / 3
2^(3p) − n(M_p) = ( 7M_p² + 7M_p + 10 ) / 3            (p tek,  M_p asal)
```

- `2^(3p)`  (M_p + 1)³, bir sekizlik hane sınırı, 1 ve ardından p sıfır
- `2^(3p) − n(M_p)`  bir Mersenne asalının oku 2^(3p)'nin hemen altına düşer

---

## Bilinen ve bilinmeyen

Okunan kaynaklarda bulunmadı. Bilinen olabilir.

- (28) … (31)  Bow Draw. Bir asalın eldeleri satırlara tam bir kez, küpün hemen ötesinde yetişir, küp kök oku geri getirir.
- (10)  Çekirdek biçimi. Asal, kendi satırından önce Pascal'ın orta sayılarının çarpımında yoktur ve oraya tam 1 ile girer.
- (15)  Hem asal sayacına hem Resolver'a hizmet eden tek sayaç birimi.
- (20)  2^p − 1 tabanında eldesiz Pascal satırları için N(p) ≥ p + 2 sınırı.

Bilinen sonuçların kendi yazımımız. (1) … (3), (5), (6), (8), (9), (12) … (14), (17), (21) … (25). İçerik temel aritmetik ya da klasik, 11_x, dişli, kapı ve 1-3-7 yığını dili bizim.

Adıyla bilinen. (7) Eratosthenes, (11) Willans, (16) Fermat ve Euler, (18) Lucas ve Lehmer, işaret OEIS A123271, (19) Vasiga ve Shallit 2004, (26) Euler ve Lagrange, (27) Cunningham zincirleri. (4) sezgisel bir tahmindir.

---

İfadeler, kanıtlar ve sınamalar [TEOREMLER.md](TEOREMLER.md) içinde. Yukarıda linki verilen kartlar [prime-numbers/figures/cards](https://github.com/JamesAugustus/prime-numbers/tree/main/figures/cards) içinde durur.
