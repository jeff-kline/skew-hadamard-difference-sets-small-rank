> Saved by the coordinator from A1's hand-back (A1's own write was refused), 2026-12-09.

## A1 cold audit of skew-HDS small-rank v0.2.0: PASS WITH FIXES (no blockers)

**REPORT.md was not written.** The harness refused the Write call ("Subagents should return findings as text, not write report files"), and I did not try to get around that. The full report is below. Save it to <workspace> if you want it on disk.

All new proofs are correct and every new theorem and corollary holds as stated. One proof has an arithmetic slip that does not change its conclusion. One open question claims more than its evidence shows, and the figure caption and two attribution sentences need small corrections.

I checked by hand and with two scripts I wrote in that A1 directory (about 65 s of CPU in total, run with `nice -n 19` and `<venv python>`):
- `crit_check.py` (output in `crit_check.log`) is my own implementation of the (T)/(P) criterion of Propositions 5.10 and 5.12, written from the paper's definitions rather than from `status_map.py`.
- `rank4_kernel.py` (output in `rank4_kernel.log`) recomputes the numbers in Remark 5.14 at p = 3.

### Findings

**1. FIX, line 463 (proof of Theorem 5, case s = 3).**
- **Problem:** the text says "t_2(a)=6". With a = (3,2,2,2,2), t_2(a) = 3+2 = 5. The conclusion U_2 = 0 still holds because 5 > 4. Recomputed: U = (0,1,0), U_3 undefined, h = 2, c_0 = 1; (T) gives 5 ≥ 5 and (P) gives 0 ≥ 0.
- **Fix:** write "t_2(a)=5".

**2. FIX, line 565 (Section 8, item 1).**
- **Problem:** the sentence "the congruences modulo p of Lemma 3.2 do not suffice for the methods of this paper: for p=3 their solution space … is not totally isotropic, and Proposition 5.12 applies for no S and I" claims more than its evidence shows.
  - Remark 5.14 itself explains why it isn't decisive that the full form q has no isotropic solution space: a restricted form q_S can still vanish on the solution space K. In fact the sum of ε² over any subspace W ≤ Ḡ* is ≡ −1.
  - v0.1.0 gave exactly this evidence for C_{p^3}^2×C_{p^2}^2×C_p, and v0.2.0 now excludes that group using only the mod-p congruences.
  - What is actually established is narrower: (T) and (P) fail for every S and I. I re-verified this.
  - `restricted_kernel.log` section D tests only the restricted kernels for a few S, not q_S on the full K. I did not run that computation either; it is too heavy for this laptop.
  - As written, item 1 also conflicts with item 3, which says that question is open.
- **Fix:** reword to the narrower claim ("Proposition 5.12 applies for no S and I; for p=3 the full solution space is not totally isotropic for q; whether some q_S vanishes on it was not checked"), or run that check at p = 3 before keeping the stronger wording.

**3. FIX, line 146 (Figure 1 caption).**
- **Problem:** "each square or circle is one group". The new ◆ mark is neither, and it appears in 9 cells.
- **Fix:** "each square, diamond or circle".

**4. FIX, line 39 (abstract), with lines 92 and 161.**
- **Problem:** the abstract says the "Fourth" result uses the equal-factor theorem, but says nothing for "First". Its rank-five part (Theorem 5) needs either the exponent bound or the equal-factor theorem. The paper quotes the exponent bound secondhand too (line 110). Line 92 ("This settles rank five…") and line 161 ("this gives Theorems 5 and 6") likewise credit Proposition 5.12 alone. Line 98 states the dependence correctly.
- **Fix:** add something like "for rank five the proof uses the exponent bound of Chen, Xiang and Sehgal" to the abstract, and a matching qualifier at lines 92 and 161.

**5. NIT, line 501.**
- **Problem:** "no other result of this paper uses it" is inaccurate, because the second proof of Theorem 5 (line 466) uses the equal-factor theorem; line 104 correctly says "depends on". Also, "as Corollary 2 uses the exponent bound" suggests Corollary 2 is its only user, but Theorem 5's first proof uses it too.
- **Fix:** "Theorem 6 depends on the equal-factor theorem and Corollary 2 on the exponent bound; Theorem 5 needs one of the two; no other result depends on either."

