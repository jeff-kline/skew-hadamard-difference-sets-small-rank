> Saved by the coordinator from L3's hand-back message (L3's own write was refused by the harness), 2026-12-09.

# L3 prior-art report: v0.2.0 fast follow, skew HDS in abelian groups of small rank

Lane L3 (Sonnet 5.5, high). Run 2026-12-09, about 13:54 to 14:15 UTC. No novelty verdict.

**`L3/REPORT.md` was not written.** The Write tool refused ("Subagents should return findings as text, not write report files"), and I did not work around the refusal. This message is the full report. Raw logs and scripts are on disk in `L3/logs/`, `L3/*.sh` and `L3/*.py`. Downloaded PDFs are in per-source directories under `L3/` (`dl_dwx`, `dl_mom`, `dl_garcia`, `dl_sl`, `dl_2612_12658`, `dl_z24769057`, `dl_web`).

Everything is an index or listing search unless marked OPENED, and absence in an index is not absence in the literature. Labels:
- OPENED: page or PDF read and grepped.
- SNIPPET: result list, abstract or search-engine summary only.
- NOT PERFORMED: not done or failed. A failure is not "no hits".

## 0. Headline

1. **No source found** that excludes any of C_{p^2}^4 x C_p, C_{p^2}^k x C_p, C_{p^s}^4 x C_p or C_{p^3}^2 x C_{p^2}^2 x C_p, including order 3^9 or 3^11 groups such as Z_9^4 x Z_3. **No source found** stating that rank five (or at most five or six) forces elementary abelian. What exists is the open conjecture "abelian + SHDS implies elementary abelian" and the case of order p^3 or p^5. Quotes are in 3.1.
2. **No source found** with a restriction, quotient or projection form of the polynomial-method or Euler-criterion congruence argument for skew Hadamard or Paley-type difference sets. The nearest items, which differ in object or method, are in 3.2.
3. **No work found since 2026-12-08 that cites, follows or reproduces v0.1.0.** OpenAlex lists 0 citers of the v0.1.0 record. Details are in 3.3.
4. **The GitHub code-index control for the paper itself failed.** The repository's own contents are not in the code index, so code search cannot detect reproductions of v0.1.0 text. Code-search negatives are weak.

## 1. Source ledger (control first, then searches)

All rows are dated 2026-12-09.

### GitHub repository search (`gh search repos`, authenticated as jeff-kline), OPENED (result lists). Logs: `logs/gh_repos.log`, `logs/gh_repos2.log`
- **Positive control PASS.** `gh search repos skew-hadamard-difference-sets-small-rank` returned `jeff-kline/skew-hadamard-difference-sets-small-rank`. It was created 2026-12-08T10:45:31Z, updated 2026-12-08T12:00:54Z, and visibility is now **public**.
- Queries, with terms as separate arguments:
  - `skew hadamard difference set`
  - `skew-hadamard`
  - `paley difference set`
  - `"difference set" abelian p-group`
  - `hadamard difference set rank`
  - `chen xiang sehgal`
  - `skew hadamard small rank`
  - `skew hadamard "difference sets" polynomial method`
  - `3^9 difference set`
  - `skew hadamard exponent bound`
  - `Z9 skew hadamard`
  - `difference set --created ">=2026-12-08"`
  - sorted-by-updated passes over `skew hadamard`, `hadamard difference set`, `difference set`, `difference sets abelian`, `paley type`
- **Result.** Apart from the paper repo and other jeff-kline repos, nothing on skew HDS in abelian groups. `difference set` created on or after 2026-12-08 returns only the paper repo.
- Adjacent, not SHDS:
  - `Generalised-Superintelligence/{Difference-Sets-Small-Groups, Partial-Difference-Sets, Cyclic-Difference-Sets}` (pushed 2026-12-07).
  - `dmgordo/difference-sets` (HEAD still e936aab of 2026-11-12).
  - `abhidinkale/signed-difference-sets` and clones (signed DS).
  - `adrianmaciasquintero/weighing-matrices` (matrices).

