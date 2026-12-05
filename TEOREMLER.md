# Teoremler

James Augustus · ORCID 0009-0002-7286-7730

Yalnız ifadeler, alt alta. Etiketler tezdeki gibi.
**PROOF** kanıtlı. **PROOF (elementary)** tek satırlık temel aritmetikle kanıtlı. **CLASSICAL** bilinen sonuç, bu dilde. **COUNT** verilen aralıkta bilgisayarla sayıldı, kanıt değil.

Yazım. 11_x = x + 1 (x'in bir sonrakisi). a·b bir çarpımdır, a sütun, b kat. El yazması sayfalarda a.b diye yazılır, yani oradaki 5.1, 5 × 1 demektir, ondalık sayı değildir.

Her ifadenin ne kadar güçlü desteklendiğine göre sıralı. T1 … T17 numaraları aynı kaldı, teoremler arası atıflar geçerli. Yalnız formüller, her terimin açıklamasıyla [FORMULLER.md](FORMULLER.md) içinde.

| | teorem |
|---|---|
| I. Kanıtlı ve bilgisayarda koşuldu | T9, T11, T12, T13, T14, T15, T16, T17 |
| II. Kanıtlı | T2, T3, T3b, T8 |
| III. Tek satırlık aritmetikle kanıtlı | T5, T6, T10 |
| IV. Bilinen sonuçlar, bu dilde | T1, T4, T7 |

---

## I. Kanıtlı ve bilgisayarda koşuldu

**T9. Çift bölmeler ve Goldbach.** PROOF (denklik) ve COUNT
Çift n için 11_u ve 11_v'nin ikisi de asal olan n = u + v bölmeleri, tam olarak n + 2'nin iki asalın toplamı olarak yazılışlarıdır.
4'ten 10⁷'ye bölmesiz çift n yok. Goldbach sanısı 4 · 10¹⁸'e kadar zaten doğrulanmıştır (Oliveira e Silva, Herzog ve Pardi, 2014) ve kanıtlanmış değildir. Buradaki sayımın değeri, bölme sayısının Hardy–Littlewood tahminine yaklaşmasındadır (10⁷'de oran 0,996).

**T11. Tek kanal, iki makine.** PROOF (elementary) ve COUNT
Bir CTCPU kanalı r ← a·r + d (mod q), yalnız toplama ve geri alma ile, bütün kanallar üstünde kapı NOR(r = 0).
a = 1, d = 2 iken sayı akar ve kanallar zincirin kendi asallarıdır, kapı tam olarak tek asallarda açılır (T1), x'e kadarki açık kapılar 2 ile birlikte π(x)'i sayar. Bulunan bir q asalının kanalı kapıya k = q²'de katılır, sayacı orada r = 0'dan başlar ve sonra sayıyla birlikte adım atar.
a = 8, d = sekizlik hane iken kanallar sabit bir N üstünde akar, sıfırdaki kanal N'nin çarpanıdır (Resolver).
Ölçüm ilk modda 1000'in altında 168 asal, ikinci modda 2^67 − 1'in 193 707 721 çarpanı 10 749 691. kanalda (1,87 sn).
Dişliler ve tek algılayıcı fikri Eratosthenes'e ve D. H. Lehmer'in zincirli (1926) ve ışıklı (1932) elek makinelerine uzanır. Buradaki biçim, makinenin kendi dişlilerini üretmesi ve Resolver ile tek birimi paylaşması, okunan kaynaklarda bulunmadı. Bilinen olabilir.

