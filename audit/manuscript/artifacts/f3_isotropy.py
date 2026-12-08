"""F_p solution space of the Lemma 3.2 congruences S_{V^perp}(x) = 0 mod p, over
the subspaces V of Gbar = F_p^r with weight w(V) <= alpha-1 (or a given list), in one
variable per line of Gbar^*. Tests total isotropy of sum_lines eps^2 (the quantity of
Lemma 5.5), and the polynomial-degree conclusions of Lemma 5.4.

usage: f3_isotropy.py p a1,a2,...,ar [mode]
mode: 'all' (all subspaces with w<=alpha-1), 'lines' (0 and lines), 'rank5' (0, lines,
span(l,v) with l in span(e4,e5)), 'zero' (V=0 only)."""
import itertools, sys
import numpy as np

def leg_table(p):
    t = np.zeros(p, dtype=np.int64)
    for u in range(1, p):
        t[u] = 1 if pow(u, (p - 1) // 2, p) == 1 else p - 1
    return t

def rref_mod(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            M[[r, k]] = M[[k, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        col = M[:, c].copy()
        col[r] = 0
        M -= np.outer(col, M[r])
        M %= p
        piv.append(c)
        r += 1
    return M[:r], piv

def nullspace_mod(R, piv, n, p):
    free = [c for c in range(n) if c not in set(piv)]
    K = np.zeros((n, len(free)), dtype=np.int64)
    for j, fc in enumerate(free):
        K[fc, j] = 1
        for i, pc in enumerate(piv):
            K[pc, j] = (-R[i, fc]) % p
    return K

def all_vectors(p, r):
    return [np.array(v, dtype=np.int64) for v in itertools.product(range(p), repeat=r)]

def line_reps(p, r):
    reps = []
    for v in itertools.product(range(p), repeat=r):
        nz = [x for x in v if x]
        if nz and nz[0] == 1:
            reps.append(np.array(v, dtype=np.int64))
    return reps

def subspaces(p, r, maxdim):
    # RREF matrices of rank k
    out = [np.zeros((0, r), dtype=np.int64)]
    for k in range(1, maxdim + 1):
        for pivs in itertools.combinations(range(r), k):
            free_pos = [(i, c) for i, pc in enumerate(pivs) for c in range(pc + 1, r) if c not in pivs]
            for vals in itertools.product(range(p), repeat=len(free_pos)):
                B = np.zeros((k, r), dtype=np.int64)
                for i, pc in enumerate(pivs):
                    B[i, pc] = 1
                for (i, c), val in zip(free_pos, vals):
                    B[i, c] = val
                out.append(B)
    return out

def rank_mod(B, p):
    if B.shape[0] == 0:
        return 0
    R, piv = rref_mod(B, p)
    return len(piv)

def weight(B, a, p):
    k = rank_mod(B, p)
    w = 0
    for lev in range(1, max(a) + 1):
        # T_{lev-1} = span{e_i : a_i <= lev-1}; dim(V/(V cap T)) = rank of projection onto coords with a_i >= lev
        cols = [i for i, ai in enumerate(a) if ai >= lev]
        w += rank_mod(B[:, cols], p) if B.shape[0] else 0
    return w

def main():
    p = int(sys.argv[1])
    a = tuple(int(x) for x in sys.argv[2].split(","))
    mode = sys.argv[3] if len(sys.argv) > 3 else "all"
    r = len(a)
    m = sum(a)
    alpha = (m - 1) // 2
    L = leg_table(p)
    reps = line_reps(p, r)
    nvar = len(reps)
    Rep = np.array(reps)  # nvar x r
    X = np.array(list(itertools.product(range(p), repeat=r)), dtype=np.int64)
    # Vs
    if mode == "all":
        Vs = [B for B in subspaces(p, r, r) if weight(B, a, p) <= alpha - 1]
    elif mode == "zero":
        Vs = [np.zeros((0, r), dtype=np.int64)]
    elif mode == "lines":
        Vs = [np.zeros((0, r), dtype=np.int64)] + [v[None, :] for v in reps]
    elif mode == "rank5":
        Vs = [np.zeros((0, r), dtype=np.int64)] + [v[None, :] for v in reps]
        ls = [v for v in reps if all(v[i] == 0 for i in range(3))]
        for l in ls:
            for v in reps:
                Vs.append(np.vstack([l, v]))
    print(f"p={p} type={a} alpha={alpha} mode={mode} nvar={nvar} #V={len(Vs)}", flush=True)
    dims = {}
    for B in Vs:
        k = rank_mod(B, p)
        dims[k] = dims.get(k, 0) + 1
    print("  V dims:", dict(sorted(dims.items())), flush=True)
    # Build rows: for each V, lines a in V^perp (a.B^T = 0), x over X
    basisR = np.zeros((0, nvar), dtype=np.int64)
    piv = []
    batch = []
    nrows = 0
    PX = (Rep @ X.T) % p  # nvar x |X| : a.x
    LegAX = L[PX]          # legendre(a.x) mod p
    def flush(batch, basisR, piv):
        Bm = np.vstack(batch)
        if len(piv):
            Bm = (Bm - Bm[:, piv] @ basisR) % p
        Bm = Bm[np.any(Bm != 0, axis=1)]
        if Bm.shape[0] == 0:
            return basisR, piv
        R, pv = rref_mod(np.vstack([basisR, Bm]), p)
        return R, pv
    for B in Vs:
        if B.shape[0]:
            inperp = np.all((Rep @ B.T) % p == 0, axis=1)
        else:
            inperp = np.ones(nvar, dtype=bool)
        rows = (LegAX * inperp[:, None]).T  # |X| x nvar
        rows = np.unique(rows, axis=0)
        batch.append(rows)
        nrows += rows.shape[0]
        if sum(b.shape[0] for b in batch) > 3000:
            basisR, piv = flush(batch, basisR, piv)
            batch = []
            if len(piv) == nvar:
                break
    if batch:
        basisR, piv = flush(batch, basisR, piv)
    K = nullspace_mod(basisR, piv, nvar, p)
    print(f"  rows used={nrows} rank={len(piv)} solution dim={K.shape[1]}")
    Gram = (K.T @ K) % p
    iso = not np.any(Gram)
    print(f"  totally isotropic (sum eps^2 = 0 on solution space): {iso}")
    # polynomial degree check: interpolate each basis solution as function on F_p^r
    if K.shape[1] and r <= 5:
        d = (p - 1) // 2
        maxdeg = 0
        e45viol = 0
        # Vandermonde inverse for one coordinate: f(t) = sum_k c_k t^k
        V1 = np.array([[pow(t, k, p) if not (t == 0 and k == 0) else 1 for k in range(p)] for t in range(p)], dtype=np.int64)
        # invert mod p
        aug = np.hstack([V1, np.eye(p, dtype=np.int64)])
        Rr, pv = rref_mod(aug, p)
        V1inv = Rr[:, p:]
        idx = {tuple(x): i for i, x in enumerate(X)}
        for j in range(K.shape[1]):
            vals = np.zeros(len(X), dtype=np.int64)
            for li, rep in enumerate(reps):
                for t in range(1, p):
                    y = (t * rep) % p
                    vals[idx[tuple(y)]] = (K[li, j] * L[t]) % p
            T = vals.reshape((p,) * r)
            for ax in range(r):
                T = np.tensordot(V1inv, T, axes=([1], [ax])) % p
                T = np.moveaxis(T, 0, ax)
            for e in zip(*np.nonzero(T)):
                deg = sum(e)
                maxdeg = max(maxdeg, deg)
                if mode == "rank5" and deg == 5 * d and e[3] + e[4] <= 2 * d:
                    e45viol += 1
        print(f"  max total degree of solutions = {maxdeg} (d={d}, 2dr={2*d*r})" + (f"; E_5d terms with e4+e5<=2d: {e45viol}" if mode == "rank5" else ""))

if __name__ == "__main__":
    main()