### GitHub code search (`gh search code`), OPENED (result lists). Logs: `logs/gh_code.log`, `logs/gh_code2.log`, `logs/gh_cite.log`
- Queries were spaced 8 to 9 s apart. No rate-limit error occurred, and every call returned JSON. An empty `[]` is therefore a genuine empty result, subject to control 2.
- **Control 1 PASS.** `gh search code CirculantHadamard --owner openai` returned `openai/math` Lean files.
- **Control 2 FAILED.** `gh search code status_map --repo jeff-kline/skew-hadamard-difference-sets-small-rank` returned `[]`. `gh search code skew --owner jeff-kline` also returned `[]`.
- Queries:
  - `SHDS "difference set" skew`
  - `skew-hadamard-difference-sets-small-rank`
  - `"skew Hadamard difference set"`
  - `skew Hadamard difference set rank five elementary abelian`
  - `"C_{p^2}^4" skew Hadamard`
  - `"elementary abelian" "skew Hadamard difference set" nonexistence`
  - `"Euler criterion" "difference set" abelian p-group`
  - `"Legendre symbol" "difference set" "polynomial method"`
  - `Chen Xiang Sehgal exponent bound difference set`
  - `"skew Hadamard" 19683`
  - `"skew Hadamard" "rank five"`
  - `"exponent bound" "skew Hadamard difference set"`
  - `Sehgal "difference set"`
  - `"skew Hadamard" "small rank"`
  - `24973196`
  - `"Skew Hadamard difference sets in abelian groups of small rank"`
  - `Kline skew Hadamard difference sets`
  - `Proposition 5.10 skew Hadamard`
  - `prop:G skew`
- **Hits.** Metadata mirrors (arxiv_meta, dblp, WOS), `qedavid/solverz` (signed DS, screened in the v0.1.0 log), `6/clank-lab`, `incrediblecrab/armchair-mathematics`, `eliottcassidy2000/math`, `Mapika/math` and `vatskishan03/Hadamard`. All are noise by title or path. No hit for any rank, elementary-forcing or quotient-criterion statement.
- `gh search commits "skew Hadamard"` sorted by author date (`logs/gh_commits.log`): the newest relevant non-jeff-kline items are `eb1386/mathproofs` (2026-12-01 and 12-02) and `qedavid/solverz` (12-02, signed DS). `gh search issues` for the repo name and the DOI found nothing relevant.
- OPENED: `6/clank-lab/results/difference-set-243/paper/paper.tex` (Graham, 2026-11-22). It covers nonexistence of (243,121,60) in C3xC9xC9 for ordinary difference sets. It cites Chen–Xiang–Sehgal only to say that a "skew-only exponent bound cannot be applied to the ordinary difference-set question". Not about rank.
- OPENED: `eb1386/mathproofs` READMEs `garcia-skew-exponent`, `garcia-skew-p-groups` and `ternary-skew-difference-sets` (Lean-checked, 2026-12-01 and 12-02).
  - `garcia-skew-exponent` states: "If a group of order p^{2a+1} admits a skew Hadamard difference set, then every element has order dividing p^{a+1}". This is for general groups. The README itself notes that Johnsen's bound already gives it for abelian groups.
  - `garcia-skew-p-groups` shows every finite group with an SHDS is a p-group.
  - Neither mentions rank or elementary-abelian forcing.

### Zenodo (REST API), OPENED (hit lists). Logs: `logs/zenodo*.log`, `logs/zen_hadamard_all.log`
- **Control PASS.** q=`"skew Hadamard difference sets" "small rank"` returned 24973196 first. q=`"skew Hadamard" AND ("difference set" OR "difference sets")` returned 24973196, 24765370 and 24356140.
- Queries:
  - `"skew Hadamard difference set"`
  - `"skew Hadamard" AND "abelian"`
  - `"skew Hadamard difference set" AND "elementary abelian"`
  - `"difference set" AND "abelian p-group" AND "rank"`
  - `"Paley difference set" OR "Paley-type difference set"`
  - `"Chen-Xiang-Sehgal" OR "Chen, Xiang, and Sehgal"`
  - `"exponent bound" AND "difference set"`
  - `"skew Hadamard" AND "polynomial method"`
  - `"Z_9" AND "skew Hadamard"`
  - `"difference set" AND "Euler criterion"`
  - `"skew-Hadamard difference set"`
  - `"Paley" AND "difference set" AND "abelian"`
  - `"difference set" AND "exponent" AND "elementary abelian"`
  - `"Menon" AND "difference set" AND "p-group"`
  - `"skew Hadamard difference sets" AND "nonexistence"`