**T12. Nihai formül, kapalı ve kendi kendine yeten.** PROOF (T1 ve Bertrand ile) ve COUNT
Her tek asal p ≥ 3 için
sonraki(p) = p + 2 + 2 · Σ_(m=1)^(p−2) Π_(j=1)^(m) ( 1 − Π_(k=1)^(⌊(√(p+2j) − 1)/2⌋) ⌈ ((p + 2j) mod (2k + 1)) / (2k + 1) ⌉ ).
Dalga biçimiyle ⌈ |sin(π (p + 2j)/(2k + 1))| ⌉ (kesin sinüs ya da kalan yaya indirilmiş açı, olağan kayan nokta hemen bozulur, sin(3π) ≈ 3,7·10⁻¹⁶). Kalansız eşi ⌈ (p + 2j)/(2k + 1) − ⌊(p + 2j)/(2k + 1)⌋ ⌉, kesir kısmının tavanı (kesin aritmetik gerekir, kayan nokta 10¹⁷ civarında kesri kaybeder). Tavan terimi, tek çark 2k + 1 aday p + 2j'yi bölüyorsa 0, bölmüyorsa 1'dir. Önceki asallar gerekmez. 200 000'in altındaki 17 983 tek asalın hepsinde sınandı. Deneme bölmesi ve Willans türü kapalı formüller ailesindendir. T3 aynı iskelettir, çarklar zincirin kendi asallarıdır (10⁶ civarında üç kat az iş).

**T13. Mersenne kapısı, katlanmış sıfır ve eldesiz Pascal satırları.** PROOF (Euler, Lucas–Lehmer, binom) ve COUNT
Tek asal p için M_p = 2^p − 1, S_0 = 4 ve S_(i+1) = Fold(S_i² − 2) olsun. Fold(x) = (x ≫ p) + (x ∧ M_p), x ≤ M_p olana kadar tekrarlanır (S_i = 1 iken x = −1 için işaretsiz ödünç kuralı Fold(−1) = M_p − 1 uygulanır). Bölme yoktur ve Fold(x) ≡ x (mod M_p).
1. Deneme dişlileri. M_p'nin her asal böleni q = 2kp + 1 ve q ≡ ±1 (mod 8) biçimindedir. Böyle bir q, M_p'yi tam olarak 2^p ≡ 1 (mod q) iken böler. Deneme dişlileri √M_p'nin altında kalmalıdır, yoksa q = M_p'nin kendisi her Mersenne asalını reddeder (ölçüldü, şartsız p = 3, 5, 7, 13, 17, 19 yanlış). 2^p mod q'yu doğrudan hesaplamak, q − 1'in çarpanlarını isteyen ord_q(2)'yi bulmaktan ucuzdur.
2. Katlanmış sıfır (kesin olarak M_p). x > 0 iken Fold(x) > 0 olduğundan, S_i ≥ 2 için S_i² − 2 > 0 ve S_i = 1 için x = −1 ↦ M_p − 1 > 0 kalır; durum her adımda kesin olarak [1, M_p] aralığındadır. Bu aralıkta M_p'ye bölünen tek sayı M_p'nin kendisi (bütün bitleri 1 olan 11…1 sözcüğü) olduğundan katlama hiçbir zaman 0'da durmaz ve sıfır sınaması tek eşitliğe iner:
M(p) = Π_(q = 2kp + 1, q ≡ ±1 (mod 8), q ≤ √M_p) [ 2^p mod q ≠ 1 ] · [ Fold(S_(p−2)) = M_p ].
3'ten 640'a bütün asal p'lerde bilinen Mersenne üsleriyle sınandı, yanlış yok. Deneme aşaması M_67'nin Cole çarpanını, 193 707 721'i, 0,007 sn'de buldu.
3. Eldesiz Pascal satırları. b = M_p tabanında (b + 1)^n = 2^(pn)'in haneleri tam olarak n ≤ N(p) = max { n : C(n, ⌊n/2⌋) < 2^p − 1 } iken C(n, 0), C(n, 1), …, C(n, n)'dir. Her p ≥ 7 için N(p) ≥ p + 2 kanıtı: p = 7 için C(9, 4) = 126 < 127; Pascal özdeşliği C(n+1, k) = C(n, k) + C(n, k−1) gereği orta katsayı en çok iki katına çıkarken taban 2^(p+1) − 1 = 2(2^p − 1) + 1 > 2(2^p − 1) olur, dolayısıyla tümevarımla C(p+3, ⌊(p+3)/2⌋) ≤ 2·C(p+2, ⌊(p+2)/2⌋) < 2^(p+1) − 1 sağlanır (sınır p = 6'da C(8, 4) = 70 ≥ 63 ile bozulur; N(3) = 4, N(5) = 6). Sayım: 7 ≤ p ≤ 20 000 aralığındaki her asal p için (2 259 asal) N(p) − p − ½·log₂(πp/2) −1,0 ile 0,271 arasında kalır (en büyük değeri 2 − ½·log₂(7π/2) ≈ 0,2706'yı tek aykırı nokta olan p = 7'de alır; 7 < p ≤ 20 000 için (−1,0; 0,006) içinde kalır, tepe değeri p = 647'de +0,00544); haneler p ≤ 61 için doğrudan denetlendi. Satırı orta katsayısından büyük bir tabanda eldesiz okumak Islam, Islam, Hossan ve Kibria'da var ([Heliyon 8 (2022), e11651](https://doi.org/10.1016/j.heliyon.2022.e11651)). Onlar satırı sabitleyip tabanı büyütür, burada taban M_p'de sabittir.

