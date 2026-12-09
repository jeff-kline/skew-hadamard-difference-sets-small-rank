> Saved by the coordinator from L2's phase-2 hand-back (L2's own write was refused by the harness), 2026-12-09.

L2 Phase 2: no BROKEN item and no gap in the mathematics, but S5 depends on the equal-factor theorem (EF) and the REPORT misstates where v0.1.0 used it. Everything else checks out: S1–S6 and Corollary R4 are VERIFIED, with S5 conditional on EF, and the open items are wording and editing.

**`L2/REPORT.md` was not written.** The harness refused the write ("Subagents should return findings as text"), as it did for L1. Please save the report below as `L2/REPORT.md`. `PHASE1.md` is unchanged.

**What I ran:**
- **L1's scripts.** `trap4_iso.py` matches its log. `qcrit.py 30 31` reproduces `qcrit.log` byte for byte. `qcrit.py 8 21` does not reproduce `qcrit_small.log`: the rerun prints one more final section, so that log came from an earlier version of the script (cosmetic).
- **My own checks**, in `L2/`, using the criterion I wrote in Phase 1 rather than L1's: `phase2_checks.py` (log `phase2_checks.log`) and `rank6_cxs.py` (logs `rank6_cxs.log`, `rank6_cxs_61.log`).
- Phase 2 used about 25 CPU-seconds. All runs were by path, with `nice -n 19` and `-I`.

---

# L2 cold examiner, Phase 2: audit of L1/REPORT.md and L1/draft.tex (2026-12-09)

Model and effort: Claude Opus 5.5, xhigh.

## Verdicts

| Item | Verdict | Note |
|---|---|---|
| S1 (Proposition Q; draft `prop:Q`) | VERIFIED | Every step checked; wording points D1, D2 |
| S2 and Corollary R4 (`cor:R4`) | VERIFIED | Proof checked; 2382 partitions recounted independently |
| "R4 is the best statement with \|C\| = 4" (REPORT only) | VERIFIED | Exact up to groups Proposition R2 already excludes; the \|C\| = 3 claim too |
| S3 (`th:rank5b`), Route A and Route B | VERIFIED | Route B agrees with my Phase 1 finding (C_{p^3} × C_{p^2}^4) |
| S4 (`cor:family2`) | VERIFIED | Both parities; stated U_c, c_0, h checked for k = 2..60 |
| S5 (`th:rank6b`), all exponents | VERIFIED, conditional on EF | EF is essential; REPORT misstates v0.1.0's use of EF (R1) |
| S6 (`rem:Qcontrols`) | VERIFIED | Same closed form as my Phase 1 proof |

## S1: VERIFIED

