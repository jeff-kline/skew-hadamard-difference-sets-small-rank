"""Validator's independent implementation of Theorem G (round-02 report, Section 3) and Corollary R6.

Written from the statement in 02-report.md, not from the prover's criterion.py.
Checks:
  1. rank 4, R2-surviving (a1+a2 <= alpha+1), m <= 29: G  <=>  a1 <= alpha-1
  2. rank 5, R2-surviving, m <= 29: G <=> a1<=alpha-1 and (a1+a4<=alpha-1 or a2+a3<=alpha-1);
     on a1=a2: G <=> a1+a4 <= alpha-1 (paper Theorem 3)
  3. rank 6, R2-surviving, m <= 39: G <=> R6 = a1<=alpha-1 and ((a)|(b)|(c)|(d))
  4. smallest-k choice of I is optimal: G over all subsets I == G over k-smallest
  5. elementary abelian C_p^r, r odd <= 25: not claimed
  6. controls not claimed
  7. list of rank-6 types, m <= 15, a1=a2=s>=2, m >= 4s-1, with verdicts
"""
import itertools


def t(lst, u):
    return sum(sorted(lst, reverse=True)[:u])


def G_with_I(a, I):
    a = list(a)
    r, m = len(a), sum(a)
    if m % 2 == 0:
        return False
    alpha = (m - 1) // 2
    if alpha < 1:
        return False
    cap = alpha - 1
    k = len(I)
    aI = [a[i] for i in I]
    U = []
    for c in range(r):
        cands = [u for u in range(c + 1) if t(a, u) + t(aI, c - u) <= cap]
        if not cands:
            break
        U.append(max(cands))
    h = len(U) - 1
    c0 = max(c for c in range(h + 1) if U[c] == c)
    if c0 + h + 2 < r:
        return False
    for c in range(c0 + 1, h + 1):
        for cp in range(c, h + 1):
            if c + cp <= r - 1 and U[c] + U[cp] < r - 1 - k:
                return False
    return True


def G_small(a):
    a = sorted(a, reverse=True)
    r = len(a)
    return [k for k in range(r + 1) if G_with_I(a, list(range(r - k, r)))]


def G_any(a):
    a = sorted(a, reverse=True)
    r = len(a)
    for k in range(r + 1):
        for I in itertools.combinations(range(r), k):
            if G_with_I(a, list(I)):
                return True
    return False


def parts(m, r, mx=None):
    if mx is None:
        mx = m
    if r == 0:
        if m == 0:
            yield ()
        return
    for x in range(min(m - (r - 1), mx), (m + r - 1) // r - 1, -1):
        for rest in parts(m - x, r - 1, x):
            yield (x,) + rest


def R6(a):
    a1, a2, a3, a4, a5, a6 = a
    al = (sum(a) - 1) // 2
    cap = al - 1
    conds = {'a': a1 + a2 <= cap, 'b': a1 + a4 + a5 <= cap,
             'c': a1 + a3 <= cap and a3 + a4 + a5 <= cap, 'd': a2 + a3 + a4 <= cap}
    return (a1 <= cap and any(conds.values())), [x for x in 'abcd' if conds[x]]


def r2(a):
    al = (sum(a) - 1) // 2
    return al >= 1 and a[0] + a[1] <= al + 1


fails = 0


def check(name, ok, detail=''):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name + (' ' + detail if detail else ''), flush=True)
    if not ok:
        fails += 1


# 1 rank 4
bad = []
for m in range(5, 30, 2):
    for a in parts(m, 4):
        if not r2(a):
            continue
        al = (m - 1) // 2
        if bool(G_small(a)) != (a[0] <= al - 1):
            bad.append(a)
check('rank4: G <=> a1<=alpha-1 on R2-surviving, m<=29', not bad, str(bad[:5]))

# 2 rank 5
bad, bad55 = [], []
for m in range(5, 30, 2):
    for a in parts(m, 5):
        if not r2(a):
            continue
        al = (m - 1) // 2
        cap = al - 1
        g = bool(G_small(a))
        pred = a[0] <= cap and (a[0] + a[3] <= cap or a[1] + a[2] <= cap)
        if g != pred:
            bad.append(a)
        if a[0] == a[1] and g != (a[0] + a[3] <= cap):
            bad55.append(a)
check('rank5: G <=> a1<=al-1 & (a1+a4<=al-1 | a2+a3<=al-1), m<=29', not bad, str(bad[:5]))
check('rank5, a1=a2: G <=> Theorem 3 (a1+a4<=al-1), m<=29', not bad55, str(bad55[:5]))

