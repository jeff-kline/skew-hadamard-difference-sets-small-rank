"""Independent check of Proposition 5.10 (T)/(P), Theorem 4 (a)-(c), Corollary 2,
and a moment-level isotropy test of the Prop 5.10 argument.

Usage: prop_check.py combinatorics
       prop_check.py moments p type1 type2 ...   (types as 4,4,4,1,1,1)
"""
import sys
import itertools
import numpy as np


def t(u, lst):
    s = sorted(lst, reverse=True)
    return sum(s[:u])


def prop_data(a, alpha, I):
    r = len(a)
    aI = [a[i] for i in I]
    U = []
    for c in range(0, r):
        adm = [u for u in range(c + 1) if t(u, a) + t(c - u, aI) <= alpha - 1]
        if not adm:
            break
        U.append(max(adm))
    h = len(U) - 1
    c0 = max(c for c in range(h + 1) if U[c] == c)
    return U, h, c0


def prop_holds_for(a, alpha, I):
    r, k = len(a), len(I)
    U, h, c0 = prop_data(a, alpha, I)
    if c0 + h + 2 < r:
        return False
    for c in range(c0 + 1, h + 1):
        for cp in range(c, h + 1):
            if c + cp <= r - 1 and U[c] + U[cp] < r - 1 - k:
                return False
    return True


def prop_any(a, alpha):
    r = len(a)
    for k in range(r + 1):
        for I in itertools.combinations(range(r), k):
            if prop_holds_for(a, alpha, I):
                return I
    return None


def partitions(m, r, maxpart=None):
    if maxpart is None:
        maxpart = m
    if r == 0:
        if m == 0:
            yield ()
        return
    for x in range(min(m - (r - 1), maxpart), 0, -1):
        if x * r < m:
            break
        for rest in partitions(m - x, r - 1, x):
            yield (x,) + rest


def thm4(a, alpha):
    a1, a2, a3, a4, a5, a6 = a
    A = a1 + a2 <= alpha - 1
    B = a1 + a4 + a5 <= alpha - 1
    C = a1 + a3 <= alpha - 1 and a3 + a4 + a5 <= alpha - 1
    return A, B, C


def combinatorics():
    # sanity: Theorem 4 named groups
    named = [(2, 2, 2, 2, 2, 1), (4, 4, 4, 1, 1, 1), (4, 4, 2, 2, 2, 1),
             (3, 3, 3, 3, 2, 1), (3, 3, 3, 2, 2, 2)]
    for a in named:
        m = sum(a)
        alpha = (m - 1) // 2
        s = a[0]
        print("named", a, "m", m, "alpha", alpha, "abc", thm4(a, alpha),
              "prop I", prop_any(a, alpha), "boundary 4s-1" if m == 4 * s - 1 else ("m-(4s-1)=%d" % (m - 4 * s + 1)))
    controls = [(4, 4, 3, 2, 1, 1), (3, 3, 3, 2, 1, 1), (3, 3, 2, 2, 2, 1), (2, 2, 2, 1, 1, 1), (3, 3, 2, 1, 1, 1),
                (3, 3, 2, 2, 1), (1, 1, 1), (1, 1, 1, 1, 1)]
    for a in controls:
        m = sum(a)
        alpha = (m - 1) // 2
        print("control", a, "prop I", prop_any(a, alpha))
    # rank-6 sweep
    bad = 0
    extra6 = []
    extra5 = []
    for r in (4, 5, 6, 7):
        for m in range(3, 46, 2):
            alpha = (m - 1) // 2
            if alpha < 1:
                continue
            for a in partitions(m, r):
                I = prop_any(a, alpha)
                if r == 6:
                    A, B, C = thm4(a, alpha)
                    if (A or B or C) and I is None:
                        bad += 1
                        print("ERROR: abc but no prop", a)
                    # each case with the proof's I
                    if A and not prop_holds_for(a, alpha, ()):
                        print("ERROR case a", a)
                    if (not A) and B and not prop_holds_for(a, alpha, (3, 4, 5)):
                        print("ERROR case b", a)
                    if (not A) and C and not prop_holds_for(a, alpha, (2, 3, 4, 5)):
                        print("ERROR case c", a)
                    if I is not None and not (A or B or C) and a[0] == a[1]:
                        s = a[0]
                        if m >= 4 * s - 1 and s >= 2:
                            extra6.append((a, m, I))
                if r == 5:
                    th3 = a[0] + a[3] <= alpha - 1
                    if th3 and I is None:
                        print("ERROR: thm3 but no prop", a)
                    if th3 and not prop_holds_for(a, alpha, (3, 4)):
                        print("ERROR thm3 via I={4,5}", a)
                    if I is not None and not th3 and a[0] == a[1] and a[0] >= 2 and m >= 4 * a[0] - 1:
                        extra5.append((a, m, I))
                if r == 4:
                    if a[0] <= alpha - 1 and not prop_holds_for(a, alpha, ()):
                        print("ERROR rank4 I=empty", a)
                # Corollary 2 check: rank<=6 (r in 4..6 here), a1=a2=s>=2, m>=4s+3 -> prop
                if r <= 6 and a[0] >= 2 and m >= 4 * a[0] + 3 and I is None:
                    print("Cor2 gap (needs a1=a2?)", a, m)
    print("abc=>prop failures:", bad)
    print("rank-6 types (a1=a2, s>=2, m>=4s-1, m<=45) excluded by Prop 5.10 but not by (a)-(c):", len(extra6))
    for x in extra6[:40]:
        print("  ", x)
    print("rank-5 types (a1=a2, m>=4s-1) excluded by Prop 5.10 but not by Theorem 3:", len(extra5))
    for x in extra5[:40]:
        print("  ", x)


