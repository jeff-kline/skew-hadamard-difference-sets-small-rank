# Release prior-art scan 01: SHDS rank / small-rank results (access date 2026-12-07)

Scope: N1 (no abelian p-group of rank <= 4 other than C_p, C_p^3 has an SHDS), N2 (C_{p^s}^2 x C_p^{2s-1}), N3 (three order-p^11 groups), N4 (F_p-linear Euler-criterion sign method, vanishing top coefficient of the square). p = 3 mod 4. Read after release-00-prior-art.md; its searches were not repeated.

## Verdicts

| Result | Verdict |
|---|---|
| N1 | PARTIAL-OVERLAP (see below): the Chen-Xiang-Sehgal bound, as restated by Ding-Wang-Xiang, already forces every abelian SHDS group of rank <= 3 to be elementary and reduces rank 4 to C_{p^s}^3 x C_{p^{s-1}}. No source found for the rank-4 residue (s >= 2), i.e. for the new part. |
| N2 | NO-SOURCE-FOUND-IN-SCOPE |
| N3 | NO-SOURCE-FOUND-IN-SCOPE |
| N4 | NO-SOURCE-FOUND-IN-SCOPE (method). Caveat: the CXS 1994 full text was not obtained, so its proof technique is unchecked. |

## Closest sources

1. Ding-Wang-Xiang, "Skew Hadamard difference sets from the Ree-Tits slice symplectic spreads", arXiv math/0609586, Thm 1.1 (read full PDF text). Quote: "Let D be a (v, k, lambda) skew Hadamard difference set in an abelian group G. Then v is equal to a prime power p^m = 3 (mod 4) ... Moreover, if G has exponent p^s with s >= 2, then s <= (m + 1)/4. In particular, if v = p^3 or p^5, then G must be elementary abelian." Also: "Theorem 1.1 contains all known results on this conjecture." (stated 2006).
   - Overlap with N1: this is the CXS bound written in terms of m (equivalent to s <= (alpha+1)/2 for m = 2 alpha + 1).
   - INFERENCE (my derivation, not in any source): with exponent p^s, rank r, order p^m, m <= r s. The bound gives m >= 4s - 1.
     - Rank <= 3: m <= 3s < 4s - 1 for s >= 2, so s = 1, G is C_p^m with m <= 3, i.e. C_p or C_p^3. So the rank <= 3 part of N1 follows from CXS in two lines.
     - Rank 4: m odd, m <= 4s and m >= 4s - 1 force m = 4s - 1 and G = C_{p^s}^3 x C_{p^{s-1}} (s >= 2). N1 for rank 4 is therefore the statement that these groups, s >= 2, contain no SHDS. Your p^7 result is s = 2.
     - N2 (m = 4s - 1) and all three N3 groups (m = 11 = 4*3 - 1) also lie exactly on the CXS boundary m = 4s - 1. This is the structural reason the boundary case is the live one.
   - Verify the inference before relying on it. I did not find it stated anywhere.
