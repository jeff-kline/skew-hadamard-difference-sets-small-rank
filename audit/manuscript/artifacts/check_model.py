"""Check Prop 2.1(d),(e) as an identity: choose signs eps on cyclic subgroups of the
character group compatibly with (b), define fhat = eps p^alpha g, invert, compare with
the kappa formula. Also checks Lemma 4.1's character claim."""
import itertools, random, sys
import numpy as np

def leg(u, p):
    u %= p
    if u == 0:
        return 0
    return 1 if pow(u, (p - 1) // 2, p) == 1 else -1

def run(p, a):
    random.seed(1)
    r = len(a)
    s = max(a)
    v = 1
    for ai in a:
        v *= p ** ai
    m = sum(a)
    assert m % 2 == 1
    alpha = (m - 1) // 2
    zeta = np.exp(2j * np.pi / p ** s)
    G = list(itertools.product(*[range(p ** ai) for ai in a]))
    # characters chi_c(x) = zeta^{sum c_i x_i p^{s-a_i}}, c_i mod p^{a_i}
    chars = G
    def phase(c, x):
        return sum(ci * xi * p ** (s - ai) for ci, xi, ai in zip(c, x, a)) % (p ** s)
    def order(c):
        o = 1
        for ci, ai in zip(c, a):
            k = p ** ai
            from math import gcd
            oi = k // gcd(ci, k)
            o = max(o, oi)
        return o
    g = sum(leg(t, p) * np.exp(2j * np.pi * t / p) for t in range(p))
    assert abs(g * g + p) < 1e-9
    eps = {}
    for c in chars:
        if all(ci == 0 for ci in c) or c in eps:
            continue
        e = random.choice([1, -1])
        o = order(c)
        for u in range(1, o):
            if u % p == 0:
                continue
            cu = tuple((u * ci) % (p ** ai) for ci, ai in zip(c, a))
            eps[cu] = leg(u, p) * e
    # f via inversion
    maxerr = 0.0
    for x in G:
        tot = 0
        for c in chars:
            if all(ci == 0 for ci in c):
                continue
            tot += eps[c] * p ** alpha * g * zeta ** (-phase(c, x))
        f = tot / v
        # formula: p^alpha f = sum_C p^{j-1} kappa_C
        seen = set()
        rhs = 0
        for c in chars:
            if all(ci == 0 for ci in c) or c in seen:
                continue
            o = order(c)
            gens = []
            for u in range(1, o):
                if u % p:
                    gens.append(tuple((u * ci) % (p ** ai) for ci, ai in zip(c, a)))
            seen.update(gens)
            ph = phase(c, x)  # chi(x) = zeta^ph
            # chi(x) in mu_p iff ph divisible by p^{s-1}
            if ph % (p ** (s - 1)) == 0:
                b = ph // p ** (s - 1)
                j = {p ** k: k for k in range(1, s + 1)}[o]
                rhs += p ** (j - 1) * eps[c] * leg(b, p)
        maxerr = max(maxerr, abs(p ** alpha * f - rhs))
        if abs(f.imag) > 1e-8:
            maxerr = max(maxerr, abs(f.imag))
    print(f"p={p} type={a}: max |p^a f - formula| = {maxerr:.2e}")

def lemmaA_chars(p, a, r):
    # G = C_{p^a} x C_p^r; check chi(x) not in mu_p for x1 unit, ord chi >= p^2
    typ = (a,) + (1,) * r
    s = a
    bad = 0
    for c in itertools.product(*[range(p ** ai) for ai in typ]):
        from math import gcd
        o = max(p ** ai // gcd(ci, p ** ai) for ci, ai in zip(c, typ))
        if o < p * p:
            continue
        for x in itertools.product(*[range(p ** ai) for ai in typ]):
            if x[0] % p == 0:
                continue
            ph = sum(ci * xi * p ** (s - ai) for ci, xi, ai in zip(c, x, typ)) % p ** s
            if ph % p ** (s - 1) == 0:
                bad += 1
    print(f"Lemma 4.1 char claim p={p} a={a} r={r}: violations={bad}")

if __name__ == "__main__":
    run(3, (2, 1))
    run(3, (2, 2, 1))
    run(7, (2, 1))
    run(3, (3, 1, 1))
    lemmaA_chars(3, 2, 1)
    lemmaA_chars(3, 3, 2)
    lemmaA_chars(7, 2, 1)
