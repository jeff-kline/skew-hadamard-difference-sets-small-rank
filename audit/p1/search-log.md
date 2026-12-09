# P1 search log (prior work and credit)

Searched corpus and dates. "NOT PERFORMED" marks failed searches; absence is never global novelty.

## Root-agent GitHub code searches (2026-12-07, before drafting)
Raw output: gh-code-search-2026-12-07.log.
| Query | Result |
|---|---|
| `gh search code CirculantHadamard --owner openai` (control) | first attempt 0 hits (anomalous); rerun: hits `openai/math` — control PASS |
| `gh search code Johnsen skew hadamard` | 0 (run twice) |
| `gh search code Camion Mann skew` | 0 (run twice) |
| `gh search code skew hadamard difference set` | 20 shown: WOS/arXiv metadata mirrors; `qedavid/solverz` (signed difference sets); `google-deepmind/formal-papers` (Menon DS annotations); `vatskishan03/Hadamard`; `eliottcassidy2000/math` |
| `gh search code skew hadamard difference elementary abelian` | 0 (run twice) |
| `gh search code Salazar-Lazaro` | 20: unrelated name matches; `qedavid/solverz` toolbox note |
| `gh search code Chen Xiang Sehgal` | 1: `qedavid/solverz` review R96/n07 |
| `gh search code` in `qedavid/solverz` for "skew Hadamard", "elementary abelian", "2187", "exponent" | 30 each; screened overview files below |

Screen of `qedavid/solverz` (AI-agent repository, Lean-checked; created 2026-10-22, pushed 2026-12-05): its problem is *signed* difference sets in Gordon's SDS table (P2 frame: "decide 19,082 of the 22,459 cases"). Skew Hadamard difference sets appear only as examples (Paley sets of GF(27), GF(243)) and in a remark "skew Hadamard difference set minus a PDS". The CXS bound is cited as background. No statement on skew Hadamard difference sets in non-elementary abelian groups, order 3^7 or p^7. Verdict: different object; no overlap.

## Delegated scans
- Stage 0 (2026-12-07): 00-prior-art.md — PARTIAL, nothing resolves 3^7.
- Release rescan (2026-12-07): release-00-prior-art.md — NO-SOURCE-FOUND-IN-SCOPE for all four results. Sources stating the question open in 2026: Garcia arXiv 2606.13536 (Australas. J. Combin. 95(2)); Egan–Kotsireas–London–Ó Catháin arXiv 2610.27175, Problem 14. Gordon's database (commit e936aab, 2026-11-12) lists DS(2187,1093,546) in [3,9,9,9] and [3,3,3,9,9] as Open. Gaps: watch-list authors Feng, Weng, Y. Q. Chen, Schmidt, Leung, Muzychuk not searched by name; CXS 1994 citers not enumerated; one malformed arXiv query.
- Salazar-Lazaro 2007 Caltech thesis read by the coordinator (pdftotext): p. 134 leaves feasibility of Prop 3.4.20 elements A, B open; no 3^7 computation.

## Inaccessible / not read
- Chen–Xiang–Sehgal, Des. Codes Cryptogr. 4 (1994) 313–317: full text not openly accessible; statement read via Salazar-Lazaro Thm 1.4 / Prop 7.3.
- Johnsen (1966) and Camion–Mann original papers: not located.

