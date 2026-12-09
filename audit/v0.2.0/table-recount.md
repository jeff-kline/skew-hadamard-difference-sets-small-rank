# L4 report: independent census of Figure 1 / README tables

VERDICT: AGREE. My independent classifier matches Figure 1, both README tables, Theorem 6's survivor list,
the "17 of 74" claim, Corollary 4 (k=2..12) and Remark 5.15 (odd m<=25), and matches code/status_map.py 19
in all 48 (m, rank) cells (m=7..19, rank 7 = ">=7") plus the per-group P/Q/O lists (0 discrepancies).

Files here: l4_census.py (classifier), l4_checks.py (items 3-6), l4_compare.py (diff vs status_map),
l4_readme2.py (README table 2), census.log, checks.log, compare.log, readme2.log, status_map.out.
Total CPU about 30 s (status_map.py 19 took 23 s; mine 2 s). I ran status_map only after my own counts.

## Definitions as implemented (from the paper text only)
- E: a_2 != a_1 (a_2 = 0 for rank 1) or m < 4*a_1 - 1.
- T: rank <= 4 (Thm 1); a = (s,s,1^(2s-1)) (Thm 2); rank 5 and a1+a4 <= alpha-1 (Thm 3);
  rank 6 and (a) a1+a2<=alpha-1, (b) a1+a4+a5<=alpha-1, or (c) a1+a3<=alpha-1 and a3+a4+a5<=alpha-1 (Thm 4).
  alpha = (m-1)/2. Theorems 5, 6 are not in T (they rely on Q / E).
