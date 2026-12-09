> Saved by the coordinator from L1's hand-back message (L1's own write was refused by the harness), 2026-12-09.

# L1 report: prover and writer (Claude Opus 5.5), 2026-12-09

All six statements are proved: S1, S2 (in a more general form), S3, S4, S5 for all exponents, and S6. The harness refused the write of `L1/REPORT.md` because subagents may not write report files, so this message is the report; please save it as `L1/REPORT.md`.

Sources read in full: BRIEF.md, STATEMENTS.md, `paper/main.tex` (v0.1.0) and `code/status_map.py`. I did not open SCREEN.md and did not run the coordinator's scripts. My own script reproduces their census figure (see the census section). Nothing outside `L1/` was edited.

Files in `<workspace>`:
- `draft.tex`: the LaTeX draft. It compiles without errors in a stub preamble with the paper's macros.
- `qcrit.py`, `qcrit.log`, `qcrit_small.log`: my own implementation of Proposition 5.10 and Proposition Q, with the checks.
- `trap4_iso.py`, `trap4_iso.log`: the trap-4 computation.

## Verdicts

| Statement | Verdict | External inputs |
|---|---|---|
| S1 (Proposition Q) | PROVED | none beyond v0.1.0 Sections 2–5 |
| S2 (rank 5, a_1+a_5 ≤ α−1) | PROVED, and generalized to every rank r ≥ 4 (Corollary R4) | none |
| S3 (rank 5 ⇒ C_p^5) | PROVED, by two independent routes | Route A: the equal-factor theorem only. Route B: the CXS exponent bound only. Both use Theorem 2 with s=2. |
| S4 (C_{p^2}^k × C_p) | PROVED for all k ≥ 2 and all p | none |
| S5 (rank ≤ 6) | PROVED for all exponents | the equal-factor theorem, which v0.1.0 Corollary 2 already relies on |
| S6 (no C_p^m excluded) | PROVED by a direct combinatorial argument | none |

## S1. Proposition Q: PROVED

**Setup.** Let S ⊆ {1..r}, C its complement, r' = |C|, w(S) = Σ_S a_i ≤ α−1, and α' = α − w(S) ≥ 1. Let X_S = span(ē_i : i∈S).

**(a) C ≠ ∅ holds automatically.** w({1..r}) = 2α+1 > α−1. Hence r' ≥ 1. This is where "C ≠ ∅" enters: in P5, p^{r'} − 1 ≡ −1 needs r' ≥ 1.

**(b) The restricted sign function.** Let ε'(z) = ε(0_S, z) for z ∈ F_p^C ≅ X_S^⊥ = {y : y_S = 0}. Then:
- ε'(0) = 0;
- ε'(z) = ±1 for z ≠ 0;
- ε'(tz) = (t/p) ε'(z), by Proposition 2.1(b).

**(c) Weights (trap 1).** Only two facts are used.
- *Subadditivity.* w(A+B) ≤ w(A) + w(B) for all subspaces, because each dim π_k is subadditive.
- *Coordinate bound.* w(X_S) ≤ Σ_S a_i, from the level bound.

The additivity in trap 1, w(X_S ⊕ V') = w(X_S) + w(V') for V' ≤ X_C, is true: T_{k−1} is a coordinate subspace, so the intersection splits. But the proof does not use it, and it is not extended to any other V0.

For V' ≤ X_C we have V' ∩ T_{k−1} = V' ∩ (T_{k−1} ∩ X_C), and T_{k−1} ∩ X_C is the flag of the parts a_C. So the weight of V' is the weight for the parts a_C. Lemma W then holds inside X_C: for v_1..v_u ∈ X_C and l_1..l_j ∈ X_I with I ⊆ C, the span has weight ≤ t_u(a_C) + t_j(a_I).

