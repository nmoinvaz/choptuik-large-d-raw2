"""real_tables() of hp/solution_sheets.py with the one-line fix, on today's second_solution_low.csv and on the one before the
rows with an empty A were added (c7872eacf^). Run from a worktree root."""
import csv, io, subprocess, sys
sys.path.insert(0, "hp")
import solution_sheets as S

now = S.real_tables()
plain = S.rows
old = subprocess.run(["git", "show", "c7872eacf^:hp/data/second_solution_low.csv"], capture_output=True, text=True, check=True).stdout
S.rows = lambda name: list(csv.DictReader(io.StringIO(old))) if name == "second_solution_low.csv" else plain(name)
then = S.real_tables()
def flat(o, k=""):
    if isinstance(o, dict):
        return {x: y for a, b in o.items() for x, y in flat(b, f"{k}/{a}").items()}
    if isinstance(o, (list, tuple)):
        return {x: y for a, b in enumerate(o) for x, y in flat(b, f"{k}/{a}").items()}
    if hasattr(o, "__dict__"):
        return flat(vars(o), k)
    if hasattr(o, "__slots__"):
        return flat({s: getattr(o, s) for s in o.__slots__}, k)
    return {k: repr(o)}
A, B = flat(now), flat(then)
if "--mutate=shift" in sys.argv:
    A[sorted(A)[0]] += "1"
d = [k for k in sorted(set(A) | set(B)) if A.get(k) != B.get(k)]
print(len(d), "leaves differ of", len(A), "now and", len(B), "then:", [(k, A.get(k), B.get(k)) for k in d[:6]])
sys.exit(bool(d))
