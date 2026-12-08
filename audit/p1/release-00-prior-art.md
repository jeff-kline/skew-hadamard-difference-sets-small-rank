# Release prior-art / fast-follow scan (access date 2026-12-07)

Scope: results 1-4 (no SHDS in Z9^3xZ3, Z9^2xZ3^3; p^7 elementary abelian; C_{p^2}^3xC_p and C_{p^2}^2xC_p^3 for p=3 mod 4; Salazar-Lazaro Prop 9.1/9.2 feasibility answered negatively; lattice lemma + PG(3,p) line averaging).

## Verdicts
| Result | Verdict |
|---|---|
| 1. No SHDS in Z9^3xZ3, Z9^2xZ3^3; order 3^7 forces elementary abelian | NO-SOURCE-FOUND-IN-SCOPE. Gordon DB (commit 2026-11-12) still lists both as Open. |
| 2. All p=3 mod 4: none in C_{p^2}^3xC_p, C_{p^2}^2xC_p^3; p^7 elementary abelian; m=4s-1 never holds for s=2 | NO-SOURCE-FOUND-IN-SCOPE. Latest sources (Garcia, Egan et al.) state the abelian question open. |
| 3. Salazar-Lazaro Prop 9.2(1) GSHDS restriction + Prop 9.1 feasibility answered negatively | NO-SOURCE-FOUND-IN-SCOPE. The only citer of 1405.0045 is Garcia 2606.13536, which does not address it. |
| 4. Mechanisms (lattice lemma on P^1(F_p) Legendre vectors; line averaging on PG(3,p)) | NO-SOURCE-FOUND-IN-SCOPE. No searched source uses either. |

Overlap to cite (not settling): Chen-Xiang-Sehgal bound s <= (alpha+1)/2 for |G|=p^{2alpha+1} (quoted in Salazar-Lazaro Thm 1.4); for p^7 (alpha=3) it allows s=2, which is exactly the boundary case the new results close. Johnsen bound s <= alpha+1 is weaker.
Caveat: absence of a source is not proof; search covers only the listed indexes, newest-first or title/abstract-level.

## Positive controls
- `gh search repos butson hadamard` (2026-12-07): HIT (5 shown; e.g. zblore/butson-hadamard-lean, acprk/butson-hadamard-prime-once).
- `gh search code CirculantHadamard --owner openai`: HIT (openai/math: lean/OAI/LinearAlgebra/CirculantHadamard/Main.lean etc.).
Both passed, so the GitHub tool was working.

