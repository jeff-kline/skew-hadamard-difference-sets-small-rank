"""Independent program (written by an auditor for version 0.2.0): exact restricted congruence kernels
over F_p, written from the definitions of the paper (Section 3: weight via the flag T_k, Lemma 3.2 in its Legendre form
S_{V^perp}(x) = 0 mod p), NOT from poly_screen.py (which uses the Euler/beta form and a random
projection).  Also a Paley positive control (real SHDS sign functions).

Restricted system for (a, S): unknowns eps_L on the projective points L of V0^perp = F_p^C
(C = complement of S, normalised representatives), one row for each subspace V' <= F_p^C with
w(V0 + V') <= alpha - 1 (weight computed from the definition in the full space F_p^r) and each
x in P(F_p^C):   sum_{L <= V'^perp} eps_L * leg(rep_L . x) = 0 (mod p).
The kernel K' is totally isotropic for B'(phi, psi) = sum_{y in F_p^C} phi(y) psi(y)
= (p-1) sum_L phi_L psi_L  iff  K' K'^T = 0 mod p.  Proposition 5.12 predicts isotropy whenever
its criterion fires for (a, S).

Usage: restricted_kernel.py
"""
import itertools
import sys
import time

import numpy as np


def leg_vec(t, p):
    t = np.asarray(t) % p
    sq = np.zeros(p, dtype=np.int64)
    for x in range(1, p):
        sq[(x * x) % p] = 1
    out = np.where(sq[t] == 1, 1, -1)
    out[t == 0] = 0
    return out


