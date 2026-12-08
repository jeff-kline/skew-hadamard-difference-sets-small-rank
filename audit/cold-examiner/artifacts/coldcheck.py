"""Independent cold-examiner checks (written from scratch; imports nothing from the campaign).

(a) sign model  s f = S_p + p S_{p^2}  vs FFT inverse DFT, random epsilon, three groups
(b) T1 Lemma C(p) step 2: P_K = h + T_K exactly, #C = p^3, T_K = 0 off H   (C9^3 x C3)
(c) T2 Step 1.2-1.3 and Step 4 on C9^2 x C3^3
(d) Lemma L lattice facts for p = 3 mod 4, p <= 43
(e) counting identities of T1 Lemma E, T2 Steps 1,5,6,7, Lemma A for p = 3 mod 4 < 10^4
"""
import itertools, math, random, sys
import numpy as np

random.seed(12345)


def leg_table(p):
    t = [0] * p
    for a in range(1, p):
        t[(a * a) % p] = 1
    return [0] + [1 if t[a] else -1 for a in range(1, p)]


def order_of(a, n):
    o = 1
    for ai, ni in zip(a, n):
        o = max(o, ni // math.gcd(ai, ni))
    return o


def cyclic_subgroups(n, p):
    """canonical generator -> order, for all nontrivial cyclic subgroups of Z/n1 x ... (dual group)."""
    seen = set()
    subs = []
    for a in itertools.product(*[range(ni) for ni in n]):
        if not any(a) or a in seen:
            continue
        o = order_of(a, n)
        gens = []
        for u in range(1, o):
            if u % p:
                gens.append(tuple((u * ai) % ni for ai, ni in zip(a, n)))
        for g in gens:
            seen.add(g)
        subs.append((min(gens), o))
    return subs


def exps(a, n, p, X):
    """exponent E with chi_a(x) = zeta_{p^2}^E, for all x (X = list of coordinate grids)."""
    E = np.zeros(X[0].shape, dtype=np.int64)
    for ai, ni, Xi in zip(a, n, X):
        E += ai * Xi * (p * p // ni)
    return E % (p * p)


def build(n, p, eps_of):
    v = int(np.prod(n))
    m = round(math.log(v, p))
    assert p ** m == v and m % 2 == 1
    s = p ** ((m - 1) // 2)
    L = leg_table(p)
    g = sum(L[a] * np.exp(2j * np.pi * a / p) for a in range(1, p))
    assert abs(g * g + p) < 1e-9
    gamma = s * g
    subs = cyclic_subgroups(n, p)
    F = np.zeros(n, dtype=complex)
    for (aC, o) in subs:
        e = eps_of[aC]
        for u in range(1, o):
            if u % p:
                a = tuple((u * ai) % ni for ai, ni in zip(aC, n))
                F[a] = e * L[u % p] * gamma
    f = np.fft.fftn(F) / v
    X = np.meshgrid(*[np.arange(ni) for ni in n], indexing="ij")
    Sp = np.zeros(n)
    Sp2 = np.zeros(n)
    lam = {}
    for (aC, o) in subs:
        E = exps(aC, n, p, X)
        mask = (E % p == 0)
        lv = np.where(mask, np.array(L)[(E // p) % p], 0)
        lam[aC] = lv
        if o == p:
            Sp += eps_of[aC] * lv
        else:
            Sp2 += eps_of[aC] * lv
    return dict(n=n, p=p, s=s, f=f, Sp=Sp, Sp2=Sp2, subs=subs, lam=lam, X=X, L=L)


def check_model(n, p):
    subs = cyclic_subgroups(n, p)
    eps_of = {aC: random.choice((-1, 1)) for (aC, o) in subs}
    B = build(n, p, eps_of)
    err_imag = np.max(np.abs(B["f"].imag))
    lhs = B["s"] * B["f"].real
    rhs = B["Sp"] + p * B["Sp2"]
    err = np.max(np.abs(lhs - rhs))
    print(f"(a) model {n}: #cyclic subgroups={len(subs)}  max|Im f|={err_imag:.1e}  max|s f - (Sp+pSp2)|={err:.1e}")
    assert err < 1e-7 and err_imag < 1e-7
    return B, eps_of


def shift(arr, k):
    return np.roll(arr, shift=[-ki for ki in k], axis=tuple(range(len(k))))


def check_T1_projection(p):
    n = (p * p, p * p, p * p, p)
    B, eps_of = check_model(n, p)
    f = B["f"].real
    h = B["Sp"] / p
    L = B["L"]
    X = B["X"]
    ok = True
    for beta in itertools.product(range(p), repeat=3):
        if not any(beta):
            continue
        first = next(b for b in beta if b)
        if first != 1:
            continue  # projective representative
        # K = {(p c1, p c2, p c3, 0) : beta . c = 0}
        K = [c for c in itertools.product(range(p), repeat=3) if sum(b * ci for b, ci in zip(beta, c)) % p == 0]
        assert len(K) == p * p
        PK = np.zeros(n)
        for c in K:
            PK += shift(f, (p * c[0], p * c[1], p * c[2], 0))
        # order-p^2 C trivial on K: chi_C(p c) = zeta_{p^2}^{sum a_i p c_i * (p^2/n_i)}
        TK = np.zeros(n)
        cnt = 0
        for (aC, o) in B["subs"]:
            if o != p * p:
                continue
            triv = all(sum(aC[i] * p * c[i] for i in range(3)) % (p * p) == 0 for c in K)
            if triv:
                cnt += 1
                TK += eps_of[aC] * B["lam"][aC]
        Hmask = ((beta[0] * X[0] + beta[1] * X[1] + beta[2] * X[2]) % p == 0)
        e1 = np.max(np.abs(PK - (h + TK)))
        e2 = np.max(np.abs(TK[~Hmask]))
        if not (cnt == p ** 3 and e1 < 1e-7 and e2 < 1e-12):
            ok = False
            print("   FAIL", beta, cnt, e1, e2)
    print(f"(b) T1 projection P_K = h + T_K, #C = p^3, T_K = 0 off H, all K, p={p}: {'PASS' if ok else 'FAIL'}")
    return ok


def check_T2_step1(p):
    n = (p * p, p * p, p, p, p)
    B, eps_of = check_model(n, p)
    f = B["f"].real
    X = B["X"]
    ok = True
    nplanes = 0
    for beta in itertools.product(range(p), repeat=3):  # plane Q = beta-perp inside L0 (coords 2,3,4)
        if not any(beta) or next(b for b in beta if b) != 1:
            continue
        nplanes += 1
        Q = [q for q in itertools.product(range(p), repeat=3) if sum(b * qi for b, qi in zip(beta, q)) % p == 0]
        pi = np.zeros(n)
        for q in Q:
            pi += shift(f, (0, 0) + q)
        # order-p characters a (entries: a0,a1 multiples of p mod p^2; a2..a4 mod p) trivial on Qtilde
        SQ = np.zeros(n)
        nterms = np.zeros(n, dtype=int)
        nQ = 0
        T = np.zeros(n)
        for (aC, o) in B["subs"]:
            trivQ = all((aC[2] * q[0] + aC[3] * q[1] + aC[4] * q[2]) % p == 0 for q in Q)
            if not trivQ:
                continue
            if o == p:
                nQ += 1
                SQ += eps_of[aC] * B["lam"][aC]
                nterms += (B["lam"][aC] != 0)
            else:
                T += eps_of[aC] * B["lam"][aC]
        e = np.max(np.abs(p * pi - (SQ + p * T)))
        # xbar in Q  <=>  x0 = x1 = 0 mod p and (x2,x3,x4) in Q
        inQ = (X[0] % p == 0) & (X[1] % p == 0) & ((beta[0] * X[2] + beta[1] * X[3] + beta[2] * X[4]) % p == 0)
        c1 = np.all(nterms[inQ] == 0) and np.all(nterms[~inQ] == p * p)
        # Step 4 bridge: sum_{q in Q} Sp(z+q) = p^2 SQ(z)
        br = np.zeros(n)
        for q in Q:
            br += shift(B["Sp"], (0, 0) + q)
        e4 = np.max(np.abs(br - p * p * SQ))
        if not (nQ == p * p + p + 1 and e < 1e-7 and c1 and e4 < 1e-9):
            ok = False
            print("   FAIL", beta, nQ, e, c1, e4)
    print(f"(c) T2 Step 1.1-1.3 + Step 4 on C{p*p}^2xC{p}^3, {nplanes} planes: {'PASS' if ok else 'FAIL'}")
    return ok


def check_lemmaL(p):
    d = (p - 1) // 2
    L = leg_table(p)
    pts = [(1, t) for t in range(p)] + [(0, 1)]   # reps of P(W); dual points b use same reps
    lam = np.array([[L[(b[0] * x[0] + b[1] * x[1]) % p] for x in pts] for b in pts], dtype=np.int64)
    gram_ok = np.array_equal(lam @ lam.T, p * np.eye(p + 1, dtype=np.int64))
    euler_ok = all((lam[i, j] - pow(b[0] * x[0] + b[1] * x[1], d, p)) % p == 0
                   for i, b in enumerate(pts) for j, x in enumerate(pts))
    # evaluation of the d+1 monomials x^i y^(d-i) at the p+1 points: rank mod p must be d+1
    Ev = [[pow(x[0], i, p) * pow(x[1], d - i, p) % p for i in range(d + 1)] for x in pts]
    rk = rank_mod_p(Ev, p)
    ok = gram_ok and euler_ok and rk == d + 1 and (p + 1) - (d + 1) == (p + 1) // 2
    return ok


def rank_mod_p(M, p):
    M = [row[:] for row in M]
    r = 0
    cols = len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                fct = M[i][c]
                M[i] = [(x - fct * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r


def is_square(n):
    return n >= 0 and math.isqrt(n) ** 2 == n


def arithmetic(P):
    bad = []
    for p in P:
        N4 = (p**4 - 1) // (p - 1)
        lines = (p * p + 1) * (p * p + p + 1)
        # T1 Lemma E
        if (p * p + p + 1) * p * N4 != lines * p * (p + 1):
            bad.append(("T1 mean", p))
        # h^2 from (p^2+p+1) p(p+1) = (p^2+p) h^2 + p N4
        num = (p * p + p + 1) * p * (p + 1) - p * N4
        if num % (p * p + p) or num // (p * p + p) != p or is_square(p):
            bad.append(("T1 h^2", p))
        # F3: sum over P^3 of h^2 = p N4 : sum_x Sp^2 = N4 (p^4-p^3); /(p-1) /p^2
        if N4 * (p**4 - p**3) != (p - 1) * p * p * p * N4:
            bad.append(("F3", p))
        # T2
        N5 = (p**5 - 1) // (p - 1)
        if (p * p + p + 1) * (p**3 - p * p) != (p**3 - 1) * p * p:
            bad.append(("T2 s1", p))
        lhsL0 = (p * p + p + 1) * p * (p - 1) * p**6
        if lhsL0 % p**3 or lhsL0 // p**3 != (p**3 - 1) * p**4:
            bad.append(("T2 s5", p))
        if N5 * (p**5 - p**4) != (p**5 - 1) * p**4:
            bad.append(("T2 s6a", p))
        if (p**5 - 1) * p**4 - (p**3 - 1) * p**4 != (p**5 - p**3) * p**4:
            bad.append(("T2 s6b", p))
        num7 = (p * p + p + 1) * p**4 - p**6
        if num7 % (p * p + p) or num7 // (p * p + p) != p**3 or is_square(p**3):
            bad.append(("T2 s7", p))
        # Lemma A, r = 5: lower bound (p-1)p^r s^2 vs total (p^{r+1}-1)p^r, s = p^3
        r = 5
        if not ((p - 1) * p**r * p**6 > (p**(r + 1) - 1) * p**r):
            bad.append(("LemA", p))
    return bad


def primes_3mod4(lim):
    out = []
    for q in range(3, lim):
        if q % 4 == 3 and all(q % r for r in range(2, math.isqrt(q) + 1)):
            out.append(q)
    return out


if __name__ == "__main__":
    check_model((49, 7), 7)
    check_model((9, 3), 3)
    okb = check_T1_projection(3)
    okc = check_T2_step1(3)
    PL = primes_3mod4(44)
    okL = all(check_lemmaL(p) for p in PL)
    print(f"(d) Lemma L lattice facts (Gram = pI, Euler, eval rank d+1) for p in {PL}: {'PASS' if okL else 'FAIL'}")
    P = primes_3mod4(10000)
    bad = arithmetic(P)
    print(f"(e) counting identities for {len(P)} primes p = 3 mod 4 < 10^4: {'PASS' if not bad else bad[:5]}")
