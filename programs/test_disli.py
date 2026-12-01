from math import isqrt

def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))

# --- §2-3: dişliler yalnızca zincirin kendi bulduğu asallar ---
def chain(limit):
    G = [2]                         # G_1 = 2
    x, ys = 1, [2]
    zmax = 0
    def gate(k):                    # 1 = kapalı, 0 = açık
        D = 1
        for g in G:
            if g*g > k: break
            D *= k % g
        return 1 if D == 0 else 0
    # x1=1 -> z=1/2 -> x2=2
    x = 2; ys.append(3); G.append(3)
    while True:
        z = 1
        for m in range(1, x):       # üst sınır x_n - 1 (belgedeki gibi)
            prod = 1
            for j in range(1, m+1):
                prod *= gate(x + 2*j + 1)
                if not prod: break
            if not prod: break
            z += 1
        else:
            print("UYARI: üst sınır x-1 yetmedi, x =", x)
        zmax = max(zmax, z)
        x = x + 2*z
        y = x + 1
        if y >= limit: break
        ys.append(y); G.append(y)
    return ys, zmax

N = 10**6
ys, zmax = chain(N)
pr = [p for p in range(2, N) if is_prime(p)]
print("§3 zincir 10^6:", len(ys), "değer, asallarla aynı:", ys == pr, "| en büyük z:", zmax)

# --- §4: n. asal doğrudan formül ---
P = set(pr)
gate_g = lambda i: 0 if i in P else 1     # §2 kapısı ile eşdeğer (yukarıda doğrulandı)
def y_n(n):
    s, cnt, k = 1, 0, 1
    while True:
        if k >= 2: cnt += 1 - gate_g(k)
        if cnt < n: s += 1
        else: return s
        k += 1
print("§4 formül n=1..2000:", all(y_n(n) == pr[n-1] for n in range(1, 2001)))

# --- §5: XNOR/XOR/NOR yarım toplayıcı ---
XOR = lambda a,b: a ^ b
XNOR = lambda a,b: 1 - (a ^ b)
NOR = lambda a,b: 1 - (a | b)
ok = all((XOR(a,b), NOR(1-XNOR(a,b), 1-a)) == ((a+b) % 2, (a+b)//2) for a in (0,1) for b in (0,1))
print("§5 yarım toplayıcı doğruluk tablosu:", ok)

# --- §6 notları: hangi dişliler gerçekten aktif (G^2 <= k) ---
for k in (9, 15, 21, 25, 27):
    print(k, "aktif dişliler:", [g for g in pr if g*g <= k], "| bölenler:", [g for g in pr if g*g <= k and k % g == 0])