def rref(M, p):
    M = np.array(M, dtype=np.int64) % p
    rows, cols = M.shape
    r, piv = 0, []
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            continue
        i = r + nz[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        col = M[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if nzr.size:
            M[nzr] = (M[nzr] - np.outer(col[nzr], M[r])) % p
        piv.append(c)
        r += 1
    return M[:r], piv


def rank(M, p):
    if M.shape[0] == 0 or M.shape[1] == 0:
        return 0
    return len(rref(M, p)[1])


class Basis:
    """Incremental row space over F_p, kept in reduced row echelon form."""

    def __init__(self, n, p):
        self.n, self.p = n, p
        self.R = np.zeros((0, n), dtype=np.int64)
        self.piv = []

    def add(self, X):
        p = self.p
        X = np.array(X, dtype=np.int64) % p
        if self.R.shape[0]:
            X = (X - np.rint(X[:, self.piv].astype(np.float64) @ self.R.astype(np.float64)).astype(np.int64)) % p
        X = X[np.any(X, axis=1)]
        if X.shape[0]:
            # X is zero in the pivot columns of R; reduce X alone, then clear its pivot columns from R
            Xr, px = rref(X, p)
            if len(px):
                R = self.R
                if R.shape[0]:
                    R = (R - np.rint(R[:, px].astype(np.float64) @ Xr.astype(np.float64)).astype(np.int64)) % p
                rows = list(R) + list(Xr)
                piv = list(self.piv) + list(px)
                order = np.argsort(piv)
                self.R = np.array([rows[i] for i in order], dtype=np.int64).reshape(len(rows), self.n)
                self.piv = [piv[i] for i in order]

    def kernel(self):
        n, p = self.n, self.p
        free = [c for c in range(n) if c not in set(self.piv)]
        K = np.zeros((len(free), n), dtype=np.int64)
        for j, f in enumerate(free):
            K[j, f] = 1
            for row, pc in zip(self.R, self.piv):
                K[j, pc] = (-row[f]) % p
        return K


def proj_reps(n, p):
    pts = [v for v in itertools.product(range(p), repeat=n) if any(v) and v[next(i for i in range(n) if v[i])] == 1]
    return np.array(pts, dtype=np.int64).reshape(len(pts), n)


def subspaces(n, p, maxdim=None):
    """All subspaces of F_p^n of dimension <= maxdim as RREF basis matrices (k x n)."""
    if maxdim is None:
        maxdim = n
    if maxdim < 0:
        return
    yield np.zeros((0, n), dtype=np.int64)
    for k in range(1, min(n, maxdim) + 1):
        for piv in itertools.combinations(range(n), k):
            free = [(i, j) for i in range(k) for j in range(n) if j > piv[i] and j not in piv]
            for vals in itertools.product(range(p), repeat=len(free)):
                B = np.zeros((k, n), dtype=np.int64)
                for i in range(k):
                    B[i, piv[i]] = 1
                for (i, j), x in zip(free, vals):
                    B[i, j] = x
                yield B


def weight_def(V, a, p):
    """w(V) = sum_{k=1}^{a_1} dim(V / (V cap T_{k-1})), T_j = span{e_i : a_i <= j}, from the definition:
    dim(V cap T) = dim V + dim T - dim(V + T)."""
    r = len(a)
    dV = rank(V, p) if V.shape[0] else 0
    w = 0
    for k in range(1, max(a) + 1):
        Tidx = [i for i in range(r) if a[i] <= k - 1]
        T = np.eye(r, dtype=np.int64)[Tidx]
        dT = len(Tidx)
        dsum = rank(np.vstack([V, T]), p) if (V.shape[0] + dT) else 0
        w += dV - (dV + dT - dsum)
    return w


def weight_proj(Vc, aC, p):
    """Projection formula on the coordinates C only: sum_k rank of Vc restricted to {i in C : a_i >= k}."""
    w = 0
    for k in range(1, max(aC) + 1):
        cols = [i for i in range(len(aC)) if aC[i] >= k]
        if Vc.shape[0] and cols:
            w += rank(Vc[:, cols], p)
    return w


def restricted_system(a, S, p, eps=None, want_kernel=True):
    """Build the restricted Lemma 3.2 system for (a, S).  Returns a dict with kernel data, and
    (if eps, a dict line-rep tuple -> sign, is given) whether eps restricted to V0^perp satisfies every row."""
    a = tuple(a)
    r = len(a)
    m = sum(a)
    alpha = (m - 1) // 2
    C = [i for i in range(r) if i not in S]
    aC = [a[i] for i in C]
    wS = sum(a[i] for i in S)
    rp = len(C)
    Z = proj_reps(rp, p)                    # unknowns: lines of F_p^C
    N = Z.shape[0]
    LEG = leg_vec(Z @ Z.T, p)               # LEG[x, L] = leg(rep_x . rep_L)
    basis = Basis(N, p)
    n_allowed = 0
    add_bad = 0
    eps_ok = True
    epsv = None
    # w(V) >= dim V (the k = 1 summand is dim V), so allowed V0 + V' has |S| + dim V' <= alpha - 1
    maxdim = alpha - 1 - len(S)
    if eps is not None:
        full = np.zeros((N, r), dtype=np.int64)
        full[:, C] = Z
        epsv = np.array([eps[tuple(int(u) for u in row)] for row in full], dtype=np.int64)
    V0 = np.eye(r, dtype=np.int64)[list(S)]
    for Vc in subspaces(rp, p, maxdim):
        Vfull = np.zeros((Vc.shape[0], r), dtype=np.int64)
        Vfull[:, C] = Vc
        Vtot = np.vstack([V0, Vfull])
        wdef = weight_def(Vtot, a, p)
        wadd = wS + (weight_proj(Vc, aC, p) if Vc.shape[0] else 0)
        if wdef != wadd:
            add_bad += 1
        if wdef > alpha - 1:
            continue
        n_allowed += 1
        mask = np.all((Z @ Vc.T) % p == 0, axis=1) if Vc.shape[0] else np.ones(N, dtype=bool)
        rows = LEG * mask[None, :]
        if epsv is not None and np.any((rows @ epsv) % p):
            eps_ok = False
        if want_kernel:
            basis.add(rref(rows, p)[0])
    out = dict(a=a, S=tuple(S), p=p, alpha=alpha, alpha_p=alpha - wS, rp=rp, N=N,
               allowed=n_allowed, additivity_failures=add_bad, eps_in_kernel=eps_ok if eps is not None else None)
    if want_kernel:
        K = basis.kernel()
        # self-check: every kernel vector satisfies every row
        ok = True
        for Vc in subspaces(rp, p, maxdim):
            Vfull = np.zeros((Vc.shape[0], r), dtype=np.int64)
            Vfull[:, C] = Vc
            if weight_def(np.vstack([V0, Vfull]), a, p) > alpha - 1:
                continue
            mask = np.all((Z @ Vc.T) % p == 0, axis=1) if Vc.shape[0] else np.ones(N, dtype=bool)
            if K.shape[0] and np.any(((LEG * mask[None, :]) @ K.T) % p):
                ok = False
                break
        G = (K @ K.T) % p if K.shape[0] else np.zeros((0, 0), dtype=np.int64)
        out.update(kernel_dim=K.shape[0], kernel_ok=ok, gram_rank=rank(G, p) if K.shape[0] else 0)
        out['K'] = K
        out['Z'] = Z
    return out


def show(d, note=""):
    keys = ['a', 'S', 'p', 'alpha', 'alpha_p', 'rp', 'N', 'allowed', 'additivity_failures',
            'kernel_dim', 'kernel_ok', 'gram_rank', 'eps_in_kernel']
    s = ", ".join(f"{k}={d[k]}" for k in keys if k in d and d[k] is not None)
    if 'gram_rank' in d:
        s += " -> " + ("ISOTROPIC" if d['gram_rank'] == 0 else "not isotropic")
    print(s + (("   # " + note) if note else ""), flush=True)


# ------------------------------ Paley control ------------------------------
def paley_eps(p, m):
    """Sign function eps on F_p^m (coefficient coordinates) of the Paley SHDS in F_{p^m}."""
    q = p ** m
    # find a primitive polynomial x^m = c(x) by testing that x has order q-1
    for coeffs in itertools.product(range(p), repeat=m):
        if coeffs[0] == 0:
            continue
        cur = [1] + [0] * (m - 1)
        seen = set()
        powers = []
        good = True
        for _ in range(q - 1):
            tcur = tuple(cur)
            if tcur in seen:
                good = False
                break
            seen.add(tcur)
            powers.append(tcur)
            top = cur[-1]
            cur = [0] + cur[:-1]
            cur = [(cur[i] + top * coeffs[i]) % p for i in range(m)]
        if good and tuple(cur) == tuple([1] + [0] * (m - 1)):
            break
    else:
        raise RuntimeError("no primitive polynomial")
    D = set(powers[0::2])                     # nonzero squares
    pts = list(itertools.product(range(p), repeat=m))
    f = np.array([0 if not any(y) else (-1 if y in D else 1) for y in pts], dtype=np.float64)  # 1_{-D} - 1_D
    Y = np.array(pts, dtype=np.int64)
    zeta = np.exp(2j * np.pi / p)
    g = sum(int(leg_vec(np.array([t]), p)[0]) * zeta ** t for t in range(p))
    alpha = (m - 1) // 2
    ph = (Y @ Y.T) % p
    fh = (zeta ** ph) @ f                     # fhat(chi_a) = sum_y f(y) zeta^{a.y}
    e = fh / (p ** alpha * g)
    eps, worst = {}, 0.0
    for y, val in zip(pts, e):
        if not any(y):
            continue
        s = 1 if val.real > 0 else -1
        worst = max(worst, abs(val - s))
        eps[tuple(y)] = s
    # sign model (b): eps(t a) = leg(t) eps(a)
    bad_b = 0
    for y in eps:
        for t in range(2, p):
            ty = tuple((t * u) % p for u in y)
            if eps[ty] != int(leg_vec(np.array([t]), p)[0]) * eps[y]:
                bad_b += 1
    return eps, worst, bad_b


def main():
    t0 = time.process_time()
    p = 3
    print("== A. Positive control: Paley sign functions (real SHDS) ==")
    for (pp, m) in [(3, 3), (3, 5), (7, 3), (3, 7)]:
        eps, worst, bad_b = paley_eps(pp, m)
        alpha = (m - 1) // 2
        print(f"Paley C_{pp}^{m}: max |eps - sign| = {worst:.2e}, sign-model (b) failures = {bad_b}")
        a = (1,) * m
        for s in range(0, alpha):                # |S| = w(S) <= alpha - 1
            S = tuple(range(s))                    # coordinate choice is arbitrary for C_p^m
            want = (pp ** (m - s) <= 81)            # exact kernel only when small
            if m == 7 and s == 0:
                continue                           # 99463 planes: not needed here
            d = restricted_system(a, S, pp, eps=eps, want_kernel=want)
            show(d, "Paley eps restricted must lie in the kernel; then B'(eps,eps) = p^r' - 1 = -1 != 0")

    print("\n== A2. w(V0 + V') = w(S) + w_{a_C}(V') for ALL subspaces V' of F_3^C (weight from the definition) ==")
    for a, S in [((3, 3, 2, 2, 1), (4,)), ((4, 4, 3, 2, 1, 1), (4, 5)), ((3, 3, 2, 2, 1), (0,)),
                 ((4, 3, 2, 2, 1), (1, 3))]:
        r = len(a)
        C = [i for i in range(r) if i not in S]
        aC = [a[i] for i in C]
        V0 = np.eye(r, dtype=np.int64)[list(S)]
        nV, bad = 0, 0
        for Vc in subspaces(len(C), p):
            Vfull = np.zeros((Vc.shape[0], r), dtype=np.int64)
            Vfull[:, C] = Vc
            nV += 1
            if weight_def(np.vstack([V0, Vfull]), a, p) != sum(a[i] for i in S) + (weight_proj(Vc, aC, p) if Vc.shape[0] else 0):
                bad += 1
        print(f"   a={a}, S={S}: {nV} subspaces, additivity failures = {bad}")
    # a non-coordinate V0 for contrast: V0 = span(e_1 + e_5) in (3,3,2,2,1); additivity w.r.t. V' in X_C, C = {2,3,4,5}
    a = (3, 3, 2, 2, 1)
    v0 = np.array([[1, 0, 0, 0, 1]], dtype=np.int64)
    w0 = weight_def(v0, a, p)
    worst = []
    for Vc in subspaces(4, p):
        Vfull = np.zeros((Vc.shape[0], 5), dtype=np.int64)
        Vfull[:, 1:] = Vc
        lhs = weight_def(np.vstack([v0, Vfull]), a, p)
        rhs = w0 + (weight_def(Vfull, a, p) if Vc.shape[0] else 0)
        if lhs != rhs:
            worst.append((Vc.tolist(), lhs, rhs))
    print(f"   contrast, non-coordinate V0 = span(e1+e5) (weight {w0}) in {a}: additivity fails for {len(worst)} V' "
          f"(e.g. {worst[0] if worst else None}); subadditivity lhs <= rhs violated: "
          f"{sum(1 for x in worst if x[1] > x[2])}")

    print("\n== B. Independent reproduction of v0.1.0 full kernels (S = empty), p = 3 ==")
    for a, note in [((2, 2, 2, 1), "v0.1.0 log: dim 20, Gram rank 0"),
                    ((1, 1, 1, 1, 1), "v0.1.0 log: dim 86, Gram rank 51"),
                    ((3, 3, 3, 1, 1), "v0.1.0 log: dim 50, Gram rank 0"),
                    ((3, 3, 2, 2, 1), "v0.1.0 log: dim 63, Gram rank 9 (Open question 1 group)")]:
        d = restricted_system(a, (), p)
        show(d, note)
        if a == (3, 3, 2, 2, 1):
            K, Z = d['K'], d['Z']
            sub = Z[:, 4] == 0                     # lines inside V0^perp = {y_5 = 0}
            Gs = (K[:, sub] @ K[:, sub].T) % p
            print(f"   Corollary 3: full kernel K of (3,3,2,2,1), quadratic form summed over {{y_5=0}} only: Gram rank = {rank(Gs, p)}"
                  f" (Corollary 3 predicts 0; summed over all of F_3^5 it is {d['gram_rank']})")

    print("\n== C. Restricted kernels where Proposition 5.12 applies (prediction: ISOTROPIC), p = 3 ==")
    for a, S, note in [((2, 2, 2, 2, 1), (4,), "Corollary 3: a1+a5 = 3 <= alpha-1 = 3"),
                       ((3, 3, 2, 2, 1), (4,), "Corollary 3: order-p^11 group left open by version 0.1.0"),
                       ((3, 3, 3, 3, 1), (4,), "Corollary 3"),
                       ((3, 3, 3, 2, 1, 1), (4, 5), "Remark 5.14"),
                       ((4, 4, 3, 2, 1, 1), (4, 5), "Remark 5.14"),
                       ((4, 4, 3, 3, 2, 1), (4, 5), "S = parts (2,1)"),
                       ((4, 4, 4, 2, 2, 1), (5,), "S = part 1, needs I = parts (2,2), r' = 5")]:
        d = restricted_system(a, S, p)
        show(d, note)

    print("\n== D. Restricted kernels where Proposition 5.12 does NOT apply (information only), p = 3 ==")
    for a, S, note in [((3, 3, 2, 2, 2, 1), (5,), "Remark 5.11 control"),
                       ((3, 3, 2, 2, 2, 1), (4, 5), "Remark 5.11 control"),
                       ((2, 2, 2, 1, 1, 1), (5,), "Remark 5.11 control"),
                       ((2, 2, 2, 1, 1, 1), (4, 5), "Remark 5.11 control"),
                       ((3, 3, 2, 1, 1, 1), (5,), "Remark 5.11 control"),
                       ((3, 3, 2, 1, 1, 1), (3, 4, 5), "Remark 5.11 control, r' = 3")]:
        d = restricted_system(a, S, p)
        show(d, note)

    print("\n== E. p = 7: (2,2,2,2,1), S = {5} (prediction: ISOTROPIC) ==")
    d = restricted_system((2, 2, 2, 2, 1), (4,), 7)
    show(d, "Corollary 3 at p = 7")


if __name__ == "__main__":
    main()
