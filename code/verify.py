"""Replay every check in code/checks.tsv and compare its output with the pinned copy in evidence/.

Run from the repository root:  python -I code/verify.py   Prints one MATCH or DIFF line per check; exits nonzero on any DIFF.
"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
bad = 0
for line in (ROOT / "code" / "checks.tsv").read_text().splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    script, args, log, _ = line.split("\t")
    out = subprocess.run([sys.executable, "-I", str(ROOT / "code" / script), *args.split()],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    ok = out == (ROOT / "evidence" / log).read_text()
    print(f"{'MATCH' if ok else 'DIFF '} {script} {args}".rstrip())
    bad += not ok
print("ALL MATCH" if bad == 0 else f"{bad} DIFF")
sys.exit(1 if bad else 0)