2. Momihara, EJC 27(3) (2020) P3.36 (read PDF text). Quote: "This conjecture is still open in general while an exponent bound on groups containing skew Hadamard difference sets was studied in [4]." Also "if there exists a counterexample for Conjecture 2, then there exist infinitely many counterexamples" and "Problem 23. Can one find a skew Hadamard difference set in a nonelementary abelian group?" (the Egan et al. Problem 14 restates this). Momihara does not mention rank.
3. Garcia 2606.13536 (read via pdftotext; grep for rank/exponent): no rank statement. Quote at line 405: "If we suppose that G is a p-group, trying to find exponent bounds similar to the bound given in [2] seems particularly challenging." Garcia's DCC 2026 paper (OpenAlex W7153899484, abstract read): group codes, central idempotents; nothing on existence.
4. Egan-Kotsireas-London-O Catháin 2610.27175 (grep for rank/exponent): only Problem 14 plus a "Bounded exponent" problem 13 about Hadamard matrices, not SHDS.
5. Coulter-Gutekunst, "Special subsets of difference sets with particular emphasis on skew Hadamard difference sets", DCC 53 (2009) 1-12 (read PDF text, grepped). Gives multiplier and stabilizer structure for abelian SHDS in p-groups of exponent p^s, plus Thm 5.4 (for p != 3, product of the elements of D_{p^s}, and of D minus D_{p^s}, equals 1). No rank or nonexistence theorem for non-elementary groups. Related in flavour to N4 (element-product identities) but not the F_p-linear sign method. Not in the campaign's known list.
6. Graham, "Nonexistence of (243,121,60) difference sets in C3 x C9 x C9", Zenodo 10.5281/zenodo.23534852 (2026-10-21; Zenodo record 24432580 dated 2026-11-21; OpenAlex W7223248971; it cites CXS 1994). Abstract read; full text not opened. It says Keita Baba proved this first by SAT with a verified checker. Overlap: order 3^5, rank 3. This covers all (243,121,60) difference sets, not only skew. It does not overlap N1-N3 (N1 for rank 3 order 243 already follows from CXS for skew sets). Note: it states Gordon singled this case out, which agrees with the Gordon DB listing it open in release-00. This is new compared with the DB status in release-00 (the DB commit of 2026-11-12 may predate it).
7. Muzychuk arXiv 1012.2089 (abstract read): exponentially many non-isomorphic SHDS in elementary abelian groups of order q^3; no rank result. Feng-Xiang 1101.2994 and Feng-Xiang 1201.0701 (abstracts): cyclotomic constructions in F_q additive groups; nothing on non-elementary groups. Weng-Hu DCC 50 (2009) (abstract via search snippet only): divisible difference sets, duality of SHDS in abelian groups, inequivalence; no rank result.
8. Leung-Ma and Davis (via arXiv math/0603518 abstract): Paley-parameter PDS in rank-2 abelian groups exist iff G = Z_{p^n}^2. That is about PDS, not SHDS. Use only as terminological context: "rank 2" results exist for PDS, and none was found for SHDS.
9. Citers of CXS 1994 (OpenAlex W1980515556, 25 citers, listed in full): includes Arasu-Sehgal 1999, Xiang 1995/2005, Jungnickel-Schmidt 1997, Ding-Yuan, Ding-Wang-Xiang, Weng et al., Feng 2009, Chen-Polhill, Chen-Feng 2011-13, Ding-Pott-Wang 2014, Salazar-Lazaro 2007/2014, Momihara 2020/2021, Garcia x2, Graham 2026. No title suggests a rank bound; I did not open the ones not listed above. Momihara's citers (W3083415819): 4 (Egan et al., Momihara 2021, Garcia x2), unchanged from release-00.

## Search table (this scan; all 2026-12-07)

