# I1335-sph2-dh170: raw output of the nonspherical modes on solution 2 (D 3.93 to 5.93)

Machine dh170-fedora (x86-64 Linux, one thread per process, nice 10). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1335.
Code and notes are on the branch wip/i1335-sph2 of choptuik-large-d (solver/newmath/nonspherical_second.py,
notes/NONSPHERICAL_SECOND.md). Input states: folder I1335-waves2-surface of this repository.

- `forecast.md`: the forecasts, written before the runs they name.
- `r2/`: this round. Folders: `bg*` sampled backgrounds (`sample`) and their `bgcheck.log`; `s2*`, `s5*`, `s39` scalar rates
  (`sw rates`, logs and csvs); `s_D*`, `t1` vector and test rates (`vector_waves.py rates`); `pl`, `final` controls and planted
  checks; `echo` echo checks; `ctl_s` sampler controls. `r1` is void (exploratory) and is not here.
- The scripts `run_*.sh` in `r2/` hold the commands; each runs from solver/newmath with the venv python.

Commands (from solver/newmath, R = the folder r2 here):

    nonspherical_second.py sample STATE.rts --out=DIR --nt=512 --Nq=400        (Nq 800 for D 3.93)
    nonspherical_second.py sw bg DIR/NAME_nq400.npz                              (exit 0 below the bar 1e-5)
    nonspherical_second.py sw rates DIR/NAME_nq400.npz L --refine=0 --B=14 --xmin=X --dxi=0.02 --cfl=0.8 --checks=0|1 --csv=OUT.csv
    nonspherical_second.py sw plant DIR/NAME_nq400.npz 2 [--eps=0]
    nonspherical_second.py score RATES.csv --table=scalar_waves_rates.csv --D=3.5 --l=2
    nonspherical_second.py road STATE.rts --l=2 --guess=0.4427,1.178 --expect=0.442718,1.177796 --npz=NPZ [--mutate=shift|coupling]
    bash make_tables.sh                                                           (the three tables, from the docstring's commands)
