"""Point 5: write the arguments out where a note names a check without them.  Run from the repository root."""
import sys

EDITS = [
    ("notes/AXI_COLLAPSE.md", "`axi_growth.py check` asks",
     "`axi_growth.py check data/axi_growth.csv data/axi_growth_runs.csv` asks"),
    ("notes/HELD_HARMONICS.md", "`held_fit.py check` compares",
     "`held_fit.py check . data/held_fit.json` (it reads no folder of states) compares"),
    ("notes/LOW_D_MATH.md", "`log_chain.py check` (the tangent, M 9)",
     "`log_chain.py check RAW/I1326-ninth-mm5/newton/low/j1/s1_D12_M17_J200_a0.1.txt` (the tangent, M 9)"),
    ("matter/COMPLEX_CRITICAL.md", "(`complex_imag.py check`, printed",
     "(`complex_imag.py check ../../hp/data/states/up_D10.0000.npz`, printed"),
    ("matter/COMPLEX_IMAG_DD.md", "(`complex_imag_dd.py check`, tol",
     "(`complex_imag_dd.py check ../../hp/data/states/up6_D30.0688.npz`, tol"),
    ("notes/WHY_TWO_LOBES.md", "| `cone_match.py check` | 0 |",
     "| `cone_match.py check --d5=RAW2/I1332-horizon/st/lift1231_D5.0000_M96.npz` | 0 |"),
    ("notes/WHY_TWO_LOBES.md", "| the matching program after its change |",
     "| the matching program after its change; `RAW2` is a clone of choptuik-large-d-raw2 |"),
    ("notes/STATIC_BALL.md", "`ball_slice.py check`; `--mutate",
     "`ball_slice.py check RAW/I1326-lowd-mm5/series/s3/states/s3_D8.5_M41_J1100.txt.gz 8.5 3`, with `RAW` a clone of choptuik-large-d-raw; `--mutate"),
]
for path, old, new in EDITS:
    text = open(path, encoding="utf-8").read()
    if text.count(old) != 1:
        sys.exit(f"{path}: {text.count(old)} matches of {old!r}")
    open(path, "w", encoding="utf-8").write(text.replace(old, new))
    print(path)
