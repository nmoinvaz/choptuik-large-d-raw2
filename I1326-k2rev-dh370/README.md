# I1326-k2rev-dh370: logs and tables of the independent review of K2 in the closing test of the existence proof for solution 2

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Code: branch wip/i1326-k2rev of the code repository,
`solver/rt/k2_review.py`, note `notes/SECOND_EXISTENCE_K2_review.md`. Inputs: the raw2 folders `I1326-exist2-*` (profiles, orbit) and `I1326-exb-dh370`.

- `forecast.md`: the forecast, written before any run (2027-01-01 18:17 UTC).
- `hand_before_reading_7.md`: the hand derivation of D2F.
- `r4/`: the round of every command at the final code, plain and with each mutation; the last line of each log is `exit N`.
  `r4.sh` is the script that ran it; `DONE` marks the end. The `.npy` files are the profile caches that `tube` reads.
  Plain runs exit 0 (toy, tube, factors, lout, lcarry); every run with `--mutate=` exits 1.
- `r1/` to `r3/` of the working folder were earlier rounds at earlier code and are not kept.
