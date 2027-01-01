"""sort the failing rows of the table by cause and say what each one does now

    python3 sort.py [--mutate=drop|twice]     writes sort.md and sort.csv beside this file; exit 1 unless every row has one cause
"""
import collections
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = "/home/nathan/Source/out-checks3/r2/check_commands_after_rerun.csv"
NEW = "/home/nathan/Worktrees/choptuik-large-d/checks3/data/check_commands.csv"

CAUSES = [
    ("missing raw or input file", "3 8 12 13 15 19 21 23 27 29 31 55 56 60 61 64 65 66 67 71 72 73 78 79 81"),
    ("missing package, build or third-party input", "7 37 49 50 51 53 58"),
    ("needs arguments", "4 11 14 16 17 18 22 25 26 40 41 42 47 52 54 57 63 68 74 75 77 80 85"),
    ("usage line or prose that does not run as written", "0 2 9 20 24 28 32 33 35 36 38 39 59 62 70 76 82 83"),
    ("data or machine moved on", "1 48"),
    ("documented exit 1", "5 6 34 44 45 46 69 84"),
    ("real failure", "10 30 43"),
]
# rows whose command text changed, and a part of the row that stands for it now ("" when the text was never a command)
NOW = {0: "", 2: "", 9: "rich_family.py check --kind arc3 --data DIR", 20: "", 24: "review_box_tau.py selftest NORMS13",
       28: "", 32: "solver/matter/axi_compare.py", 33: "solver/matter/axi_converge.py", 35: "solver/matter/axi_growth.py check",
       36: "solver/matter/axi_rates.py", 38: "solver/matter/axi_thresholds.py", 39: "", 59: "solver/newmath/wave_lobes.py check",
       62: "b7_M3.py check --M=3 --adj=b7_M3_adj_M3_0.00855.json --box=b7_M3_box_M3.json", 70: "lemma6b1_cover.py check '--drop=<j>", 76: "route3_abs.py --check F"}
# rows run a second time with their inputs in place: row -> the run's tag in one of the tables below
WITH = {3: "raw_sources", 8: "join2", 12: "far_inverse", 13: "far_weighted", 15: "far_weighted_whole", 19: "mode_finite_dd",
        23: "nk_second", 29: "complex_amp_jac", 31: "part2", 55: "mode_reaction", 56: "mode_tones", 60: "why_two", 61: "b3_chain",
        64: "j1_h2", 65: "j1_h2_M1", 66: "j1_h2_M3", 67: "j1_h2_path", 72: "cover_M3x", 73: "cover_M3x", 78: "route3_late",
        79: "start_cover", 81: "thm_A"}


def with_inputs():
    """tag -> exit code of its last run (later tables override earlier ones)"""
    got = {}
    for name, col in (("/home/nathan/Source/out-checks2/r3/point4_run.tsv", 2), ("../stage/raw.tsv", 1), ("../stage/raw2.tsv", 1),
                      ("../stage/raw3.tsv", 1)):
        with open(os.path.join(HERE, name), encoding="utf-8") as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) > col and f[col].isdigit():
                    got[f[0]] = int(f[col])
    return got


def main():
    mutate = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
    causes = list(CAUSES)
    if mutate == "drop":
        causes[-1] = (causes[-1][0], causes[-1][1].rsplit(" ", 1)[0])
    if mutate == "twice":
        causes[-1] = (causes[-1][0], causes[-1][1] + " 0")
    read = lambda p: list(csv.DictReader(open(p, newline="", encoding="utf-8")))
    old = [r for r in read(OLD) if r["status"] == "fail"]
    new = {(r["command"], r["cwd"]): r for r in read(NEW)}
    given = collections.Counter(int(i) for _, s in causes for i in s.split())
    bad = [i for i in range(len(old)) if given[i] != 1] + [i for i in given if i >= len(old)]
    if bad:
        print(f"FAIL: {len(old)} failing rows, these do not have exactly one cause: {bad}")
        return 1

    def outcome(i):
        r = old[i]
        if i in NOW:
            if not NOW[i]:
                assert (r["command"], r["cwd"]) not in new, r["command"]
                return "no longer read as a command"
            hit = [x for x in new.values() if x["command"].endswith(NOW[i])] or [x for x in new.values() if NOW[i] in x["command"]]
            assert len(hit) == 1, (NOW[i], [x["command"] for x in hit])
            x = hit[0]
        else:
            x = new[(r["command"], r["cwd"])]
        if x["left_out"]:
            return "names its input, so left out"
        return {"pass": "passes", "fail": "fails", "time limit": "time limit"}.get(x["status"], x["status"])

    rows = [(c, i, old[i]["command"], old[i]["cwd"], outcome(i), old[i]["last_line"]) for c, s in causes for i in map(int, s.split())]
    with open(os.path.join(HERE, "sort.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["cause", "row", "command", "cwd", "now", "last_line_before"])
        w.writerows(rows)
    cols = ["passes", "no longer read as a command", "names its input, so left out", "time limit", "fails"]
    extra = sorted({r[4] for r in rows} - set(cols))
    assert not extra, extra
    count = collections.Counter((r[0], r[4]) for r in rows)
    out = ["| cause | rows | passes now | was prose | now left out | time limit | still fails |",
           "| :-- | --: | --: | --: | --: | --: | --: |"]
    for c, _ in causes:
        out.append(f"| {c} | {sum(count[c, k] for k in cols)} | " + " | ".join(str(count[c, k]) for k in cols) + " |")
    out.append(f"| all | {len(rows)} | " + " | ".join(str(sum(count[c, k] for c, _ in causes)) for k in cols) + " |")
    run = with_inputs()
    codes = collections.Counter(run[t] for i, t in WITH.items())
    assert len(WITH) == codes[0] + codes[143], codes
    out += ["", f"{len(WITH)} missing-input rows were run again with their inputs: {codes[0]} exit 0, {codes[143]} over the 2 GB cap."]
    for c, _ in causes:
        out += ["", f"**{c}**", ""]
        for r in rows:
            if r[0] == c:
                cmd = r[2].replace("python3 ", "").replace("|", "\\|")
                got = f"; with its inputs, exit {run[WITH[r[1]]]}" if r[1] in WITH else ""
                out.append(f"- `{cmd[:90]}` ({r[3]}): {r[4]}{got}")
    with open(os.path.join(HERE, "sort.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out[:2 + len(causes) + 3]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
