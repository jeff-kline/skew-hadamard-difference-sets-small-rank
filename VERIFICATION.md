# Reproduce the paper and checks

Run these commands in the project root with Python 3 and NumPy, GNU Make or a compatible Make, and pdfLaTeX.

```sh
make verify PY=/path/to/python
make paper
```

The first command runs every script listed in [code/checks.tsv](code/checks.tsv) and compares its output with the stored copy in [evidence/](evidence/). There are eight checks:

- `poly_screen.py` at $p=3$: the controls $C_3^3$ and $C_3^5$ of Remark 5.7 are not excluded, instances of Theorems 1 and 3 are excluded, and the two open groups of order $3^{11}$ are not excluded (Section 8);
- `family_identities.py`, the exact budget and coset identities of Theorem 2 for $s=2,\dots,12$ and six primes;
- `poly_screen.py` at $p=3$: groups of Theorem 3 above the boundary and the five groups of Theorem 4 are excluded, and four controls are not (Remark 5.11);
- `f3_isotropy.py`, a separately written program, for each of the four groups of order $3^{15}$ in Theorem 4;
- `status_map.py`, the counts of Figure 1 and of the README table: every non-elementary abelian group of order $p^m$, $3\le m\le19$, classed by whether the earlier theorems, Theorems 1 to 4, Proposition 5.10 or none of them exclude it. A separately written implementation of Proposition 5.10 by the rank-six auditor (`audit/manuscript/artifacts-rank6/prop_check.py`) agrees on all 685 partitions with $m\le17$.

The proofs in the paper do not depend on these computations; the first seven check instances at $p=3$, and the last applies the stated hypotheses of Theorems 1 to 4 and Proposition 5.10 to every group.

The second command rebuilds the fourteen-page PDF from TeX with fixed time settings. The build fails on unresolved references, unresolved citations, LaTeX warnings and overfull boxes. A second rebuild on 8 December 2026 produced an identical PDF, SHA-256 `796fb1d758cee492555a17eadfb22805e20c1ba805a36e20e4202cf5fb6208c2`. [Paper source](paper/main.tex) · [Compiled paper](paper/main.pdf)

On 8 December 2026 `make verify` printed `ALL MATCH` for all eight checks.

The archived edition used Python 3.9.6 with NumPy 2.0.2, GNU Make 3.81 and pdfTeX 1.40.22 (TeX Live 2021). Another TeX installation may build a PDF that differs in bytes. The [SHA-256 manifest](MANIFEST.sha256) pins every tracked file except itself. After rebuilding from a clean extraction, run `shasum -a 256 -c MANIFEST.sha256` to confirm that the regenerated PDF matches the frozen copy.

The postpublication reading copy adds the version DOI on the title page. Its SHA-256 is `e326b975cffbeb7fcc2d349ce77b25edd2407dc46a0e70e3e9ce19936160a76c`. The archive comparison and its checksums are recorded in the [admission record](ADMISSION.md).