**T14. Paketlenmiş geri Lucas–Lehmer kapısı ve sondan bir önceki bit-kaydırma mührü.** PROOF ve COUNT
Tek asal p için P_0(x) = x ve P_k(x) = P_(k−1)(x² − 2) (mod M_p) olsun. Her m için P_k(S_m) ≡ S_(m+k) (mod M_p) (S ↦ S² − 2 adımının k kez bileşkesi), yani [P_k(S_(p−2−k)) ≡ 0 (mod M_p)] kapısı tam olarak Lucas–Lehmer testidir. M_p asalken ve k ≤ p − 2 için P_k'nin mod M_p kökleri 0'ın bütün 2^k geri öncülleridir ve 2^k dereceli tek bir polinomda toplanır (ölçülen dereceler 2, 4, 8, 16, 32, 64; 13 ≤ p ≤ 31, k = 1 … 5 için sınandı). P_k'yi bir noktada hesaplamak ileri gitmekle aynı k kare alma ister, P_k'yi açmak 2^k ister. Paket bir yazım biçimidir, hızlandırma değildir.
k = 1 için kapı S_(p−3)² ≡ 2 (mod M_p)'dir. 2^(p+1) ≡ 2 (mod M_p) olduğundan M_p asalken 2'nin iki karekökü ±2^((p+1)/2)'dir, M_p bileşikken S_(p−2) ≢ 0 (mod M_p)'dir. Bu yüzden:
M_p asaldır ⇔ S_(p−3) ≡ ±2^((p+1)/2) (mod M_p).
3'ten 640'a bütün asal p'lerde sınandı, yanlış yok. İşaretler ölçüldü: p = 3, 5, 13, 31, 61, 127 için +, p = 7, 17, 19, 89, 107, 521, 607 için −. Hangi işaretin çıktığı, sondan bir önceki Lucas–Lehmer terimi üstüne bilinen ve çalışılmış bir sorudur, adı Lehmer simgesi (OEIS A123271). Bir Mersenne asalı üstünde x ↦ x² − 2 altında 0'ın geri öncüllerinin ağacı, Vasiga ve Shallit'in Teorem 17'sidir (On the iteration of certain quadratic maps over GF(p), Discrete Mathematics, 2004). Burada yazılan, aynı ağacın tek polinom hâli ve ondan okunan mühürdür.

