"""Polynomial-method screen for skew Hadamard difference sets (Section 5 of the paper).

For an abelian p-group of type parts = (a_1 >= ... >= a_r), |G| = p^m, m = 2*alpha + 1:
order-p signs eps_a on projective points a of F_p^r (normalised reps). Level-1 congruences (Lemma R + Euler):
for every subspace V of Gbar = F_p^r with weight w(V) <= alpha - 1 and every |beta| = d = (p-1)/2,
    sum_{a in P(V^perp)} eps_a a^beta = 0 (mod p).
w(V) = sum_{k=1}^{s} dim(V / (V cap L_{k-2})), L_j = span of coordinates with a_i <= j+1 (L_{-1} = 0).
SOUNDNESS: all V of dim <= 2 with w <= alpha-1 are used; for dim >= 3 all subspaces are scanned when there are at
most LIMIT of that dimension, otherwise only those inside L_0 (the output says 'subset'). A subset of rows gives a
kernel K containing the true one, so 'EXCLUDED' is always sound; 'not isotropic' describes the true kernel only
when the output says 'all allowed'. If K is totally isotropic for
q(x,y) = sum_a x_a y_a, then no +-1 vector lies in K (q(eps,eps) = N = 1 mod p), so no SHDS.
Non-isotropic = inconclusive. Kernel via random projection (can only enlarge K; still sound) + check that the
kernel vectors satisfy every original row.

Size estimate (before first run), p = 3: worst type (2,2,1^5): r = 7, N = 1093 unknowns; planes of F_3^7 = 99463
enumerated in Python (~10 s), ~4e4 allowed, rows ~3e5 x 1093 float in chunks of 2e4 (~175 MB per chunk);
projection matmul 1123 x 3e5 x 1093 ~ 3.7e11 flop ~ 1-3 CPU-min; elimination 1123 x 1093 mod 3 in numpy ~ seconds.
Total < 5 CPU-min, < 1 GB.
"""
import itertools, sys
import numpy as np


def proj_points(r, p):
    pts = []
    for v in itertools.product(range(p), repeat=r):
        nz = [x for x in v if x]
        if nz and nz[0] == 1:
            pts.append(v)
    return np.array(pts, dtype=np.int64)


def rref_subspaces(n, k, p, coords=None):
    """All k-dim subspaces of the coordinate subspace spanned by `coords` (default all), as k x n matrices."""
    if coords is None:
        coords = list(range(n))
    m = len(coords)
    out = []
    for piv in itertools.combinations(range(m), k):
        free = [(i, j) for i in range(k) for j in range(m) if j > piv[i] and j not in piv]
        for vals in itertools.product(range(p), repeat=len(free)):
            B = np.zeros((k, n), dtype=np.int64)
            for i in range(k):
                B[i, coords[piv[i]]] = 1
            for (i, j), x in zip(free, vals):
                B[i, coords[j]] = x
            out.append(B)
    return out


def rank_mod(M, p):
    M = np.array(M, dtype=np.int64) % p
    rows, cols = M.shape
    r = 0
    piv = []
    for c in range(cols):
        if r == rows:
            break
        nzr = np.nonzero(M[r:, c])[0]
        if len(nzr) == 0:
            continue
        i = r + nzr[0]
        M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        others = np.nonzero(M[:, c])[0]
        others = others[others != r]
        if len(others):
            M[others] = (M[others] - np.outer(M[others, c], M[r])) % p
        piv.append(c)
        r += 1
    return r, M[:r], piv


def nullspace_mod(Mred, piv, n, p):
    free = [c for c in range(n) if c not in set(piv)]
    out = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for row, pc in zip(Mred, piv):
            v[pc] = (-row[f]) % p
        out.append(v)
    return np.array(out, dtype=np.int64).reshape(len(out), n)


LIMIT = 200000


def gauss_binom(n, k, p):
    num, den = 1, 1
    for i in range(k):
        num *= p ** (n - i) - 1
        den *= p ** (i + 1) - 1
    return num // den


