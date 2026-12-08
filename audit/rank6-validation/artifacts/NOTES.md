# Round 02 validator notes

## Slip 1 (recorded after the fact)
First run of v_criterion.py had no size estimate and an unpruned partition generator
(no lower-bound pruning: recursed on x with r*x < m). Killed by PID after ~2.1 CPU-min, output empty (buffered).
Fix: prune x >= ceil(m/r); flush prints.

## Estimates
- v_criterion.py (pruned): partitions of m<=59 into 6 parts ~1e5 total, each O(1) work; G_any over 2^r subsets
  for ranks 4-6, m<=21 (~3e3 types x 64 x ~30 c-loops). Estimate < 30 CPU-s.
- v_kernel.py p=3, rank 6: enumerate all subspaces of F_3^6 (~5.7e4, RREF), weight via small mod-3 ranks
  (~4 per subspace), rows = 6 per allowed V over 364 monomial unknowns; random-projection accumulation +
  full verification pass. Estimate ~20-40 CPU-s per type; run 4 targets + 5 controls ~ 3-5 CPU-min.
- release poly_screen.py on 4,4,4,1,1,1 only: ~20-60 CPU-s.
Running total cap 20 CPU-min.

## Slip 2
Second run hung in the elementary-abelian check: G_any((1,)*25) enumerates 2^25 subsets. Killed by PID after
~3.0 CPU-min (checks 1-4 had printed PASS). Fix: G_small (k-smallest) for elementary groups; all k-subsets are
equivalent there by symmetry. Running total so far ~5.2 CPU-min. Re-run estimate < 1 CPU-min.
