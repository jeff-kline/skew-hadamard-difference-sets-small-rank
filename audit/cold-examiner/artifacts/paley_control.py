"""Positive control for the forward direction of the sign model: Paley SHDS in C_p^3 (GF(p^3)).
Checks D is skew, a difference set, and fhat(chi) = +-gamma with fhat(chi^u) = eps_C (u/p) gamma."""
import itertools, sys
import numpy as np

p = int(sys.argv[1])


def mul(a, b, mod):  # polynomials over F_p as tuples (c0,c1,c2), modulus x^3 = -(m0 + m1 x + m2 x^2)
    prod = [0] * 5
    for i in range(3):
        for j in range(3):
            prod[i + j] = (prod[i + j] + a[i] * b[j]) % p
    for k in (4, 3):
        c = prod[k]
        if c:
            prod[k] = 0
            for t in range(3):
                prod[k - 3 + t] = (prod[k - 3 + t] - c * mod[t]) % p
    return tuple(prod[:3])


for mod in itertools.product(range(p), repeat=3):
    if all((r**3 + mod[2] * r * r + mod[1] * r + mod[0]) % p for r in range(p)):
        break
elems = [e for e in itertools.product(range(p), repeat=3) if any(e)]
D = {mul(e, e, mod) for e in elems}
assert len(D) == (p**3 - 1) // 2
neg = {tuple((-c) % p for c in e) for e in D}
assert not (D & neg) and len(D | neg) == p**3 - 1
f = np.zeros((p, p, p))
for e in neg:
    f[e] = 1
for e in D:
    f[e] = -1
# difference-set check via autocorrelation of indicator
ind = np.zeros((p, p, p))
for e in D:
    ind[e] = 1
F = np.fft.fftn(ind)
auto = np.fft.ifftn(F * np.conj(F)).real
lam = (p**3 - 3) // 4
offzero = np.round(auto).astype(int)
offzero[0, 0, 0] = lam
assert np.all(offzero == lam), "not a difference set"
fh = np.fft.fftn(f)  # sum_x f(x) exp(-2 pi i a.x/p)  = fhat(chi_{-a}); sign convention irrelevant for +-gamma test
L = [0] + [1 if pow(a, (p - 1) // 2, p) == 1 else -1 for a in range(1, p)]
g = sum(L[a] * np.exp(2j * np.pi * a / p) for a in range(1, p))
gamma = p * g
ok = True
for a in itertools.product(range(p), repeat=3):
    if not any(a):
        continue
    r = fh[a] / gamma
    if abs(abs(r) - 1) > 1e-9 or abs(r.imag) > 1e-9:
        ok = False
    for u in range(1, p):
        b = tuple((u * ai) % p for ai in a)
        if abs(fh[b] - L[u] * fh[a]) > 1e-8:
            ok = False
print(f"Paley C_{p}^3 control: skew + difference set (lambda={lam}) + fhat = eps (u/p) gamma: {'PASS' if ok else 'FAIL'}")