Every step of the `prop:Q` proof is correct:
- C ≠ ∅ is automatic, since the whole index set has weight 2α + 1 > α − 1.
- Only subadditivity of w and w(X_S) ≤ w(S) are used. The flag of X_C is T_k ∩ X_C, so Lemma W holds inside X_C with t_u(a_C).
- Restricted P1 comes from V = X_S + V', whose annihilator is {y_S = 0, y_C ∈ V'^⊥}, with β supported on C.
- P2 holds with r' layers, P3 with sign (−1)^{r'}, P5 with p^{r'} − 1 ≡ −1, and Lemma M with I_j ⊆ C.
- The proof never uses Σ a_i = 2α + 1.

Two wording points:
- **D1.** The draft says "Step 1 uses Lemmas W, M and P2". Step 1 also uses (∗), which comes from Lemma P3. P3 is established earlier in the proof, so only the attribution is incomplete.
- **D2.** The proposition fixes S in the preceding paragraph. Better: "Suppose there is S ⊆ {1,…,r} with w(S) ≤ α − 1 and I ⊆ C such that …".

**Trap 4 (`rem:Qiso`): correct.**
- q_S vanishes on the restricted kernel, which contains the restriction of the full kernel K. A real sign vector has q_S ≡ number of lines ≡ 1 (mod p).
- Independently confirmed in Phase 1: the restricted kernel has dimension 20 and is isotropic. For (3,3,2,2,1) the full Gram rank is 9, and the Gram rank over {y_5 = 0} is 0.
- The cited Gram ranks 24 and 12 match `evidence/poly_screen_p3_rank56.log`.

## S2 and Corollary R4: VERIFIED

Proof with S = {5..r}, I = ∅:
- α' ≥ a_1 + 1 ≥ 2.
- h = 3, since u = 0 is always admissible.
- U_1 = 1, so c_0 ≥ 1.
- (T) holds: c_0 + h + 2 ≥ 6 ≥ 4.
- (P) is vacuous: c ≥ 2 gives c + c' ≥ 4 > 3.
- The equivalence with a_2 + a_3 + a_4 ≥ α + 2 follows from Σ a_i = 2α + 1.

COMPUTED: the same 2382 partitions as L1 (rank 4–8, m ≤ 31).

**"Best with |C| = 4": VERIFIED.**
- If c_0 ≥ 1, any I works.
- If c_0 = 0, every U_c is 0, so (T) needs h ≥ 2 and (P) at (1,1) needs k ≥ 3.
- So the condition is w(S) + a_{C,1} ≤ α − 1, or w(S) + a_{C,2} + a_{C,3} ≤ α − 1.
- Optimized over C, that becomes a_2 + a_3 + a_4 ≥ α + 2, or a_1 + a_4 ≥ α + 2 (a case Proposition R2 already excludes).
- COMPUTED: exact on 1754 partitions (m ≤ 21).
- "|C| = 3 adds nothing" (fires if and only if a_1 + a_3 ≥ α + 2) is also VERIFIED: 1902 partitions, 0 mismatches.

## S3: VERIFIED

**Route A (EF):**
- R4 gives a_1 + a_5 ≥ α.
- With a_1 = a_2 = s this becomes a_3 + a_4 ≤ a_5 + 1, which forces a_3 = a_4 = a_5 = 1.
- Then α = s + 1, and Proposition R2 forces s = 2, which Theorem 2 excludes. CXS is not used.

**Route B (CXS):**
- a_5 ≥ s − 1.
- a_5 = s would need s ≤ 1, a contradiction.
- a_5 = s − 1 gives a_2 + a_3 + a_4 = 2s with each part in {s − 1, s}. Then s ≤ 3 and the group is (2,2,1,1,1) or (3,2,2,2,2).
- For (3,2,2,2,2), Proposition 5.10 with I = {2,3,4,5}: U = (0,1,0), h = 2, c_0 = 1, (T) reads 5 ≥ 5 and (P) reads 0 ≥ 0. Recomputed.
- This is my Phase 1 group C_{p^3} × C_{p^2}^4. L1's argument is cleaner than my enumeration for s ≤ 6.

Checks:
- **D3.** Add the step "the number of parts equal to s is 3 − s, so s ≤ 3".
- COMPUTED to m ≤ 101: in the CXS range, R4 fails only at {(2,2,1,1,1), (3,2,2,2,2)}.
- COMPUTED to m ≤ 101: with a_1 = a_2, R4 fails only at (s,s,1,1,1), and only s = 2 passes Proposition R2.
- The REPORT's side claim holds: Proposition 5.10 with S = ∅ excludes all 23 rank-five groups with a_1 > a_2 ≥ 2 in the CXS range, m ≤ 31.

## S4: VERIFIED

- **k odd, S = ∅, I = ∅:** U_c = min(c, (k−1)/2), c_0 = (k−1)/2, h = k. (P) is vacuous because c + c' ≥ k + 1 > k.
- **k even, S = {k+1}:** α' = k − 1, r' = k, U_c = min(c, (k−2)/2), h = k − 1. (P) is vacuous because c + c' ≥ k > k − 1.
- **The other choice fails with I = ∅:**
  - k odd with S = {k+1}: c_0 = (k−3)/2, and (P) at c = c' = (k−1)/2 asks k − 3 ≥ k − 1.
  - k even with S = ∅: (P) at c = c' = k/2 asks k − 2 ≥ k.
- For p ≢ 3 (mod 4) the order is not ≡ 3 (mod 4).
- COMPUTED for k = 2..60: exact U lists, c_0, h, and the failures.

## S5: VERIFIED for all exponents, conditional on EF

**Reduction to m = 4s ∓ 1:**
- C_p^6 is excluded because its exponent 6 is even.
- **EF** gives a_1 = a_2 = s. This is the only cited input.
- Proposition R2 then gives m ≥ 4s − 1 (Remark 3.6), so CXS is not needed.
- Theorem 4(a) covers m ≥ 4s + 3.

**When R4 fails:**
- m = 4s − 1: the four parts sum to 2s − 1, which is odd, so a_5 + a_6 = s − 1 = α − s and a_3 + a_4 = s = α − s + 1.
- m = 4s + 1: a_5 + a_6 = s and a_3 + a_4 = s + 1.

PROVED, and COMPUTED for s ≤ 30.

**Four-cell table:** VERIFIED. It follows from a_4 ≤ ⌊(a_3 + a_4)/2⌋, a_5 ≥ ⌈(a_5 + a_6)/2⌉ and a_4 ≥ a_5. For s ≤ 30, the groups where R4 fails equal the table cell in every case.

**Theorem 4(c) for t ≥ 2:** all eight inequalities correct:
- 3t ≤ 4t − 2 (twice);
- 3t + 1 ≤ 4t − 1 (twice);
- 3t + 2 ≤ 4t and 3t + 1 ≤ 4t;
- 3t + 2 ≤ 4t + 1 and 3t + 3 ≤ 4t + 1.

The closed form agrees with Proposition 5.10 at I = {3,4,5,6} everywhere. Case (a) never applies, so v0.1.0's case-(c) proof runs with c_0 = 1.

**t = 1:**
- The cell (t,t,t,t−1) would need a_6 = 0, so it is empty. Indeed there is no rank-six partition of 7 with a_1 = a_2 = 2.
- The other three cells give exactly (2,2,2,1,1,1), (3,3,2,1,1,1) and (3,3,2,2,2,1).
- A full search over all (S, I) excludes none of the three (COMPUTED).

**R1 (REPORT error about citations).** The REPORT says twice that EF is something "which v0.1.0 Corollary 2 already relies on". That is wrong.
- Corollary 2 relies on CXS (main.tex line 403).
- No v0.1.0 theorem depends on EF. Lemma A was proved so that Corollary 1 would not (line 249).
- The draft's closing paragraph gets this right.
- **For the owner:** `th:rank6b` would be the first theorem in the paper to rest on EF, which the paper cites only through Salazar-Lazaro. State this next to the theorem and in the introduction.

**EF is essential for S5 with the present tools** (COMPUTED, information only). Take rank-six groups with a_1 > a_2 ≥ 2 in the CXS range and remove those excluded by Proposition R2, Lemma A, R4 or a full Proposition Q search. For m ≤ 61 three survive: (3,2,2,2,1,1) of order p^11, (4,3,3,2,2,1) of order p^15, and (5,4,4,2,2,2) of order p^19. So a CXS-only version of S5 would have at least three more exceptions.

**D4.** The rank-six paragraph of the proof should restate p ≡ 3 (mod 4).

**D5.** Include the inequality table, and note that the cell (t,t,t,t−1) is empty at t = 1.

## S6: VERIFIED

Same closed form as my Phase 1 proof:
- k ≥ α': (T) fails, since 2α' < r'.
- k ≤ α' − 1: (P) at c = c' = α' needs −2 − k ≥ σ, which fails.

## draft.tex against REPORT.md and v0.1.0

- **Cross-references.** All 22 `\ref` targets resolve: 14 to v0.1.0 labels and 8 to new labels. The header comment's list of new labels omits `rem:Qcontrols`.
- **Statements.** They match S1–S6. No hypothesis is weaker or stronger than what is proved, and there is no overclaim.
- **D6, renumbering.** Inserting the subsection after Proposition 5.10 renumbers Remark 5.11, to about 5.15. That number is cited in README.md line 80, VERIFICATION.md line 14 and code/checks.tsv line 4. The new results also become Corollaries 3–4 and Theorems 5–6 inside Section 5. Consider stating them in Section 1.1, as v0.1.0 does.
- **D7, forward references.**
  - `rem:Qiso` cites Remark 5.11, which would come later.
  - `th:rank6b` uses Theorem 4, whose proof comes later.
  - `th:rank5b` uses Theorem 2, in Section 6.

  None is circular. Placing the subsection after `rem:rank6check` fixes the first two.
- **D8.** "contains the condition a_1 + a_4 ≤ α − 1 of Theorem 3" should read "is implied by" or "is weaker than".
- **D9, v0.1.0 text the draft does not yet touch** (also in PHASE1.md):
  - the abstract;
  - the paragraph after Corollary 1 (C_{p^3}^2 × C_{p^2}^2 × C_p "remain[s] open");
  - Section 8 items 1–3 ("do not suffice", "presumably need congruences modulo p^2", "the congruences do not exclude …", now false for (4,4,3,2,1,1), (3,3,3,2,1,1) and (3,3,2,2,1));
  - Figure 1 and the README table (L4);
  - Theorem 3 and Corollary 2, now superseded.
- **R2 (cosmetic).** The REPORT counts (4,4,4,3,1,1) with S = {1,1} among the "four other choices". It uses the common pattern (C_p factors, I = ∅, R4: 6 ≤ 7), so only three closures use other choices.
- **R3 (cosmetic).** `qcrit_small.log` is stale, as described above.

## Summary for the coordinator

1. **Mathematics.** S1–S6 and Corollary R4 are VERIFIED. S5 holds for all exponents but depends on EF, which the paper knows only through a secondary source, and the dependence is essential with the present tools.
2. **Before merging the draft:**
   - correct the REPORT's claim that v0.1.0 Corollary 2 relies on EF, and make th:rank6b's dependence on EF visible next to the theorem and in the introduction;
   - make the wording fixes D1–D5 and D8;
   - choose a placement (D6, D7) and update the external "Remark 5.11" references;
   - revise the v0.1.0 passages in D9.
