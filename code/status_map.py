"""Status of the non-elementary abelian p-groups of order p^m (m odd), p = 3 mod 4,
under the results as stated in the paper (Figure 1 and the README table).

Usage: status_map.py [max_m]    (default 15)

A group is the partition a = (a_1 >= ... >= a_r) of m; its order is p^m.
Classes, in this order of precedence:
  E  excluded by earlier results: the exponent bound of Chen, Xiang and Sehgal
     (exponent p^s with s >= 2 needs m >= 4s - 1) or the equal-factor theorem of
     Camion and Mann (a_1 = a_2);
  T  excluded by Theorems 1-4 of the paper, and not by E;
  P  excluded by Proposition 5.10 (conditions (T) and (P) for some I), and by
     neither E nor T;
  Q  excluded by Proposition 5.12 (Proposition 5.10 applied to the parts outside
     a nonempty set S of factors with w(S) <= alpha - 1, budget alpha - w(S)),
     and by none of E, T, P; this class contains the groups that Theorems 5 and 6
     and Corollaries 3 and 4 exclude in addition to Theorems 1-4;
  O  excluded by none of these.
The conditions do not involve p, so the counts hold for every p = 3 mod 4.
"""
import sys
from collections import defaultdict
from itertools import combinations


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def earlier(a, m):
    s = a[0]
    if len(a) == 1:
        return True  # cyclic with s >= 2: a_1 = a_2 fails
    return m < 4 * s - 1 or a[0] != a[1]


def theorems(a, m):
    r = len(a)
    alpha = (m - 1) // 2
    s = a[0]
    if r <= 4:
        return True  # Theorem 1
    if s >= 2 and a == (s, s) + (1,) * (2 * s - 1):
        return True  # Theorem 2
    if r == 5 and a[0] + a[3] <= alpha - 1:
        return True  # Theorem 3
    if r == 6:
        if a[0] + a[1] <= alpha - 1:
            return True  # Theorem 4(a)
        if a[0] + a[3] + a[4] <= alpha - 1:
            return True  # Theorem 4(b)
        if a[0] + a[2] <= alpha - 1 and a[2] + a[3] + a[4] <= alpha - 1:
            return True  # Theorem 4(c)
    return False


def t(b, u):
    """Sum of the u largest entries of the nonincreasing list b."""
    return sum(b[:u])


def prop_510_for(a, alpha, I):
    r, k = len(a), len(I)
    aI = sorted((a[i] for i in I), reverse=True)
    U = []
    for c in range(r):  # c = 0, ..., r-1
        ok = [u for u in range(c + 1) if t(a, u) + t(aI, c - u) <= alpha - 1]
        if not ok:
            break
        U.append(max(ok))
    if not U:
        return False
    h = len(U) - 1
    c0 = max(c for c in range(h + 1) if U[c] == c)
    if c0 + h + 2 < r:  # (T)
        return False
    for c in range(c0 + 1, h + 1):  # (P)
        for cp in range(c, h + 1):
            if c + cp <= r - 1 and U[c] + U[cp] < r - 1 - k:
                return False
    return True


def prop_510(a, m):
    alpha = (m - 1) // 2
    if alpha < 1:
        return False
    r = len(a)
    for k in range(r + 1):
        for I in combinations(range(r), k):
            if prop_510_for(a, alpha, I):
                return True
    return False


def _multisets(cnt):
    keys = sorted(cnt)
    out = [{}]
    for k in keys:
        out = [{**d, k: j} for d in out for j in range(cnt[k] + 1)]
    return out


def prop_Q(a, m):
    """Proposition 5.12 with S nonempty. prop_510_for depends on S and I only through
    the multisets of parts they select, so one representative per multiset suffices."""
    alpha = (m - 1) // 2
    cnt = defaultdict(int)
    for x in a:
        cnt[x] += 1
    for take in _multisets(cnt):
        wS = sum(k * v for k, v in take.items())
        if wS == 0 or wS > alpha - 1:
            continue
        rest = []
        for k in sorted(cnt, reverse=True):
            rest += [k] * (cnt[k] - take[k])
        ccnt = defaultdict(int)
        for x in rest:
            ccnt[x] += 1
        for itake in _multisets(ccnt):
            I, used = [], defaultdict(int)
            for i, x in enumerate(rest):
                if used[x] < itake[x]:
                    I.append(i)
                    used[x] += 1
            if prop_510_for(rest, alpha - wS, tuple(I)):
                return True
    return False


def classify(a, m):
    if earlier(a, m):
        return "E"
    if theorems(a, m):
        return "T"
    if prop_510(a, m):
        return "P"
    if prop_Q(a, m):
        return "Q"
    return "O"


max_m = int(sys.argv[1]) if len(sys.argv) > 1 else 15

print("Census by order p^m and rank (rank 7 means rank >= 7); counts E/T/P/Q/O")
wedge = defaultdict(lambda: defaultdict(int))  # rank <= 6: (s, m) -> class counts
for m in range(3, max_m + 1, 2):
    tally = defaultdict(lambda: defaultdict(int))
    lists = defaultdict(list)
    for a in partitions(m):
        if a[0] == 1:
            continue  # elementary abelian: Paley
        cls = classify(a, m)
        tally[min(len(a), 7)][cls] += 1
        if cls in "PQO":
            lists[cls].append(a)
        if len(a) <= 6:
            wedge[(a[0], m)][cls] += 1
    row = "  ".join(
        f"r{k}:" + "/".join(str(tally[k][c]) for c in "ETPQO") for k in sorted(tally))
    print(f"m={m:2d}  {row}")
    print(f"      Prop 5.10 only: {lists['P']}")
    print(f"      Prop 5.12 only: {lists['Q']}")
    print(f"      open: {lists['O']}")

print()
print("Rank <= 6, by exponent p^s and order p^m: E/T/P/Q/O counts ('-' = no group)")
for m in range(7, max_m + 1, 2):
    cells = []
    for s in range(2, (max_m + 1) // 4 + 2):
        d = wedge.get((s, m))
        cells.append(f"s={s}:" + ("-" if not d else "/".join(str(d[c]) for c in "ETPQO")))
    print(f"m={m:2d}  " + "  ".join(cells))
