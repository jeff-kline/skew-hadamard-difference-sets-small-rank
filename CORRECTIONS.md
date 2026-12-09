# Corrections

After publication, material changes to a theorem, a proof, a computation or the priority record should receive a dated explanation, an identifiable version and a link to the affected release. A withdrawal should explain which conclusions are affected. A later result that supersedes one of these results will be noted here and in the README. Prior public versions should remain available with their correction notices.

## Version history

Version 0.1.0 was released on 8 December 2026. The post-archive update adds the DOI to the reading copy and records admission. [Archived edition](https://doi.org/10.5281/zenodo.24973196)

Version 0.2.0 was released on 9 December 2026 ([archived edition](https://doi.org/10.5281/zenodo.25017372)). It adds Section 5.4: a quotient criterion (Proposition 5.12), which applies Proposition 5.10 to the signs of the characters that are trivial on a set of cyclic factors; Corollary 3; Theorem 5 (rank five: only $C_p^5$); Corollary 4 ($C_{p^2}^k\times C_p$); Theorem 6 (rank at most six, three groups remain, using the equal-factor theorem); and two checks: `code/restricted_isotropy.py` (Remark 5.14, at $p=3$) and `code/restricted_kernel.py`, an independently written program that computes restricted kernels at $p=3$ and $p=7$, with Paley controls and a reproduction of the version 0.1.0 kernels. Theorem 5 implies Theorem 3. No theorem or proof of version 0.1.0 changed. The abstract, the introduction, Figure 1, the README tables, the last sentence of Remark 5.11 and the open questions of Section 8 were updated to the new results. The abstract no longer names the family $C_{p^s}^3\times C_{p^t}^2$ or Corollary 2; both remain in the paper unchanged.

Correction. Figure 1 of version 0.1.0, and the README table copied from it, give 11 remaining groups at order $p^{13}$. The marks in that column, and `evidence/status_map.log` of version 0.1.0, count 12: one of rank five, two of rank six and nine of rank at least seven. The total for $p^{13}$ was misstated; no mark was wrong. Version 0.2.0 gives 9.

Build note for the version 0.2.0 archive. In a clean extraction the first `make paper` stops on a LaTeX rerun warning, because the title of Section 5.4 contains references that the PDF bookmarks pick up only on the second pass. Run `make paper` again; the second run builds the identical PDF. The default branch fixes the title's bookmark text, which leaves the PDF unchanged, and the next version will include the fix. The post-archive update also adds the version DOI to the reading copy and records admission.
