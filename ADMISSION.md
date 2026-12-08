# Admission record

**Current verdict: ADMITTED.** Version 0.1.0, 8 December 2026 (Chicago). Jeffery Kline. Prepared under the [public research standard](https://jeff-kline.github.io/posts/research-program/index.html).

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
