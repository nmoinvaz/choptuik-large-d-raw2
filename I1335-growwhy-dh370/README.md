# I1335-growwhy-dh370: logs, forecasts, sampled backgrounds and run outputs of the D = 3.5 growth-cause tests

Machine: dh370-fedora (Fedora, x86-64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335.
Branch of the code: `wip/i1335-growwhy` of choptuik-large-d; the note is `notes/RING_WAVES_CAUSE.md`.

| folder | holds |
|---|---|
| `forecast.md` | every forecast F1 to F13, written before the run it names, and the scores of F8 to F10 |
| `in/` | the task text and the earlier inputs the runs started from |
| `bg/` | background states sampled with `light_rays.py sample` (npz, nq 240 and 400) |
| `res/` | outputs of `ring_waves_cause.py` (energy, profile, frozen, leak) before they were merged into the tracked tables |
| `scan/` | rates at D 3.425, 3.45, 3.475, l = 2 to 24 (`birth_<D>_<l>.csv` and logs); D 3.6, l 16 at dxi 0.0125 to 0.005 (`l16_dxi<dxi>.csv` and logs, F13) |
| `csv/` | ring tables of `light_rays.py rings` for the real and the echo-averaged background |
| `mut/` | control runs (each mutated run ends with an `exit` line) |
| `jobs/` | the command lines of every queue |
| `logs/` | logs of the runs and queues |

Decisive tables are the tracked `solver/newmath/ring_waves_cause_*.csv` of the branch. The first weighted-energy run
(`res/old/`) double-weighted the transport term and is kept as the record of that bug (F8).

`energy3/`: the 16 runs of `ring_waves_cause.py energy` behind the tables `ring_waves_cause_energy.csv` (e_D_l.csv) and
`ring_waves_cause_profile.csv` (p_D_l.csv) of the main repository, with the flux through the inner edge as its own column.
