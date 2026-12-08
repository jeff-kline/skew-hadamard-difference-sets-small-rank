"""Random test of Lemma W (report Sec. 2): w(span(v_1..v_u, l_1..l_j)) <= t_u(a) + t_j(a_I), l_i in X_I.
Also reports how often the bound is attained (tightness), p = 3 and p = 7."""
import random
from v_kernel import weight, tsum

random.seed(7)
viol, tight, tot = 0, 0, 0
for p in (3, 7):
    for trial in range(20000):
        r = random.randint(2, 7)
        a = sorted([random.randint(1, 6) for _ in range(r)], reverse=True)
        k = random.randint(0, r)
        I = sorted(random.sample(range(r), k))
        u = random.randint(0, 3)
        j = random.randint(0, 3) if k else 0
        vecs = [[random.randrange(p) for _ in range(r)] for _ in range(u)]
        for _ in range(j):
            vecs.append([random.randrange(p) if i in I else 0 for i in range(r)])
        vecs = [v for v in vecs if any(v)]
        w = weight(vecs, a, p) if vecs else 0
        bound = tsum(a, u) + tsum([a[i] for i in I], j)
        tot += 1
        viol += w > bound
        tight += w == bound
print(f"Lemma W random test: {tot} cases, violations={viol}, bound attained in {tight}")
