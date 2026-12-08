# Approved additions, 2026-12-08 (owner: "approved.")

Figure 1 (paper, Section 1.2), its key and caption; the attribution sentence; the lead-in sentence; the README section, then titled "Which groups remain in rank at most six". Verbatim from the sources below. The second approval below renamed the section "Which groups remain" and added the census table; its README text supersedes the README text of this first approval and matches the README verbatim.

## Paper: lead-in sentence and Figure 1 (LaTeX)

```latex
Figure~\ref{fig:status} shows, for orders up to $p^{15}$, which groups the earlier theorems exclude, which the results of this paper exclude in addition, and which remain.

\begin{figure}[t]
\centering
\newcommand{\Old}{\ensuremath{\cdot}}
\newcommand{\New}{\ensuremath{\scriptstyle\blacksquare}}
\newcommand{\Prp}{\ensuremath{\scriptstyle\square}}
\newcommand{\Opn}{\ensuremath{\circ}}
\begin{tabular}{lccccc}
\toprule
& \multicolumn{5}{c}{order}\\
\cmidrule(lr){2-6}
rank & $p^7$ & $p^9$ & $p^{11}$ & $p^{13}$ & $p^{15}$\\
\midrule
at most 3 & \Old & \Old & \Old & \Old & \Old\\
4 & \New & \Old & \New & \Old & \New\\
\cmidrule(lr){1-6}
5 & \New & \Opn & \New\ \Opn & \New\ \Opn & \New\New\New\ \Opn\\
6 & \Old & \Opn & \New\ \Opn & \Opn\Opn & \New\New\New\New\ \Opn\\
at least 7 & -- & \Opn & \New\ \Opn\Opn\Opn & $9\times$\Opn & \New\Prp\ $17\times$\Opn\\
\midrule
excluded here & 2 & 0 & 4 & 1 & 10\\
remaining & \textbf{0} & 3 & 5 & 11 & 19\\
\bottomrule
\end{tabular}

\smallskip
{\small \New\ excluded by Theorems~\ref{th:rank4} to~\ref{th:rank6}\qquad \Prp\ excluded by Proposition~\ref{prop:G}\qquad \Opn\ excluded by no result here\par}
\caption{Non-elementary abelian $p$-groups of order $p^m$, $7\le m\le15$, by rank, for every prime $p\equiv3\pmod4$; each square or circle is one group that the earlier results do not exclude. A dot means that earlier results (the exponent bound of Chen, Xiang and Sehgal and the equal-factor theorem of Camion and Mann) exclude every group of that rank and order; these results also settle the orders $p^3$ and $p^5$. A dash means there is no such group. Rows of rank at most four contain no remaining group (Theorem~\ref{th:rank4}), and the rank-four square recurs at every order $p^{4s-1}$. Corollary~\ref{cor:twoorders} confines the remaining groups of ranks five and six to the orders $p^{4s-1}$ and $p^{4s+1}$ for each exponent $p^s$. The hollow square is $C_{p^2}^7\times C_p$. \texttt{code/status\_map.py} reproduces the counts.}\label{fig:status}
\end{figure}
```

## Paper: attribution sentence (LaTeX)

```latex
The conjecture is old: Jungnickel and Schmidt \cite[Conjecture~4.3]{js} recorded it in 1997 as ``a longstanding open conjecture''. We have not found where it was first stated. 
```

## README section (superseded by the second approval below)

## Which groups remain in rank at most six

The table covers abelian $p$-groups of rank at most six, by exponent $p^s$ and order $p^m$, for every prime $p\equiv 3\pmod 4$. In each column, open groups can occur only at the two orders $p^{4s-1}$ and $p^{4s+1}$ (Corollary 2); every larger order is settled.

| order | exponent $p^2$ | exponent $p^3$ | exponent $p^4$ | exponent $p^5$ |
|---|---|---|---|---|
| $p^7$ | settled | earlier | earlier | earlier |
| $p^9$ | 2 open | earlier | earlier | earlier |
| $p^{11}$ | settled | 2 open | earlier | earlier |
| $p^{13}$ | – | 3 open | earlier | earlier |
| $p^{15}$ | – | settled | 2 open | earlier |
| $p^{17}$ | – | settled | 4 open | earlier |
| $p^{19}$ | – | – | settled | 3 open |

"Earlier" means that the exponent bound or the equal-factor theorem excludes every such group. "Settled" means that no such group contains a skew Hadamard difference set, by those results and this paper. An "open" cell counts the groups that no result excludes. A dash means there is no such group. Figure 1 of the paper gives the same census by rank, for all ranks up to order $p^{15}$. `code/status_map.py` reproduces both.


## Second approval, 2026-12-08 (owner: "approved.")

README: the census table (Figure 1 as Markdown) added to the section, renamed "Which groups remain". Conjecture age, verbatim:

- Abstract: "and it has been conjectured since at least 1997 that no other abelian group contains one."
- README introduction: "and it has been conjectured since at least 1997 (Jungnickel and Schmidt, Conjecture 4.3) that no other abelian group contains one."
- Paper Section 1: "It has been conjectured since at least 1997 \cite[Conjecture~4.3]{js} that these are the only abelian groups that contain an SHDS;"

CITATION.cff abstract updated to match. README section as approved:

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


Rendering fix (2026-12-08, no change of wording): the census table uses default column alignment instead of centred columns, because GitHub dropped the exponents of the math in centred header cells (owner screenshot).
