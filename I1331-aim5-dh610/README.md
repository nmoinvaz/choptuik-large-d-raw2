# I1331-aim5-dh610: runs of the second tuned border at D = 4 (border_second.py, border_second_dd)

Machine: dh610 (Fedora, 20 cores, heavily loaded by other sessions: load average 18 to 28).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Code: branch wip/i1331-aim5 of choptuik-large-d (solver/matter/border_second.py, solver/matter/border_second_dd/).
Notes: notes/BORDER_SECOND.md on that branch.

Folders (a round of runs each; a folder marked void holds runs that do not count):

- `in/`: stored solutions (flow-mm5_s2_4_G1-3, flow-low-mm5_s1_4_G1-3) and the growing modes of solution 2
  (modes_s2_G2_N18_m11.npz, made by `border_second.py modes`).
- `r1/`: void, not kept.
- `r2/`: the first double runs of solution 2. Superseded; kept for the record.
- `r3/`: solution 1 known case in double (N 16, N 20) and double-double (`fin/`, width 3.6e-28, valid); the kick control
  (`s1_N16_dd_kick*`); the solution 2 runs with the Xe = 1 schedule (void: the cone of solution 1 leaves the domain
  cut); logs of the eps = -1e-5, eps = +1e-3 and mode 3 starts that stalled (names say why).
- `r4/`: the solution 2 border with the cone-following hybrid schedule (`s2_m2_em3_v2_*`; `fin2/` is the snapshot the
  notes use: width 1.78e-25), the solution 1 run with the same cone-following cuts (`s1c_*`, `fin/`), and the N 20
  attempts with cone-following cuts (`n20/`, void: NaN, bracket, stays long). `s1c_dd.bracket_void.log` is a run
  whose bracket did not hold.
- `r5/`: reruns in double that write border_second.csv (N 20, G3).
- `scratch/`: first exploratory double runs (exp4.log is a solution 1 search), superseded.
- `forecast.md`: the forecasts written before the runs.

Commands (from the repository root of the branch; python is the venv of the machine, numpy and scipy; the Rust binary is
built with `cargo build --release` in solver/matter/border_second_dd, multidouble =10.11.0):

    border_second.py modes SOL modes.npz
    border_second.py sched OUTDIR SOL [modes.npz] --N=16 --eps=-1e-3 --mode=2 --other=S1 --tag=T --margin0=1.75
    border_second_dd bisect --sched=T_sched.txt --start=T_start.txt --N=16 --lo=Q,0 --hi=Q,0 --par=3 --width=1e-29 --out=PREFIX
    border_second_dd final --sched=T_sched.txt --start=T_start.txt --N=16 --out=PREFIX
    border_second.py checkdd PREFIX --rates=2.877418035,1.761371424,1.112949896 --s1rate=2.674077670 --win_lo=1e-24 --case=NAME
    border_second.py fitdd PREFIX SOL [modes.npz] --N=16 --sched=T_sched.txt --name0=S1
    border_second.py border OUTDIR SOL [modes.npz] --N=20 --tag=T --lo=Q --hi=Q --width=1e-15 --case=NAME
    border_second.py selftest
