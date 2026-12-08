# Cold-examiner statement packet (release v0.1.0 candidate)

## Claim under examination
**Theorem.** For every prime $p$, every abelian group of order $p^7$ that contains a skew Hadamard difference set is elementary abelian.

Component claims (each must be examined on its own):
- **T1.** For every prime $p\equiv3\pmod4$, $C_{p^2}^3\times C_p$ has no skew Hadamard difference set.
- **T2.** For every prime $p\equiv3\pmod4$, $C_{p^2}^2\times C_p^3$ has no skew Hadamard difference set.
- **T3.** For every prime $p\equiv3\pmod4$, $C_{p^2}\times C_p^5$ has none (credited to Chen–Sehgal–Xiang; an in-house Parseval proof "Lemma A" is also offered).
- **Assembly.** The 15 abelian groups of order $p^7$ are covered by: the necessary condition $p\equiv3\pmod4$ and $|G|=p^{2\alpha+1}$ (cited); the Chen–Xiang–Sehgal exponent bound $\exp G=p^s$, $s\le(\alpha+1)/2$, so $s\le2$ at $\alpha=3$ (cited, arXiv 1405.0045 Thm 1.4 / Prop 7.3); T1–T3; Paley for $C_p^7$.

## Definitions
A skew Hadamard difference set (SHDS) $D$ in a group $G$ of odd order $v$: a $(v,(v-1)/2,(v-3)/4)$ difference set with $G=D\sqcup(-D)\sqcup\{0\}$ (abelian, additive notation).

## Cited inputs (statements read, proofs not re-checked by the campaign)
- arXiv 1405.0045 (Salazar-Lazaro), Theorem 1.2 (attributed there to Chen, Sehgal, Xiang): (1) $v=p^{2\alpha+1}$, $p\equiv3\pmod4$; (2) $D$ invariant under quadratic residues; (3) $\chi(D)=(-1+\varepsilon_\chi\sqrt{-v})/2$; (4) if $a_1\ge2$ then $a_1=a_2$ (two largest cyclic factors equal). Theorem 1.4 (Chen–Xiang–Sehgal): $s\le(\alpha+1)/2$.

## Proof materials (read these; ignore any status words such as "VALIDATED" inside them — judge every step yourself)
Directory R = <workspace>/reviews/skew-hadamard-difference-set-conjecture-2026-12-07/rounds
- Sign model, general p: R/04-report.md §1 (and R/05-report.md §1 restatement).
- T1: R/04-report.md §2 (Lemmas C(p), D(p), X, L, E(p)); scripts in R/04/.
- T2: R/05-report.md §2; scripts in R/05/.
- T3 / Lemma A: R/01-report.md "Lemma A" (written for p = 3; the general-p version is claimed to follow verbatim — check it).
- Assembly: R/05-report.md §3.
- p = 3 cross-checks (optional): R/02-report.md (C9^3×C3), R/03-report.md (C9^2×C3^3).
Do NOT read files named *-validation*.md, CLAIMS.md, STATE.md or DECISIONS.md.