**T15. Ardışık Mersenne asal üsleri, evren çapası sıçraması.** PROOF (evren eleği, T13, T14) ve COUNT
q_1 < q_2 < … asallar, W_v = Π_(i=1)^v q_i evren modülü, G_v = {q_i : i > v} dişliler (evrende olmayan asallar) ve ΔW_v(p), p'den başlayarak W_v ile aralarında asal tam sayılara giden sıralı δ > 0 uzaklıkları olsun. Bilinen bir asal üs p ≥ q_(v+1) ve başlangıç fazları r_(q,0) = p mod q ile, deneme sınırı B < 2^c − 1 (örneğin B = min(B_maks, ⌊√(2^c − 1)⌋)) altında:
p_M,sonraki = min { c = p + δ | δ ∈ ΔW_v(p), δ > 0, Π_(q ∈ G_v, q ≤ ⌊√c⌋) [ (r_(q,0) + δ) mod q ≠ 0 ] · Π_(j ≥ 0, k ∈ {4j, 4j + (−c mod 4)}, k ≥ 1, 2kc + 1 ≤ B) [ 2^c mod (2kc + 1) ≠ 1 ] · [ S_(c−3) ≡ ±2^((c+1)/2) (mod 2^c − 1) ] = 1 }.
Evren q_1, …, q_v'nin katlarını, dişli çarpımı q_(v+1), …, ⌊√c⌋'nin katlarını atar; ikisi birlikte tam olarak asal c üslerini geçirir.
Adım ayrıntıları ve kanıt.
1. Aritmetik k-ilerlemesi (bellek–hesap takası). k ∈ {4j, 4j + (−c mod 4)} üretimi tek c için tam olarak q ≡ ±1 (mod 8) kuralını verir (tek c < 3000 için sınandı). Bit maskesi veya dallanma olmadan aday k'ların yarısını eler; ancak küçük asallarla ön-elemeden geçmeyen bileşik q = 2kc + 1 adayları sonucu bozmadan fazladan modüler üs alma (modpow) çalıştırır.
2. İki katlama ve işaretsiz ödünç. Lucas–Lehmer adımı S_(i+1) = Fold⁽²⁾(S_i² − 2) biçimindedir; sıfır 2^c − 1 olarak tutulur ve S_i = 1 iken x = −1 için Fold(−1) = M_c − 1 ödünç kuralı uygulanır. 1 ≤ S_i ≤ M_c iken S_i = 1 durumunda M_c − 1 ≤ M_c elde edilir; 2 ≤ S_i ≤ M_c durumunda ise S_i² − 2 < 2^(2c) olduğundan ilk katlama en çok 2^(c+1) − 2, ikincisi en çok M_c olur (kanıtlı, ayrıca 7'den 640'a her asal c için ölçüldü).
3. Ara biçimlerin geçmişi. Önceki taslaklardaki q ≤ √(2^c − 1) sınırı büyük c için ~2^(c/2)/c aday gerektirdiğinden çalıştırılamaz; sabit B = 10⁶ sınırı ise q = 2^c − 1 sayısının kendisi denemeye girdiği için c ∈ {13, 17, 19} asallarını eler (ölçüldü).
Sayım ve darboğaz. Her bilinen üsten bir sonrakine varır: 7 → 13 → 17 → 19 → 31 → 61 → 89 → 107 → 127 → 521 → 607 (W_3 = 30 evreni, p ≥ 7) ve 17 → 19 → … → 607 (W_6 = 30 030 evreni, p ≥ 17). Sıralı bir aramadır, GIMPS'in klasik düzenidir (üs eleği, deneme çarpanı, Lucas–Lehmer), kestirme değildir. GIMPS bugün deneme çarpanından sonra P−1 de koşar ve Lucas–Lehmer yerine PRP ile sınar. Ölçülen darboğaz (Python büyük tamsayı, c = 1 257 787): bir adım karede 50,5 ms, iki katlamada 0,063 ms, düz mod işleminde 1314 ms sürer. Katlama bölmeyi kaldırdıktan sonra zamanın %99,8'inden fazlası karededir; büyük üslerde hızlanmak için alt-kuadratik kare alma (FFT, IBDWT) gerekir, daha iyi bir evren ya da indirgeme değil. T13.3'ün eldesiz Pascal satırları 2^c − 1 tabanının bir özelliğidir ve bu aramanın içinde kullanılmaz.