- Date-windowed queries with `publication_date:[2026-12-08 TO *]` for `"skew Hadamard"`, `"difference set"`, `"difference sets"` and `"Hadamard"` (all 32 hits read by title). Also `"Paley" AND "difference set"` since 2026-12-01.
- Citation-link queries: `"24973196"`, `"zenodo.24973196"` and `related.identifier:"10.5281/zenodo.24973196"`.
- **Result.** The only skew-HDS record since 2026-12-08 is the paper itself. Other Dec 8–9 difference-set records are signed, cyclic or unrelated:
  - 24989869 and 24989872 (Johnson, signed DS)
  - 24971475 (Stapleton, signed DS)
  - 24979142 (cyclic difference data)
  - 24963628 (cyclic planar)
  - 24985277 (Petersen forts)
- The DOI-string queries return nothing citing the paper. Zenodo query syntax is fragile, so this is a weak negative.

### arXiv API and listings, OPENED. Logs: `logs/arxiv1.log`, `logs/arxiv2.log`
- My first arXiv script (`ax2.py`) failed on response parsing and its empty output is not a result. It was replaced by `ax3.py`.
- **Control PASS.** `all:"skew Hadamard difference set"` returned 15 items. These include Momihara (1207.2197, 1308.1161, 2011.14523), Feng–Xiang (1101.2994), Feng–Momihara–Xiang (1201.0701), Muzychuk (1012.2089), Ding–Wang–Xiang (math/0609586), Salazar-Lazaro (1405.0045) and Garcia (2606.13536).
- All-years queries, with hit counts where recorded:
  - `"skew Hadamard difference sets"` and `"skew-Hadamard difference set"`
  - `"skew Hadamard" AND "abelian"` (8)
  - `"skew Hadamard" AND "elementary abelian"` (4)
  - `"skew Hadamard" AND "exponent"` (3)
  - `"Paley type difference set"` (0)
  - `"Paley difference set"` (4)
  - `"Paley-type" AND "difference set" AND "abelian"` (5)
  - `"difference set" AND "elementary abelian" AND "rank"` (1, unrelated)
  - `"Chen" AND "Xiang" AND "Sehgal"` (0)
  - `"Chen, Xiang" AND "Sehgal"` (0)
  - `"exponent bound" AND "difference sets"` (1, Salazar-Lazaro)
  - `"exponent bound" AND "skew Hadamard"` (1)
  - `"skew difference set"` (0)
  - `"Hadamard difference set" AND "abelian p-group"` (0)
  - `"Kline" AND "Hadamard"` (0; the API does not find Zenodo-only papers)
- Date-windowed queries (submittedDate up to 2026-12-10):
  - `"difference set"` from 12-08: 2 unrelated.
  - `"difference sets"` from 12-06: 6, only 2612.09665 adjacent.
  - `"Hadamard" AND "abelian"` from 12-06: 2612.09665 only.
  - `"skew" AND "Hadamard"` from 12-04: 2612.12658 only.
  - `"Paley"` from 12-06: 6 unrelated.
  - `"p-group" AND "difference"` from 12-01: 2612.07668 plus one unrelated.
  - math.CO `"abelian group" AND "difference set"` from 11-25: 2612.07668.
  - `"elementary abelian" AND "difference set"` from 10-01: 2612.07668.
- **Listings.** `https://arxiv.org/list/math.CO/recent?skip=0&show=1000` covers 3–9 Dec 2026 (451 entries). Title grep for difference set, Hadamard, abelian, skew, Paley, p-group, Gauss sum, cyclotomic, group ring and multiplier gave 2612.12658, 2612.12372, 2612.11212, 2612.09665 and 2612.07668. The last two serve as listing controls. The same grep on math.NT (196), math.GR (105), cs.IT (157) and math.RT (87) found nothing relevant.
- Abstracts read via the API: 1901.10063 and 1908.07055 (Z. Wang, Paley-type PDS orders, not rank or exponent) and 1207.2197.

### aiXiv (aixiv.online, server-rendered), OPENED. Logs: `logs/aixiv.log`, `logs/aixiv_indexed.txt`
- **Control PASS.** `search?q=circulant Hadamard conjecture` returned /abs/2610.00626. Ranking is fuzzy.
- Queries:
  - `skew Hadamard difference sets abelian`
  - `skew Hadamard`
  - `Paley difference set`
  - `abelian p-group difference set rank`
  - `difference sets elementary abelian exponent bound`
  - `Chen Xiang Sehgal`
  - `polynomial method difference set`
