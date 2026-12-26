# I1331-step3-win2: the pass matrix of solution 2 at D 20.043653, and its planted case on solution 1 (#1331, step 3)

Machine: win2 (desktop-pc). 2026-12-26, from 20:59 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

Made by `solver/matter/near_start.py` (branch `wip/i1331-step3`). The table made from the runs is
`solver/matter/data/near_start_second.csv` of the code repository; its rules are in notes/NEAR_SECOND.md section 8.

- `s1/`: solution 1's series data check (`init_series_4096`) and the direct passes of its two symmetry directions.
- `s2/`: solution 2: the series state at D 20.043653 (`state_*.npz`, conv_v.py, M 25, J 160), initial data
  `init_N` (cut 1.05,1.25) and `initpw_N` (cut 1.2,1.4), control runs `in_N` and `ctrlpw_N`, the basis runs
  `runbas_<q|r><k>_N` (k to 10, N = 2048, 4096, 8192) and the symmetry runs `run_gauge_<T|scale>_N`.

- `s1a/`, `s2g/`: solution 1's basis runs to k = 13 at each function's own amplitude (the second range), with the
  linearity passes `lin_*`; solution 2's symmetry runs from shapes fitted to degree 24.
- `s1e11/`: solution 1's basis runs to k = 13 at amplitude 1e-11. They give the sizes the amplitude rule uses, and the
  matrices that are wrong for their rounding.
- `s2m21/`: solution 2 from the state at M = 21: data, control to half a period, symmetry runs.
- `scripts/`, `logs/`: the drivers that ran the batches and the comparisons, and their output (paths as on win2).

Solution 1's basis runs at 1e-6 are in `I1331-control-win2`, with two linearity passes `lin_r12_1e-10_4096`.

## Commands

`near_start.py` stands for `python solver/matter/near_start.py`, run from the code repository's root; `R` is this folder
and `R1` is `I1331-control-win2`.

    near_start.py series --D=20.043653 --from=s2_D18.058_M25.npz,s2_D20.4744_M25.npz,s2_D23.8003_M25.npz,s2_D28.5071_M25.npz --out=R/s2/state_s2_D20.043653_M25.npz
    near_start.py data --state=R/s2/state_s2_D20.043653_M25.npz --M=128 --j0=53 --cut=CUT --like=up2_D20.0437_M48.npz --cells=N --out=R/s2/<init|initpw>_N.npz   # needs hpkernel
    near_start.py evolve --init=R/s2/init_N.npz --out=R/s2/in_N.npz --threads=3
    near_start.py evolve --init=R/s2/initpw_N.npz --out=R/s2/ctrlpw_N.npz --ray-k=30 --x0=1.15 --kend=8 --threads=1
    near_start.py basis --dir=R/s2 --degree=10
    near_start.py gauge --control=R/s2/ctrlpw_4096.npz --dir=R/s2
    near_start.py evolve --init=R/s2/initpw_N.npz --out=R/s2/<name>_N.npz --replay=R/s2/ctrlpw_N.npz --ray-k=30 --x0=1.15 --kend=8 --threads=1 --bump=1e-6 --shape=R/s2/<basis|gauge>_....npz
    near_start.py gauge --control=R/s2g/ctrlpw_4096.npz --dir=R/s2g --degree=24   # ctrlpw copied from s2
    amps.py R/s1e11 R1 R/s1a jobs_s1a.txt      # scripts/basis_a.sh: the amplitudes 3e-8 / largest image, then the runs
    linjobs.py R/s1a R1 jobs_lin.txt           # the linearity passes at 10 times the amplitude
    near_start.py spectrum --sol1=R1,R/s1a --gauge1=R/s1 --sol2=R/s2 --gauge2b=R/s2g --lin1=R/s1e11
    near_start.py table --dir=R1 --passes=R/s1a      # step 2's table with the matrix rows from the linear passes
    near_start.py check --part=spectrum              # and --part=linear, --part=matrix

The stored series states `s2_D<D>_M25_J160_a0.08.npz` are in `I1326-ninth-mm5/newton/nodes/s2/` of
choptuik-large-d-raw. `up2_D20.0437_M48.npz` is `I254-mac/states/` there; it fixes only the phase of the start.