# ---------------- moment-level isotropy test ----------------

def norm(z, twod):
    return tuple(0 if x == 0 else ((x - 1) % twod) + 1 for x in z)


def rank_mod_p(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    rnk = 0
    piv_cols = []
    for col in range(cols):
        if rnk == rows:
            break
        nz = np.nonzero(M[rnk:, col])[0]
        if nz.size == 0:
            continue
        piv = rnk + nz[0]
        if piv != rnk:
            M[[rnk, piv]] = M[[piv, rnk]]
        inv = pow(int(M[rnk, col]), p - 2, p)
        M[rnk] = (M[rnk] * inv) % p
        others = np.nonzero(M[:, col])[0]
        others = others[others != rnk]
        if others.size:
            M[others] = (M[others] - np.outer(M[others, col], M[rnk])) % p
        piv_cols.append(col)
        rnk += 1
    return M[:rnk], piv_cols


def kernel_mod_p(M, p, n):
    R, piv = rank_mod_p(M, p)
    free = [j for j in range(n) if j not in set(piv)]
    K = np.zeros((len(free), n), dtype=np.int64)
    for idx, f in enumerate(free):
        K[idx, f] = 1
        for ri, pc in enumerate(piv):
            K[idx, pc] = (-R[ri, f]) % p
    return K


def moment_test(p, a, use_I=None):
    r = len(a)
    d = (p - 1) // 2
    twod = 2 * d
    m = sum(a)
    alpha = (m - 1) // 2
    exps = [e for e in itertools.product(range(twod + 1), repeat=r) if sum(e) % twod == d % twod]
    n = len(exps)
    E = np.array(exps, dtype=np.int64)
    gam_all = [g for g in itertools.product(range(twod + 1), repeat=r) if sum(g) == twod]
    betas = [b for b in itertools.product(range(d + 1), repeat=r) if sum(b) == d]
    zetas = set()
    Is = []
    for k in range(r + 1):
        Is.extend(itertools.combinations(range(r), k))
    if use_I is not None:
        Is = [tuple(use_I)]
    for I in Is:
        aI = [a[i] for i in I]
        gam_I = [g for g in gam_all if all(g[i] == 0 for i in range(r) if i not in I)]
        for c in range(r):
            for u in range(c + 1):
                j = c - u
                if t(u, a) + t(j, aI) > alpha - 1:
                    continue
                if j > 0 and not gam_I:
                    continue
                S = {norm(b, twod) for b in betas}
                for _ in range(u):
                    S = {norm(tuple(x + y for x, y in zip(z, g)), twod) for z in S for g in gam_all}
                for _ in range(j):
                    S = {norm(tuple(x + y for x, y in zip(z, g)), twod) for z in S for g in gam_I}
                zetas |= S
    Z = np.array(sorted(zetas), dtype=np.int64)
    # row[z, e] = [e+z in (2d Z>0)^r]
    s = Z[:, None, :] + E[None, :, :]
    M = np.all((s > 0) & (s % twod == 0), axis=2).astype(np.int64)
    K = kernel_mod_p(M, p, n)
    s2 = E[:, None, :] + E[None, :, :]
    Gm = np.all((s2 > 0) & (s2 % twod == 0), axis=2).astype(np.int64)
    if K.shape[0] == 0:
        grank = 0
    else:
        Q = (K @ Gm % p) @ K.T % p
        R, _ = rank_mod_p(Q, p)
        grank = R.shape[0]
    return n, len(zetas), K.shape[0], grank


def moments(argv):
    p = int(argv[0])
    for ty in argv[1:]:
        a = tuple(int(x) for x in ty.split(","))
        alpha = (sum(a) - 1) // 2
        I = prop_any(a, alpha)
        n, nz, kd, gr = moment_test(p, a)
        print("p=%d type=%s prop I=%s nvar=%d zetas=%d kernel=%d gram rank=%d -> %s" % (
            p, a, I, n, nz, kd, gr, "isotropic" if gr == 0 else "not isotropic"))
        sys.stdout.flush()


if __name__ == "__main__":
    if sys.argv[1] == "combinatorics":
        combinatorics()
    else:
        moments(sys.argv[2:])
