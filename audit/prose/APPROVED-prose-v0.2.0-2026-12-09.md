# v0.2.0 prose — APPROVED by the owner 2026-12-09 ("i approve"): new and changed reader-facing sentences only

Abstract: 319 words (v0.1.0: 308, +4%). Unchanged sentences are not repeated.

## Abstract

- "First, the only abelian $p$-groups of rank at most four that contain a skew Hadamard difference set are $C_p$ and $C_p^3$." becomes
  **"First, the only abelian $p$-groups of rank at most five that contain a skew Hadamard difference set are $C_p$, $C_p^3$ and $C_p^5$."**
- "Fourth, criteria in ranks five and six exclude infinitely many further groups, among them $C_{p^s}^3\times C_{p^t}^2$ for every odd $s\ge3$ and $1\le t\le s$; with the known exponent bound they show that an abelian $p$-group of rank at most six and exponent $p^s$, $s\ge2$, that contains one has order $p^{4s-1}$ or $p^{4s+1}$." becomes
  **"Fourth, a non-elementary abelian $p$-group of rank six that contains one is $C_{p^2}^3\times C_p^3$, $C_{p^3}^2\times C_{p^2}\times C_p^3$ or $C_{p^3}^2\times C_{p^2}^3\times C_p$; this result uses the equal-factor theorem of Camion and Mann. A criterion in every rank also excludes $C_{p^2}^k\times C_p$ for every $k\ge2$."**
- Appended to the method sentence ("… could make the sum of the squared signs nonzero"):
  **"; the same argument applies to the signs of the characters that are trivial on some of the cyclic factors."**

## Paper, Section 1.1 (new, after Corollary 2)

> The congruences behind Theorems 3 and 4 still apply after some cyclic factors of $G$ are set aside (Proposition 5.12). This settles rank five and leaves three groups in rank six.
>
> **Theorem 5 (rank five).** Let $p$ be a prime and let $G$ be an abelian $p$-group of rank five. If $G$ contains a skew Hadamard difference set, then $G\cong C_p^5$ (and $p\equiv3\pmod4$).
>
> Paley's construction gives one in $C_p^5$. The proof uses the exponent bound; a second proof uses the equal-factor theorem instead (Section 5.4). Theorem 5 implies Theorem 3. Its main step, Corollary 3, excludes every group of rank $r\ge4$ with $a_1+a_5+\dots+a_r\le\alpha-1$, for instance $C_{p^2}^4\times C_p$ of order $p^9$ and $C_{p^3}^2\times C_{p^2}^2\times C_p$ of order $p^{11}$.
>
> **Theorem 6 (rank at most six).** If an abelian $p$-group of rank at most six contains a skew Hadamard difference set, then it is elementary abelian or it is one of $C_{p^2}^3\times C_p^3$, $C_{p^3}^2\times C_{p^2}\times C_p^3$ and $C_{p^3}^2\times C_{p^2}^3\times C_p$, of orders $p^9$, $p^{11}$ and $p^{13}$.
>
> The proof uses the equal-factor theorem of Camion and Mann (Section 1.2), which we cite through Salazar-Lazaro and have not compared with the original; no other result of this paper depends on it. Proposition 5.12 excludes none of the three groups that remain. In every rank, Corollary 4 excludes $C_{p^2}^k\times C_p$ for all $k\ge2$.

Other changed passages in the paper (not repeated here): the p^11 paragraph after Corollary 1, the Figure 1 rows and caption, the novelty paragraph (search through 9 December), the Method section (one sentence), Remark 5.11 (one sentence), new Section 5.4, and the open questions (items 1–3 rewritten; "rank five in general" removed as answered).

## README (proposed)

Intro bullets 1, 4 and 5 become:

- the only abelian $p$-groups of rank at most five that contain a skew Hadamard difference set are $C_p$, $C_p^3$ and $C_p^5$;
- (unchanged) for every $s\ge 2$ … $C_{p^s}^2\times C_p^{2s-1}$ contains none;
- (unchanged) every abelian group of order $p^7$ that contains one is elementary abelian;
- a non-elementary abelian $p$-group of rank six that contains one is $C_{p^2}^3\times C_p^3$, $C_{p^3}^2\times C_{p^2}\times C_p^3$ or $C_{p^3}^2\times C_{p^2}^3\times C_p$ (this uses the equal-factor theorem of Camion and Mann);
- for every $k\ge2$, the group $C_{p^2}^k\times C_p$ contains none.

Method paragraph, after "… although that sum is $-1$.": **"The same argument applies to the signs of the characters that are trivial on some of the cyclic factors, with the remaining factors in place of $G$; this settles rank five and, with the equal-factor theorem, leaves three groups in rank six."**

What is new, new item 5 (items 1–4 unchanged except that item 4's last two sentences are replaced by "Version 0.2.0 settles $C_{p^3}^2\times C_{p^2}^2\times C_p$; $C_{p^3}^2\times C_{p^2}\times C_p^3$ remains open."):

5. **Ranks five and six (new in version 0.2.0; Theorems 5 and 6, Proposition 5.12, Corollaries 3 and 4).** The criterion of Proposition 5.10 still applies after some cyclic factors are set aside: restricted to the characters that are trivial on those factors, the signs satisfy the same congruences for the remaining factors. In rank $r\ge4$ this excludes every group with $a_1+a_5+\dots+a_r\le\alpha-1$, which settles rank five: only $C_p^5$ contains a skew Hadamard difference set. With the equal-factor theorem, the only non-elementary groups of rank six that may contain one are $C_{p^2}^3\times C_p^3$, $C_{p^3}^2\times C_{p^2}\times C_p^3$ and $C_{p^3}^2\times C_{p^2}^3\times C_p$. The criterion also excludes $C_{p^2}^k\times C_p$ for every $k\ge2$, and 17 of the 74 groups of order at most $p^{17}$ that version 0.1.0 left open.

Correction recorded for v0.2.0: Figure 1 and the README table of v0.1.0 give 11 remaining groups at order $p^{13}$; the marks in that column, and `evidence/status_map.log`, count 12.

## Later approvals the same day (after the audits)

- "Move it to Theorem 5": What is new item 1 becomes "Rank at most four (Theorem 1)"; item 5 becomes "Ranks five and six (principal result of version 0.2.0; …)".
- "Apply as proposed": the abstract's first result ends "…$C_p^5$; in rank five the proof uses the exponent bound of Chen, Xiang and Sehgal."; Section 1.1 reads "With the exponent bound this settles rank five, and with the equal-factor theorem it leaves three groups in rank six."; the Method paragraph adds "with the exponent bound and the equal-factor theorem, respectively"; the README first bullet adds "(rank five uses the exponent bound of Chen, Xiang and Sehgal)" and the README method sentence reads "with the exponent bound this settles rank five and, with the equal-factor theorem, leaves three groups in rank six". Abstract: 333 words.