**(d) Restricted P1 (trap 2).** Take V' ≤ X_C with w(V') ≤ α'−1 and put V = X_S + V'. Then w(V) ≤ α−1, so Lemmas R and P1 apply to V in G.
- V^⊥ = {y : y_S = 0, y_C ∈ V'^⊥}, so the P1 sum over W = V^⊥ lies in {y_S = 0}.
- Taking β supported on C, |β| = d, gives Σ_{z∈V'^⊥} ε'(z) z^β = 0.

**(e) The remaining lemmas hold for ε' on F_p^{r'}, with r' in place of r.**
- **P2.** Its proof uses only (b). The layers are c ∈ {0..r'−1}.
- **P3.** Holds with sign (−1)^{r'}.
- **P5.** Σ ε'^2 = p^{r'} − 1 ≡ −1.
- **M.** Holds for I_j ⊆ C, via 1_{V'^⊥}(z) = Π_j (1 − (v_j·z)^{2d}) on F_p^{r'} and (d).

**(f) Where r, a and α enter the proof of Proposition 5.10 (trap 3).** I checked every occurrence. In the restricted run each reads as follows.
- **Definitions.** U_c = max{u ≤ c : t_u(a_C) + t_{c−u}(a_I) ≤ α'−1}; h ≤ r'−1; U_0 = 0 because α' ≥ 1. This is where w(S) ≤ α−1 enters.
- **Step 0.** "U_c = c for c ≤ c0" uses t_c(a_C) ≤ t_{c0}(a_C) ≤ α'−1. "U nonincreasing on (c0, h]" uses t_{c−1−u}(a_I) ≤ t_{c−u}(a_I).
- **Step 1.**
  - For e of layer c, |e| = (2r'−1−2c)d and |θ| = (2c+1)d.
  - θ_I = 2dk − e_I ≥ 2dj.
  - Use u copies of X_C and j copies of X_I. Their span has weight ≤ t_u(a_C) + t_j(a_I) ≤ α'−1; then apply restricted Lemma M.
  - (∗) on F_p^{r'}, with |e'+θ| = 2dr' + 2d(c−c').
- **Step 2.**
  - P5 gives −1 and P3 gives the sign (−1)^{r'}.
  - |e+e'| = 2dr' + 2dn with n = r'−1−c−c'.
  - (T) is used with r', and (P) with r' and k = |I|.
- **What the proof does not use.** It never uses Σ a_i = 2α+1; Lemma codim, which needs it, is not invoked. This matters because the data (a_C, α') do not satisfy Σ a_C = 2α'+1.

So the proof of Proposition 5.10 runs verbatim and gives Σ ε'^2 = 0 ≠ −1. ∎

**Sanity checks (PROVED).**
- S = ∅ gives Proposition 5.10.
- |C| ∈ {1, 2} with I = ∅: the criterion always holds. This agrees with Lemma codim (codimension ≥ 3).
- |C| = 3: the best condition is a_1 + a_3 ≥ α+2, which is impossible under Proposition R2. So |C| = 3 adds nothing.

### Trap 4: no conflict (PROVED; illustrated by a computation)

The restricted test is not stronger in linear content: it uses a subset of the congruences. It tests a different quadratic form.

- A genuine sign vector has q_W(ε) = Σ_{lines of W} ε² ≡ 1 (mod p) for every nonzero subspace W ≤ Ḡ*.
- The v0.1.0 isotropy test checks only W = Ḡ*.
- Steps 1–2 use only the linear congruences and homogeneity; only the final "≠ −1" uses ±1. So every F_p-solution of the restricted congruences has Σ ε'² = 0, and q_{X_S^⊥} ∘ res vanishes on the full kernel K, while q itself need not.

For (3,3,3,2,1,1) and (4,4,3,2,1,1), Corollary R4 applies with S = the two C_p factors. The restricted system is then the rank-four system on W = {y_5 = y_6 = 0} ≅ F_p^4, the same for both groups.

- COMPUTED (`trap4_iso.log`, p = 3): 40 line variables, 164 rows; the kernel has dimension 20 and q_W is totally isotropic on it.
- CITED from v0.1.0 `evidence/poly_screen_p3_rank56.log` ("all allowed"): the full kernels have Gram rank 24 and 12 for q.

Both hold together. The kernel vectors with q ≠ 0 all have q_W = 0, so none of them is a sign vector.

## S2: PROVED, with a more general form

**Corollary R4.** Let p ≡ 3 (mod 4), r ≥ 4 and a_1 + a_5 + … + a_r ≤ α−1 (equivalently a_2 + a_3 + a_4 ≥ α+2). Then G contains no SHDS.

*Proof.* Take S = {5..r} and I = ∅.
- α' ≥ a_1 + 1.
- With I = ∅, u = 0 is always admissible, so h = 3.
- t_1(a_C) = a_1 ≤ α'−1, so U_1 = 1 and c0 ≥ 1.
- (T): c0 + h + 2 ≥ 6 ≥ 4.
- (P) is vacuous: c ≥ 2 gives c + c' ≥ 4 > r'−1 = 3. ∎

S2 is the case r = 5, with S = {5}. It strictly contains v0.1.0 Theorem 3, since a_5 ≤ a_4. For r = 4 it is Theorem 1's case a_1 ≤ α−1.

**This is the best statement with |C| = 4 (PROVED).** There are two ways (T) and (P) can hold.
- c0 ≥ 1, i.e. w(S) + a_{C,1} ≤ α−1, for any I.
- c0 = 0. Then all U_c = 0, so h ≥ 2 and k ≥ 3, i.e. w(S) + a_{C,2} + a_{C,3} ≤ α−1.

Optimizing over C, the first condition becomes a_2 + a_3 + a_4 ≥ α+2. The second becomes a_1 + a_4 ≥ α+2, which is impossible under Proposition R2.

**Recommendation:** state Corollary R4 for every rank and derive S2 from it.

COMPUTED: the hypothesis implies Q with S = {5..r}, I = ∅ for 2382 partitions of rank 4–8 with m ≤ 31.

## S3: PROVED

**Setup.** v = p^m ≡ 3 (mod 4) gives p ≡ 3 (mod 4) and m odd. This is elementary; the Johnsen / Camion–Mann order theorem is not needed for a p-group. Also α ≥ 2. Exponent p gives C_p^5, so let s ≥ 2. Corollary R4 gives (†) a_1 + a_5 ≥ α.

**Route A (equal-factor theorem; no CXS).**
1. The equal-factor theorem gives a_1 = a_2 = s.
2. (†) becomes a_3 + a_4 ≤ a_5 + 1, which forces a_3 = a_4 = a_5 = 1. So G = C_{p^s}^2 × C_p^3 with α = s+1.
3. Proposition R2 gives 2s ≤ s+2, so s = 2. Theorem 2 with s=2 excludes C_{p^2}^2 × C_p^3.

**Route B (CXS; no equal-factor theorem).**
1. CXS gives α ≥ 2s−1. With (†), a_5 ≥ s−1.
2. If a_5 = s, then G = C_{p^s}^5, and 2s ≥ (5s−1)/2 forces s ≤ 1. Contradiction.
3. If a_5 = s−1, then m = 4s−1 and a_2 + a_3 + a_4 = 2s with each part in {s−1, s}. This leaves two groups:
   - (2,2,1,1,1): Theorem 2.
   - (3,2,2,2,2), α = 5: Proposition 5.10 itself with I = {2,3,4,5}. Here U_1 = 1, U_2 = 0, U_3 is undefined, c0 = 1 and h = 2. (T) reads 5 ≥ 5, and (P) asks only 0 ≥ 0.

COMPUTED: every rank-5 group with a_1 > a_2 ≥ 2 in the CXS range, m ≤ 31, is excluded by Proposition 5.10 alone (S = ∅).

## S4: PROVED for all k ≥ 2 and all primes

For p ≢ 3 (mod 4) the order p^{2k+1} is not ≡ 3 (mod 4). So let p ≡ 3 (mod 4): α = k, a = (2^k, 1), and take I = ∅.

**k odd, S = ∅** (this is Proposition 5.10 itself).
- U_c = min(c, (k−1)/2), so c0 = (k−1)/2 and h = k.
- (T) holds.
- (P) is vacuous, since c + c' ≥ k+1 > r−1.

**k even, S = {the C_p factor}.**
- α' = k−1, a_C = (2^k), r' = k.
- U_c = min(c, (k−2)/2), so c0 = (k−2)/2 and h = k−1.
- (T) holds.
- (P) is vacuous, since c + c' ≥ k > r'−1.

With I = ∅ the other choice fails in each parity: at (P) with c = c' = (k−1)/2 (k odd, S = {C_p}) and with c = c' = k/2 (k even, S = ∅). The coordinator's finding is confirmed, now with a proof.

COMPUTED: k = 2..60, including the failures of the other choice.

## S5: PROVED for all exponents

1. **Ranks ≤ 4 and rank 5.** Theorem 1 and S3.
2. **Reduction in rank 6.** Rank 6 with exponent p is excluded, because m = 6 is even. Let s ≥ 2.
   - The equal-factor theorem gives a_1 = a_2 = s.
   - Proposition R2 gives m ≥ 4s−1 (Remark 3.6).
   - If m ≥ 4s+3, Theorem 4(a) applies.
   - So m = 4s ∓ 1, α ∈ {2s−1, 2s}, and Σ(a_3..a_6) = 2s ∓ 1.
3. **Corollary R4 case.** If a_5 + a_6 ≤ α−1−s, Corollary R4 applies (S = {5,6}, I = ∅).
4. **Otherwise.** Since a_5 + a_6 ≤ a_3 + a_4, we get a_5 + a_6 = α−s and a_3 + a_4 = α−s+1. Monotonicity then pins (a_3, a_4, a_5, a_6):

| | m = 4s−1 | m = 4s+1 |
|---|---|---|
| s = 2t | (t,t,t,t−1), t ≥ 2 | (t+1,t,t,t) |
| s = 2t+1 | (t+1,t,t,t) | (t+1,t+1,t+1,t) |

5. **Theorem 4(c) for t ≥ 2.** In every cell, Theorem 4(c) (S = ∅, I = {3,4,5,6}) holds for t ≥ 2. The two conditions are a_1 + a_3 ≤ α−1 and a_3 + a_4 + a_5 ≤ α−1:

| cell | a_1 + a_3 ≤ α−1 | a_3 + a_4 + a_5 ≤ α−1 |
|---|---|---|
| s=2t, m=4s−1 | 3t ≤ 4t−2 | 3t ≤ 4t−2 |
| s=2t, m=4s+1 | 3t+1 ≤ 4t−1 | 3t+1 ≤ 4t−1 |
| s=2t+1, m=4s−1 | 3t+2 ≤ 4t | 3t+1 ≤ 4t |
| s=2t+1, m=4s+1 | 3t+2 ≤ 4t+1 | 3t+3 ≤ 4t+1 |

6. **The three exceptions.** At t = 1 the three remaining cells are exactly the three groups in S5. ∎

**Explicit (S, I) as functions of the parts:**
- (∅, ∅) when m ≥ 4s+3;
- ({5,6}, ∅) when a_5 + a_6 ≤ α−1−s;
- (∅, {3,4,5,6}) otherwise, for t ≥ 2.

COMPUTED, s ≤ 30: the groups not covered by these explicit choices are exactly the groups a full (S, I) search does not exclude, namely {(2,2,2,1,1,1), (3,3,2,1,1,1), (3,3,2,2,2,1)}. So Proposition Q is exhausted in rank ≤ 6.

## S6: PROVED (directly; it also follows from S1 together with Paley)

Let a = (1^m), σ = |S| ≤ α−1, α' = α−σ and r' = 2α'+1+σ. Let k = |I|.

- U_c = c exactly for c ≤ α'−1, so c0 = α'−1.
- **If k ≥ α':** U_{α'} is undefined, so h = α'−1. Then (T) fails: 2α' < r'.
- **If k ≤ α'−1:** h = r'−1 and U_c = α'−1−k for c ≥ α'. The pair c = c' = α' is in the range of (P), and (P) would need −2−k ≥ σ, which fails. ∎

COMPUTED: m ≤ 31, using the full (S, I) search.

## Census (COMPUTED, my own code)

Among v0.1.0-open groups with m ≤ 17, my code finds **74 open, 17 closed by Q, 57 still open**. This matches the coordinator's figure. The list is in `qcrit.log`. Most closures use S made of C_p factors with I = ∅. Four use other choices:
- (4,4,4,2,2,1): S = {1}, I = {2,2};
- (4,4,3,3,2,1): S = {2,1};
- (4,4,2,2,2,2,1): S = {1}, I = {2,2,2,2};
- (4,4,4,3,1,1): S = {1,1}.

## draft.tex contents

A new subsection, "Coordinate quotients", placed after Proposition 5.10. It contains:
- Proposition Q, with the proof above;
- Remark Qdata (where the data enter) and Remark Qiso (trap 4);
- Corollary R4;
- Theorem rank5b (S3, Route A in the proof and Route B in a following paragraph);
- Corollary family2 (S4);
- Theorem rank6b (S5, with the table);
- Remark Qcontrols (S6).

## Notes

- **CPU use.** About 2.3 CPU-minutes in total, within the 3-minute cap.
  - A first `qcrit.py` run with oversized ranges used about 2 CPU-minutes before I stopped it; I confirmed no process was left.
  - The final runs took 18 s and under 1 s.
- **Dependence on external theorems.**
  - S3 and S5 depend on the equal-factor theorem in the same way v0.1.0 Corollary 2 does.
  - S3 Route B removes that dependence for rank five.
  - Whether rank six can be done with CXS alone is OPEN; I did not attempt it.
- **Decisions for you.**
  - Whether to keep v0.1.0 Theorem 3 as a pointer or retire it, since Corollary R4 supersedes it.
  - Figure 1 and the proof of Corollary 2 (which cites Theorem 3) need L4's recount.
