"""abtest.py [ab]: the grading of the last two runs, fed the step .15 runs under A's labels (a dry run of the code)."""
import sys
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

rows = [dict(v, cfl="0.1") for v in nt.folder_rows("bis/s2_K1024_a_E1e-5_cfl0.15")]
out = nt.ab_grade(rows, sys.argv[1] if len(sys.argv) > 1 else "")
print(out)
