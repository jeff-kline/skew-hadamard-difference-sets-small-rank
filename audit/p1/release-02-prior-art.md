# Release 02 prior-art rescan (pre-public)

Run: 2026-12-08 ~10:45-11:15 UTC. Model: Sonnet 5.5 (claude-sonnet-5-5), effort medium. Read-only except this file.
Scope statement: only what the searched indexes contained. No novelty claim is made. Index searches (title/abstract/metadata), not full text.
Scratch scripts/logs: <scratchpad> (ax.sh, axp.py, oa.py, z.py, au.log).

## Controls (run before the searches)
| Mode | Query | Expected | Observed |
|---|---|---|---|
| GitHub repos | `gh search repos difference-sets --owner dmgordo` | dmgordo/difference-sets | PASS (3 repos incl. it) |
| GitHub code | `gh search code CirculantHadamard --owner openai` | openai/math Lean files | PASS |
| arXiv API | `all:"skew Hadamard difference sets" AND au:Garcia` | 2606.13536 | PASS (first attempt HTTP 429; retried OK) |
| arXiv API | `all:"skew Hadamard difference set"` | known list | PASS: 15 hits incl. 2606.13536, 1405.0045, Momihara, Feng-Xiang |
| Zenodo | `"skew Hadamard"` | Skew Hadamard 4040/5192 record | PASS (24357696 returned) |
| OpenAlex | cites W1980515556 (CXS) | Garcia, group-codes paper, Graham | PASS (3 citers since 2024) |
| Hexagon | `search?q=difference set` | records | PASS (several works returned; search is server-rendered) |
| aiXiv | `search?q=skew Hadamard difference set` | related records | PASS-WEAK: returns Hadamard/Menon DS items (4p^2), fuzzy ranking |

## Searches
| Source | Exact query | Result count | Relevant items |
|---|---|---|---|
| arXiv | au queries since 2024-01-01 for: Tao Feng (+difference/Hadamard/srg), Qing Xiang, Guobiao Weng, Yu Qing Chen, Bernhard Schmidt, Ka Hin Leung, Mikhail Muzychuk, Koji Momihara, Ronan Egan, Padraig/Pádraig Ó Catháin, Daniel (M.) Gordon, Stephen Garcia | 30/10/0*/0/6/3/6/1/7/38/8/0 | none skew-Hadamard-DS. Closest: Feng-Kang-Schmidt 2612.09665; Kölsch 2612.07668 (see below). *Weng/Chen: 0 or only noise (name collision); NOT a clean negative |
| arXiv | `all:"skew Hadamard" ` 2026-11-25..12-09 | 0 | none |
| arXiv | `all:"skew difference set"` 2024-2026 | 0 | none |
| arXiv | `all:"Paley difference set"` 2024-2026 | 0 | none |
| arXiv | `all:"difference set" AND all:"abelian p-group"` 2024-2026 | 3 | 2612.07668 (Kölsch), 2610.24408 (arrays), 2407.15632 (PDS Denniston); none skew |
| arXiv | `all:"skew-Hadamard"` 2024-2026 | 7 | 2606.13536 (known), 2602.16089 (matrix order 1252), 2402.11074 (order 36), others matrices/frames; none on abelian p-group DS |
| arXiv | `all:"difference sets" AND all:"non-elementary abelian"` 2024-2026 | 1 | 2607.19842 (negative Latin-square-type PDS, 2-groups); different object |
| arXiv | `all:"Hadamard difference set"` 2026-11-25..12-09 | 2 | 2612.09665; 2612.03150 (sequences) |
| arXiv | `all:"difference set" AND all:"p-group" AND cat:math.CO` 2026-11-25..12-09 | 1 | 2612.07668 |
| arXiv | `all:"Chen-Xiang-Sehgal" OR "Chen, Xiang and Sehgal"` | 0 | none |
| arXiv | `all:"skew Hadamard difference set"` (all years) | 15 | all known/older (Momihara, Feng-Xiang, Muzychuk 1012.2089, Ding-Pott-Wang, Ding-Wang-Xiang math/0609586) |
| OpenAlex | cites CXS W1980515556, from 2024 | 3 | Des. Codes Cryptogr. 2026 group codes (10.1007/s10623-026-01846-6, abstract only read earlier: no nonexistence); Garcia 2606.13536; Zenodo 23534852 (Graham, (243,121,60) in C3xC9xC9) |
| OpenAlex | cites Garcia 2606.13536 (W7164540885) | 0 (cited_by_count 0) | none |
| OpenAlex | cites Egan et al. 2610.27175 (W7223155683) | 8 | titles only: Williamson 65, BH(122,6), Butson power projections, determinantal bounds, Hadamard 668 check, etc.; none skew DS |
| OpenAlex | cites Salazar-Lazaro 1405.0045 | 1 | Garcia only |
| Zenodo | `"skew Hadamard difference set"` + publication_date>=2026-11-01 | 1 | 24768978 (two-layer signed difference sets, Paley schemes): signed DS, different object (screened earlier) |
| Zenodo | 10 further queries (skew Hadamard abelian; difference set rank abelian p-group; exponent bound; Paley nonexistence; 2187; Chen-Xiang-Sehgal; ...) since 2026-11-01 | noisy (hundreds-thousands) / 0 | no skew-DS rank/p-group record by title in top 15 of each. Unquoted terms make Zenodo ranking unreliable: weak negative |
| GitHub repos | `skew Hadamard difference set` / `skew-Hadamard difference set` | 1 | ONLY the paper's own repo jeff-kline/skew-hadamard-difference-sets-small-rank (updated 2026-12-08T10:45Z); see FLAG |
| GitHub code | 4 queries: skew Hadamard difference set abelian; difference set Chen Xiang Sehgal exponent; skew Hadamard elementary abelian p-group; C_{p^s} skew Hadamard difference set | 0 each | none (0 is also what an unindexed corpus returns; earlier log saw a spurious 0 on a control) |
| GitHub commits | `gh api repos/dmgordo/difference-sets/commits` | HEAD still e936aab (2026-11-12); `since=2026-11-12T12:00Z` returns only that commit | no change since; (2187,1093,546) entries unchanged by inference from no new commit |
| aiXiv | search q = skew Hadamard difference set; skew-Hadamard; Paley difference set; abelian p-group difference set | 30 / fuzzy | no skew Hadamard DS result. Related: aiXiv 2610.02827 / Schmidt 2610.37417 (Hadamard DS, order 4p^2), 2611.00632 (Lander, abelian cyclic Sylow), circulant Hadamard (OpenAI 179) |
| Hexagon | search q = skew Hadamard; skew Hadamard difference set; Paley difference set; abelian p-group difference set; Chen Xiang Sehgal | 0 works each | none; q=skew alone: 28 unrelated (Schur, braces). Homepage grep: 0 hits |

