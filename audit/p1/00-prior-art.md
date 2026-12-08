# Stage 0 prior-art scan: abelian SHDS in non-elementary groups (order 3^7)

Access date for all sources: 2026-12-07. Scope: Q1-Q5 of the brief. ~35 source operations.

## Verdict

**PARTIAL.** NO-SOURCE-FOUND-IN-SCOPE for any resolution of C9^3 x C3 or C9^2 x C3^3 (or any order-p^7 case), for ruling out the equality case m = 4s-1, and for any computer search on these groups. Two scope gaps: the Semantic Scholar citation list could not be retrieved (rate-limited; see table), and the 2007 Caltech thesis full text was unreachable (timeouts). Neither is a "no hits" result.

## 0. Corrections to the brief (from the primary source)

- 1405.0045 is a v1-only arXiv preprint (30 Apr 2014). The "two largest cyclic factors equal" statement is Theorem 1.2 part 4, which the paper attributes to Chen-Sehgal-Xiang [3], not to itself. The brief's "m >= 4s-1" is the paper's Theorem 1.4 (s <= (alpha+1)/2, with |G| = p^(2alpha+1)); equivalent to m >= 4s-1.
- The paper's family (Z/p^2)^(2alpha+1) x Z/p has order p^(4alpha+3). At p=3, alpha=1 gives C9^3 x C3, order 3^7. So Prop 9.2 (alpha=1) is exactly the 3^7 case C9^3 x C3. C9^2 x C3^3 is not in the paper's family.
- The paper has no computation and does not mention 3^7 or 2187.

## 1. Sources

### S1. Salazar-Lazaro, "Generalized Skew Hadamard Difference Sets", arXiv:1405.0045v1 [math.CO], 30 Apr 2014 (PDF read in full via pdftotext)
Locators and quotes (pdftotext of the v1 PDF; formulas partly garbled, so exponents below are transcribed with care):

