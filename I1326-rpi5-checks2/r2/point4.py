"""Point 4: where the input of each of the 26 missing-input rows is.  Reads the file lists of the two raw-data
repositories (raw1_files.txt, raw2_files.txt) and writes point4.tsv.  A named path that is not in its list is an error
and the script exits 1; --mutate=path renames one path and must exit 1."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LISTS = {"raw": "raw1_files.txt", "raw2": "raw2_files.txt"}
FILES = {k: open(os.path.join(HERE, v)).read().split("\n") for k, v in LISTS.items()}

# (command, where, [repo:path or repo:folder/], note)
ROWS = [
    ("hp published_table3.py --check", "nowhere", [], "PAPER.txt is the text of arXiv:2602.10185, a published paper; fetch it"),
    ("hp raw_sources.py check", "raw", ["raw:INDEX.md"], "the input is the raw clone itself (--raw=CLONE)"),
    ("factored_s join2_band.py --selftest", "raw", ["raw:I1098-mac-a/ladder_records/D300/"], "release_ls_h31_D300.0000.npz"),
    ("inner_conv far_inverse.py check", "raw", ["raw:I89-low-dh370/states/u_13_90_60.npz"], ""),
    ("inner_conv far_weighted.py check", "raw", ["raw:I89-low-dh370/states/u_13_90_100.npz"], "--state="),
    ("inner_conv far_weighted_whole.py check", "raw", ["raw:I89-low-dh370/states/u_13_90_100.npz"], "I89_STATES="),
    ("inner_conv mode_finite_dd.py check", "raw", ["raw:I1326-ninth-mm5/newton/nodes/s3b/s3_D24.4812_M33_J160_a0.08.txt"], ""),
    ("inner_conv nk_box_second_table.py --parts=...", "raw", ["raw:I361-361d200/centre_hi.json.gz", "raw:I361-361d200/box3/"], ""),
    ("inner_pert growth_mp.py check 7", "raw", ["raw:I1326-sprite-m7rates/roots/zero7.json"],
     "--zero=; GAMMA.md quotes it without, and the default data/first_order_hier_M7_xi0.2.json is nowhere; not run, 2248 s"),
    ("inner_stokes complex_amp_jac.py check", "raw", ["raw:I363-r12-sprite/R5K4/sector_R5_K4_0.jsonl"], ""),
    ("lowd_law part2.py selftest", "raw", ["raw:I1200-sprite/results/delta_table.csv"], "LOWD_TABLE="),
    ("newmath mode_reaction.py check", "raw", ["raw:I1326-ninth-mm5/newton/nodes/s2/"], "s2_D18.058 states"),
    ("newmath mode_tones_finite.py check", "raw2", ["raw2:I1326-tones-dh170/states/"], "D = infinity states"),
    ("newmath size_curves.py --b18 --gbh --check", "nowhere", [], "two arXiv PDFs (1807.10342, 2404.15839), published; fetch them"),
    ("newmath why_two.py check", "raw, raw2", ["raw2:I1335-oldpuzzle-mm5/in/", "raw2:I1332-horizon/st/lift1231_D5.0000_M96.npz",
                                              "raw:I1231-macm3/inputs/lowDv_D3.7500_M80.npz"], "--in= --d5= --mid="),
    ("proof b3_chain_check.py check", "raw", ["raw:I364-b7m3-cx-sprite/", "raw:I364-b7m3-rev-sprite/", "raw:I364-j1-sprite/",
                                             "raw:I364-j1close3-sprite/", "raw:I364-jarc-sprite/"], "--raw="),
    ("proof j1_h2_M3.py check", "raw", ["raw:I364-sprite/"], "--raw="),
    ("proof j1_h2_M3.py check --M=1", "raw", ["raw:I364-sprite/"], "--raw="),
    ("proof j1_h2_M3.py check --M=3", "raw", ["raw:I364-sprite/"], "--raw="),
    ("proof j1_h2_path_M3.py check", "raw", ["raw:I364-sprite/"], "--raw="),
    ("proof lemma6b1_cover.py check --tag=_repro", "not needed", [], "output of the documented step before it; the stored runs are lemma6b1_runs/ in the repository"),
    ("proof lemma6b1_cover_M.py check", "repository", ["raw:I38-macm3/lemma6b1_runs_M5_cert/ray.json"],
     "M = 3 by default, as the next row; for M = 5 the raw folder with --M=5 --h=1e-18 --x=P5 --runsdir="),
    ("proof lemma6b1_cover_M.py check --M=3", "repository", [],
     "lemma6b1_runs_M3_cert/ is tracked; needs --h=1.1e-9 --tag=_cert --x=P (proof/A_lemmas_M.md 10), bare it exits 3"),
    ("proof start_cover_lemmas_M.py check", "raw", ["raw:I38-macm3/lemma6b1_runs_M5_cert/ray.json"], "--raw="),
    ("proof theorem_A_sets_M.py --M=7 --selftest", "raw", ["raw:I360-win2/m7_cert015/cover/lemma6b1_runs_M7_cert015/ray.json"], "--cert= --ray="),
    ("proof theorem_A_sets_M.py --selftest", "raw", ["raw:I38-macm3/lemma6b1_runs_M5_cert/ray.json"], "--raw="),
]


def main():
    mutate = "--mutate=path" in sys.argv
    rows, bad = [], 0
    assert len(ROWS) == 26, len(ROWS)
    for i, (command, where, paths, note) in enumerate(ROWS):
        if mutate and i == 3:
            paths = [paths[0] + ".gone"]
        for p in paths:
            repo, path = p.split(":", 1)
            found = any(f.startswith(path) for f in FILES[repo]) if path.endswith("/") else path in FILES[repo]
            if not found:
                print(f"FAIL {command}: {p} is not in {LISTS[repo]}")
                bad += 1
        rows.append("\t".join([str(i + 1), command, where, " ".join(paths), note]))
    if not mutate:
        open(os.path.join(HERE, "point4.tsv"), "w").write("\n".join(["n\tcommand\twhere\tpaths\tnote"] + rows) + "\n")
    count = {}
    for r in ROWS:
        count[r[1]] = count.get(r[1], 0) + 1
    print(count, f"{bad} paths missing")
    return 1 if bad else 0


sys.exit(main())
