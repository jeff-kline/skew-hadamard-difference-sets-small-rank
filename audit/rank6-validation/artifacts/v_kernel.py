"""Validator's independent F_3 level-1 kernel in the MONOMIAL basis (not the prover's code, not poly_screen).

Unknowns: coefficients c_e of the reduced polynomial of eps, e in {0,..,2d}^r with |e| = d mod 2d.
Rows (paper Lemma 5.1, Euler form): for every subspace V of F_p^r with w(V) <= alpha-1 and |beta| = d,
    sum_{y in V^perp} y^beta * sum_e c_e y^e = 0.
All subspaces of F_p^r are enumerated (RREF), so the row set is complete.
Weight: w(V) = sum_{k>=1} rank of V projected to coordinates with a_i >= k.
Kernel: random projection of all rows mod p, exact elimination, then every original row is re-checked on the
kernel basis (this makes the computed kernel exactly ker(rows)).
Quadratic form: sum_y eps(y)^2 = (-1)^r sum c_e c_e' [e+e' in (2d Z_{>0})^r]  (paper Lemma 5.3).
Predicted survivor set S from Theorem G (report Sec. 3) for a given k: level c (|e| = (2r-1-2c)d) survives iff
c > h, or c0 < c <= h and e_I > 2d(k - c + U_c), I = k coordinates with smallest a_i.

usage: v_kernel.py p k type [k type ...]   e.g.  v_kernel.py 3 3 4,4,4,1,1,1
"""
import itertools, sys, time
import numpy as np


def rank_small(rows, p):
    M = [list(r) for r in rows]
    rk, ncol = 0, (len(M[0]) if M else 0)
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(x * inv) % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def subspaces(r, p):
    yield []
    for k in range(1, r + 1):
        for piv in itertools.combinations(range(r), k):
            free = [(i, j) for i in range(k) for j in range(r) if j > piv[i] and j not in piv]
            for vals in itertools.product(range(p), repeat=len(free)):
                B = [[0] * r for _ in range(k)]
                for i in range(k):
                    B[i][piv[i]] = 1
                for (i, j), x in zip(free, vals):
                    B[i][j] = x
                yield B


def weight(B, a, p):
    if not B:
        return 0
    w = 0
    for k in range(1, max(a) + 1):
        cols = [i for i in range(len(a)) if a[i] >= k]
        w += rank_small([[row[i] for i in cols] for row in B], p)
    return w


