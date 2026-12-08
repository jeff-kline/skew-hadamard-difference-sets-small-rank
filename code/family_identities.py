"""Exact integer checks of the counting identities in the proof of Theorem 2 (Section 6).

For s = 2..12 and p in {3, 7, 11, 19, 23, 31}: n = 2s-1 = dim L_0, r = 2s+1 = rank, N_k = (p^k-1)/(p-1).
  (budget)  N_r p^{r-1} (p-1) = N_n p^2 p^{n-1} (p-1) + (p^r - p^n) p^{2s}   [global Parseval = L_0 part + off-L_0 minimum]
  (coset)   N_n p p^{2s-2} = p^{2n-1} + N_{n-1} T^2  has the unique solution T^2 = p^n = p^{2s-1}, not a square.
Usage: python -I code/family_identities.py
"""
from math import isqrt

ok = True
for s in range(2, 13):
    n, r = 2 * s - 1, 2 * s + 1
    for p in (3, 7, 11, 19, 23, 31):
        N = lambda k: (p ** k - 1) // (p - 1)
        lhs = N(r) * p ** (r - 1) * (p - 1)
        rhs = N(n) * p ** 2 * p ** (n - 1) * (p - 1) + (p ** r - p ** n) * p ** (2 * s)
        num = N(n) * p * p ** (2 * s - 2) - p ** (2 * n - 1)
        T2, rem = divmod(num, N(n - 1))
        good = lhs == rhs and rem == 0 and T2 == p ** n and isqrt(T2) ** 2 != T2
        ok &= good
        print(f"s={s:2d} p={p:2d}: budget {'tight' if lhs == rhs else 'FAIL'}; T^2 = p^{n} {'yes' if T2 == p ** n and rem == 0 else 'NO'}; square {isqrt(T2) ** 2 == T2}")
print("ALL PASS" if ok else "FAIL")
