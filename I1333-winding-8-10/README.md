# I1333-winding-8-10: rates of the opposite parity of echoing solutions 8, 9 and 10 at infinite D

Machine: dh370 (x86-64 Fedora 45, 12 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1333. Together with
`I1333-pitchfork` this folder makes `solver/newmath/winding_pitchfork.csv` (command in the
main repository's `data/csv_makers.csv`).

| folder or file | what |
|---|---|
| `states/nN.txt` | the D = infinity state of solution N, 57 harmonics and 220 powers, from `ladder_low.py refine` (`refN.log`) |
| `spec/sN/` | `mode_field.py spectrum --line=-4.1 --top=1.08`; solution 8's block (130, 41) with `--top=1.05` |
| `spec_edge108/s8/` | solution 8's block (130, 41) with `--top=1.08`: exit 1, four dense eigenvalues beside the strip's edge; not used |
| `mult/` | `winding_pitchfork.py multiplicity` of the eigenvalue -2 + i omega on the seven blocks |
| `run.log`, `run.sh`, `wind8b.sh`, `w10c.sh` | the log and the job scripts |

Solution 8's block (110, 37) and solution 10's (130, 41) also end with exit 1: eigenvalues beside the edge, and copies of the known
rates off by 3.5e-3. Solution 10's nearest rate is not resolved at (130, 41).
