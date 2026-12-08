# Cold-examiner report: SHDS order p^7 (release v0.1.0 candidate)

Saved by the coordinator from the examiner's hand-back (the harness refused the examiner's own write). Examiner: process-separated Claude agent, opus/high, 2026-12-07; shares model priors with the authors (INTERNAL-NONINDEPENDENT in that sense). Artifacts copied to artifacts/.

## Verdicts
| component | verdict |
|---|---|
| Sign model (general p, exponent ≤ p²) | VERIFIED |
| T1, C_{p²}³×C_p | VERIFIED |
| T2, C_{p²}²×C_p³ | VERIFIED |
| T3 / Lemma A, C_{p²}×C_p⁵ | VERIFIED-WITH-FIXES (documentation only) |
| Assembly | VERIFIED-WITH-FIXES (citation documentation only) |

Audits the written argument; cited external proofs (Camion–Mann/Johnsen condition, CXS exponent bound, Thm 1.2(4)) not checked.

## Phase 1 (statement only; sealed in artifacts/phase1.md before proofs opened): NOT-BROKEN
Partition coverage complete (15 partitions; 4 with parts ≤ 2); CXS Thm 1.4 read verbatim in 1405.0045, α = 3 ⇒ s ≤ 2 applied correctly; Thm 1.2(1) makes p ≢ 3 mod 4 vacuous; Paley C_p^7 consistent; Thm 1.2(4) excludes (2,1⁵); T1, T2 have a₁ = a₂ so no cited result covers them; no known SHDS in a non-elementary abelian group (cannot rule out unseen 2025–26 work); 1405.0045 Prop 1.7 gives necessary conditions only for T1's group.

## Phase 2: every step of sign model, T1 (F1–F3, Lemmas C(p), D(p), X, L, E(p)), T2 (Steps 1–7), Lemma A at general p, and assembly re-derived by hand. Hypothesis use: p ≡ 3 mod 4 (sign model g² = −p; Legendre-oddness for Lemma L; T2 Step 5 T = 0); d < p (Lemma C step 4, Lemma D step 1); 2d ≤ p−1 (Lemma D step 3, Lemma X); exponent ≤ p² (sign model).

Lemma A, general p: G = C_{p²}×C_p^r, r odd, s = p^{(r+1)/2}. For x̄₁ ≠ 0 no order-p² character has χ(x) ∈ μ_p, so S_{p²} = 0, S_p = ±s at (p−1)p^r points, but Parseval total is (p^{r+1}−1)p^r < (p−1)p^r·p^{r+1}.

## Findings
| id | label | finding |
|---|---|---|
| S1 | sharpening | Lemma A excludes C_{p²}×C_p^r for every odd r, p ≡ 3 mod 4; special case of Thm 1.2(4), in-house route, not new. |
| D1 | documentation | Write out general-p Lemma A (written text is p = 3 only). |
| D2 | documentation | Cite primary sources (CXS DCC 1994; Camion–Mann 1971; Johnsen 1966); verify which proves Thm 1.2(4). |
| D3 | documentation | Cite 1405.0045 Prop 1.7 as closest prior work on T1's group. |
| D4 | documentation | Release must rest on proofs, not "VALIDATED" status words in R/05 §3. |
| D5 | documentation | T1: "(F1)" label reused for three facts; M₀ needs 0⁰ = 1; Lemma C step 4 should say shift moves only x₀ (pG/K = ⟨k₀⟩). |
| D6 | documentation | T2 Step 7: state Step 3 applied after translating X to L₀. |

## Independent checks (own code, no campaign imports)
Sign-model inverse on C49×C7, C9×C3, C9³×C3, C9²×C3³ random signs (float err ≤ 6e-14); Paley C_p³ forward check p = 3, 7, 11; T1 P_K = h + T_K exact, all 13 K at p = 3; T2 Steps 1.1–1.3 and 4, all 13 planes at p = 3; Lemma L facts p ≤ 43; counting identities and non-square step for all 619 primes p ≡ 3 mod 4 below 10⁴. Not done: end-to-end at p⁷ beyond p = 3 pieces; p = 7 structural model; campaign scripts. CPU ≈ 3 s.