Items surfaced that are NOT skew but are abelian-DS adjacent (read abstract only, via arXiv API):
- Kölsch 2612.07668 (2026-12-04): new infinite DS family in elementary abelian p-group x cyclic; disproves multiplier conjecture.
- Feng-Kang-Schmidt 2612.09665 (2026-12-06): five families disproving multiplier conjecture; bases McFarland, Spence, "Hadamard difference sets of order ..." (abstract truncated in my read; the Hadamard base is Menon-type, not skew). Neither mentions skew DS or non-elementary SHDS; both have gcd(v,n)>1 parameters, which excludes Paley parameters (v = 3^k, n = (v-1)/4 coprime to v). Not read in full.
No item contradicts the conjecture; no new SHDS in a non-elementary abelian group was found.

## Statement verdicts
1. Rank <= 4 (C_p, C_p^3 only; new part C_{p^s}^3 x C_{p^(s-1)}): NO-SOURCE-FOUND-IN-SCOPE for the new part. Known credit from earlier rounds stands: ranks <= 3 follow from CXS 1994 (DOI 10.1007/bf01388647; exponent bound s <= (m+1)/4, restated as Ding-Wang-Xiang math/0609586 Thm 1.1). Nothing new this round.
2. C_{p^s}^2 x C_p^(2s-1): NO-SOURCE-FOUND-IN-SCOPE.
3. Order p^7 abelian => elementary: NO-SOURCE-FOUND-IN-SCOPE. Gordon's database (HEAD e936aab) lists (2187,1093,546) in [3,9,9,9] and [3,3,3,9,9] as Open (earlier log; no repo change since). Garcia 2606.13536 and Egan et al. Problem 14 state the question open (earlier log).
4. Rank five (a_1+a_4 <= alpha-1; C_{p^s}^3 x C_{p^t}^2; C_{p^s}^5): NO-SOURCE-FOUND-IN-SCOPE.
5. Rank six criteria and general-rank polynomial/Euler/Legendre-sign criterion: NO-SOURCE-FOUND-IN-SCOPE.
6. Rank <= 6 and exponent p^s, s>=2 => order p^(4s-1) or p^(4s+1): NO-SOURCE-FOUND-IN-SCOPE.
Open cases C_{p^3}^2 x C_{p^2}^2 x C_p and C_{p^3}^2 x C_{p^2} x C_p^3: nothing found settling either (no hits at all in scope).
Contradicting constructions (SHDS in non-elementary abelian group): none found. Momihara EJC 2020 Problem 23 (earlier log) still the cited open question.

## FLAG
The paper's own repository jeff-kline/skew-hadamard-difference-sets-small-rank appears in public `gh search repos` results (updated 2026-12-08T10:45Z). If the release is meant to be pre-public, check its visibility now (`gh repo view --json visibility`); I did not inspect or change it.

## Gaps (NOT PERFORMED or not read in full)
- Full texts: CXS 1994, Johnsen, Camion-Mann, Kölsch 2612.07668, Feng-Kang-Schmidt 2612.09665, the 8 citers of Egan et al., the 3 citers of CXS (abstract/title only), Zenodo records beyond titles.
- Weng and Y. Q. Chen arXiv au: queries were ambiguous (name collisions, 236 noise hits for Weng under a broad filter); no clean author-level negative. OpenAlex author-ID queries not run.
- Semantic Scholar, Google Scholar, MathSciNet, zbMATH NOT PERFORMED.
- GitHub code search returning 0 is weak evidence; Zenodo unquoted queries noisy; aiXiv search is fuzzy and its result counts were not extracted; Hexagon search is exact-token.
- arXiv listing pages for math.CO were not scanned directly; the API date-window queries (2026-11-25..12-09) substituted. Date field is submittedDate, so papers announced but submitted earlier are outside the window.
- Dmgordo entries for (2187,1093,546) not re-read this round; unchanged status is inferred from no new commit.
