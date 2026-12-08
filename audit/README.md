# Audit records

Every review below was done by a process-separated AI agent (Claude), not by a human expert. The agents share model priors with the authoring agent, so the reviews are not independent in that sense. Independent expert review is pending.

| Review | Scope | Outcome | Record |
| --- | --- | --- | --- |
| Cold examiner (Opus, high) | Sign model and the order-$p^7$ argument, from an isolated statement packet, then the proofs | Every component verified; documentation fixes applied | [cold-examiner/report.md](cold-examiner/report.md) |
| Manuscript audit (Opus, high) | The whole paper: proofs, claims, citations, hygiene; independent isotropy computations | No mathematical error in the theorems; three credit and scope errors (E1 to E3) and the minor findings were fixed in the paper and README | [manuscript/report.md](manuscript/report.md) |
| Rank-six prover and validator (Opus, high, separate agents) | Lemma 5.8, Proposition 5.10, Theorem 4 | Validator verified each claim with its own code; one wording fix applied. The validator also checked a further characterisation that the paper does not include | [rank6-validation/report.md](rank6-validation/report.md) · [prover report](rank6-validation/prover-report.md) |
| Rank-six write-up audit (Opus, high) | Section 5.3, Theorem 4, Corollary 2, Section 8 as written | No mathematical error; findings F1 to F11 fixed | [manuscript/report-rank6.md](manuscript/report-rank6.md) |
| Prior work (P1) | arXiv, Zenodo, OpenAlex, GitHub, aiXiv, Hexagon, the open-problem statements | No earlier statement of Theorems 1 to 4, Proposition 5.10 or Corollaries 1 and 2 found in the scope searched | [p1/search-log.md](p1/search-log.md) |
| Figure 1 census (coordinator) | `code/status_map.py` against the auditor's separately written Proposition 5.10 checker | The two agree on all 685 partitions with $m\le17$; in this range Proposition 5.10 excludes $C_{p^2}^7\times C_p$ (order $p^{15}$) and two groups of order $p^{17}$ beyond Theorems 1 to 4 | [figure-check/compare_prop510.log](figure-check/compare_prop510.log) |
| Prose | Abstract, README introduction, What is new | Approved by the author on 8 December 2026 | [prose/APPROVED-prose-v3-2026-12-08.md](prose/APPROVED-prose-v3-2026-12-08.md) |

The computations at $p=3$ are replayed by `make verify` (see [VERIFICATION.md](../VERIFICATION.md)). The isotropy check of the four groups of order $3^{15}$ in Theorem 4 uses a program written by the manuscript auditor, separately from `code/poly_screen.py`. Scripts in the `artifacts` folders are kept as records; some refer to the reviewers' scratch folders, shown as `<scratchpad>` or `<workspace>`.
