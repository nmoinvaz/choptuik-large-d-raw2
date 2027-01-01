# I1326-u2rev-dh370: logs and tables of the independent review of b = 1.5356e4 of the chain u2

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Code: branch wip/i1326-u2rev of the code repository,
`solver/rt/u2_review.py`, note `notes/SECOND_EXISTENCE_U2_review.md`. Inputs: the raw2 folders `I1326-exist2-*` (profiles, orbit) and `I1326-exb-dh370`.

- `r1/`: first round, run before the last edits of the code (partition index rule, process pool). Superseded by r2; the numbers agree.
- `r2/`: the round of the note. `u2_review_all.csv` is the table of 560 parts x 15 links (part, link, exact_upper, recorded,
  recorded_over_exact_minus_1); `exit_codes.txt` lists each command's exit code; `sens_F.log` are the tracked-error runs at factor F.
- `forecast.md`: forecasts and scores.

Commands (from solver/rt, venv-exb python): `u2_review.py balls --exist2 DIR --exb DIR --parts all --procs 3 --csv u2_review_all.csv`,
`u2_review.py round ...`, `u2_review.py derive`, `u2_review.py dn ORBIT.npz`, `u2_review.py sens --factor F`, `exb_round.py`.
