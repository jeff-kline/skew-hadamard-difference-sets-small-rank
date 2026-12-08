"""List rank-5 types a1=a2>=a3>=a4>=a5>=1 with odd sum m, a1>=2, m>=4*a1-1 (not excluded
by the exponent bound / equal-factor theorem), and a1+a4 <= alpha-1 (Prop 5.8)."""
import itertools
for m in range(7, 22, 2):
    alpha = (m - 1) // 2
    hits = []
    for a in itertools.product(range(1, m), repeat=5):
        if list(a) != sorted(a, reverse=True) or sum(a) != m:
            continue
        s = a[0]
        if s < 2 or a[1] != s or m < 4 * s - 1:
            continue
        if a[0] + a[3] <= alpha - 1:
            hits.append((a, "boundary" if m == 4 * s - 1 else "above"))
    if hits:
        print(m, hits)