- **Result.** No skew-HDS or abelian-SHDS item. Only related items appeared: 2612.02590 (Lander), 2610.02827 (Hadamard DS of order 4p^2), 2611.00632, and the author's own 2612.02441.
- `list/all?order=indexed`, skip 0–350, 387 items, newest 2612.03211: grep for difference set, Hadamard, Paley, abelian, p-group and skew gave nothing on SHDS. The index lags.

### Hexagon (hexagonmath.org, server-rendered search), OPENED. Log: `logs/hexagon.log`
- **Control PASS.** `search?q=Hadamard difference sets` returned 2611.00102v1. The search is strict on token sets: `skew Hadamard` returns 0, although `skew` and `Hadamard` separately return many.
- Queries:
  - `skew Hadamard`
  - `skew Hadamard difference set`
  - `Paley difference set`
  - `difference set abelian p-group`
  - `abelian group rank elementary abelian`
  - `Chen Xiang Sehgal`
  - `exponent bound difference set`
  - `polynomial method Legendre symbol`
  - `Menon difference set`
  - the single words `difference`, `Hadamard`, `abelian` and `skew`, with per_page=100
- **Result.** No skew-HDS item. The homepage "recent" list tops out at 2612.00931 (index lag).

### OpenAlex, OPENED (API). Logs: `logs/openalex*.log`
- **Control PASS.** `search=skew Hadamard difference set` returned Ding–Yuan 2005, Muzychuk, Feng–Xiang, Momihara and Salazar-Lazaro.
- Citation filters:
  - `cites:W7248841613` (the v0.1.0 record, DOI 10.5281/zenodo.24973195): **0 citers**.
  - `cites:W7164540885` (Garcia): 1 citer, Đoković–Kotsireas–Kumar–Ó Catháin–Seberry, arXiv 2612.12658.
  - `cites:W1980515556` (Chen–Xiang–Sehgal) since 2026-06-01: Garcia, and Graham's Zenodo 23534852.
  - `cites:W2530706547` (Salazar-Lazaro): Garcia only.
  - `cites:W7223155683` (Egan et al.) since 2026-12-01: 3 citers (Gilman 2612.00800, Orden Zenodo 24852598, 2612.12658), none SHDS.
- Topic searches, both date-windowed and open:
  - `skew Hadamard difference set` from 2026-06-01. The newest relevant item is the paper itself, W7248841613 (2026-12-08).
  - `difference set abelian group` from 2026-12-01
  - `Paley difference set` from 2026-10-01
  - `abelian p-group elementary abelian difference set exponent` from 2026-09-01
  - `Hadamard difference set` from 2026-12-05
  - a title search for the paper (only the paper)
  - six open topic searches covering Paley-type PDS and exponent conditions, polynomial method plus Euler criterion, quotient/projection/character-sum congruences, the elementary-abelian conjecture with Chen–Xiang–Sehgal, rank in groups containing an SHDS, and nonexistence of Paley sets in non-elementary groups
- Nothing on rank or quotient criteria for SHDS.

### Semantic Scholar (citation graph), OPENED. Log: `logs/semsch.log`
- Citers of Chen–Xiang–Sehgal (DOI 10.1007/BF01388647): 22. The newest is Garcia (2026-06-11), and none are later.
- Citers of Ding–Wang–Xiang (math/0609586): 10. The newest is arXiv 2609.22754 (2026-09-19), none on SHDS rank.
- Citer queries for Garcia and Salazar-Lazaro hit HTTP 429 and are **NOT PERFORMED**. OpenAlex covers both above.

### General web search (WebSearch, standard mode), SNIPPET
- Queries:
  - `skew Hadamard difference set abelian group rank five must be elementary abelian`
  - `"skew Hadamard difference sets in abelian groups of small rank"`
  - `skew Hadamard difference set nonelementary abelian p-group nonexistence quotient character sum congruence`
  - `abelian group of order 3^9 skew Hadamard difference set Z_9 exponent nonexistence`
  - `Chen Xiang Sehgal "An exponent bound on skew Hadamard abelian difference sets" citing rank p-group elementary abelian improvement`
  - `skew Hadamard difference sets abelian groups December 2026 arXiv new result nonexistence C_{p^2}`
- **The paper's exact-title query did not return the paper.** The engine does not index the Zenodo record, so web search is blind to v0.1.0 and to anything copying it.
- The results were the classical set (Ding–Wang–Xiang, Momihara EJC 2020, Muzychuk, Feng–Xiang, Garcia, Salazar-Lazaro).

