# I1274-countlow-dh610: mode-count boxes of solutions 1 to 3 at low D (rtshoot logs, states, scripts)

Machine: dh610 (Fedora, 20 cores shared, one thread per process, at most 4 processes).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
Code: branch wip/i1274-countlow of choptuik-large-d (solver/rt/rt_count_low.py, solver/rt/rt_shoot_modes.py).

Build: `cargo build --profile quick --features all-sizes --locked` in solver/rt/shoot (CARGO_TARGET_DIR outside the repo).
Run: `RAYON_NUM_THREADS=1 nice -n 10 rtshoot modes STATE --box=re0,re1,im0,im1`, the log in logs/.

- logs/: one log per run, named r<run>_<what>.log; a run folder r<N> is never reused.
- states/: the RT states the logs were made from (.rts, hex f64), regridded and polished by `rtshoot regrid` and `newton`.
- scripts/: the shell lines that started the runs.
