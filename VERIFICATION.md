# Reproduce the paper and checks

Run these commands in the project root with Python 3 and NumPy, GNU Make or a compatible Make, and pdfLaTeX.

```sh
make verify PY=/path/to/python
make paper
```

The first command runs every script listed in [code/checks.tsv](code/checks.tsv) and compares its output with the stored copy in [evidence/](evidence/). There are ten checks:

- `poly_screen.py` at $p=3$: the controls $C_3^3$ and $C_3^5$ of Remark 5.7 are not excluded, instances of Theorems 1 and 3 are excluded, and the two open groups of order $3^{11}$ are not excluded (Section 8);
- `family_identities.py`, the exact budget and coset identities of Theorem 2 for $s=2,\dots,12$ and six primes;
- `poly_screen.py` at $p=3$: groups of Theorem 3 above the boundary and the five groups of Theorem 4 are excluded, and four controls are not (Remark 5.11);
- `f3_isotropy.py`, a separately written program, for each of the four groups of order $3^{15}$ in Theorem 4;
- `status_map.py`, the counts of Figure 1 and of the README tables: every non-elementary abelian group of order $p^m$, $3\le m\le19$, classed by whether the earlier theorems, Theorems 1 to 4, Proposition 5.10, Proposition 5.12 or none of them exclude it. A separately written implementation of Proposition 5.10 by the rank-six auditor (`audit/manuscript/artifacts-rank6/prop_check.py`) agrees on all 685 partitions with $m\le17$. For version 0.2.0 a separately written census (`audit/v0.2.0/table-recount.md`) agrees with every count for $m\le19$;
- `restricted_isotropy.py`, Remark 5.14: at $p=3$ the restricted congruences on $\mathbb F_3^4$ for $C_{27}^3\times C_9\times C_3^2$ and $C_{81}^2\times C_{27}\times C_9\times C_3^2$ have a solution space of dimension 20 that is totally isotropic for $q_S$;
- `restricted_kernel.py`, a separately written program by the version 0.2.0 validator: Paley controls, additivity of the weight, the version 0.1.0 full kernels, and restricted kernels at $p=3$ and $p=7$, which are totally isotropic wherever Proposition 5.12 applies (about 30 seconds).

The proofs in the paper do not depend on these computations; `status_map.py` applies the stated hypotheses of Theorems 1 to 4 and Propositions 5.10 and 5.12 to every group, and the other checks are instances at $p=3$ (and one at $p=7$).

The second command rebuilds the sixteen-page PDF from TeX with fixed time settings. The build fails on unresolved references, unresolved citations, LaTeX warnings and overfull boxes. For the version 0.2.0 candidate a second rebuild on 9 December 2026 produced an identical PDF, SHA-256 `6fbab517fa7bde773397f111f2ca582cad71b0457d3ad4837e476a95804b0340`. Version 0.1.0 is recorded in its [tagged copy of this file](https://github.com/jeff-kline/skew-hadamard-difference-sets-small-rank/blob/v0.1.0/VERIFICATION.md). [Paper source](paper/main.tex) · [Compiled paper](paper/main.pdf)

On 9 December 2026 `make verify` printed `ALL MATCH` for all ten checks (about 14 minutes on one core).

The archived edition used Python 3.9.6 with NumPy 2.0.2, GNU Make 3.81 and pdfTeX 1.40.22 (TeX Live 2021). Another TeX installation may build a PDF that differs in bytes. The [SHA-256 manifest](MANIFEST.sha256) pins every tracked file except itself. After rebuilding from a clean extraction, run `shasum -a 256 -c MANIFEST.sha256` to confirm that the regenerated PDF matches the frozen copy.

In a clean extraction of the version 0.2.0 archive, run `make paper` twice: the first run stops on a rerun warning (see [Corrections](CORRECTIONS.md)). The default branch no longer needs the second run. The postpublication reading copy adds the version DOI and the date of first release on the title page and a section "Release history"; its SHA-256 is `743154d3da8c2164dd5a38fe55c4bd3d371e5cad65697934da3151075b66aba2`. The archive comparisons and their checksums are recorded in the [admission record](ADMISSION.md).
