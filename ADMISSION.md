# Admission record

**Current verdict: ADMITTED.** Version 0.2.0, 9 December 2026 (Chicago); version 0.1.0 remains admitted (below).

## Version 0.2.0

**Verdict: ADMITTED.** Version 0.2.0, 9 December 2026 (Chicago). Jeffery Kline. Prepared under the [public research standard](https://jeff-kline.github.io/posts/research-program/index.html).

| Gate | State | Evidence |
| --- | --- | --- |
| P1, prior work | PASS for the searched scope | A rescan on 9 December 2026 of GitHub repositories, code and commits, Zenodo, arXiv, aiXiv, Hexagon, OpenAlex and Semantic Scholar found no earlier statement of Proposition 5.12, Corollaries 3 and 4 or Theorems 5 and 6, and no work citing or following version 0.1.0. A code-search control on this repository failed (not yet indexed), so code-search negatives for reproductions are weak. [Search log](audit/p1/search-log.md) |
| A1, claim consistency | PASS | The author approved the new and changed abstract, introduction and README sentences on 9 December 2026, then two audit-driven changes: Theorem 5 is marked as the principal result of version 0.2.0, and the abstract, Section 1.1 and README state that rank five uses the exponent bound. A prover, a separate validator, a table recount, a manuscript audit and a claims and privacy audit (process-separated AI agents) checked the additions; their findings were fixed. Theorem 6 depends on the equal-factor theorem of Camion and Mann, cited through Salazar-Lazaro. [Audit records](audit/README.md) |
| R1, reproducibility and stewardship | PASS | `make verify` printed `ALL MATCH` for all ten checks on 9 December 2026 on the tagged tree. The Zenodo ZIP matches the GitHub tag zipball byte for byte, and its manifest verifies all 87 listed files in a clean extraction, where the sixteen-page PDF rebuilt identically. In that extraction the first `make paper` stops on a rerun warning and the second succeeds; see [Corrections](CORRECTIONS.md). [Verification](VERIFICATION.md) |

**Obstacle.** Version 0.1.0 named $C_{p^3}^2\times C_{p^2}^2\times C_p$ as open and recorded at $p=3$ that its full solution space of the congruences is not totally isotropic. Proposition 5.12 excludes it by evaluating a different quadratic form on fewer congruences (Remark 5.14).

**Reach.** The same criterion settles rank five, leaves three groups in rank six, excludes the family $C_{p^2}^k\times C_p$ for every $k\ge2$, and closes 17 of the 74 groups of order at most $p^{17}$ that version 0.1.0 left open (a census of all groups, `code/status_map.py`, confirmed by a separately written recount).

**Correction.** Figure 1 of version 0.1.0 gave 11 remaining groups at order $p^{13}$ instead of 12 ([Corrections](CORRECTIONS.md)).

GitHub published v0.2.0 on 9 December 2026 at 16:01 UTC (10:01 Chicago). The tag points to commit `28aee69b2e6e0836afd92a6ca307412509da4b75`. Zenodo lists 9 December 2026 as the publication date. [GitHub release](https://github.com/jeff-kline/skew-hadamard-difference-sets-small-rank/releases/tag/v0.2.0) · [Version DOI](https://doi.org/10.5281/zenodo.25017372) · [Concept DOI](https://doi.org/10.5281/zenodo.24973195)

The GitHub zipball, downloaded twice, and the Zenodo file are 699319 bytes each. Their common SHA-256 is `522f3353e11f86209a011f4cb714aad16f9599b43f7bfb7385265d914fc92c91`. Zenodo's MD5 is `092cf7ce49b4cabe1353dbe756d7f3ec`. The default branch carries the postpublication DOI and admission record.

The author approved the release notes, the tag and release, and the admission records, and gave the admission verdict on 9 December 2026.

Hexagon deposit: [hexagon:2612.07918v1](https://hexagonmath.org/abs/2612.07918), 25 December 2026, CC BY 4.0, subject math.CO with cross-lists math.GR and math.NT. Hexagon compiled it from the uploaded `main.tex`, which is identical to `paper/main.tex` from this commit on. It adds to the source at commit `4ba94f8` the title-page line "First public release and DOI: 8 December 2026 (version 0.1.0)" and the section "Release history", which record when the work first became public; the mathematics is unchanged. Hexagon's source download is byte-identical to the upload, and its text is identical to the living PDF apart from Hexagon's identifier stamp.

## Version 0.1.0

**Verdict: ADMITTED.** Version 0.1.0, 8 December 2026 (Chicago). Jeffery Kline. Prepared under the [public research standard](https://jeff-kline.github.io/posts/research-program/index.html).

| Gate | State | Evidence |
| --- | --- | --- |
| P1, prior work | PASS for the searched scope | Searches of arXiv, Zenodo, OpenAlex, GitHub repositories and code, aiXiv and Hexagon found no earlier statement of Theorems 1 to 4, Proposition 5.10 or Corollaries 1 and 2. The conjecture is stated as open by Momihara (2020), Garcia (2026) and Egan, Kotsireas, London and Ó Catháin (2026). The equal-factor theorem is credited to Camion and Mann, and the exponent bound to Chen, Xiang and Sehgal. A pre-public rescan on 8 December 2026, which also searched the watch-list authors by name, found nothing new in scope. Sources not obtained and searches not performed are listed. The tag should follow within seven days of that rescan. [Search log](audit/p1/search-log.md) |
| A1, claim consistency | PASS | The author approved the abstract, README introduction and What is new on 8 December 2026, and later the same day Figure 1, the README tables of remaining groups and the dating of the conjecture to at least 1997. Process-separated AI reviews checked the proofs, the rank-six additions, the claims across the paper and README, and the citations; their findings were fixed. Independent expert review is pending. [Audit records](audit/README.md) |
| R1, reproducibility and stewardship | PASS | The Zenodo ZIP matches the GitHub tag zipball byte for byte. Its manifest verifies all 75 listed files. `make verify` printed `ALL MATCH` for all eight checks in a clean extraction, and the fourteen-page PDF rebuilt identically. [Verification](VERIFICATION.md) · [Corrections](CORRECTIONS.md) |

GitHub published v0.1.0 on 8 December 2026 at 12:06 UTC (06:06 Chicago). The tag points to commit `d6e96e9dd850b6e7370186a4075d2a2e04d1f31c`. Zenodo lists 8 December 2026 as the publication date. [GitHub release](https://github.com/jeff-kline/skew-hadamard-difference-sets-small-rank/releases/tag/v0.1.0) · [Version DOI](https://doi.org/10.5281/zenodo.24973196) · [Concept DOI](https://doi.org/10.5281/zenodo.24973195)

The GitHub zipball, downloaded twice, and the Zenodo file are 613494 bytes each. Their common SHA-256 is `3ea993716818c20f5763a591b1c6b828d5d6beedeeff8d978c970e57fd797a97`. Zenodo's MD5 is `e0bf82c3c1e312eee510ffb3238329dc`. The download from `archive/refs/tags/v0.1.0.zip` is a different form (611128 bytes) and is not expected to match. The default branch carries the postpublication DOI and admission record.

The site lists the paper. [Site entry](https://jeff-kline.github.io/#project-skew-hadamard-difference-sets-small-rank)

**Obstacle.** The abelian case of the conjecture is stated as open in the sources above. Before this paper, the exponent bound left the rank-four groups $C_{p^s}^3\times C_{p^{s-1}}$, and Salazar-Lazaro left open whether his necessary conditions in $C_{p^2}^{2\beta+1}\times C_p$ can be met.

**Reach.** At the first prose checkpoint (7 December 2026) no reach beyond the headline results was checked, and the author chose to proceed on the results' standalone merits. The author then asked for the rank-five reach to be stated. The same polynomial method, extended to every rank (Proposition 5.10), excludes the family $C_{p^s}^3\times C_{p^t}^2$ (odd $s\ge3$, $1\le t\le s$) and five named groups of rank six. With the exponent bound, it leaves only the orders $p^{4s-1}$ and $p^{4s+1}$ in rank at most six (Corollary 2). These results were verified by a separate validator and a write-up audit and are stated in the approved abstract.

The candidate was first frozen at local commit `059e15c` and re-frozen after Figure 1 and the README tables were added; the README and the paper now state the same counts, which `code/status_map.py` reproduces. The author made the repository public, approved the release notes, the tag and release, and the site entry, and gave the admission verdict on 8 December 2026.
