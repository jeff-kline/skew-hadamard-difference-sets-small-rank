Size estimates (written before running coldcheck.py):
- model check on C9^3xC3 (2187 pts), C9^2xC3^3 (2187), C49xC7 (343): enumerate all characters (<= 2187), cyclic subgroups by canonical generator; one FFT each. < 5 CPU-s.
- P_K = h + T_K for all 13 hyperplanes K of pG on C9^3xC3: 13 x 2187 x 27 adds. < 2 CPU-s.
- T2 Step 1.2 / 1.3 on C9^2xC3^3: 13 planes Q x 2187 points. < 2 CPU-s.
- Lemma L lattice facts for p <= 43 (p = 3 mod 4): (p+1)x(p+1) Gram, evaluation rank mod p. < 2 CPU-s.
- Counting identities for p = 3 mod 4 < 10^4 (integer arithmetic). < 2 CPU-s.
Cap: 60 CPU-s total.
