# I1326-loopcheck-dh170: logs of hp/loop_check.py with the case f64hcut

Machine: dh170-fedora (x86-64 Linux, AVX2), 29 Dec 2026, other jobs running (load about 13 on 8 cores).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-loopchk of the code repository (hp/loop_check.py), on main 042699e3c; multidouble 10.11.0,
multisolver 0.12.0, multishoot 15.0.0.

- `build.sh`, `build.log`: the low-memory native release build of hp (exit 0).
- `split_1.log` to `split_6.log`: the 17 cases in six processes, `python loop_check.py --threads=1 --cases=<list>`:
  1 far,f64gfar; 2 stall,calls; 3 refuse,f64,f64h; 4 f64retry,dd4,delta; 5 retry,dd4retry,f64g,f64gblock;
  6 f64floor,f64hcut,f64hg. Run from `hp/`. Exit 0 in each; no DIFFERS.
- `mut_ulp.log`, `mut_armijo.log`: `--cases=f64hcut --mutate=ulp|armijo`; `mut_jvp.log`: `--cases=f64g --mutate=jvp`.
  Each ends with `EXIT 1`.
- `partial_f64.log`: `--cases=f64,f64h`, prints the paths reached and not reached.
- `run_all_stopped.log`: the first run of all cases at `--threads=6`, stopped after its first case.
- `forecast.md`: forecasts and scores.