**6. NIT, line 460.**
- **Problem:** "For r=4 … and its proof is the rank-four argument … run on X_S^⊥". When r = 4, S is empty, so the clause says nothing there; it is meant for general r.
- **Fix:** split into two sentences, the second beginning "In general its proof is …".

### Checked and correct

- **Proposition 5.12 (check 1a).** I traced every ingredient through the actual text of the proof of Proposition 5.10.
  - The restricted Lemma 5.1 is Lemma 5.1 applied to V = X_S + V'. By subadditivity, w(V) ≤ w(S) + w(V') ≤ α−1, and V^⊥ = {y_S = 0, y_C ∈ V'^⊥}.
  - The weight of any V' ≤ X_C equals its a_C-weight.
  - Lemmas 5.9, 5.2, 5.3, 5.5 and 5.8 carry over to F_p^{r'} as stated.
  - Steps 0–2 hold for ε' with the data (a_C, α', r', I): Step 0 needs α' ≥ 1; Step 1 uses |θ| = (2c+1)d, θ_I ≥ 2dj and the induction inequality; Step 2 uses n = r'−1−c−c', (T) and (P).
  - Σ a_i = 2α+1 is never used. It enters only through Lemma 3.2, which is applied in the full group G. Remark 5.13 matches this.
- **Corollary 3 (check 1b).**
  - Data: α' ≥ a_1+1, h = 3, U_1 = 1, c_0 ≥ 1. (T) gives 6 ≥ 4 and (P) is vacuous.
  - The equivalence with a_2+a_3+a_4 ≥ α+2 holds, and all the stated example groups satisfy the hypothesis.
- **Theorem 5 (check 1c).**
  - The whole case chain is correct apart from finding 1.
  - A script over all rank-five groups up to order p^61 found no survivors by either route (exponent bound or equal-factor theorem). The extra Proposition 5.10 step is needed only for (3,2,2,2,2).
- **Equal-factor second proof (check 1d).** Correct.
- **Corollary 4 (check 1e).**
  - Both parities are correct, including k = 2.
  - The claim that the other choice of S fails when I = ∅ is right.
  - Script-checked for k = 2…60.
- **Theorem 6 (check 1f).**
  - The case reduction to the two shapes and the parity assignment are correct.
  - I recomputed all 8 inequalities in the table; all hold for t ≥ 2.
  - The t = 1 exceptions are right.
  - Theorem 4(a) and 4(c) are applied with their actual hypotheses, and p ≡ 3 (mod 4) is in force.
  - Script: the steps in the proof leave exactly the three stated groups up to order p^61, and neither Proposition 5.10 nor 5.12 applies to any of them, for any S and I.
- **Remark 5.15 (check 1g).** The arithmetic is correct. Script: Proposition 5.12 excludes no elementary abelian group (1^m) for m ≤ 41.
- **Remark 5.14.** I recomputed it independently at p = 3: the solution space has dimension 20 on the 40 lines and the Gram matrix is zero.
- **Figure 1.** An independent recount reproduces every cell, the "excluded here" row 2/1/5/4/13 and the "remaining" row 0/2/4/9/16. The □ is C_{p^2}^7×C_p.
- **Text around the results.**
  - Line 84 (order p^11) and lines 98 and 104 are correct.
  - Section 8 item 2: the example C_{p^3}×C_{p^2}^3×C_p^2 is excluded by none of the stated results.
  - Section 8 item 3: the smallest remaining group of rank at least seven is C_{p^2}^2×C_p^5, of order p^9.
- **Cross-references and stale text.**
  - Every `\ref` resolves, and the PDF has no "??".
  - Numbering is as described: Theorems 5–6, Corollaries 3–4, Proposition 5.12, Remarks 5.13–5.15.
  - Nothing still calls C_{p^3}^2×C_{p^2}^2×C_p or rank five open.
  - "Theorems 1 to 4" survives only where it is correct: the figure legend and the first novelty search.

### Files
- `crit_check.py` and `crit_check.log` (A1 directory above)
- `rank4_kernel.py` and `rank4_kernel.log` (same directory)
