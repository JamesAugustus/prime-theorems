// kanal.c (30 Kasım 2026).
// Tek bir CTCPU kanalı: r ← a·r + d (mod q), bölme yok, yalnız toplama ve geri alma (çıkarma). Sıfırda mı? → NOR kapısı.
//   sayaç modu    a = 1, d = 2      zemin +2 ile akar, kanal = dişli (halka sayacı), kapı açık = asal
//   Resolver modu a = 8, d = hane   sabit bir N'nin sekizlik haneleri akar, kanal sonunda N mod q, sıfır = çarpan
// Aynı kanal, aynı kapı, yalnız giriş farklı.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;
static inline u64 kanal(u64 r, unsigned a, unsigned d, u64 q) {          // a ≤ 8, d < 8 ya da 2; sonuç < q
    u64 t = 0; for (unsigned i = 0; i < a; i++) { t += r; if (t >= q) t -= q; }   // a·r, her adımda geri alma
    t += d; while (t >= q) t -= q; return t; }
int main(int argc, char **argv) {
    struct timespec t0, t1;
    // 1) sayaç modu: 3'ten 1000'e tek sayılar, kanallar zincirin kendi asalları (karesinde devreye)
    u64 G[200], R[200]; int nG = 0, say = 1; printf("sayaç modu, 1000'e kadar asallar: 2");
    for (u64 k = 3; k < 1000; k += 2) {
        int kapali = 0;
        for (int i = 0; i < nG; i++) { if (G[i] * G[i] > k) break; R[i] = kanal(R[i], 1, 2, G[i]); if (R[i] == 0) kapali = 1; }
        // karesine yeni gelen dişli: sayaç orada 0'dan başlar
        for (int i = 0; i < nG; i++) if (G[i] * G[i] == k) { R[i] = 0; kapali = 1; }
        if (!kapali) { G[nG] = k; R[nG] = 0; nG++; say++; if (say <= 12) printf(" %llu", (unsigned long long)k); }
    }
    printf(" …  toplam %d (doğrusu 168)\n", say);
    // 2) Resolver modu: N = 2^67 − 1 (Cole), sekizlik haneleri bütün tek asal kanallara akar
    const char *N8 = "17777777777777777777777"; // 2^67 − 1 sekizlik: 1 ve 22 tane 7
    u64 L = argc > 1 ? strtoull(argv[1], 0, 10) : 200000000ULL;
    uint8_t *e = calloc(L + 1, 1); clock_gettime(CLOCK_MONOTONIC, &t0); long kanalsay = 0;
    for (u64 i = 3; i * i <= L; i += 2) if (!e[i]) for (u64 j = i * i; j <= L; j += 2 * i) e[j] = 1;
    for (u64 q = 3; q <= L; q += 2) if (!e[q]) { kanalsay++; u64 r = 0; for (const char *c = N8; *c; c++) r = kanal(r, 8, (unsigned)(*c - '0'), q);
        if (r == 0) { clock_gettime(CLOCK_MONOTONIC, &t1); printf("Resolver modu, 2^67 − 1: kanal %llu sıfırda → çarpan %llu  (%ld kanal, %.3f sn)\n",
            (unsigned long long)q, (unsigned long long)q, kanalsay, (t1.tv_sec - t0.tv_sec) + (t1.tv_nsec - t0.tv_nsec) / 1e9); return 0; } }
    printf("çarpan bulunamadı\n"); return 0;
}
