# I1332-fast-dh370: runs and timings of outer_patch.py --fast (the horizon loop in Rust on Big<N>)

Machine: dh370-fedora (12 CPUs, shared and loaded: every time here is inflated), 27 December 2026.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1332
Code: branch wip/i1332-fast of choptuik-large-d (solver/cauchy/outer_patch.py and solver/cauchy/outer_fast), tip 7b2883d6d when this
folder was written. `Big<N>` is branch feat/big of multidouble, tip 3beca1ccd2ebc7bfe41b0f87f1e4d5333a2795c6.

- `cmp/`: the `outer_patch.py compare` logs of cases A (4:64), B (12:64:4) and C (56:96:7, 104 points) and the timing scripts.
  `cmp/final/` holds the checks (`check --fast` with the mutations delta, half and sign) and case A on the final release binary.
  `cmp/timing.txt` (case, threads, seconds, time; thread 0 is the Python path) and `timing_summary.txt`; `cmp/scaling*.txt`,
  the gain by width. `*.last` are the outputs of single runs.
- `forecast.md` (the forecast, written before the runs, scored after) and `forecast/`: `cone_a.py`, `fit_steps.py`, `fit_cost.py`,
  `forecast.py` and `make_md.py`, with `cone_a.csv` and `forecast.csv` that they wrote.
- `profile/`: cProfile of the Python loop (solution 4, D 12, 64 points) and its report. `build/`: build and cargo logs.
- `wide_build.md`: how widths above 960 bits were run. `msg_t5_bench.txt`: the Big<N> bench message.

Commands, from solver/cauchy of the branch, with OUTER_CONE the cone data of the runs of #1332 (I1332-horizon/cone_all.csv):

    cd outer_fast && cargo build --release --locked && cd ..
    python3 outer_patch.py check --fast [--mutate=delta|half|sign]
    python3 outer_patch.py compare 12:64:4 --s0=0.12 --J=77 --Jc=350 --tol=1e-88 --bits=576 --send=12 --fast --noise
    cmp/time_loops.sh 64|128 0 1 2 4        (paths inside it are those of dh370)
    python3 forecast/forecast.py forecast/forecast.csv && python3 forecast/make_md.py