## Sources
1. Garcia, "On the non-existence of skew-Hadamard difference sets in certain non-abelian groups", arXiv:2606.13536v1 (2026-06-11); Australas. J. Combin. 95(2) (2026) 248-256. Read full text. Quote: "it is conjectured that a finite abelian group G admits an SHDS if and only if G is elementary abelian." Quote: "If we suppose that G is a p-group, trying to find exponent bounds similar to the bound given in [2] seems particularly challenging." (ref [2] = Chen-Xiang-Sehgal). Gives 1-4: does not give. Cites 1405.0045 and CXS; contains no 2187/p^7/Z9 content (grep of text: no "2187", "3^7", "p^7").
2. Egan-Kotsireas-London O Catháin, "Recent progress in the construction of Hadamard matrices", arXiv:2610.27175 (2026-10-19). Quote: "Problem 14 (Skew Hadamard difference sets). If an abelian group contains a skew Hadamard difference set, must it be elementary abelian? Momihara showed that one counterexample would give infinitely many [75]." Cites Momihara 2020. Gives 1-4: does not give; confirms open as of 2026-10.
3. Garcia, "On group codes arising from Paley-type PDS and skew-Hadamard difference sets", Des. Codes Cryptogr. 2026, doi 10.1007/s10623-026-01846-6 (OpenAlex W7153899484; cites Momihara 2020). Only metadata read (abstract not fetched). Likely codes, not existence in p-groups (inference). Gives 1-4: no evidence it does.
4. Salazar-Lazaro, "Generalized Skew Hadamard Difference Sets", arXiv:1405.0045v1 (2014-04-30). Read text. Quote: "Skew Hadamard difference sets are conjectured to exist only in elementary p-abelian groups." Thm 1.4 CXS: s <= (alpha+1)/2. Props 9.1/9.2 present (lines 1864, 2074). Gives 1-4: does not give (known context).
5. Momihara, "A Recursive Construction for Skew Hadamard Difference Sets", Electron. J. Combin. 27(3) P3.36 (2020), OpenAlex W3083415819. Citers (OpenAlex, 4): Egan et al. 2610.27175; Momihara 2021 (Pure Gauss sums, Finite Fields Appl.); Garcia DCC 2026; Garcia 2606.13536. None is a new existence/nonexistence result for p^7.
6. Gordon difference-sets DB, github.com/dmgordo/difference-sets, latest commit e936aab on 2026-11-12 "Final update to difference set database, code." Parsed ds.json (1,085,783 entries). Status: DS(2187,1093,546,[3,9,9,9]) Open; [3,3,3,9,9] Open; also open: [27,81],[3,9,81],[3,3,3,81],[3,27,27],[9,9,27],[3,3,9,27],[3,3,3,3,27],[3,3,3,3,3,9]; No: [2187],[3,729],[9,243],[3,3,243] (Lander Thm 4.38); Yes: [3]^7 (Paley). Gives 1: does not give (open as of 2026-11-12). Note: the DB covers all difference sets, so these entries are open for all (2187,1093,546) difference sets, i.e. the DB does not itself use the skew hypothesis (inference from entry type; our result concerns skew ones only). Any DB closure would need to hold for non-skew sets, which our results do not cover.
7. OpenAlex citers of 1405.0045 (W2530706547, cited_by_count 1): only Garcia 2606.13536. CXS 1994 (DCC 4, 313-317) NOT resolved in OpenAlex by two searches (top results were later papers citing it); citers not enumerated: gap.
8. arXiv listing: no 2024-2026 result matching skew Hadamard/difference sets except Garcia 2606.13536 (2026-06-11) and 2602.16089 (2026-02-17, skew Hadamard matrix order 1252, cyclotomic unions: unrelated to p-group exponent). arXiv au:Momihara newest within 2024+: 2507.18045 (near-factorizations; unrelated). au:Salazar-Lazaro: 2 hits, none 2024+.
9. Zenodo: phrase queries "skew Hadamard difference set" and "skew-Hadamard difference sets": 1 hit each, 2026-12-04 10.5281/zenodo.24768978 "Two-layer signed difference sets from Paley schemes and pencil transversals" and 2026-12-05 10.5281/zenodo.24852923 "Exact margins for flat cyclic rise-fall scores" (titles only; not opened; titles suggest unrelated: inference).
10. aiXiv (aixiv.online): server-side search page /search?q=... works. Queries returned no hit containing "skew Hadamard"; nearby: aiXiv 2610.02827 / 2611.00632 "Hadamard difference sets in groups with a cyclic odd quotient" (Menon groups of order 4u^2; not skew, not p-groups). Gives 1-4: no.
11. Hexagon (hexagonmath.org): arXiv-compatible /api/query works. all:"difference set" gives 9 (newest 2026-12-07 2612.00705 "Ryser's conjecture when the order divides the group order", 2611.00102 Menon-type, 2611.01342 Golay); skew queries give 0. Not relevant to 1-4.
12. GitHub code hits for "skew hadamard difference set": only mirrors/notes of known literature (Sage, a catalogue V3R1T4S/known-unknowns skew-Hadamard orders table, etc.); none claims results 1-4.

