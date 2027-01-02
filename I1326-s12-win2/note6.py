"""put section 6 into notes/PHASE_LEFT.md, its tables taken from data/s12_score.csv and data/s12_low.csv"""
import csv
W = "D:/Worktrees/choptuik-large-d/s12/"
def read(p):
    with open(W + p, encoding="utf-8") as f: return list(csv.DictReader(f))
score = read("solver/inner_conv/data/s12_score.csv")
low = [r for r in read("solver/inner_conv/data/s12_low.csv") if r["D"] == "20"]
seconds = sorted(low, key=lambda r: (int(r["J"]), int(r["M"]), bool(r["start_moved_by"])))
rows = "\n".join(f"| {r['D']} | {float(r['period_solved']):.6f} | {r['miss_law_percent']} | {r['miss_three_numbers_percent']} |".replace("| -", "| −") for r in score)
def how(r):
    if not r["from_M"]: return "predicted"
    return f"from M {r['from_M']}, J {r['from_J']}" + (", moved by 10⁻⁵" if r["start_moved_by"] else "")
checks = "\n".join(f"| {r['M']} | {r['J']} | {how(r)} | {float(r['Delta']):.9f} |" for r in seconds)
body = open("C:/Users/nathan/Source/out-s12/section6_draft.md", encoding="utf-8").read()
body = body.replace("@@TABLE@@", rows).replace("@@CHECKS_TABLE@@", checks)
assert "@@" not in body
with open(W + "notes/PHASE_LEFT.md", encoding="utf-8") as f: note = f.read()
note = note.split("\n## 6. Solution 12")[0].rstrip("\n") + "\n"
with open(W + "notes/PHASE_LEFT.md", "w", encoding="utf-8", newline="\n") as f: f.write(note + body)
print(len(body.splitlines()), "lines")