def weight(B, parts, p):
    """w(V) = sum_{k=1}^{s} dim(V/(V cap L_{k-2})) = sum_k rank of V projected to coords with a_i >= k."""
    s = max(parts)
    w = 0
    for k in range(1, s + 1):
        cols = [i for i, a in enumerate(parts) if a >= k]
        w += rank_mod(B[:, cols], p)[0] if cols else 0
    return w


def screen(parts, p, seed=1):
    parts = tuple(sorted(parts, reverse=True))
    r, m = len(parts), sum(parts)
    assert m % 2 == 1
    alpha = (m - 1) // 2
    cap = alpha - 1
    d = (p - 1) // 2
    A = proj_points(r, p)
    N = len(A)
    L0 = [i for i, a in enumerate(parts) if a == 1]
    Vs = [np.zeros((0, r), dtype=np.int64)] if cap >= 0 else []
    for k in (1, 2):
        if k > cap:
            break
        for B in rref_subspaces(r, k, p):
            if weight(B, parts, p) <= cap:
                Vs.append(B)
    complete = True
    for k in range(3, cap + 1):
        if k > r:
            break
        if gauss_binom(r, k, p) <= LIMIT:
            cands = rref_subspaces(r, k, p)
        else:
            complete = False
            cands = rref_subspaces(r, k, p, coords=L0) if k <= len(L0) else []
        for B in cands:
            if weight(B, parts, p) <= cap:
                Vs.append(B)
    betas = [b for b in itertools.product(range(d + 1), repeat=r) if sum(b) == d]
    mons = np.array([np.prod([A[:, i] ** b[i] for i in range(r)], axis=0) % p for b in betas], dtype=np.int64)
    rng = np.random.default_rng(seed)
    P = rng.integers(0, p, size=(N + 30, 0))
    M = np.zeros((N + 30, N), dtype=np.int64)
    chunk, nrows = [], 0
    allrows_check = []

    def flush(chunk, M):
        R = np.array(chunk, dtype=np.float64)
        Pj = rng.integers(0, p, size=(N + 30, R.shape[0])).astype(np.float64)
        return (M + np.rint(Pj @ R).astype(np.int64)) % p

    for B in Vs:
        perp = np.all((A @ B.T) % p == 0, axis=1) if B.shape[0] else np.ones(N, dtype=bool)
        for mon in mons:
            row = (mon * perp) % p
            chunk.append(row)
            nrows += 1
            if len(allrows_check) < 50000:
                allrows_check.append(row)
            if len(chunk) >= 20000:
                M = flush(chunk, M); chunk = []
    if chunk:
        M = flush(chunk, M)
    rk, Mred, piv = rank_mod(M, p)
    K = nullspace_mod(Mred, piv, N, p)
    # verify kernel against original rows (first 50000 stored + full pass recomputed)
    ok = True
    for B in Vs:
        perp = np.all((A @ B.T) % p == 0, axis=1) if B.shape[0] else np.ones(N, dtype=bool)
        R = (mons * perp) % p
        if K.shape[0] and np.any((R @ K.T) % p):
            ok = False; break
    G = (K @ K.T) % p if K.shape[0] else np.zeros((0, 0))
    iso = bool(K.shape[0] == 0 or not np.any(G))
    verdict = "EXCLUDED (isotropic)" if iso else ("inconclusive (not isotropic)" + ("" if complete else "; row set is a subset, so the true kernel may be smaller"))
    print(f"type {parts} p={p} m={m} alpha={alpha} cap={cap}: N={N}, subspaces={len(Vs)} ({'all allowed' if complete else 'subset'}), rows={nrows}, "
          f"kernel dim={K.shape[0]}, kernel satisfies all rows={ok}, Gram rank={rank_mod(G, p)[0] if K.shape[0] else 0} -> {verdict}",
          flush=True)
    return iso, ok


if __name__ == "__main__":
    p = int(sys.argv[1])
    for arg in sys.argv[2:]:
        screen(tuple(int(x) for x in arg.split(",")), p)
