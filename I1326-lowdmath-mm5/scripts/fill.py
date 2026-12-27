"""fill the draft note's tables from the CSVs: fill.py > notes/LOW_D_MATH.md"""
import csv, os, sys
S = os.path.expanduser("~/Worktrees/choptuik-large-d/lowd-math-scratch"); W = os.path.expanduser("~/Worktrees/choptuik-large-d/wip-i1326-lowd-math")
rows = [r for f in ("s4", "s6_s11") for r in csv.DictReader(open(f"{W}/hp/data/points_log_{f}.csv"))]
main = {(int(r["solution"]), float(r["D"])): r for r in csv.DictReader(open(os.path.expanduser("~/Source/choptuik-large-d/hp/data/solutions_all_D.csv"))) if r["best"] == "1" and r["method"] == "series"}
main[10, 21.0] = dict(Delta="3.668837312298"); main[11, 25.0] = dict(Delta="3.279531683471")
low = {4: "7.5", 6: "11 (10 at one M)", 7: "14.75", 8: "19", 9: "19", 10: "21", 11: "24"}
t = lambda v: f"{float(v):.1e}" if v else ""
out = ["| solution | lowest D of the series | lowest D here with both steps | period | error | still lacks |", "|---|---|---|---|---|---|"]
for k in (4, 6, 7, 8, 9, 10, 11):
    v = [r for r in rows if int(r["solution"]) == k and r["error"]]
    if not v: continue
    r = min(v, key=lambda r: float(r["D"])); out.append(f"| {k} | {low[k]} | {r['D']} | {r['Delta']} | {r['error']} | {r['missing'] or 'nothing'} |")
lowest = "Lowest D with both steps: " + ", ".join(f"{v.split(' | ')[0][2:]} at D {v.split(' | ')[2]}" for v in out[2:]) + "."
out = ["| solution, D | period | M, points | M step | step in points | start or return off | known vectors | residual | ratio at the cone | minus the series |", "|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    if not r["error"] or int(r["solution"]) == 4 and float(r["D"]) not in (6, 5.18) or sum(1 for q in rows if q["solution"] == r["solution"] and q["error"] and float(q["D"]) < float(r["D"])) > 0: continue
    k, D = int(r["solution"]), float(r["D"]); s = main.get((k, D)); off = r["start_off"] if abs(float(r["start_off"] or 0)) >= 1e-5 else r["back_off"] or r["start_off"]
    out.append(f"| {k}, {r['D']} | {r['Delta']} | {r['M']}, {r['N']} | {r['M_step']} | {r['N_step']} | {off} | {r['returns']} | {r['residual']} | {r['tail_ratio']} | {'' if s is None else format(float(r['Delta']) - float(s['Delta']), '+.1e')} |")
table = "\n".join(out)
s = open(f"{S}/note_new.md").read()
extra = {k: open(f"{S}/{k}.txt").read().strip() if os.path.exists(f"{S}/{k}.txt") else f"@{k}@" for k in ("COST", "RESUME", "TAILS", "MAPS", "FIXED", "LOW10", "LOW11", "AGAINST")}
for k, v in dict(LOWLINE=lowest, TABLE=table, RESUME=extra.pop('RESUME'), **extra).items(): s = s.replace(f"@{k}@", v)
import re, textwrap
def flow(s, width=120):
    out, para, code = [], [], False
    def end():
        if para:
            m = re.match(r"(- |\d\. )?", para[0]); pre = m[0]; out.extend(textwrap.wrap(" ".join(" ".join(para).split())[len(pre):], width, initial_indent=pre, subsequent_indent=" " * len(pre), break_long_words=False, break_on_hyphens=False)); para.clear()
    for l in s.split("\n"):
        if not l.strip() or l.startswith(("    ", "|", "#")): end(); out.append(l)
        else:
            if re.match(r"- |\d\. ", l): end()
            para.append(l)
    end(); return re.sub(r"\n{3,}", "\n\n", "\n".join(out))
sys.stdout.write(flow(s))
