"""Writes REPORT.md from report_head.md, triage.tsv, results.csv and checks.txt (paths beside this file)."""
import csv
import os

H = os.path.dirname(os.path.abspath(__file__))
head = open(os.path.join(H, "report_head.md")).read().replace("CHECKS\n", open(os.path.join(H, "checks.txt")).read())
last = {(r["cwd"], r["command"]): r["last_line"] for r in csv.DictReader(open(os.path.join(H, "results.csv")))}
skip = ("pass", "control fired", "over 300 s", "over 2.5 GB")
cell = lambda s: s.replace("|", "\\|").replace(os.path.expanduser("~") + "/Worktrees/choptuik-large-d/checks-run", "run").replace(os.path.expanduser("~"), "~").replace("`", "'")
out = [head, "| class | folder | command | exit | last line |\n|---|---|---|---|---|\n"]
order = ("real, fixed", "real, proposed", "machine-dependent")
rows = open(os.path.join(H, "triage.tsv")).read().split("\n")[1:]
for line in sorted(rows, key=lambda l: order.index(l.split("\t")[0]) if l.split("\t")[0] in order else 9):
    if not line:
        continue
    cls, log, cwd, cmd, code, why = line.split("\t")
    if cls not in skip:
        out.append(f"| {cls} | `{cwd}` | `{cell(cmd.removeprefix('python3 '))}` | {code} | {'`' + cell(last[(cwd, cmd)])[:90] + '`' if last[(cwd, cmd)] else '(no output)'} |\n")
open(os.path.join(H, "..", "REPORT.md"), "w").write("".join(out))
