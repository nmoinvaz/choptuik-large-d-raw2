"""Gives every command of the first run a class and writes triage.tsv and counts.txt.

    python3 triage.py RESULTS.jsonl [--mutate=drop]      exit 1 when a non-passing command gets no class
The classes of the failures are judgments made from each log and note; they are the rules below.
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# (class, regex on "cwd :: command", reason)
RULES = [
    ("real, fixed", r"solution_sheets\.py check$", "rows with an empty A; fixed in ffcb8675a"),
    ("real, proposed", r"make_mustfail_leanreal\.py --check", "4 theorems added without regenerating the must-fail copies"),
    ("real, proposed", r"make_mustfail_leanmap\.py --check", "a hand-added block the generator does not write"),
    ("real, proposed", r"start_cover_M2\.py.*--selftest", "fixed_point_M.py changed after the certificates recorded its hash"),
    ("documented exit 1", r"parts_quoted\.py --selftest", "notes/DD_PARTS.md says it fails once the README has the new digits"),
    ("machine-dependent", r"inner_nb\.py check 1 3 5 7", "M 7 ratio 30 on aarch64, bar 10 (raw I964-rpi5)"),
    ("machine-dependent", r"ell_orth\.py selftest", "planted case needs noise to scatter a root by 1e-5; 6.7e-06 here"),
    ("documented exit 1", r"proof_status_lint\.py --selftest", "a listed planted line exits 1"),
    ("documented exit 1", r"readme_bars\.py --selftest", "the workflow expects exit 1"),
    ("documented exit 1", r"rt_mpsolve\.py --selftest --inner gcr", "the note says this variant exits 1"),
    ("documented exit 1", r"axi_growth\.py check solver", "the note says 3 of 8 comparisons fail"),
    ("documented exit 1", r"near_tuned\.py check", "the note says these bars are missed"),
    ("documented exit 1", r"lemma6b1_cover\.py check --drop=5,6", "--drop is the control"),
    ("missing package", r"(mode_qd|mode_hlu)\.py|m_wall\.py score|fit_audit\.py --selftest|float64_audit\.py --selftest", "multidouble here is older than 6.7.0"),
    ("missing package", r"ell_b12rs\.py selftest", "the Rust kernel here is older"),
    ("needs a build", r"outer_patch\.py check", "cargo build"),
    ("collector error", r"algfit\.py check$|rt_low\.py check$|complex_amp\.py check$", "a word of the prose taken for a mode"),
    ("collector error", r"m_wall\.py --selftest", "the docstring says score --selftest"),
    ("collector error", r"series_digits\.py --check|plan_auto_gain\.py --check|axi_thresholds\.py --check", "a flag taken without its mode and files; the documented full form passes"),
    ("collector error", r"wave_lobes\.py check", "run from the script's folder; from the root it passes"),
    ("text fixed", r"gen_react\.py --check|miss_map\.py check", "quoted without its arguments; now written out"),
    ("text fixed", r"hf_points\.py selftest", "needs --seed=GRID, now in the docstring and the note"),
    ("missing input", r"join2_band|far_inverse|far_weighted\.py check|far_weighted_whole|mode_finite_dd|mode_tones_finite|size_curves|why_two\.py check$", "a file outside the repository"),
    ("missing input", r"growth_mp\.py check 7|complex_amp_jac|part2\.py selftest|j1_h2_M3|mode_reaction\.py check$|raw_sources", "raw data or an untracked result"),
    ("missing input", r"b3_chain_check\.py check$|j1_h2_path_M3|start_cover_lemmas_M|theorem_A_sets_M|published_table3", "raw data or a file outside the repository"),
    ("missing input", r"nk_box_second_table\.py --parts|lemma6b1_cover\.py check --tag|lemma6b1_cover_M\.py check", "the outputs of the documented step before it"),
    ("cannot run as written", r"m7_zero_mp\.py check", "quoted without its arguments; the full form runs past 300 s"),
    ("cannot run as written", r"axi_growth\.py (check|--check)$|axi_(compare|converge|rates|thresholds|tests)\.py|compare_published_matter", "quoted without its arguments (a built program or raw data)"),
    ("cannot run as written", r"held_fit|negn_pin|plan_auto_gain|ball_slice|rich_family|box_code_review|large_d_(rates|series)|log_chain|mode_box|review_points_89|review_box_tau", "quoted without its arguments"),
    ("cannot run as written", r"complex_imag|ell_(b12rs|fastdd|fastm) check|ell_(b12rs|fastdd|fastm)\.py check|ell_ddm|ell_eigs|front_slope|ring_map|cone_match|one_strength|b7_M3|b7_adjoint|route3_(abs|late)", "quoted without its arguments"),
    ("cannot run as written", r"far_weighted_defect|nk_box_numbers|nk_box_record|nk_box_second_table\.py --check|cut_jump|cut_second_review|faulty_copies_89|jarc_cert|rt_dd\.py --check|six_poly|lemma6b1_cover\.py check --drop=j", "quoted without its arguments"),
]


def main(argv):
    res = [json.loads(l) for l in open(argv[0])]
    if "--mutate=drop" in argv:
        RULES.pop(0)
    status = {(r["cwd"], r["command"]): r["status"] for r in res}
    rows, lost = [], []
    for r in res:
        key = f"{r['cwd']} :: {r['command']}"
        log = os.path.join(HERE, "run", r["log"])
        text = open(log, errors="replace").read() if os.path.exists(log) else ""
        st, why = r["status"], ""
        if st == "pass":
            cls = "pass"
        elif st == "control fired":
            base = (r["cwd"], re.sub(r" --mutate(=| )\S+", "", r["command"]))
            cls = "control fired"
            if status.get(base) == "fail":
                cls, why = "control fired, base fails too", "says nothing until the base command passes"
        elif st == "control silent":
            cls, why = "control, exit 0 by design", "prints that the mutation was caught" if "MUTATION" in r["last_line"] else ""
            if not why:
                cls = None
        elif st == "not run here: time limit":
            cls = "over 300 s"
        elif st == "not run here: memory limit":
            cls = "over 2.5 GB"
        elif "multidouble 5.1 is older" in text:
            cls, why = "missing package", "multidouble here is older than 6.7.0"
        elif st.startswith("missing package"):
            cls, why = "missing package", st.split(": ")[1]
        else:
            cls, why = next(((c, w) for c, rx, w in RULES if re.search(rx, key)), (None, ""))
        if cls is None:
            lost.append(key)
            cls = "NO CLASS"
        rows.append((cls, r["log"], r["cwd"], r["command"], str(r["exit"]), why))
    rows.sort()
    with open(os.path.join(HERE, "triage.tsv"), "w") as f:
        f.write("class\tlog\tcwd\tcommand\texit\treason\n")
        f.writelines("\t".join(x) + "\n" for x in rows)
    count = collections.Counter(x[0] for x in rows)
    text = "".join(f"{n:4d}  {c}\n" for c, n in count.most_common()) + f"{len(rows):4d}  all\n"
    with open(os.path.join(HERE, "counts.txt"), "w") as f:
        f.write(text)
    print(text, end="")
    for k in lost:
        print("no class:", k)
    return 1 if lost else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