- P: exists I in {1..r}, S empty, with (T) and (P) of Prop 5.10.
- Q: exists S nonempty with w(S) <= alpha-1 and I subset of C, with (T),(P) for (a_C, alpha-w(S), r'=|C|, I).
- t_u(b): sum of the u largest entries (all if u exceeds the length). U_c = max{u in 0..c : t_u(a_C)+t_{c-u}(a_I) <= alpha'-1}.
  h = largest h <= r'-1 with U_0..U_h all defined; c_0 = max{c<=h : U_c=c}; k=|I|.
  (T): c_0+h+2 >= r'. (P): U_c+U_c' >= r'-1-k for all c_0<c<=c'<=h with c+c' <= r'-1.
- S, I enumerated up to multiset symmetry: for each distinct part size choose (s_v, i_v) with s_v+i_v <= multiplicity.
  Exhaustive over these choices (no heuristic pruning beyond w(S) <= alpha-1).

## Counts per (m, rank), E/T/P/Q/O (ranks >= 7 listed individually; status_map merges them, sums agree)
m=7:  r4 2/1/0/0/0  r5 1/1/0/0/0  r6 1/0/0/0/0 (r1-3 all E)
m=9:  r5 4/0/0/1/0  r6 2/0/0/0/1  r7 1/0/0/0/1  r8 1/0/0/0/0
m=11: r4 10/1/0/0/0 r5 8/1/0/1/0 r6 5/1/0/0/1 r7 3/1/0/0/1 r8 2/0/0/0/1 r9 1/0/0/0/1
m=13: r5 16/1/0/1/0 r6 12/0/0/1/1 r7 8/0/0/1/2 r8 5/0/0/0/2 r9 3/0/0/0/2 r10 2/0/0/0/1 r11 1/0/0/0/1
m=15: r4 26/1/0/0/0 r5 26/3/0/1/0 r6 21/4/0/1/0 r7 16/0/0/1/4 r8 11/0/1/0/3 r9 7/1/0/0/3 r10 5/0/0/0/2 r11 3/0/0/0/2 r12 2/0/0/0/1 r13 1/0/0/0/1
m=17: r5 44/2/0/1/0 r6 39/2/0/3/0 r7 31/0/2/4/1 r8 23/0/0/0/6 r9 16/0/0/1/5 r10 11/0/0/0/4 r11 7/0/0/0/4 r12 5/0/0/0/2 r13 3/0/0/0/2 r14 2/0/0/0/1 r15 1/0/0/0/1
m=19: r4 53/1/0/0/0 r5 64/5/0/1/0 r6 62/7/0/2/0 r7 52/0/4/6/3 r8 41/0/2/2/7 r9 31/0/0/0/10 r10 22/0/1/0/7 r11 15/1/0/0/6 r12 11/0/0/0/4 r13 7/0/0/0/4 r14 5/0/0/0/2 r15 3/0/0/0/2 r16 2/0/0/0/1 r17 1/0/0/0/1
(rows with all groups E and no others omitted; full table in census.log. Ranks 1-3 are all E for every m.)

## Discrepancies vs status_map.py
None. 48/48 (m, rank>=7-merged) cells equal; P-only, Q-only and open group lists equal for m=7..19.

## Item 1: Figure 1 (p^7..p^15)
All 25 cells and the "excluded here" (2,1,5,4,13) and "remaining" (0,2,4,9,16) rows reproduce exactly.
Examples: p^15 rank >=7 = T1 (rank 9) + P1 (rank 8) + Q1 (rank 7) + 16 O; p^13 rank 6 = Q1 + O1;
the hollow square (P) at p^15 is C_{p^2}^7 x C_p (status_map lists (2,2,2,2,2,2,2,1) as P-only).
## Item 2: README
Table 1 = Figure 1 (match). Table 2 (rank<=6, exponent s=2..5, m=7..19) reproduced by l4_readme2.py:
every settled/earlier/"1 open"/dash cell matches (p^9 s=2: 1 open; p^11 s=3: 1 open; p^13 s=3: 1 open; p^15,p^17 s=3,4 settled;
p^19 s=4,5 settled).
## Item 3: Theorem 6
Rank<=6 non-E groups left in class O for odd m=7..31: exactly (2,2,2,1,1,1) [m=9], (3,3,2,1,1,1) [m=11],
(3,3,2,2,2,1) [m=13]. For each, the exhaustive (S,I) search finds neither P nor Q (crit returns None). AGREE.
(Beyond m=31 not checked; this rests on Theorems 1-4 and Cor R4 patterns, finite-range evidence only.)
## Item 4: "17 of 74"
m<=17, all ranks: O+Q = 74 and Q = 17 (O = 57). AGREE. (m<=15: 39 and 8; m<=19: 132 and 28.)
## Item 5: Corollary 4 (C_{p^2}^k x C_p, k=2..12)
Every k is excluded: k=2 E, k=3 T (rank 4), k=5 T (Thm 4a), odd k>=7 P, even k>=4 Q.
Proof's routes confirmed: k odd works with (S,I)=(empty,empty) and fails with S={C_p};
k even works with S={C_p}, I=empty and fails with S=empty (matches the paper's closing remark), k=2..12.
## Item 6: Remark 5.15
Exhaustive (S,I) search on C_p^m, m=3,5,...,25: Prop 5.12 (and 5.10) never applies. AGREE.

## Ambiguities in the paper and my choices
1. "Earlier" for rank 1: a_2 undefined; I take a_2=0, so cyclic groups are E (consistent with Prop 3.x r>=2 and the figure).
2. Class order E > T > P > Q > O, with S=empty (Prop 5.12 with S empty = Prop 5.10) counted as P, so Q means S nonempty.
   A group excluded by both T and P counts only as T. This is what produces the Figure's marks.
3. Theorem 3's "in particular" clause and Theorems 5, 6 are consequences/other tools; T uses only the stated hypotheses.
   Cor R4 (a1+a5+..+ar<=alpha-1) is not in T; it falls into Q (S={5..r}, I empty) as the paper's closing paragraph says.
4. Definition of c_0 as a max over all c<=h with U_c=c (not necessarily an initial run) is implemented literally; U_c=c is
   monotone in c, so there is no difference.
5. Prop 5.12 requires I subset of C and w(S)<=alpha-1 (alpha'>=1); I enforced both. In (P), k=|I| with I as a subset of C.
6. Theorem 4(a)-(c) and Prop 5.10 inputs use a sorted nonincreasing; a_I is re-sorted, matching t_u's "u largest".
7. Item 3 is a finite-range check (m<=31): the theorem itself is for all m and is proved on paper, not by this computation.