### Other
- GSI research list (generalised.si/research), SNIPPET: items GSI-R-0019..0025 (cyclic, partial and Hadamard difference sets, weighing matrices) and GSI-R-0002 (skew-symmetric Hadamard matrices). No abelian SHDS item.
- NOT PERFORMED: Google Scholar, MathSciNet and zbMATH (no access), and any full-text index search.

## 2. Texts OPENED and grepped

| Text | Why |
|---|---|
| Ding–Wang–Xiang, arXiv math/0609586 | statement of what was known on the elementary-abelian conjecture |
| Momihara, EJC 27(3) (2020) #P3.36 | Conjecture 2, Problem 23 |
| Garcia, arXiv 2606.13536 (AJC 95(2)) | current statement of the abelian conjecture |
| Salazar-Lazaro, arXiv 1405.0045 | conditions for C_{p^2}^{2a+1} x C_p; Thm 1.2(4) |
| Đoković et al., arXiv 2612.12658 | the only new (8 Dec) item mentioning skew HDS |
| Johnson, Zenodo 24769058 (P3-nonexistence.pdf; the search record 24769057 redirects to it) | signed-DS criteria on quotients |
| Graham, `6/clank-lab` paper.tex | mentions Chen–Xiang–Sehgal |
| `eb1386/mathproofs` READMEs | Lean proofs on Garcia's questions |

## 3. Findings with exact quotes

### 3.1 Near item 1 (elementary-abelian forcing, rank, specific groups)

- **Ding–Wang–Xiang, math/0609586, Theorem 1.1 (OPENED).**
  - Statement: "Let D be a (v, k, λ) skew Hadamard difference set in an abelian group G. Then v is equal to a prime power p^m ≡ 3 (mod 4), and the quadratic residues modulo v are multipliers of D. Moreover, if G has exponent p^s with s ≥ 2, then s ≤ (m + 1)/4. In particular, if v = p^3 or p^5, then G must be elementary abelian."
  - Next paragraph: "It was conjectured that if an abelian group G contains a skew Hadamard difference set, then G has to be elementary abelian. This conjecture is still open in general. Theorem 1.1 contains all known results on this conjecture."
  - This concerns **order** p^5, not rank five. It does not cover rank five at order p^7 or above.
- **Momihara, EJC 27(3) (2020), OPENED.**
  - "Conjecture 2. If an abelian group contains a skew Hadamard difference set, then the group is necessarily elementary abelian. This conjecture is still open in general while an exponent bound on groups containing skew Hadamard difference sets was studied in [4]."
  - "Problem 23. Can one find a skew Hadamard difference set in a nonelementary abelian group?" (already in the v0.1.0 log)
- **Garcia, 2606.13536 (2026), OPENED.** "There has been significant effort to restrict which abelian p-groups could admit an SHDS (see [1], [2] and [6]), and it is conjectured that a finite abelian group G admits an SHDS if and only if G is elementary abelian." No rank statement.
- **Salazar-Lazaro, 1405.0045, abstract (OPENED).** "We will also show a set of necessary existence conditions for the family of groups G = (Z/p²Z)^{2α+1} × (Z/pZ). These conditions will be given as integral solutions to non-trivial equations in the group algebra of (Z/pZ)^{2α}."
  - Proposition 1.7 treats G = Z/p × (Z/p²)^{2α+1}, an odd number of C_{p^2} factors. Its item 2 reads "If α = 1, then D'' is a GSHDS in L".
  - The text says "We leave as an open problem the explicit calculation of L_0".
  - These are necessary conditions, not an exclusion. The even case C_{p^2}^k × C_p is not covered by Prop. 1.7. The paper is already cited in v0.1.0 §1.2.
