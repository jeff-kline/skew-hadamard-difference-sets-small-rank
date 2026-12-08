"""Compare two implementations of Proposition 5.10 over every partition of odd m <= M.
Usage: compare_prop510.py <release-root> [M]"""
import importlib.util
import sys
from pathlib import Path

root = Path(sys.argv[1])
M = int(sys.argv[2]) if len(sys.argv) > 2 else 15


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    saved = sys.argv
    sys.argv = [str(path), "15"]
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.argv = saved
    return mod


import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    sm = load("status_map", root / "code/status_map.py")
pc = load("prop_check", root / "audit/manuscript/artifacts-rank6/prop_check.py")

n = diff = 0
hits = []
for m in range(3, M + 1, 2):
    alpha = (m - 1) // 2
    for a in sm.partitions(m):
        n += 1
        x = sm.prop_510(a, m)
        y = pc.prop_any(list(a), alpha) is not None
        if x != y:
            diff += 1
            print("DIFF", m, a, x, y)
        if x and a[0] >= 2 and not sm.earlier(a, m) and not sm.theorems(a, m):
            hits.append((m, a))
print(f"partitions compared: {n}, disagreements: {diff}")
print("excluded by Prop 5.10 only (non-elementary, not E, not T):", hits)
