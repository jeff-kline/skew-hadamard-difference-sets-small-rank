# Focused audit of the rank-six additions, 2026-12-07

Saved by the coordinator from the auditor's hand-back. Auditor: process-separated Claude agent (opus/high), read-only, scope = Theorem 4, Corollary 2, Section 5.3 (equation (*), Lemmas 5.8–5.9, Proposition 5.10, proofs, Remark 5.11), Section 8 "Higher rank". Independent scripts in artifacts-rank6/ (about 78 CPU-s).

Verdicts: no mathematical error. Theorem 4, paragraph after it, Corollary 2, method sentence, equation (*), Lemma 5.8, Lemma 5.9, definitions, Proposition 5.10 Steps 0–2, paragraph after it: VERIFIED. Proof of Theorem 4 and of Corollary 2, sentence after Corollary 2, Section 8 item: VERIFIED-WITH-FIXES. Remark 5.11 matches the evidence.

Independent computations: (1) direct evaluation of (T) and (P) over every I for every partition of ranks 4–7 with odd m ≤ 45: no case where (a), (b) or (c) holds and the proof's I fails; Theorem 3's condition passes with I = {4,5}; rank four with a_1 ≤ α−1 passes with I = ∅; all controls fail for every I; in rank ≤ 6 Theorems 3 and 4 capture Proposition 5.10 (m ≤ 45); Corollary 2 holds without a_1 = a_2. (2) Lemma 5.8 constraints alone at p = 3: the five Theorem 4 groups and (3,3,3,2,2), (3,3,3,1,1) isotropic, also with the single I of the proof; controls not isotropic with Gram ranks 12, 24, 2, 36, 18.

Findings and disposition (coordinator):
- F1 Corollary 2 does not need the equal-factor theorem (a_1 + a_2 ≤ 2a_1): FIXED in proof, sentence after it, README row, prose draft.
- F2 equation tag out of order: FIXED (tag (*)).
- F3 stale subsection title: FIXED ("Proof of Theorem 3").
- F4 checks.tsv control count: FIXED (four controls; the fifth is in poly_screen_p3.log).
- F5 missing justification in case (b): FIXED.
- F6 ambiguous order labels in Theorem 4: FIXED.
- F7 non-exclusion only shown at p = 3: FIXED in Section 8.
- F8 "level" clash: FIXED ("layer" for exponent vectors); k and γ_i index reuse left as is.
- F9 novelty sentence: FIXED (adds Proposition 5.10).
- F10 Theorem 4 missing from the boundary sentence: FIXED.
- F11 abstract/README stale: FIXED 2026-12-08; the owner approved prose v3 (audit/prose/APPROVED-prose-v3-2026-12-08.md) and it was applied to the abstract, README introduction and What is new.