- Conjecture 1.1 (p.2): "Let G admit a SHDS. Then, G = (Z/pZ)^(2alpha+1) where p = 3 mod 4." Preceded by: "Skew Hadamard difference sets are conjectured to exist only in elementary p-abelian groups."
- Theorem 1.2 (p.2), attributed to Chen, Sehgal and Xiang [3]: "A SHDS has parameters (v,k,lambda) = (v, (v-1)/2, (v-3)/4). Also, if D subset G is a SHDS, and G is abelian, then: 1. The order of G satisfies v = p^(2alpha+1), where p = 3 mod 4, 2. The set D is invariant under the action of the quadratic residues. That is, for (n,p)=1 and n^(p-1)/2... [garbled in extraction]... D(x^n) = D(x), 3. If chi is any nonprincipal character, then chi(D) = (-1 + eps_chi sqrt(-v))/2, where eps_chi in {+1,-1}, 4. If G = Z/p^a1 x Z/p^a2 x ... x Z/p^ar where a1 >= a2 >= ... >= ar and a1 >= 2, then a1 = a2."
- Theorem 1.3 (Johnsen's exponent bound): "exp(G) = p^s, |G| = p^(2alpha+1). Then, s <= alpha+1."
- Theorem 1.4 (Chen-Xiang-Sehgal): "Then, s <= (alpha+1)/2."
- Conjecture 1.6: GSHDS in abelian G implies G = (Z/pZ)^(2alpha+1).
- Prop 1.7 / Prop 9.1 (pp.3, 35-39), G = (Z/pZ) x (Z/p^2 Z)^(2alpha+1), L = pH, K = L/(Z/p): there are A, B in Z[K] and an element L0 in Z[K] (depends on the structure of G) with "p^(2alpha) A(x) = chi0(A) K(x) + L0(x)*B(x^-1)", "chi0(A) = p^(alpha-1) eps0 b0", "p^(2alpha) B(x) = chi0(B) K(x) + p L0(x)*A(x^-1)", "chi0(B) = p^alpha eps0 a0"; eps0 = +-1; a0, b0 odd; all coefficients of A, B odd. L0 satisfies "L0(x)*L0(x^-1) = p^(4alpha-1)[1] - p^(2alpha-1) K(x)".
- Setup (Sections 5-6, 8): orbit matrices A_{H,H1} of the H1 = (Z/exp(H)Z)* action on H (Galois-ring model GR(p^2, beta), Prop 8.2, 8.5), the "difference coefficient" equation A_{H,H1} nu = df_H(D) (Prop 6.8), and Corollary 5.4 / Lemma 7.1 for the exponent bounds. The paper states no standalone "divisibility criterion" beyond the odd-coefficient and p-adic-valuation conditions of Prop 9.1 and Prop 1.9 (p^k | nu_{G,L}).
- Open items the paper names itself: "We leave as an open problem the explicit calculation of L0 in terms of p and alpha" (p.4, p.35), and (p.39) "We leave as an open problem to determine the feasibility of the elements A(x), B(x) in Z[K] derived in proposition 9.1."
- Proposition 9.2 (p.40), verbatim: "Under the assumptions of Proposition (9.1), assume that alpha = 1. Then, 1. The set D'' = D cap L is a GSHDS. 2. The following holds, nu_{G,H'}(D) = p^2 d_{D cap L}, where H' = {g in G | p.g = 0}."
- Section 9 title: "Necessary Existence Conditions for (Z/p^2 Z)^(2alpha+1) x (Z/pZ)". Nothing on C9^3 x C3 beyond the alpha=1 case of Prop 9.1/9.2. No computation, no search, no list of surviving cases.
- Conclusion (p.42): only acknowledgements (referees; link to Lam's generalized cyclic difference sets).

Gives: the strongest published necessary conditions for C9^3 x C3 (Prop 9.1 + 9.2 at alpha=1: D cap L is a SHDS in C3^3; L0 left implicit). Does not give: existence or non-existence, any computation, or anything for C9^2 x C3^3 or the equality case beyond Thm 1.4 itself.

### S2. V. A. Garcia, "On the non-existence of skew-Hadamard difference sets in certain non-abelian groups", arXiv:2606.13536v1 (11 Jun 2026); Australas. J. Combin. 95(2) (2026), 248-256 (per page footer). Read PDF text.
- Only citer of S1 found (OpenAlex: cited_by_count 1, W2530706547 -> W7164540885).
- Quote: "it is conjectured that a finite abelian group G admits an SHDS if and only if G is elementary abelian. In [10], it was shown that if there exists an abelian but non-elementary abelian group admitting an SHDS, then there are infinitely many such groups, via a recursive construction." Also: "all known structural restrictions rely on the character table of G". Also notes S1's abstract says "if a group G admits an SHDS, then |G| = p^(2alpha+1)" without saying this is proved only for abelian G.
- Gives: confirms the conjecture is still open as of Jun 2026. Does not give: anything on order 3^7 or exponents (it is non-abelian; it says exponent bounds in the p-group case are "particularly challenging").

### S3. K. Momihara, "A Recursive Construction for Skew Hadamard Difference Sets", Electron. J. Combin. 27(3) (2020), P3.36, DOI 10.37236/9058 (abstract fetched)
- Quote: "if an abelian group G contains a skew Hadamard difference set, then G must be elementary abelian. This conjecture remains open in general. ... if there exists a counterexample to the conjecture, then there exist infinitely many counterexamples to it."
- Gives: the conjecture is open as of 2020, and a recursion that would propagate any non-elementary example. Does not give: any case-specific result for 3^7.

### S4. Gordon dataset "difference-sets" (GitHub dmgordo/difference-sets, ds.json, pushed 2026-04-24; read ds.json locally)
- Entries for parameters (2187,1093,546), general difference sets (no skew condition): status "No" (Lander, Thm 4.38) for [2187], [3,729], [9,243], [3,3,243]; "Open" for [27,81], [3,9,81], [3,3,3,81], [3,27,27], [9,9,27], [3,3,9,27], [3,3,3,3,27], [3,9,9,9], [3,3,3,9,9], [3,3,3,3,3,9]; "Yes, Paley" for [3^7].
- Notation is the invariant-factor list, so [3,9,9,9] = C3 x C9^3 and [3,3,3,9,9] = C3^3 x C9^2: both are listed "Open" for existence of a plain (2187,1093,546) difference set, with no search recorded.
- Gives: independent confirmation that both target groups are open as plain difference sets (weaker than skew). Does not give: any skew-specific search. Caveat: [27,81] etc. are open there but excluded for skew sets by the exponent bounds.

### S5. C. Salazar-Lazaro, "Association Schemes, Codes, and Difference Sets", Caltech Ph.D. thesis (2007), advisor R. M. Wilson, DOI 10.7907/8AMD-KY33 (record page fetched; PDF NOT read)
- Abstract (paraphrase via fetch tool): a chapter on generalized skew Hadamard difference sets reduces existence to an integral equation; gives "necessary conditions for existence in specific groups, proofs of Johnsen's and Xiang's exponent bounds, and a general necessary existence condition". So it is the origin of S1 (not Penn State).
- Full text not read (two PDF URLs timed out). Whether it contains extra computations for 3^7 is UNVERIFIED.

### S6. Background found, no relevance beyond context
- Ding-Yuan 2006 (JCTA 113, "A family of skew Hadamard difference sets") gave inequivalent SHDS in elementary abelian groups; Ding-Pott-Wang, arXiv:1305.1831 (Dickson polynomials of order 7, F_{3^m}), Feng-Xiang and others give only elementary abelian examples. arXiv list below shows no non-elementary example.
- Coulter-Thomas (Special subsets of difference sets, with emphasis on SHDS): multiplier results, not 3^7.

## 2. Direct answers

1. Resolution since 2014 for C9^3 x C3, C9^2 x C3^3, order 3^7, the equality case, or order p^7: NOT FOUND. Evidence: the only citer of 1405.0045 (S2), Momihara 2020 (S3) and Garcia 2026 (S2) all call the conjecture open; the Gordon dataset (S4) lists both groups open; arXiv title/abstract searches (table) return no such paper. Computer search on these groups: none found.
2. See S1: the paper does not attempt or report a computation for order 3^7. Open items it lists: explicit L0, feasibility of A, B in Z[K].
3. Citers: OpenAlex lists 1 (S2). Semantic Scholar: FAILED (see table). Google Scholar not queried (not reachable by tooling). A citer may therefore be missing from this list.
4. Repos/Zenodo/arXiv/AI servers: nothing on this problem (table). 
5. Momihara, Xiang, Feng, Ding, Weng, Chen: only the recursion (S3) and exponent-bound background found; no case work for 3^7. Johnsen original paper not located (only cited via S1). Salazar-Lazaro thesis: S5 (Caltech 2007).

## 3. Search log

| # | Query | Tool | Result |
|---|---|---|---|
| C1 | `gh search repos butson hadamard` (positive control) | gh | HIT (5+ repos, e.g. zblore/butson-hadamard-lean) |
| C2 | `gh search code CirculantHadamard --owner openai` (positive control) | gh | HIT (openai/math Lean files) |
| 1 | arXiv API all:"skew Hadamard difference", max 50 by date | curl | 17 entries; newest 2606.13536 (S2), 2602.16089 (order-1252 matrix), 2011.14523, 1905.08568, 1801.08776, 1405.0045, ... none about non-elementary abelian |
| 2 | arXiv all:"difference set" AND all:"non-elementary" | curl | 2 (neither skew Hadamard) |
| 3 | arXiv all:"skew Hadamard" AND all:exponent | curl | 3 (1405.0045 plus two general papers) |
| 4 | arXiv all:"skew Hadamard difference sets" AND all:abelian | curl | 6 (incl. 2606.13536; none for 3^7) |
| 5 | Zenodo records q=skew hadamard difference set | curl | 302819 total (query not phrase-matched; top 25 irrelevant or unrelated; no SHDS non-elementary item) |
| 6 | Semantic Scholar citations of arXiv:1405.0045 | curl | first call returned empty data list; a follow-up call returned HTTP 429. Treat as FAILED |
| 7 | OpenAlex works citing W2530706547 | curl | 1 (S2) |
| 8 | `gh search repos "skew hadamard difference"` | gh | 1 (a private-listed repo of the requester; irrelevant) |
| 9 | `gh search repos "skew-hadamard difference set"` | gh | 0 |
| 10 | `gh search repos "salazar-lazaro hadamard"` | gh | 0 |
| 11 | `gh search repos "difference set" skew` | gh | 0 |
| 12 | `gh search repos "hadamard difference set"` | gh | 0 |
| 13 | `gh search repos "skew hadamard"` | gh | 10+; all about skew Hadamard matrices (requester's own and others), none on abelian non-elementary SHDS |
| 14 | `gh search repos "difference sets" "abelian"` | gh | 3 (dmgordo/difference-sets = S4; two signed-difference-set repos) |
| 15 | `gh search code skew hadamard difference` | gh | 5 hits, none relevant (formal-papers annotations, unrelated JSON) |
| 16 | `gh search code difference set skew abelian` | gh | 0 |
| 17 | `gh search code SHDS hadamard` | gh | 5, unrelated |
| 18 | aixiv.online home | curl | 200 (JS app; no usable search API) |
| 19 | aixiv.online/api/search?q=skew+hadamard | curl | returns HTML shell only; FAILED as a search |
| 20 | WebSearch domain-limited to aixiv.online, hexagonmath.org: "skew Hadamard difference set abelian non-elementary" | WebSearch | 10 hits, none on SHDS; one snippet-only title "Hadamard difference sets in groups with a cyclic odd quotient" (not skew; not verified, a follow-up search did not locate it) |
| 21 | WebSearch "skew Hadamard difference set abelian group order 3^7 Z_9^3 x Z_3 existence" | WebSearch | 10 hits; none settle it |
| 22 | WebSearch Salazar-Lazaro thesis | WebSearch | Caltech thesis (S5) |
| 23 | Caltech thesis PDF (2 URLs) | curl, WebFetch | FAILED (timeouts) |
| 24 | WebSearch Momihara recursive construction | WebSearch + EJC page fetch | S3 |

No search for "Johnsen" original paper beyond the above (not located). Hexagon site search itself was not available through its home page (JS app); only WebSearch with a domain filter was used, which is a weak scan.

## 4. Notes for the campaign (inferences, labelled)

- Inference: because the paper's alpha=1 family is exactly C9^3 x C3, the target group's best known necessary conditions are Prop 9.1/9.2; the missing ingredient is the explicit L0, which the author left open. That is a concrete place to start.
- Inference: C9^2 x C3^3 has no tailored published conditions; only Theorems 1.2-1.4 and the Gordon "Open" status apply.
- Files created: this report only. Scratch files live in the session scratchpad (<scratchpad>/p1).
