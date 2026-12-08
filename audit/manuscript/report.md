# Manuscript audit (end to end), 2026-12-07

Saved by the coordinator from the auditor's hand-back (harness refused the auditor's write). Auditor: process-separated Claude agent, opus/high; read paper/main.tex, the approved prose, the source texts (1405.0045, Salazar-Lazaro thesis, Jungnickel–Schmidt 1997) and the prior-art reports; no validation/CLAIMS/STATE/DECISIONS files. Independent scripts in artifacts/ (~3 CPU-min).

## Verdicts
Prop 2.1 VERIFIED; Section 3 VERIFIED; Lemma 4.1 VERIFIED (new proof of a special case of the equal-factor theorem); Lemmas 5.1–5.5 VERIFIED; Theorem 1 VERIFIED (does not use CXS); Prop 5.8 and Theorem 3 VERIFIED; Theorem 2 VERIFIED for all s ≥ 2; Corollary 1 VERIFIED (all 15 partitions; no cited theorem used); claims consistency, citations, hygiene VERIFIED-WITH-FIXES.

Independent F_p isotropy computations: controls C_3^3, C_3^5 not isotropic; C_9^3×C_3, C_27^3×C_9, C_49^3×C_7 (p=7), C_27^3×C_3^2, C_27^3×C_9^2, C_27^5 totally isotropic; C_9×C_3^3, C_9^2×C_3^3, C_27^2×C_9^2×C_3, C_27^2×C_9×C_3^3 not isotropic (consistent with the paper).

## Findings (not documentation)
- E1 (error, credit): the equal-factor theorem is due to Camion and Mann (1405.0045 Prop 2.10, lines 491–496; thesis Prop 3.0.8), not Chen–Xiang–Sehgal; [sl, Thm 1.2] lists it among results "found in" CXS. Fix main.tex:76, 199, 348; approved prose lines 21, 28.
- E2 (error, scope): Salazar-Lazaro's open question is the integral feasibility of his A, B in Z[K] (1405.0045:2069; thesis p.134, Prop 3.4.20), posed for generalized SHDS (incl. p ≡ 1 mod 4). Theorem 1 shows only that no SHDS exists in C_{p^2}^3×C_p for p ≡ 3 mod 4. Fix main.tex:85 and approved line 23.
- E3 (error): Open question 3 says everything is on or below the boundary; false (Prop 5.8 covers C_{p^3}^3×C_{p^2}^2 at p^13 and C_{p^3}^5 at p^15; Lemma 4.1 also above).
- M1 (missing hypothesis): definition admits v = 1; say nontrivial / v > 1.
- M2 (missing hypothesis, approved line 21): exponent bound needs s ≥ 2.
- M3 (missing hypothesis, approved line 28): Prop 3.5 re-derives the bound only with the equal-factor theorem; "rank-two step" undefined.
- S1 (sharpening): Prop 5.8 proves infinite rank-5 families (boundary family C_{p^s}^3×C_{p^b}×C_{p^c}, b+c = s−1, c ≥ 1, s ≥ 3; C_{p^s}^5, odd s ≥ 3, above); novelty search needed.
- S2 (sharpening, quotation): Garcia says exponent bounds "similar to the bound given in [2] seems particularly challenging"; the paper's paraphrase changes the meaning.

## Documentation
D0 leftover \review at main.tex:199; D1 Prop 2.1(e) nontrivial cyclic subgroups; D2 Lemma 3.4 needs k ≥ 1; D3 Lemma 4.1 a+r odd; D4 N_{n−1} ≠ 0; D5 "allowed" undefined (lines 95, 269, 355); D6 notation clashes (w, ζ, α vs Salazar-Lazaro's α → β, e_i, c); D7 λ_a unused; D8 "Theorem 1 (with s=2)"; D9 line 70 needs the equal-factor theorem for "two groups"; D10 line 54 "non-elementary groups of rank ≤ 4"; D11 Euler not part of Prop 2.1 (line 348); D12 thesis numbering differs (3.4.20); D13 Jungnickel–Schmidt has rank results for other difference sets — say "no rank result for skew sets"; D14 Gordon lists ten groups of order 3^7 as open, not two; Corollary 1 settles skew case in all ten; D15 title page "release candidate"; D16 Remark 5.7 path to computation; D17 imprecise wording (indicator not character values as Legendre sums; congruences linear in signs from start, Euler makes them linear in polynomial coefficients; family fixes sizes of sums, not signs); D18 "three cases" then four results; D19 What-is-new item 1 could credit rank ≤ 3 to CXS; D20 Johnsen/Camion–Mann order-theorem credit not checkable against provided texts.

## Citations checked correct
JS Thm 4.4; SL Thm 1.2, Props 1.7, 9.1, 9.2; thesis p.134; DWX Thm 1.1; Momihara Problem 23; Egan et al. Problem 14 (exact quote); Gordon e936aab; bibliographic data for CXS, Camion–Mann, Johnsen agree with JS/SL/thesis reference lists.
