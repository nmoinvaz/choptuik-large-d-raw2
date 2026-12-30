# I1326-branch2-dh610: what solution 1's period series meets at its square-root point, and the other branch there

Machine: dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: branch wip/i1326-branch2, solver/inner_conv/second_branch.py. Files are named by the step that wrote them.

Subfolders and the command that wrote each (from solver/inner_conv of the code branch, all float64, 1 thread, nice 10):

- `ser_M17_J80.*`, `ser_M25_J120.*`: `second_branch.py series STATE OUT.npz --M= --J= --a= --prec= --every=10`. Series coefficients w_j (91 orders), the fields at every 10th order, the log. Orders above about 75 of the M 25, J 120 run are truncation limited.
- `trace13_30/`: `second_branch.py trace ser17.npz --M=13 --J=30 --a=0.1 --e0=-0.002 --nt=10 --every=1 --out=tr13_30 --e_end=-0.04`. Branch 1 into the fold and out along branch 2, 169 states.
- `poles/`: `second_branch.py scan tr13_30.npz --M= --J= --a=0.1 --k= --csv= --samples=`, one csv per truncation, run.sh is the loop.
- `series_poles/`: `second_branch.py series_poles ser_M25_J120.json --lo= --hi= --p= --csv=`.
- `step1/`: `second_branch.py compare ser_M17_J80.npz` and the M 25, J 120 one, `--nt=30 --it=15 --es=...`; `check_step1.log` and its `--mutate=kinetic` run.
- `resolution/`: `second_branch.py refine tr13_30.npz --at=-30,-10,0,15,40,60,80,-999 --csv=resolution.csv`.
- `branch2_march/`: `second_branch.py branch2 tr13_30.npz` at (13, 30), the march past the fold.
- `resonance/`: `second_branch.py resonance tr13_30.npz --k=10,11,12,15,20 --csv=resonance.csv`, then `check_resonance` and its `--mutate=smooth` run. The raw table has the largest coefficient of Y, which the tracked table drops.
- `checks/`: every exit-coded check of the report, run once from `run.sh`, with `exits.txt`.
- `forecast.md`: the forecasts written before the long runs, with their scores.
