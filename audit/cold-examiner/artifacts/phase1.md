STAGE: INITIAL (written before opening any proof file)
VERDICT: NOT-BROKEN

Exposure: packet.md only; arXiv 1405.0045 PDF (fetched, pdftotext) for the cited statements. No proof files, no validation files.

Probes:
1. Partition count. Abelian groups of order p^7 <-> partitions of 7: 15. Max part <= 2: (2,2,2,1), (2,2,1,1,1), (2,1^5), (1^7) -> 4 groups. The other 11 have a part >= 3, i.e. exp >= p^3. Coverage of assembly is complete IF exponent bound gives s <= 2.
2. Exponent bound. 1405.0045 Thm 1.4 (verbatim): "Let D be a SHDS in the abelian p-group G of exp(G)=p^s and with |G|=p^{2alpha+1}. Then s <= (alpha+1)/2." Prop 7.3: "2s <= alpha+1" (proved there for GSHDS). 7 = 2*3+1 -> alpha = 3 -> s <= 2. Correct alpha. (Johnsen Thm 1.3, s <= alpha+1 = 4, would not suffice.) Equivalent original form exp(G) <= p^{(m+1)/4}, m=7 -> p^2.
3. Necessary condition: 1405.0045 Thm 1.2(1): "v = p^{2alpha+1}, where p = 3 mod 4" for abelian G with SHDS. So for p = 2 or p = 1 mod 4 no abelian group of order p^7 has an SHDS; theorem is vacuously true there. Citation is correctly used.
4. Non-vacuity: p = 3 mod 4 => p^7 = 3 mod 4, GF(p^7) Paley set gives an SHDS in C_p^7; consistent with the conclusion.
5. T3: Thm 1.2(4) "If G = Z/p^{a1} x ... with a1 >= a2 >= ... and a1 >= 2 then a1 = a2." C_{p^2} x C_p^5 has a1=2, a2=1 -> excluded directly. T1 (2,2,2,1) and T2 (2,2,1,1,1) satisfy a1 = a2, so they are not covered by any cited result; they are the real content.
6. Known SHDS in non-elementary abelian groups: to my knowledge none is known (conjecture: only elementary abelian). If one existed in order p^7 it would refute; I know of none. Honest uncertainty: I cannot rule out a 2025-26 paper I have not seen.
7. Prior-art note: 1405.0045 Prop 1.7 treats exactly G = C_p x C_{p^2}^{2alpha+1}; at alpha=1 that is T1's group C_{p^2}^3 x C_p. It gives necessary conditions (L0, A, B identities; D'' is a GSHDS in L when alpha=1), not nonexistence. Worth citing as the closest prior treatment of T1's group.
8. Attribution: Thm 1.2 (all four items) is attributed in 1405.0045 to Chen-Sehgal-Xiang [3]; the packet cites a secondary preprint (Salazar-Lazaro, arXiv) for a published result. Documentation: cite the primary (Chen, Sehgal, Xiang, exponent bound, Des. Codes Cryptogr. 1994; Camion-Mann 1971; Johnsen 1966) as well. I did not verify from the primary which paper proves item (4).
9. Small-case attack: p = 3 groups have order 2187; exhaustive search infeasible and not attempted. A single cyclic quotient C_{p^2} cannot kill (otherwise the exponent bound would be s <= 1), so any proof must use rank >= 2 quotients / more structure. No counterexample route visible from the statement.

COVERAGE: statement-level checks only; no computation over groups.
RESOURCES: ~0 CPU-s of computation (pdftotext only).
