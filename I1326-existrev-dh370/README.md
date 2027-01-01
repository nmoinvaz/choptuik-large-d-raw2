# I1326-existrev-dh370: logs, orbit dump and results of the independent review of the second-solution existence note (#1326)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Task: independent review of
`notes/SECOND_EXISTENCE_D4.md` (branch wip/i1326-exist2, tip 58e9fcc23). Code: branch wip/i1326-existrev, programs
`solver/rt/exrev_*.py`, review `notes/SECOND_EXISTENCE_D4_review.md`. Started 2027-01-01 06:49 UTC.

- `r1/windows.json`, `r1/w1.json`: polynomial rows of windows from `exrev_dump.py` (through the note's `cd.walk`).
- `r1/def*.log`, `r1/mut1.log`: `exrev_defect.py` (claim A) and its controls.
- `r1/tail*.log`, `r1/tail*.json`, `r1/mut*.log`: `exrev_tail.py` (claim B) and its controls. The logs named `tail2`, `tail3`, `tail4` ran
  with earlier gates or steps and are kept as run; `tail5_*` and `mut5.log` are the final controls.
- `r1/fin_*.log`: final runs of `exrev_eqs.py`, `exrev_flow.py`, `exrev_eta.py` with their controls.
- `r1/lem_amp.log`: `exrev_lemma1.py --mutate=amp`.
- `forecast.md`: the forecast written before the long runs.