## Search table
| # | Query | Tool | Count / result |
|---|---|---|---|
| C1 | butson hadamard | gh search repos | HIT (control OK) |
| C2 | CirculantHadamard --owner openai | gh search code | HIT (control OK) |
| G1 | skew hadamard difference set | gh search repos | 0 |
| G2 | Salazar-Lazaro | gh search repos | 1 (unrelated portfolio) |
| G3 | skew hadamard "difference set" | gh search code | ~10 shown, notes/mirrors only |
| G4 | 2187 skew hadamard | gh search code | noise (Sage, glossary) |
| G5 | Salazar-Lazaro | gh search code | noise (dataset, dblp, other person) |
| A1 | all:"skew Hadamard difference" | arXiv API newest 50 | 17 total; 2024+: 2606.13536, 2602.16089 |
| A2 | all:"skew difference set" | arXiv | 0 |
| A3 | Chen AND Xiang AND Sehgal | arXiv | 0 |
| A4 | Johnsen AND skew AND Hadamard | arXiv | 0 |
| A5 | "skew Hadamard" AND exponent | arXiv | 3; 2024+: 2411.18897 (Hadamard database) |
| B1 | skew AND Hadamard AND "difference sets" | arXiv | 19; 2024+: 2606.13536 |
| B2 | "skew Hadamard" AND "abelian group" | arXiv | 7; 2024+: 2606.13536 |
| B3 | "difference sets" AND "elementary abelian" AND skew | arXiv | 4; none 2024+ |
| B4 | au:Momihara | arXiv | 31; 2024+: 2507.18045 |
| B5 | au:Xiang AND difference AND Hadamard | arXiv | 8; 2024+ only unrelated 2412.00648 |
| B6 | au:Muzychuk OR au:Leung AND all:difference set | arXiv | 50 but malformed (OR precedence); results irrelevant. Treat as FAILED for Muzychuk/Leung; not redone. |
| B7 | au:Salazar-Lazaro | arXiv | 2; none 2024+ |
| B8 | au:Garcia AND skew AND difference | arXiv | 8; relevant 2606.13536 |
| B9 | "skew Hadamard" AND "p^7" | arXiv | 0 |
| O1 | doi 10.48550/arxiv.1405.0045 | OpenAlex | resolved W2530706547 |
| O2 | cites:W2530706547 | OpenAlex | 1 (Garcia) |
| O3 | search CXS exponent skew | OpenAlex | 15; CXS 1994 not resolved |
| O4 | search Momihara recursive | OpenAlex | W3083415819 |
| O5 | cites:W3083415819 | OpenAlex | 4 |
| O6 | search CXS exponent bound abelian Sehgal | OpenAlex | 15; CXS not resolved |
| Z0 | q="skew Hadamard difference set" (first attempt, quoting bug) | Zenodo | FAILED (JSON error) |
| Z1 | same, re-encoded | Zenodo | 1 (unrelated) |
| Z2 | "skew-Hadamard difference sets" | Zenodo | 1 (unrelated) |
| Z3 | fuzzy skew Hadamard exponent; Salazar-Lazaro generalized skew | Zenodo | non-phrase; large noise totals, nothing relevant |
| D1 | ds.json parse, DS(2187,1093 | Gordon DB raw | 15 entries (above) |
| D2 | commits?per_page=1 | gh api | e936aab, 2026-11-12 |
| X1 | 3 queries | aixiv search | no skew-Hadamard hit |
| X2 | 3 queries + pages | hexagon /api/query | 0 skew; 9 "difference set" |
| P1 | full text 2606.13536, 2610.27175, 1405.0045 | arxiv pdf + pdftotext | read |

Not done: watch-list authors Feng, Weng, Chen (Yu Qing), Schmidt, Leung, Muzychuk each by name (only Momihara, Xiang, Garcia, Salazar-Lazaro covered; the phrase and topic queries would catch their skew-SHDS papers if indexed). Journal-only (non-arXiv) 2025-26 papers could be missed; OpenAlex fulltext search on topic returned none newer than 2026 Garcia items.
~35 source operations used.
