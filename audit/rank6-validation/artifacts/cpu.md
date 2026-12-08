**CPU** (user time, one core, `nice -n 19`, thread variables 1, venv interpreter):

| run | CPU |
|---|---|
| v_criterion.py, 1st run (unpruned partition generator; killed) | ~2.1 min |
| v_criterion.py, 2nd run (hung on 2^25 subsets; killed) | ~3.0 min |
| v_criterion.py, final | 1.2 s |
| v_kernel.py small (ranks 3–5) | 0.2 s |
| v_kernel.py (4,4,4,1,1,1) | 10.4 s |
| v_kernel.py 4 targets/by-product + 5 controls | 196 s |
| v_lemmaW.py | 3.0 s |

**Total: about 8.6 CPU-min of the 20 CPU-min cap**, of which about 5.1 min were the two killed runs.

**Rule slips (disclosed):**
1. The first `v_criterion.py` run exceeded 1 CPU-min without a size estimate in NOTES.md (I judged it trivially small; the partition generator lacked pruning). Killed by PID, confirmed gone; slip and estimate recorded in `02v/NOTES.md` before the next run.
2. The second run also exceeded 1 CPU-min (elementary check enumerated 2^25 subsets) against a NOTES estimate of < 30 s. Killed by PID, confirmed gone, recorded in NOTES.md.
3. One pointless command `~/.venvs/claude/bin/python - </dev/null` was appended to the NOTES-writing shell call: a venv interpreter reading stdin (empty, /dev/null). It ran nothing, but it is the stdin form the rules forbid.
4. Shell heredocs were used only to write NOTES.md, a sed script (`02v/fix_parts.sed`) and these two markdown fragments (`02v/table.md`, `02v/cpu.md`); no interpreter was fed a heredoc.
5. One background `until … sleep 2` wait loop (shell only) to wait for the kernel log; it exited normally.

No writes outside `rounds/02-validation.md` and `rounds/02v/`; no `rm`; no network. The prover's scripts were read only for nothing (not opened, not run); the release `poly_screen.py` was read but not run (its existing logs were used as cross-check).