**T16. Mersenne üs kapısı, kapalı sayaç biçimi.** PROOF (Euler'in bölen biçimi, Fermat) ve COUNT
Tek asal p için, 11_(2kp) = 2kp + 1 olmak üzere
Φ_11(p) = Π_(k=1)^((2^p − 2)/(2p) − 1) ⌈ ((2^p − 1) mod 11_(2kp)) / 11_(2kp) ⌉.
Φ_11(p) = 1 tam olarak 2^p − 1 asalken olur. Tavan terimi, 2kp + 1 dişlisi 2^p − 1'i bölüyorsa 0, bölmüyorsa 1'dir.
Kanıt. p asalken 2^p − 1'in her asal böleni ≡ 1 (mod 2p)'dir (T13.1), dolayısıyla her böleni de öyledir ve çarpım 1 < 2kp + 1 < 2^p − 1 olan bütün adayları tarar. Üst sınır tam sayıdır, çünkü 2p, 2^p − 2'yi böler (Fermat). Sınır bir eksik durmalıdır: k = (2^p − 2)/(2p) iken dişli 2^p − 1'in kendisidir ve çarpım her asal p için 0 olurdu. Sınır, değer değişmeden ⌊(⌊√(2^p − 1)⌋ − 1)/(2p)⌋'ye indirilebilir.
2^p − 1 hiç kurulmaz. Her terim için T11'in tek bir kanalı yeter: r ← 2r (mod 2kp + 1), r = 1'den başlayarak p adım, yalnız toplama ve geri alma ile. Dişli tam olarak kanal r = 1'de bittiğinde sıfırdadır. Formül p'nin dişlileri üstünde bir sayaçtır, çarpanlara ayırma yöntemi değildir.
p üstünde bir kapıdır, hızlı bir sınama değildir. Asal bir p yine de bileşik bir 2^p − 1 verebilir (p = 11, k = 1'de 23 dişlisi) ve terim sayısı 2^p/(2p) gibi büyür. T12'nin Mersenne karşılığıdır, deneme bölmesi ve Willans türü kapalı formüller ailesindendir; T14'ün mührü aynı soruyu p adımda yanıtlar.
3'ten 31'e her asal p için tam sınırla, 3'ten 61'e her asal p için kök sınırıyla bilinen Mersenne üslerine karşı sınandı, yanlış yok.

**T17. 1-3-7 yazımında ikiye katlayan dişli.** PROOF (Euler, 2'nin karesel karakteri) ve COUNT
Yazım. p > 3 asal için 2^p − 1 sekizlikte bir baş hane h ve ardından m tane 7'dir, h[7]^m diye yazılır. Sayı olarak (h + 1)·8^m − 1'dir. p = 3m + 1 ise h = 1, p = 3m + 2 ise h = 3. p tek olduğu için h = 1 tam olarak m çiftken, h = 3 tam olarak m tekken olur. Yani p = 3m + 1 + (m mod 2), m tek başına p'yi taşır.
İfade. p > 3 asal ve ikiye katlayan dişli q = 11_(2p) = 2p + 1 asal olsun.
1. p ≡ 2 (mod 3), yani 2^p − 1 = 3[7]^m, m tek, ve 2^q − 1 = 3[7]^(m′), m′ = 11_(2m) = 2m + 1. Dişli p'yi ve 7'lerin sayısını aynı biçimde büyütür, p → 11_(2p), m → 11_(2m), baş hane 3 kalır.
2. p ≡ 3 (mod 4) ise q, 2^p − 1'i böler ve 2^p − 1 bileşiktir (dişli k = 1'de sıfırdadır).
3. p ≡ 1 (mod 4) ise 2^p ≡ −1 (mod q) ve q, 2^p − 1'i bölmez.
Kanıt. 1. p ≡ 1 (mod 3) olsaydı 3, 2p + 1'i bölerdi, bu yüzden p ≡ 2 (mod 3). O zaman q = 2p + 1 = 6m + 5 = 3(2m + 1) + 2. 2. ve 3. 2^p = 2^((q−1)/2) ≡ (2/q) (mod q). p ≡ 3 (mod 4) iken q ≡ 7 (mod 8) ve (2/q) = 1. p ≡ 1 (mod 4) iken q ≡ 3 (mod 8) ve (2/q) = −1.
Zincirler. Dişli tekrarlanınca p_i = 2^i (p_0 + 1) − 1 ve m_i = 2^i (m_0 + 1) − 1 olur, ikilikte her adım sağa bir 1 ekler (11 = 1011, 23 = 10111, 47 = 101111). İlkinden sonraki her üye ≡ 3 (mod 4)'tür, bu yüzden sonuncusu dışındaki her üyenin dişlisi, yani bir sonraki üye, sıfırdadır. Zincirin başı ancak p_0 ≡ 3 (mod 4) ise yakalanır. Örnek 89 → 179 → 359 → 719 → 1439 → 2879, m = 29, 59, 119, 239, 479, 959. 89 ≡ 1 (mod 4) yakalanmaz ve 2^89 − 1 bir Mersenne asalıdır, 179, 359, 719 ve 1439 bir sonraki üye tarafından yakalanır. Aralık da ikiye katlanır, 419, 431, 443 (aralık 12) 839, 863, 887'ye (aralık 24) gider.
2p + 1'i asal olan p < 200 000'deki 2 056 asalın hepsinde sınandı. Her durumda baş hane 3 ve m → 2m + 1, q | 2^p − 1 tam olarak p ≡ 3 (mod 4) iken ve 2^p ≡ −1 (mod q) tam olarak p ≡ 1 (mod 4) iken, aykırı yok. 2. madde Euler'in klasik kuralıdır. Aynı 11 kuralının hem p'yi hem m'yi yürüttüğü 1-3-7 yazımı okunan kaynaklarda bulunmadı. Bilinen olabilir.

---

## II. Kanıtlı

**T2. Zincir kendini besler.** PROOF (Bertrand kullanılır, CLASSICAL)
y_n'den sonraki aday 2y_n'nin altındadır, bu yüzden gereken her dişliyi (G ≤ √k ≤ y_n) zincir zaten bulmuştur. Dışarıdan asallık bilgisi kullanılmaz.

**T3. Sonraki asal, dişli biçimi.** PROOF
Tek asal p için, Gate(k) = 1 (k'da bir dişli sıfırda, k bir kopya) ve kapı açıkken 0 olmak üzere
sonraki(p) = p + 2 + 2 · Σ_(m=1)^(p − 2) Π_(j=1)^(m) Gate(p + 2j).
Çarpım p'den sonraki kopyalar boyunca 1 kalır, sonraki asalda 0 olur. Toplam aradaki tek kopyaları sayar. 10⁶'nın altındaki her tek asal için sınandı.
Sayfa 05'in yazımıyla, A "+" A bir sonrakini veren çiftleme olmak üzere p + 2 = 11_p "+" 11_p, yani sonraki(p) = (11_p "+" 11_p) + 2 · (kapalı kapılar). Sayfa 05'te 11_19 + 11_19 = 11_20 = 21, 21'de kapı 3 ile kapalı, + 2 = 23.
Aynısı durum biçiminde (plato):
z_(n+1) = 1 + Σ_(m=1)^(x_n − 1) Π_(j=1)^(m) Gate(x_n + 2j + 1),  x_(n+1) = x_n + 2 z_(n+1),  y_(n+1) = 11_(x_(n+1)).
z_(n+1), ardışık iki asal arasındaki boşluğun yarısıdır.

**T3b. Sonraki asal, çekirdek biçimi.** PROOF (tez, Teorem 25. Klasik karşılığı Wilson)
χ(n) = 1 eğer n, çekirdek{n − 1, 0}'ı bölmüyorsa, yoksa 0. çekirdek{n, 0} = Π_(k=1)^(n) C(k, ⌊k/2⌋).
sonraki(x) = x + 1 + Σ_(j=x+1)^(2x − 1) Π_(n=x+1)^(j) (1 − χ(n))   (x ≥ 4).
Asal kendinden önceki çekirdekte yoktur ve kendi satırında tam 1 ile girer. T3 aynı biçimdedir. χ'nin (çok büyük bir çarpımın bölünmesi) yerine kapıyı (yalnız toplayan halka sayaçları) koyar ve yalnız tek sayılar üstünde adım atar, yani terim sayısı yarıdır.

**T8. Tek sayılarda bölme yalnız asallarda var.** PROOF
Tek n ≥ 3 için 11_u ve 11_v'nin ikisinin de asal olduğu bir n = u + v (u ≥ v ≥ 1) bölmesi ancak ve ancak n asalsa vardır. O zaman tektir, u = n − 1, v = 1.
Kanıt. (u + 1) + (v + 1) = n + 2 tektir, bu yüzden iki asaldan biri 2'dir, yani v = 1 ve u + 1 = n.
Bu hızlı bir sınama değildir, çünkü "11_u asal mı" sorusu yine içindedir.

---

## III. Tek satırlık aritmetikle kanıtlı

**T5. Eşik kuralı.** PROOF (elementary)
11_u + 11_v − 1 = 11_(u+v). Her parça kendi +1'ini getirir, toplamın tek eşiği vardır.
Örnek 5·1 + 5·2 → 7·2 (4 + 9 = 13). Örnek 2·2 + 7·2 → 17 (3 + 13 = 16).

**T6. Kapı ortak dişlileri atar.** PROOF (elementary)
g ≥ 2 hem A'yı hem B'yi bölüyorsa A + B − 1'i bölmez, çünkü A + B − 1 ≡ −1 (mod g).

**T10. a tabanında bloklar.** PROOF (elementary)
11a² + a = [11] 1 0 _a (Horner, üsler 2 1 0, köşeli parantez tek basamak).
a + a/(a² + a) = 111_a / 11_a.

---

## IV. Bilinen sonuçlar, bu dilde

**T1. Dişli kapı.** CLASSICAL (deneme bölmesi, Eratosthenes)
Dişliler G² ≤ k olan bütün asallar olsun. Tek k ≥ 3 için kapı (hiçbir dişli sıfırda değil) tam olarak k asalken açıktır. Zincirin bu dişlilerin hepsine her zaman sahip olduğunu T2 gösterir.

**T4. Doğrudan sıra.** CLASSICAL (Willans ailesi, kapı Wilson yerine dişlilerden)
y_n = 1 + Σ_(k ≥ 1) 1( Σ_(i=2)^(k) (1 − Gate(i)) < n ).

**T7. Kapının asal şansı.** CLASSICAL (sezgisel) ve COUNT
A ile B'nin ortak asalları p ise A + B − 1'in asal olma şansı, aynı büyüklükteki sıradan bir sayınınkinin Π p/(p − 1) katıdır.
Ölçüm 10⁶'nın altında, ikisi de katın katı olan 200 000 rastgele A, B çiftiyle, 1/ln(A + B − 1)'e göre yapıldı. Ölçülen 1,99 (kat 2), 3,00 (kat 6), 3,75 (kat 30), 4,37 (kat 210). Beklenen 2, 3, 3,75, 4,375.

---

![a·b düzlemi ve kapı A + B − 1](https://raw.githubusercontent.com/JamesAugustus/prime-numbers/main/manuscripts/gate_plane.png)

El yazması sayfalar ve programlar [prime-numbers/manuscripts](https://github.com/JamesAugustus/prime-numbers/tree/main/manuscripts) içinde.
