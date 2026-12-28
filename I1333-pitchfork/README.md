# I1333-pitchfork: rates of the opposite parity of the echoing solutions, scans of det(1 - K) at finite D, and the logs of #1333 step 4

Machine: choptuik-sprite1 (x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1333. Branch `wip/i1333-pitchfork`
(base 645e0ec79). Made by `solver/newmath/winding_pitchfork.py` and `solver/inner_conv/mode_field.py`; the table
`solver/newmath/winding_pitchfork.csv` is written from this folder:

    python3 solver/newmath/winding_pitchfork.py table --spectra=RAW/spec --scans=RAW/scans/scans.csv,RAW/scans/scans_refined.csv,RAW/scans/scans_pole.csv,RAW/scans/scans_depole.csv,RAW/scans/scans_sol2.csv --multiplicity=RAW/mult/mult.csv --csv=solver/newmath/winding_pitchfork.csv

| folder or file | what |
|---|---|
| `spec/sN/` | `mode_field.py spectrum` of the D = infinity state nN.txt (solutions 1 to 7), two blocks each, `--line=-4.1 --top=1.08` (solution 2: 1.12, solution 3: 1.05) |
| `spec_unused/s8, s9` | the same on the low-resolution states n8, n9: periods off by 5e-6, 4e-6; the copy L = 0 is missing; not used |
| `spec_old/` | the first runs of solutions 2 and 3 (exit 1 on the near-top test) |
| `scans/scans*.csv` | `winding_pitchfork.py scan` of the K program on solution 1 (and `scans_sol2.csv`, solution 2 at D = infinity); `scans_bisect_only.csv` holds the first runs at D <= 200 (sign bisection, replaced by `scans_refined.csv`); `scans_sol2_unused.csv`: controls fail |
| `mult/` | `multiplicity` of the eigenvalue -2 + i omega, solutions 1 to 7 |
| `shiftmap/`, `nt/` | `shiftmap` (image of the test field's rate -2 + i omega) and the first numtest runs of `mode_shift_review2.py` that led to it |
| `states_new/` | conv.py states of solution 1 at D = 150, 100, 70, 50, 45.05 (`go.log`); `rejected/` D = 35, 30, 25 (Delta off by 3e-5 and more) |
| `states_new2/` | conv.py states of solution 2 at D = 1000 to 200; not used (controls fail) |
| `periods_*.csv` | `winding_pitchfork.py periods`: 2 pi / omega of each state against `hp/data/solutions_all_D.csv` |
| `*.log`, `run_*.sh` | the logs and the job scripts; `forecast.md`, `clock_note.txt` (the system clock jumped by 7.5 hours during the run) |
| `windows_not_used/` | winding counts of det(1 - K) round a box of the opposite parity at D = infinity, 50, 45.05: not interpretable (the control gave 3 zeros where the pole count expected 2), the subcommand was removed |
