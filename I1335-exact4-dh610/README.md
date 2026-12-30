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
- `r2/`: round 2. Fourier x Chebyshev (RT) states: `rt4_24x41/` (D 4), `walk24_D3.9 .. 3.4` (24x41 walked down in D),
  `rt_D4.0000_24x81.npz`, `rt_D3.5000_24x81.npz`, the refine logs and the two diagnostic scripts.
- `r3/`: round 3. **Void**: first 24x81 block ladder, whose K ladder had an artefact in the Nyquist columns. Kept for
  the record; no number of the notes comes from it.
- `r4/`: round 4. `rt_nk_test.py nk` runs on 24x81, D 4 and D 3.5 (`nk_*.log`, `nk_*.csv`), the kappa scan
  (`nk_kappa_*`) and the mutation controls on real data (`mut_*.log`).
- `r5/`: round 5. The 48x41, 48x81 and 20x161 grids: states, refine logs, `nk*.log`, `.err` (peak memory from
  `/usr/bin/time`), `nk_*.csv`, the off-block profiles `prof_*.csv`, and `orb/` (cone_orbit.py restart and `--mutate=nojump`).
- `forecast.md`: the forecast written before the block tests and its scoring.