## Re-scope rescan (2026-12-07): release-01-prior-art.md
- gh control passed (openai/math).
- N1 (rank ≤ 4): PARTIAL-OVERLAP. Ding–Wang–Xiang arXiv math/0609586 Thm 1.1 states the CXS bound s ≤ (m+1)/4 ("if v = p^3 or p^5, G must be elementary abelian"). Consequence (scanner's inference, coordinator-checked: m ≤ rs and m ≥ 4s−1): every rank ≤ 3 case already follows from CXS; for rank 4 the residue is m = 4s−1, G = C_{p^s}^3 × C_{p^{s−1}}, with no source. → The paper must credit rank ≤ 3 to CXS.
- N2, N3, N4 (method): NO-SOURCE-FOUND-IN-SCOPE. CXS 1994 full text not obtained (proof technique unchecked).
- New context: Momihara EJC 2020 Problem 23 ("Can one find a skew Hadamard difference set in a nonelementary abelian group?"); Coulter–Gutekunst DCC 53 (2009) (multiplier/stabilizer structure, no rank theorem); Graham Zenodo 10.5281/zenodo.23534852 (2026-10-21, nonexistence of (243,121,60) DS in C3×C9×C9, all DS, order 3^5; abstract only).
- Gaps: Xiang 2005 survey, Jungnickel–Schmidt 1997, Arasu–Sehgal 1999, Chen–Feng papers not opened; Semantic Scholar NOT PERFORMED (429); 25 OpenAlex citers of CXS screened by title only.

## Rescan for the rank-five/rank-six additions (dispatch 22, Sonnet; run 2026-12-08 UTC = 2026-12-07 local)

Statements searched: (1) rank five, a_1 + a_4 ≤ α − 1, C_{p^s}^3 × C_{p^t}^2, C_{p^s}^5; (2) rank six (Theorem 4 groups or criterion); (3) rank ≤ 6 forces order p^{4s−1} or p^{4s+1} (Corollary 2); (4) any polynomial-method/Euler-criterion rank criterion.

Controls: `gh search repos difference-sets --owner dmgordo` hit dmgordo/difference-sets; `gh search code CirculantHadamard --owner openai` hit; arXiv Nov–Dec 2026 "difference set" query returned the 2026-12-04 and 2026-12-06 multiplier-conjecture papers; Zenodo and OpenAlex queries returned results.

Searched: GitHub repos (8 queries, 0 relevant), GitHub code (8 queries; qedavid/solverz signed-difference-set notes cite only the CXS bound; no rank criterion), arXiv API (9 queries incl. Nov–Dec 2026 window; only known items 2606.13536, 1405.0045), Zenodo API (10 queries; signed-difference-set records 24768978, 24769058, 24913136 are a different object; 24432580 excludes (243,121,60) difference sets in C3×C9×C9, rank 3, not skew-specific), aiXiv and Hexagon search pages (HTML grep only; no SHDS item), OpenAlex citers of CXS (W1980515556, DOI 10.1007/bf01388647; 25 works, none rank-based by title) and of 1405.0045 (only Garcia).

Coordinator follow-up: read the abstract of "On group codes arising from Paley-type partial difference sets and skew–Hadamard difference sets" (Des. Codes Cryptogr. 2026, doi 10.1007/s10623-026-01846-6, via OpenAlex): group codes and idempotents; no nonexistence result.

Verdicts: statements 1–4 NO-SOURCE-FOUND-IN-SCOPE. Gaps: GitHub/arXiv searches are index searches, not full text; full texts of the 25 CXS citers not read; Hexagon page may be client-rendered; Google Scholar, Semantic Scholar, MathSciNet NOT PERFORMED.

## Pre-public rescan (dispatch 24, Sonnet, medium; 2026-12-08, about 10:45 to 11:15 UTC)

Full report: release-02-prior-art.md. Controls passed for GitHub repository and code search, the arXiv API (after one HTTP 429 retry), Zenodo, OpenAlex and Hexagon; aiXiv passed weakly (fuzzy search).

Searched: watch-list authors by name on arXiv since 2024 (Feng, Xiang, Weng, Y. Q. Chen, Schmidt, Leung, Muzychuk, Momihara, Egan, Ó Catháin, Gordon, Garcia); arXiv topic queries since 2026-11-25 and since 2024; OpenAlex citers of Chen–Xiang–Sehgal since 2024 (three), of Garcia 2606.13536 (none), of Egan et al. 2610.27175 (eight, none on skew difference sets) and of 1405.0045 (Garcia only); Zenodo since 2026-11-01; aiXiv and Hexagon; GitHub code search; Gordon's repository (HEAD still e936aab of 2026-11-12).

New items seen: Feng, Kang and Schmidt, arXiv 2612.09665 (2026-12-06), and Kölsch, arXiv 2612.07668 (2026-12-04), new abelian difference-set families disproving the multiplier conjecture. Consistency control: an SHDS of order $v=p^m$ has $n=(v+1)/4$, coprime to $p$; both families have $\gcd(v,n)>1$ (per the abstracts), so they are not skew Hadamard difference sets and the paper's theorems do not apply to them. No new SHDS in a non-elementary abelian group was found.

Verdicts: statements 1 to 6 NO-SOURCE-FOUND-IN-SCOPE; nothing settles $C_{p^3}^2\times C_{p^2}^2\times C_p$ or $C_{p^3}^2\times C_{p^2}\times C_p^3$. Gaps: index searches only (full texts of the new papers and of the Egan citers not read); Weng and Y. Q. Chen gave no clean author-level negative; Semantic Scholar, Google Scholar, MathSciNet and zbMATH NOT PERFORMED.

The agent flagged that the release repository appeared in its (authenticated) GitHub search. The coordinator checked: visibility PRIVATE, and unauthenticated API and web requests return 404.

## Rescan for version 0.2.0 (Sonnet, high; 2026-12-09, about 13:54 to 14:15 UTC)

Full report: release-03-prior-art.md (saved by the coordinator from the agent's hand-back; raw logs stayed in the private workspace).

Statements searched: (1) any exclusion of $C_{p^2}^4\times C_p$, $C_{p^2}^k\times C_p$, $C_{p^s}^4\times C_p$ or $C_{p^3}^2\times C_{p^2}^2\times C_p$, and any statement that rank five (or at most five or six) forces an elementary abelian group (Theorems 5 and 6, Corollaries 3 and 4); (2) any restriction, quotient or projection form of a polynomial or Euler-criterion congruence argument for skew Hadamard or Paley-type difference sets (Proposition 5.12); (3) any work since 8 December 2026 that cites, follows or reproduces version 0.1.0.

Controls: `gh search repos skew-hadamard-difference-sets-small-rank` hit this repository; `gh search code CirculantHadamard --owner openai` hit `openai/math`. A code-search control on this repository's own files returned nothing (not yet indexed), so code-search negatives for reproductions of version 0.1.0 are weak.

Searched: GitHub repositories (about 20 queries), code (about 20) and commits; Zenodo API; arXiv API and listings; aiXiv and Hexagon (server-rendered search); OpenAlex, including citers of the version 0.1.0 record (none) and of Chen–Xiang–Sehgal; Semantic Scholar (Garcia and Salazar-Lazaro citer queries NOT PERFORMED, HTTP 429; OpenAlex covers both); general web search. Opened, among others: `eb1386/mathproofs` (Lean, 2026-12-01 and 12-02: Garcia's exponent bound for general groups and the p-group reduction; nothing on rank) and `6/clank-lab` (ordinary (243,121,60) difference sets in $C_3\times C_9\times C_9$).

Verdicts: statements 1 to 3 NO-SOURCE-FOUND-IN-SCOPE. Gaps: index and metadata searches only; full texts of the Chen–Xiang–Sehgal citers not read; aiXiv and Hexagon indexes lag; Google Scholar, MathSciNet and zbMATH NOT PERFORMED.
