#!/bin/sh
# usage: run_iso.sh p type mode  [repeatable via multiple invocations]
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd <scratchpad>/msaudit
while [ $# -ge 3 ]; do
  nice -n 19 "$HOME/.venvs/claude/bin/python" f3_isotropy.py "$1" "$2" "$3"
  shift 3
done
