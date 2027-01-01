"""Where each of the 47 commands quoted without arguments stands: list47_status.tsv."""
import csv, collections, os
H = os.path.dirname(os.path.abspath(__file__))
MENDED = "arguments added in the note"
SAME = "no change: the same note already writes the full command"
DOC = "no note to mend: quoted in the script's docstring, whose usage lines give the form"
LEFT = "left: "
S = {
 "held_fit.py": (MENDED, "not run: needs hpkernel"), "ball_slice.py": (MENDED, "exit 0, controls 1"),
 "axi_growth.py": (MENDED, "exit 1 as the note says (5 of 8), control 1 (0 of 8)"),
 "complex_imag.py": (MENDED, "exit 0, control 0: no pass bar in check mode"),
 "complex_imag_dd.py": (MENDED, "exit 0, control 0: no pass bar in check mode"),
 "cone_match.py": (MENDED, "exit 0, control 1"), "log_chain.py": (MENDED, "exit 0, control 1"),
 "ell_fastm.py": (MENDED, "exit 0, control 1"), "ell_fastdd.py": (MENDED, "exit 0, control 1"),
 "ring_map.py": (SAME, "RING_MAP.md"), "b7_adjoint.py": (SAME, "B_chain.md"),
 "m7_zero_mp.py": (SAME, "P6_scope.md"), "route3_late.py": (SAME, "P6_route3.md"), "rt_dd.py": (SAME, "RT_FORMULATION.md"),
 "ell_b12rs.py": (SAME, "SPEED_ELL1.md"), "large_d_rates.py": (SAME, "DERIVED_RATES.md"),
 "large_d_series.py": (SAME, "DERIVED_PERIOD.md"), "one_strength.py": (SAME, "WHICH_SOLUTION.md"),
 "front_slope.py": (SAME, "FRONT_SLOPE.md"),
 "jarc_cert.py": ("not a command: a formula in backticks", "J_arc_review.md"),
 "box_code_review.py": (LEFT + "over the limits", "3 GB, about 15 min"),
 "review_points_89.py": (LEFT + "over the limits", "2956 s, 2.5 GB"),
 "mode_box.py": (LEFT + "its input is not stored", "field file of mode_box.py fields"),
 "far_weighted_defect.py": (LEFT + "its input is not stored", "F90.pkl of far_weighted_cert.py fields"),
 "nk_box_record.py": (LEFT + "the note names no inputs", "box folder, three logs, code folder"),
 "axi_tests.py": (LEFT + "needs a built program", "axi_tests.py BIN"),
 "faulty_copies_89.py": (LEFT + "the docstring gives no arguments", "its argparse requires --run and --box"),
}
for f in ("negn_pin cut_jump rich_family cut_second_review_check nk_box_numbers nk_box_second_table "
          "review_box_tau six_poly axi_compare axi_converge axi_rates compare_published_matter ell_ddm ell_eigs b7_M3 "
          "lemma6b1_cover route3_abs").split():
    S[f + ".py"] = (DOC, "")
out = ["cwd\tcommand\tstate\tdetail"]; c = collections.Counter()
for l in open("~/Source/out-checks/r1/triage.tsv").read().split("\n")[1:]:
    p = l.split("\t")
    if p[0] != "cannot run as written":
        continue
    name = next(os.path.basename(w) for w in p[3].split() if w.endswith(".py"))
    st = S[name]; c[st[0]] += 1
    out.append("\t".join([p[2], p[3], st[0], st[1]]))
open(f"{H}/list47_status.tsv", "w").write("\n".join(out) + "\n")
print(len(out) - 1, "rows")
for k, v in c.most_common():
    print(f"{v:3d}  {k}")