- **Salazar-Lazaro Thm 1.2(4) (the equal-factor theorem, attributed to Camion–Mann).** "If G = Z/p^{a1} Z × … × Z/p^{ar} Z where a1 ≥ … ≥ ar and a1 ≥ 2, then a1 = a2."
- **Johnson, Zenodo 24769058.** The text has no "skew", "Sehgal" or "Ma's lemma" beyond the abstract. Its section 10 is titled "Gluing cyclic images on an elementary abelian group". It concerns signed difference sets, a different object.
- **No source found** that states or proves any of the following. Searches used terms such as `rank five`, `19683`, `C_{p^2}^4`, `Z_9`, `3^9` and `elementary abelian`, across every source in section 1.
  - (a) Rank five (or at most five or six) with an SHDS forces C_p^5, or elementary abelian or the three exceptional groups.
  - (b) An exclusion of C_{p^2}^4 × C_p, general C_{p^2}^k × C_p, C_{p^s}^4 × C_p, C_{p^3}^2 × C_{p^2}^2 × C_p, or the order-3^9 and 3^11 groups.
  - Note that Z_9^4 × Z_3 has order 3^9 and is C_{p^2}^4 × C_p at p = 3.

### 3.2 Near item 2 (restriction, quotient, projection forms)

- **Johnson, Zenodo 24769057/24769058, abstract (SNIPPET, text partly OPENED), signed difference sets, 2026-12-04.**
  - "Divisibility of character values, from decomposition groups, and Ma's lemma restrict the images of such a set on quotients; bounds on the ternary coefficients, the parity of the zeros in a coset and the sizes of the two sign populations strengthen those restrictions."
  - This is a quotient-image method, but for signed DS aimed at "the case in which a prime divides both the group order v and n = k − λ". For an SHDS, n = (v+1)/4 is coprime to p, so the situation differs. There is no SHDS statement in the text (grep).
- **Salazar-Lazaro, 1405.0045, abstract.** "a general p-divisibility condition of the difference intersection numbers ν_{G,L}(h, D) = |D ∩ hL| − |D(n_0) ∩ hL| of a GSHDS for a special class of subgroups L." This is a restriction-to-subgroup coset-count congruence for GSHDS. It is not the polynomial or Euler-criterion method. It is already in the v0.1.0 reference list.
- **Not related by content.**
  - Z. Wang 1901.10063 and 1908.07055 (Paley-type PDS orders).
  - Kölsch 2612.07668 and Feng–Kang–Schmidt 2612.09665 (multiplier-conjecture counterexamples, abstract level).
  - Đoković et al. 2612.12658 (matrices). Its only SHDS sentence is: "An abelian group containing a skew Hadamard difference set, a (v, (v − 1)/2, (v − 3)/4) difference set D with D ∩ −D = ∅, has prime power order, and Garcia extends this to nilpotent groups [31]."
- **No source found** for an Euler-criterion or Legendre-symbol congruence method, or its quotient form, applied to SHDS or Paley-type difference sets.

### 3.3 Item 3 (since 2026-12-08)

- v0.1.0 is now publicly visible. The GitHub repo is public (created 2026-12-08T10:45:31Z), Zenodo 24973196 is published (2026-12-08), and OpenAlex W7248841613 shows cited_by_count 0.
- **Not found:** any record, repo, issue, commit, or arXiv, aiXiv or Hexagon item that cites, follows or restates v0.1.0 or its theorems. The limits are:
  - Zenodo has no reverse-citation link for the record.
  - The GitHub code index lacks the repository (control 2).
  - Web search does not index the Zenodo record.
  - The arXiv API does not find Zenodo-only papers.
- **New adjacent items in 2026-12-01 to 12-09, none on abelian SHDS structure:**
  - arXiv 2612.12658, a survey of skew and symmetric Hadamard **matrices**. It cites Kline's matrix papers and Garcia, not v0.1.0.
  - Kölsch 2612.07668 and Feng–Kang–Schmidt 2612.09665 (non-skew DS families).
  - `eb1386/mathproofs` Lean proofs of Garcia's Conjecture 2.9 and the general-group exponent bound (2026-12-01 and 12-02).
  - Johnson's signed-DS Zenodo records (12-04 to 12-08).
  - GSI difference-set repositories (12-07).

## 4. Gaps

- Searches were index or metadata only (arXiv API, Zenodo API, OpenAlex, listings). I did not read the full texts of the 22 Chen–Xiang–Sehgal citers, beyond the items in section 2.
- Chen–Xiang–Sehgal 1994 and Camion–Mann full texts were not read (the same gap as v0.1.0).
- The Hexagon and aiXiv indexes lag (newest IDs 2612.00931 and 2612.03211).
- Google Scholar, MathSciNet and zbMATH were not performed. Semantic Scholar was performed for two of four items.
- The Zenodo `related.identifier` search returned 0, but that field is not guaranteed to be indexed for fresh records.
