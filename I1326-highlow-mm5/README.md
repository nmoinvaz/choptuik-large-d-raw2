# I1326-highlow-mm5: solution 15 below D 58 with the series solver, and the collocation solver's failure there (#1326)

Machine: macmini-m5-pro. 2026-12-29.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch `wip/i1326-highlow` (`solver/inner_conv/highlow_points.py`, `notes/LOW_D_MATH.md`, "Solutions 12 and 15").

- `walks/`: walk files of the series solver, `solution,D,Delta,M,J,a,decades,steps,seconds`. `walks_earlier/` holds the
  coordinator's earlier walks of solutions 15 and 20 on this machine, read only for the changes with M. `w15`, `w15j`, `w15p` and `w15q` are
  the coordinator's runs on this machine (J 1000, 1300, 1300, 1700, M 57); `walk15` and `check*` are this task's walk
  and second solves.
- `states/`: states of the walk and of the coordinator's points, gzipped text and npz.
- `run/`: the scripts of the walk and the second solves (`walk15.sh`, `checks15.sh`, `batch2.sh`, `batch3.sh`, `batch4.sh`, `batch5.sh`, `batch6.sh`, `low_dx.py`, `check.py`), and
  their logs. The series solver is `solver/inner_conv/ladder` of branch wip/i1336-rust-port's worktree at a646bff87.
- `lowd_solver/`: runs of `solver/inner_conv/log_chain.py` on solution 15 at D 53.9674 (`c15*`), the control on solution
  9 at D 22 (`z9.jsonl`), the cone exponents, and `cone_it.py`, which iterates the start's cone function alone:

      python3 cone_it.py 53.9674 57 2x30+36 1.6 0.817 n1 0.2 STATE.txt 45 [OUT.npz]
