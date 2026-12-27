# I89-boxplan-sprite: float64 constants, e-scans, box tests and plan of the weighted box for D 100 to 175

Machine: a Fly sprite (x86-64 Linux, 8 cores, 8 GB, no swap), `nice -n 10`, at most 4 processes.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

Code: `solver/inner_conv/far_box_plan.py` of branch `wip/i89-far-box-plan` (note proof/A_far_box_plan.md). The `.sh` files are the drivers that ran each part.

- `grid_d*.jsonl`, `g100.jsonl`, `const_d100.jsonl`: `far_box_plan.py constants` (a, a_dag, b_N, c, d_N, dH of one section each; J x M grids per D).
- `perstate.jsonl`: `perstate` (K Z2~, dH per J, the strip operators Op_sigma, D2 at nu1 91 and 161).
- `diffs.jsonl`, `diffs2.jsonl`: first and second differences in e. `escan.jsonl`, `escan_big.jsonl`: Chebyshev coefficients in e (1, 2 and 4 pieces).
- `width150.log`, `ctl_width*.log`: the half-width ladder at D 150 and its controls. `box150.jsonl`, `box150.log`, `ctl_box*.log`, `val2.*`: the box tests and their controls.
- `check100.jsonl`, `check100*.log`: the constants at D 100 against blk_full3.json. `fftbench.jsonl`: one product of the sweep, dense against FFT. `plan.csv`, `plan.log`: the plan table.
- `states/m33_*.npz`: centres at M 33, J 90 (conv.py states) for D 100 to 175. `forecast.md`: forecast and its score. `*.log`: the logs of each run.

Rebuild the two tables from `solver/inner_conv` of the main repository, with R this folder, B `blk_full3.json` of `I89-d100-block`, and
G = `$R/g100.jsonl,$R/grid_d115.jsonl,$R/grid_d130.jsonl,$R/grid_d150.jsonl,$R/grid_d175.jsonl` (both were rebuilt byte for byte on an arm64 Mac):

    far_box_plan.py plan --blk=$B --grids=$G --perstate=$R/perstate.jsonl --escan=$R/escan.jsonl --csv=plan.csv
    far_box_plan.py csv --blk=$B --grids=$G --perstate=$R/perstate.jsonl --diffs=$R/diffs_all.jsonl --escan=$R/escan.jsonl --widthlog=$R/width150.log --box=$R/box_all.jsonl --plan=$R/plan.csv --fft=$R/fftbench.jsonl --out=data/far_box_plan.csv
