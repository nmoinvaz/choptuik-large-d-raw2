# I1335-exact4-dh610: cone-data orbits and closing quantities of the Newton-Kantorovich test, D 4 to 3.46

Machine: dh610-fedora (Linux x86-64, float64, one thread per process, `nice -n 10`).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Numerical evidence, not a proof. Every file is float64 output of the scripts in `solver/rt/` of branch
`wip/i1335-exact4` (cone_core.py, cone_guess.py, cone_orbit.py, cone_closing.py, cone_delta.py).

Folders, one per round (void rounds are marked):

- `r1/`: round 1. Cone-data orbits `w*_n*.npz` on the interval [-0.25, 1.05] (keys D, n, sa, sb, X, T, res), their
  logs, the closing-quantity logs `close_D*_n*.log`, the tables `close_n50.csv`, `close_n80.csv`, `close4.csv`
  (n = 120, noise-limited, see its log) and `lift.csv`, the chain scripts `chain4.sh`, `chainD.sh`, `chainD2.sh`,
  `runD80.sh`, `runLift.sh`. `orb4_*.npz` are the first orbits on [-0.25, 1.0]. `wD3.5_n50.log.void` is the failed first
  step 3.6 to 3.5 (residual 0.28 at the start, NaN): void.

Commands, from the checkout's `solver/rt/` with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`:

    cone_orbit.py PROFILE.npz --n 30 --fit 22 --G 35 --h 0.006 --out orb4_n30.npz       (profile: gg_to_rt.py, hp M 96 state)
    cone_orbit.py --start orb4_n30.npz --n N [--D D] --sb 1.05 --h 0.003 --out w*_nN.npz
    cone_closing.py w*_n80.npz --h 0.003 --kmax 75 --k1 40,45,50,55,60,65,70 --lift 130 --csv close_n80.csv
    cone_closing.py w*_nN.npz --h 0.003 --kmax 20 --k1 10 --skip_S --lift 130 --lift_only --csv lift.csv
