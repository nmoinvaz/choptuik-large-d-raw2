# I1335-sph4-macm3: nonspherical modes of the second solution at D = 4
Machine: macm3 (macbook-air-m3, arm64 macOS; one thread per process, nice 10).
Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1335.
Code and notes are on the branch wip/i1335-sph4 of choptuik-large-d (notes/NONSPHERICAL_SECOND.md).

- `forecast.md`: the forecasts, written before the runs they name.
- `r1/`: sampled-background logs, rates logs and csvs (`s1_*` solution 1, the known case; `s2_*` solution 2), controls.
  The scripts `run_*.sh` hold the commands; each runs from solver/newmath with the venv python.
  `queue*.sh` and `jobs_*.txt` are the order the runs were made in.  `r1/spec*/` are the second discretization, `r1/wh*` the second
  sample of the test field, `r1/plant_*` the planted controls.  `r1/void/` and `s2_l6_B28_x16_it14` are runs not used: the latter was
  stopped after its first table, and `s2_l6_B28_long` replaces it. The sampled
  backgrounds (`*.npz`) are not kept: `run_bg.sh NAME NT NQ` remakes them.

Input state: at/s2_D4_M96.rts of the folder I1326-whole-d-dh170 of choptuik-large-d-raw, sampled with --nt=512 --Nq=800.