| # | Query | Tool | Result |
|---|---|---|---|
| C | CirculantHadamard --owner openai | gh search code | HIT (openai/math), control OK |
| 1 | all:"skew Hadamard" AND all:rank | arXiv API | 2: 2602.16089 (order 1252), 1902.10204 (unrelated) |
| 2 | all:"skew Hadamard" AND all:"p-group" | arXiv | 2: 1405.0045, 2606.13536 (known) |
| 3 | all:"skew Hadamard" AND all:"small rank" | arXiv | 0 |
| 4 | Paley type + difference set + abelian | arXiv | 5; 1908.07055, 1901.10063 (PDS orders; abstracts read, not about SHDS rank) |
| 5 | au:Feng AND "skew Hadamard" | arXiv | 2: 1101.2994, 1201.0701 |
| 6 | au:Weng AND "difference set" | arXiv | 5 irrelevant (non-math) |
| 7 | au:Schmidt AND skew AND "difference set" | arXiv | 0 |
| 8 | au:Leung AND "difference set" | arXiv | 1 irrelevant |
| 9 | au:Muzychuk AND "difference set" | arXiv | 5; 1012.2089, math/0603518 relevant context |
| 10 | au:Chen AND "skew Hadamard" | arXiv | 1 irrelevant |
| 11 | au:Baba AND "difference set" | arXiv | 1 irrelevant; Baba's SAT paper not found on arXiv |
| 12 | first batch of 10 arXiv queries using http:// and sortby | arXiv | returned empty output (transport/redirect issue); redone with https. Treat the first batch as NOT PERFORMED; queries 1-11 above are the valid ones |
| 13 | arXiv id_list: 1012.2089, 1908.07055, 1901.10063, math/0603518, 1101.2994, 1201.0701 | arXiv | abstracts read |
| 14 | title search CXS | OpenAlex | resolved W1980515556 (25 cites) |
| 15 | cites:W1980515556 | OpenAlex | 25 listed (item 9) |
| 16 | cites:W3083415819 | OpenAlex | 4 |
| 17 | fulltext "skew hadamard difference sets abelian rank" | OpenAlex | 442 noisy; nothing new beyond Garcia |
| 18 | works W7223248971, W2056658886, W7153899484 | OpenAlex | abstracts (W2056658886 has none in OpenAlex) |
| 19 | Zenodo "skew Hadamard" rank | Zenodo API | 25723, unquoted noise; useless |
| 20 | Zenodo "243,121,60" | Zenodo | 1: Graham |
| 21 | Zenodo "skew Hadamard difference set" / "... sets" / "skew-Hadamard difference set" | Zenodo | 1 / 1 / 0; the two hits are the same unrelated records as in release-00 (zenodo.24768978 opened this time: signed difference sets, unrelated) |
| 22 | Zenodo "SHDS" "difference set"; "difference sets" "abelian p-group" Hadamard | Zenodo | 89 / 1452, noisy, no skew-HDS title in the first 10 of each |
| 23 | Zenodo "skew Hadamard" "rank four" | Zenodo | 207, noise |
| 24 | aiXiv search: skew Hadamard difference set; Paley difference set abelian p-group exponent; difference set abelian group nonexistence rank | aiXiv /search | no SHDS hit; nearby: Hadamard (Menon) difference sets with cyclic odd quotient, groups of order 4p^2 (not SHDS) |
| 25 | Hexagon /api/query all:"skew Hadamard"; Paley AND difference set; abelian p-group AND difference set | Hexagon | 0 / 1 unrelated / 0 |
| 26 | Hexagon RSS /rss/all, grep "skew" | Hexagon | 0 lines |
| 27-30 | gh search code: "skew hadamard difference set" (hits: qedavid/solverz signed-difference-sets notes and Lean, vatskishan03/Hadamard NOVELTY.md, others: mirrors/notes, no rank claims); "SHDS skew Hadamard" (0); three other multi-term queries returned nothing (run too quickly after each other, possibly rate-limited: treat as NOT PERFORMED) | gh | see left |
| 31 | gh search repos "skew hadamard difference" | gh | 1: jeff-kline/cyclotomic-packets (the user's own) |
| 32-33 | Semantic Scholar graph search (twice) | S2 API | NOT PERFORMED (HTTP 429 both times) |
| 34-36 | WebSearch x3 (rank / rank<=4 Z_{p^s}^2 / CXS + Leung, Schmidt, Muzychuk) | web | no source on rank; confirmed CXS, Ding-Wang-Xiang, Salazar-Lazaro context. Surfaced arXiv 2608.22936 (He-Wu, signed difference sets, unrelated: abstract and grep for "skew" gave nothing) |
| 37 | WebSearch Weng-Hu abstract | web | abstract via snippet (item 7) |
| 38-43 | Full text (pdftotext) of 2608.22936, Schmidt "field descent" and "HDS" PDFs, Ding-Wang-Xiang, Coulter-Gutekunst, Momihara EJC, Egan et al., Garcia | direct | greps as noted. Schmidt's PDFs: no "skew"/"rank" statement on SHDS |
| 44 | CXS 1994 full text (a mirror URL) | curl | NOT OBTAINED (returned HTML, not a PDF) |

About 50 operations including reads, a little over the ~40 target.

## Gaps

- CXS 1994 full text was not read; its proof method (is it a p-adic or Euler-type congruence argument?) is unverified, so N4 is judged only against sources that cite it.
- The Chen-Feng 2012-13 papers, Arasu-Sehgal 1999, Xiang's 2005 survey and Jungnickel-Schmidt 1997 were not opened. Xiang's "Recent progress in algebraic design theory" (2005) and Jungnickel-Schmidt "Difference sets: an update" (1997) are the likeliest places for a standalone rank remark: I did not look.
- Journal-only 2025-26 papers (not on arXiv/Zenodo/OpenAlex) could be missed. Semantic Scholar was not queried. Baba's SAT result is known only via Graham's abstract.
- Absence of a source is not proof of novelty.
