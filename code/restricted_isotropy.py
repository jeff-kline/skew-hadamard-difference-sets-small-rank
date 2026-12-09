"""Remark 5.14 (version 0.2.0).  For G = (3,3,3,2,1,1) and (4,4,3,2,1,1), S = {5,6} (the two C_p factors),
W = V0^perp = {y : y_5 = y_6 = 0} = F_p^4.  The congruences of Lemma 3.2 for V = X_S + V', V' in {0} or a line
of X_C (C = {1,2,3,4}), are allowed because w(S) + a_1 <= alpha - 1 (both groups: 2 + 3 <= 5, 2 + 4 <= 6).
They involve only the signs on lines of W.  Compute, at p = 3, the F_3-solution space K_W of these
congruences in the line variables of W and test whether q_W(x) = sum_{lines in W} x^2 vanishes on it.

The true kernel K (all allowed V of G) restricts into K_W, so q_W = 0 on K_W implies q_W o res = 0 on K,
while a genuine sign vector has q_W = #lines(W) = 40 = 1 mod 3.  (The full form q = sum over all 364 lines
of F_3^6 is NOT identically 0 on K: evidence/poly_screen_p3_rank56.log and poly_screen_p3.log, Remark 5.11.)

usage: restricted_isotropy.py     (pure Python, < 1 s)
"""
from itertools import product

p, r = 3, 4
reps = [v for v in product(range(p), repeat=r) if any(v) and [x for x in v if x][0] == 1]
n = len(reps)                                      # 40 lines of F_3^4
dot = lambda u, v: sum(x * y for x, y in zip(u, v)) % p

rows = []
for V in [None] + reps:                            # V' = 0 and the 40 lines of X_C = F_3^4
    perp = [i for i, y in enumerate(reps) if V is None or dot(V, y) == 0]
    for j in range(r):                             # Lemma 5.1, beta = e_j (d = 1): sum_{lines in V'^perp} eps * y_j
        rows.append([reps[i][j] if i in perp else 0 for i in range(n)])


def nullspace(M, n, p):
    M = [row[:] for row in M]
    piv, rk = [], 0
    for c in range(n):
        k = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if k is None:
            continue
        M[rk], M[k] = M[k], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i][fc]) % p
        basis.append(v)
    return basis


K = nullspace(rows, n, p)
for v in K:
    assert all(sum(a * b for a, b in zip(row, v)) % p == 0 for row in rows)
gram_nonzero = sum(1 for u in K for v in K if sum(a * b for a, b in zip(u, v)) % p)
print(f"p=3, W = F_3^4: {n} line variables, {len(rows)} rows, dim K_W = {len(K)}, "
      f"nonzero Gram entries of q_W on K_W = {gram_nonzero}")
print("q_W totally isotropic on K_W:", gram_nonzero == 0)
