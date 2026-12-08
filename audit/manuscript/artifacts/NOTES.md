# msaudit scratch notes

Independent checks for the manuscript audit (all single-threaded, nice 19).

1. check_model.py: Prop 2.1(d),(e) as an algebraic identity with random signs, small groups
   (C_9xC_3, C_9^2xC_3, C_49xC_7). Size: <= 343^2 complex ops. < 5 CPU-s.
2. f3_isotropy.py: F_p solution space of Lemma 3.2 congruences; total-isotropy test.
   p=3, ranks 3..6 (<= 364 line variables). Subspace enumeration of F_3^6 (~56k subspaces),
   batch RREF mod 3. Estimate: < 3 CPU-min total. Print row counts before eliminating.
3. run: 3 3,3,2,1,1,1 all (364 vars, ~56k subspaces) and 7 2,2,2,1 lines (400 vars, ~1M raw rows, batched). Est. < 3 CPU-min each.
