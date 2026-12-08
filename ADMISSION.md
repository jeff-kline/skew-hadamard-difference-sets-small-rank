# Admission record

**Current verdict: NOT YET ADMITTED.** Local release candidate v0.1.0, 8 December 2026. Jeffery Kline. Prepared under the [public research standard](https://jeff-kline.github.io/posts/research-program/index.html).

| Gate | State | Evidence |
| --- | --- | --- |
| P1, prior work | PASS for the searched scope | Searches of arXiv, Zenodo, OpenAlex, GitHub repositories and code, aiXiv and Hexagon found no earlier statement of Theorems 1 to 4, Proposition 5.10 or Corollaries 1 and 2. The conjecture is stated as open by Momihara (2020), Garcia (2026) and Egan, Kotsireas, London and Ó Catháin (2026). The equal-factor theorem is credited to Camion and Mann, and the exponent bound to Chen, Xiang and Sehgal. A pre-public rescan on 8 December 2026, which also searched the watch-list authors by name, found nothing new in scope. Sources not obtained and searches not performed are listed. The tag should follow within seven days of that rescan. [Search log](audit/p1/search-log.md) |
| A1, claim consistency | PASS for the local candidate | The author approved the abstract, README introduction and What is new on 8 December 2026. Process-separated AI reviews checked the proofs, the rank-six additions, the claims across the paper and README, and the citations; their findings were fixed. Independent expert review is pending. [Audit records](audit/README.md) |
| R1, reproducibility and stewardship | PARTIAL | `make verify` reproduces all seven stored check outputs, and `make paper` rebuilds the fourteen-page PDF byte for byte. Public release and permanent archive verification remain pending. [Verification](VERIFICATION.md) · [Corrections](CORRECTIONS.md) |

**Obstacle.** The abelian case of the conjecture is stated as open in the sources above. Before this paper, the exponent bound left the rank-four groups $C_{p^s}^3\times C_{p^{s-1}}$, and Salazar-Lazaro left open whether his necessary conditions in $C_{p^2}^{2\beta+1}\times C_p$ can be met.

**Reach.** At the first prose checkpoint (7 December 2026) no reach beyond the headline results was checked, and the author chose to proceed on the results' standalone merits. The author then asked for the rank-five reach to be stated. The same polynomial method, extended to every rank (Proposition 5.10), excludes the family $C_{p^s}^3\times C_{p^t}^2$ (odd $s\ge3$, $1\le t\le s$) and five named groups of rank six. With the exponent bound, it leaves only the orders $p^{4s-1}$ and $p^{4s+1}$ in rank at most six (Corollary 2). These results were verified by a separate validator and a write-up audit and are stated in the approved abstract.

The freeze will be a local candidate commit. The repository URL in [the citation metadata](CITATION.cff) is the intended publication location. Creating the private repository, pushing, making it public, the release tag, the Zenodo archive and the site entry are separate decisions for the author.