# 3 rank 6
bad, n_claim, n_tot = [], 0, 0
for m in range(7, 40, 2):
    for a in parts(m, 6):
        if not r2(a):
            continue
        n_tot += 1
        g = bool(G_small(a))
        n_claim += g
        if g != R6(a)[0]:
            bad.append(a)
check('rank6: G <=> R6, R2-surviving m<=39 (%d claimed of %d)' % (n_claim, n_tot), not bad, str(bad[:5]))

# rank 6 over ALL types (not only R2-surviving): does G ever claim a non-R2 type differently from R6?
bad_all = []
for m in range(7, 32, 2):
    for a in parts(m, 6):
        if bool(G_small(a)) != R6(a)[0]:
            bad_all.append(a)
print('INFO rank6 all types m<=31: G vs R6 disagreements:', len(bad_all), 'all non-R2:', all(not r2(a) for a in bad_all), 'G-claims-R6-not:', sum(1 for a in bad_all if G_small(a)), bad_all[:6])

# 4 smallest-k optimal (sampled: ranks 4-6, m <= 21)
bad = []
for r in (4, 5, 6):
    for m in range(5, 22, 2):
        for a in parts(m, r):
            if bool(G_small(a)) != G_any(a):
                bad.append(a)
check('G over all subsets I == G over k-smallest I (ranks 4-6, m<=21)', not bad, str(bad[:5]))

# 5 elementary
bad = [r for r in range(1, 26, 2) if G_small((1,) * r)]
check('no elementary C_p^r (r odd <= 25) claimed (all k; subsets equivalent by symmetry)', not bad, str(bad))

# 6 controls
controls = [(4, 4, 3, 2, 1, 1), (3, 3, 3, 2, 1, 1), (3, 3, 2, 2, 2, 1), (2, 2, 2, 1, 1, 1), (3, 3, 2, 1, 1, 1), (1,) * 7]
for a in controls:
    check('control %s not claimed (any I)' % (a,), not G_any(a))

targets = [(4, 4, 4, 1, 1, 1), (4, 4, 2, 2, 2, 1), (3, 3, 3, 3, 2, 1), (3, 3, 3, 2, 2, 2)]
for a in targets:
    check('target %s claimed; R6 conds %s; G works for k in %s' % (a, R6(a)[1], G_small(a)), bool(G_small(a)) and R6(a)[0])

# simplification on a1=a2: R6 <=> (a)|(b)|(c) without the a1<=alpha-1 clause
bad = []
for m in range(7, 60, 2):
    for a in parts(m, 6):
        if a[0] != a[1]:
            continue
        al = (m - 1) // 2
        cap = al - 1
        a1, a2, a3, a4, a5, a6 = a
        simp = (a1 + a2 <= cap) or (a1 + a4 + a5 <= cap) or (a1 + a3 <= cap and a3 + a4 + a5 <= cap)
        if simp != R6(a)[0]:
            bad.append(a)
check('a1=a2: R6 <=> (a)|(b)|(c) (no separate a1<=al-1), m<=59', not bad, str(bad[:5]))
# is any of (a),(b),(c) redundant on a1=a2?
for drop in 'abc':
    ex = None
    for m in range(7, 60, 2):
        for a in parts(m, 6):
            if a[0] != a[1]:
                continue
            ok, cs = R6(a)
            cs = [x for x in cs if x != 'd']
            if cs == [drop]:
                ex = a
                break
        if ex:
            break
    print('INFO a1=a2: example covered only by (%s): %s' % (drop, ex))

# 7 list: rank 6, m<=15, a1=a2=s>=2, m>=4s-1
print('\nRank-6 types, m<=15 odd, a1=a2=s>=2, m>=4s-1 (not excluded by exponent bound / equal-factor theorem):')
for m in range(7, 16, 2):
    for a in parts(m, 6):
        s = a[0]
        if s < 2 or a[1] != s or m < 4 * s - 1:
            continue
        ok, cs = R6(a)
        g = bool(G_small(a))
        where = 'boundary' if m == 4 * s - 1 else ('m=4s+1' if m == 4 * s + 1 else 'm>=4s+3')
        print('  %s m=%d s=%d %s: R6=%s %s  G=%s' % (a, m, s, where, ok, cs, g))

print('\nALL CHECKS PASS' if fails == 0 else '\n%d FAILURES' % fails)
