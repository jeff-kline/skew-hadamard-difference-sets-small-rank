# Skew Hadamard difference sets in abelian groups of small rank

Jeffery Kline

**Status: version 0.1.0 admitted 2026-12-08.** The archive has been verified. Independent expert review is pending.

[![Version DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24973196.svg)](https://doi.org/10.5281/zenodo.24973196)

[Release v0.1.0](https://github.com/jeff-kline/skew-hadamard-difference-sets-small-rank/releases/tag/v0.1.0) · [All versions](https://doi.org/10.5281/zenodo.24973195) · [Site entry](https://jeff-kline.github.io/#project-skew-hadamard-difference-sets-small-rank)

A skew Hadamard difference set in an abelian group $G$ of odd order $v$ is a set $D$ of group elements such that $G$ is the disjoint union of $D$, $-D$ and $\lbrace 0\rbrace$, and every nonzero element of $G$ is a difference of exactly $(v-3)/4$ ordered pairs of elements of $D$. Paley's construction gives one in every elementary abelian group of order $p^m$ with $p\equiv 3\pmod 4$ and $m$ odd, and it has been conjectured since at least 1997 (Jungnickel and Schmidt, Conjecture 4.3) that no other abelian group contains one. We prove the following:

- the only abelian $p$-groups of rank at most four that contain a skew Hadamard difference set are $C_p$ and $C_p^3$;
- for every $s\ge 2$ and every prime $p\equiv 3\pmod 4$, the group $C_{p^s}^2\times C_p^{2s-1}$ contains none;
- every abelian group of order $p^7$ that contains one is elementary abelian;
- for every odd $s\ge 3$ and $1\le t\le s$, the group $C_{p^s}^3\times C_{p^t}^2$ contains none, and five further groups of rank six, such as $C_{p^3}^3\times C_{p^2}^3$, contain none;
- an abelian $p$-group of rank at most six and exponent $p^s$, $s\ge 2$, that contains one has order $p^{4s-1}$ or $p^{4s+1}$.

Order $p^7$ is the smallest order at which the conjecture was open; there the first two results settle the two groups, $C_{p^2}^3\times C_p$ and $C_{p^2}^2\times C_p^3$, that earlier theorems leave. The proofs express the function that is $1$ on $-D$, $-1$ on $D$ and $0$ at $0$ through Legendre symbols on the quotient $G/pG$, with one sign for each cyclic subgroup of the character group. Sums of this function over subgroups are integers, and this gives congruences on the signs. In ranks four to six, Euler's criterion turns the congruences into linear conditions on a polynomial over $\mathbb F_p$ that encodes the signs; they remove every pair of terms that could make the sum of the squared signs nonzero, although that sum is $-1$. For the family, divisibility and Parseval's identity fix the absolute value of the part of order $p$ off a subspace, and a final count yields an integer whose square is $p^{2s-1}$, which is impossible.

## What is new

Paley's sets give skew Hadamard difference sets in every elementary abelian group of order $p^m$ with $p\equiv3\pmod 4$ and $m$ odd. Johnsen, and Camion and Mann, showed that every abelian group containing one has such an order. Camion and Mann showed that the two largest cyclic factors have equal order, and Chen, Xiang and Sehgal proved that an exponent $p^s$ with $s\ge2$ requires $m\ge 4s-1$. Salazar-Lazaro derived necessary conditions in the groups $C_{p^2}^{2\beta+1}\times C_p$ and left open whether they can be met.

1. **Rank at most four (principal result, Theorem 1).** Among abelian $p$-groups of rank at most four, only $C_p$ and $C_p^3$ contain a skew Hadamard difference set. With the theorem of Johnsen and of Camion and Mann, the same holds among all abelian groups. Rank at most three already follows from the exponent bound; what is new is rank four, where the exponent bound leaves $C_{p^s}^3\times C_{p^{s-1}}$ for every $s\ge2$. For $s=2$ this group is the first of Salazar-Lazaro's family; we show it contains no skew Hadamard difference set for $p\equiv3\pmod4$, but do not decide whether his equations have solutions.
2. **An infinite family (Theorem 2).** For every $s\ge2$ and every prime $p\equiv3\pmod4$, $C_{p^s}^2\times C_p^{2s-1}$ contains no skew Hadamard difference set. Each of these groups lies exactly on the boundary $m=4s-1$ of the exponent bound.
3. **Order $p^7$ (Corollary 1).** For every prime $p$, every abelian group of order $p^7$ that contains a skew Hadamard difference set is elementary abelian.
4. **Ranks five and six (Theorems 3 and 4, Proposition 5.10, Corollary 2).** The polynomial argument gives a sufficient condition in every rank, in terms of the orders $p^{a_1}\ge\dots\ge p^{a_r}$ of the cyclic factors. In rank five it excludes every group with $a_1+a_4\le\alpha-1$, where the order is $p^{2\alpha+1}$; this includes $C_{p^s}^3\times C_{p^t}^2$ for every odd $s\ge3$ and $1\le t\le s$, such as $C_{p^3}^3\times C_p^2$ of order $p^{11}$, $C_{p^3}^3\times C_{p^2}^2$ of order $p^{13}$ and the homocyclic groups $C_{p^s}^5$. In rank six it excludes, for example, $C_{p^2}^5\times C_p$, $C_{p^4}^3\times C_p^3$, $C_{p^4}^2\times C_{p^2}^3\times C_p$, $C_{p^3}^4\times C_{p^2}\times C_p$ and $C_{p^3}^3\times C_{p^2}^3$. Many of these groups lie strictly above the boundary $m=4s-1$. With the exponent bound, it follows that in rank at most six a group of exponent $p^s$, $s\ge2$, that contains a skew Hadamard difference set has order $p^{4s-1}$ or $p^{4s+1}$. Of the five groups of order $p^{11}$ and exponent $p^3$ that the earlier theorems leave, three are settled here; $C_{p^3}^2\times C_{p^2}^2\times C_p$ and $C_{p^3}^2\times C_{p^2}\times C_p^3$ remain open.

The description of the character values by one sign per cyclic subgroup restates known facts in a form suited to the proofs. Proposition 3.5, together with the equal-factor theorem, re-derives the exponent bound, and a short Parseval count re-derives the equal-factor theorem when the second factor has order $p$. For $p=3$ the result for order $p^7$ concerns groups of order 2187. Gordon's La Jolla Difference Set Repository lists $(2187,1093,546)$ difference sets as open in ten abelian groups of order 2187; by Corollary 1 none of them contains a skew one. The repository entries are for all difference sets with these parameters, so they stay open. The search through 7 December 2026 found no earlier statement of Theorems 1 to 4, Proposition 5.10 or Corollaries 1 and 2. [Prior-art search](audit/p1/search-log.md)

## Which groups remain

The first table is Figure 1 of the paper. It counts the non-elementary abelian $p$-groups of order up to $p^{15}$ by rank, for every prime $p\equiv 3\pmod 4$. Each mark is one group that the earlier results (the exponent bound and the equal-factor theorem) do not exclude: ■ is excluded by Theorems 1 to 4, □ by Proposition 5.10, and ○ by no result here. A dot means that the earlier results exclude every group of that rank and order, and a dash means there is no such group. Ranks up to four contain no remaining group (Theorem 1).

| rank | order $p^7$ | $p^9$ | $p^{11}$ | $p^{13}$ | $p^{15}$ |
|---|---|---|---|---|---|
| at most 3 | · | · | · | · | · |
| 4 | ■ | · | ■ | · | ■ |
| 5 | ■ | ○ | ■ ○ | ■ ○ | ■■■ ○ |
| 6 | · | ○ | ■ ○ | ○○ | ■■■■ ○ |
| at least 7 | – | ○ | ■ ○○○ | 9×○ | ■□ 17×○ |
| excluded here | 2 | 0 | 4 | 1 | 10 |
| remaining | **0** | 3 | 5 | 11 | 19 |

The second table covers abelian $p$-groups of rank at most six, by exponent $p^s$ and order $p^m$. In each column, open groups can occur only at the two orders $p^{4s-1}$ and $p^{4s+1}$ (Corollary 2); every larger order is settled.

| order | exponent $p^2$ | exponent $p^3$ | exponent $p^4$ | exponent $p^5$ |
|---|---|---|---|---|
| $p^7$ | settled | earlier | earlier | earlier |
| $p^9$ | 2 open | earlier | earlier | earlier |
| $p^{11}$ | settled | 2 open | earlier | earlier |
| $p^{13}$ | – | 3 open | earlier | earlier |
| $p^{15}$ | – | settled | 2 open | earlier |
| $p^{17}$ | – | settled | 4 open | earlier |
| $p^{19}$ | – | – | settled | 3 open |

"Earlier" means that the exponent bound or the equal-factor theorem excludes every such group. "Settled" means that no such group contains a skew Hadamard difference set, by those results and this paper. An "open" cell counts the groups that no result excludes. A dash means there is no such group. `code/status_map.py` reproduces both tables.

## Earlier work and scope

Chen, Xiang and Sehgal's exponent bound already shows that an abelian $p$-group of rank at most three with a skew Hadamard difference set is $C_p$ or $C_p^3$, and that in rank four only the groups $C_{p^s}^3\times C_{p^{s-1}}$ with $s\ge 2$ remain; Theorem 1 excludes these. Theorems 1 and 2 concern groups on the boundary $m=4s-1$ of the exponent bound, where the counting arguments are exact; Theorems 3 and 4 and Lemma 4.1 also reach groups strictly above it, and in ranks at most six only the orders $p^{4s-1}$ and $p^{4s+1}$ remain for each exponent $p^s$ (Corollary 2). The methods do not settle $C_{p^3}^2\times C_{p^2}^2\times C_p$ or $C_{p^3}^2\times C_{p^2}\times C_p^3$: at $p=3$ the congruences used by the polynomial argument have solutions that the argument cannot exclude, and the counting argument of Theorem 2 does not close. They do not settle the three non-elementary candidates of order $p^9$ either. The results concern skew difference sets only; Gordon's repository entries for $(2187,1093,546)$ difference sets in general stay open.

## Paper and verification

[Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Computations](code/checks.tsv) · [Audit records](audit/)

| Claim | Status |
|---|---|
| Proposition 2.1, the sign model | Proved on paper; restates known facts about the character values |
| Proposition 3.5, the two largest factors | Proved on paper; with the equal-factor theorem of Camion and Mann it re-derives the exponent bound of Chen, Xiang and Sehgal |
| Lemma 4.1, $C_{p^a}\times C_p^r$ | Proved on paper; re-derives the equal-factor theorem of Camion and Mann when the second factor has order $p$ |
| Theorem 1, rank at most four | Proved on paper; rank at most three also follows from the exponent bound |
| Theorem 2, the family $C_{p^s}^2\times C_p^{2s-1}$ | Proved on paper; its counting identities are also checked exactly for $s\le 12$ and six primes |
| Theorem 3, rank five with $a_1+a_4\le\alpha-1$ | Proved on paper; its $p=3$ instances are also checked exactly over $\mathbb F_3$ |
| Proposition 5.10, a criterion in every rank | Proved on paper |
| Theorem 4, rank six | Proved on paper from Proposition 5.10; its five named groups are also checked exactly over $\mathbb F_3$, the four of order $3^{15}$ by two independently written programs |
| Corollary 1, order $p^7$ | Proved on paper from Theorems 1 and 2, Proposition 3.5 and Lemma 4.1 |
| Corollary 2, two orders per exponent in rank at most six | Proved on paper from Theorems 3 and 4, using the exponent bound of Chen, Xiang and Sehgal |
| Remarks 5.7 and 5.11 and Section 8, computations at $p=3$ | Exact computation over $\mathbb F_3$ |
| Figure 1 and the table above, which groups remain | Exact enumeration of the groups against the stated results, including Proposition 5.10 |

Run `make paper` to rebuild the paper and `make verify PY=/path/to/python` (Python 3 with NumPy) to rerun every script in `code/checks.tsv` and compare its output with `evidence/`. AI assisted the derivations, checks and exposition under the author's direction. The checks are process-separated AI reviews, not peer review.

The repository is licensed under GPL-3.0-only.

## Citation

Jeffery Kline, *Skew Hadamard difference sets in abelian groups of small rank*, version 0.1.0, [doi:10.5281/zenodo.24973196](https://doi.org/10.5281/zenodo.24973196). See the [citation metadata](CITATION.cff) and [correction policy](CORRECTIONS.md).