def mod_rref(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    r, piv = 0, []
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if not len(nz):
            continue
        i = r + nz[0]
        M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        oth = np.nonzero(M[:, c])[0]
        oth = oth[oth != r]
        if len(oth):
            M[oth] = (M[oth] - np.outer(M[oth, c], M[r])) % p
        piv.append(c)
        r += 1
    return M[:r], piv


def tsum(lst, u):
    return sum(sorted(lst, reverse=True)[:u])


def survivors(a, k, mons, d):
    r = len(a)
    m = sum(a)
    alpha = (m - 1) // 2
    cap = alpha - 1
    I = list(range(r - k, r))
    aI = [a[i] for i in I]
    U = []
    for c in range(r):
        cs = [u for u in range(c + 1) if tsum(a, u) + tsum(aI, c - u) <= cap]
        if not cs:
            break
        U.append(max(cs))
    h = len(U) - 1
    c0 = max(c for c in range(h + 1) if U[c] == c)
    S = []
    for idx, e in enumerate(mons):
        c = (2 * r - 1 - sum(e) // d) // 2
        eI = sum(e[i] for i in I)
        if c > h or (c > c0 and eI > 2 * d * (k - c + U[c])):
            S.append(idx)
    return S, U, h, c0


def run(a, k, p):
    t0 = time.process_time()
    a = tuple(sorted(a, reverse=True))
    r, m = len(a), sum(a)
    alpha = (m - 1) // 2
    cap = alpha - 1
    d = (p - 1) // 2
    Y = np.array(list(itertools.product(range(p), repeat=r)), dtype=np.int64)
    mons = [e for e in itertools.product(range(2 * d + 1), repeat=r) if sum(e) % (2 * d) == d]
    n = len(mons)
    E = np.array(mons, dtype=np.int64)
    P = np.ones((len(Y), n), dtype=np.int64)
    for i in range(r):
        P = (P * (Y[:, [i]] ** E[None, :, i])) % p  # 0**0 = 1 in numpy
    betas = [b for b in itertools.product(range(d + 1), repeat=r) if sum(b) == d]
    YB = np.array([np.prod(Y ** np.array(b)[None, :], axis=1) % p for b in betas], dtype=np.int64)
    allowed = [B for B in subspaces(r, p) if weight(B, a, p) <= cap]
    rng = np.random.default_rng(12345)
    acc = np.zeros((n + 40, n), dtype=np.int64)
    blocks = []
    nrows = 0
    for start in range(0, len(allowed), 500):
        chunk = allowed[start:start + 500]
        masks = np.array([np.all((Y @ np.array(B).T) % p == 0, axis=1) if B else np.ones(len(Y), bool)
                          for B in chunk], dtype=np.int64)
        R = np.concatenate([((masks * yb[None, :]) @ P) % p for yb in YB], axis=0)
        nrows += R.shape[0]
        blocks.append(R)
        Pj = rng.integers(0, p, size=(n + 40, R.shape[0]))
        acc = (acc + (Pj @ R) % p) % p
    Mred, piv = mod_rref(acc, p)
    free = [c for c in range(n) if c not in set(piv)]
    K = np.zeros((len(free), n), dtype=np.int64)
    for t_, f in enumerate(free):
        K[t_, f] = 1
        for row, pc in zip(Mred, piv):
            K[t_, pc] = (-row[f]) % p
    allrows_ok = all(not np.any((R @ K.T) % p) for R in blocks)
    # Gram of the quadratic form in monomial basis
    Esum = E[:, None, :] + E[None, :, :]
    Bq = np.all((Esum > 0) & (Esum % (2 * d) == 0), axis=2).astype(np.int64)
    G = (K @ Bq @ K.T) % p
    grank = len(mod_rref(G, p)[1]) if K.shape[0] else 0
    S, U, h, c0 = survivors(a, k, mons, d)
    Sset = set(S)
    notS = [i for i in range(n) if i not in Sset]
    K_in_S = not np.any(K[:, notS] % p) if K.shape[0] else True
    S_pairs = int(Bq[np.ix_(S, S)].sum())
    # count per degree
    degs = sorted(set(sum(e) for e in mons))
    kdeg = {}
    for D in degs:
        cols = [i for i, e in enumerate(mons) if sum(e) == D]
        sub = K[:, cols]
        kdeg[D] = len(mod_rref(sub, p)[1]) if K.shape[0] else 0  # rank of projection (upper bound info)
    sdeg = {D: sum(1 for i in S if sum(mons[i]) == D) for D in degs}
    print(f"type {a} p={p} m={m} alpha={alpha} cap={cap} k={k}: unknowns={n}, allowed V={len(allowed)}, rows={nrows}, "
          f"kernel dim={K.shape[0]}, all rows re-checked={allrows_ok}, Gram rank={grank} "
          f"({'ISOTROPIC' if grank == 0 else 'not isotropic'}); |S|={len(S)} (U={U}, h={h}, c0={c0}), "
          f"kernel inside span S={K_in_S}, pairs inside S={S_pairs}, kernel==span S={K_in_S and K.shape[0] == len(S)}; "
          f"S by degree={ {D: sdeg[D] for D in degs if sdeg[D]} }, kernel projection rank by degree={ {D: kdeg[D] for D in degs if kdeg[D]} } "
          f"[{time.process_time() - t0:.1f} CPU-s]", flush=True)


if __name__ == "__main__":
    p = int(sys.argv[1])
    args = sys.argv[2:]
    for i in range(0, len(args), 2):
        run(tuple(int(x) for x in args[i + 1].split(",")), int(args[i]), p)
