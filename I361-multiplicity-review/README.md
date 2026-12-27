# I361-multiplicity-review: logs of the review of the multiplicity proof and of the two shifts in the data

Machine: a Fly sprite (x86-64 Linux, 8 cores, 8 GB).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `review_multiplicity*.log`: `solver/inner_conv/review_multiplicity.py` as it is, and with `--mutate=sign`, `noS`, `logterm`, `phi1` (each must exit 1).
- `shift_action_*.log`: `solver/inner_conv/shift_action.py` at D = 1000 and 2002 (`ok`), and with `--mutate=weight`, `lnp`, `bsign`, `one`, `nophase`, `dil` (each must exit 1).
- The other logs: `conv.py zero first 46 0.05 3,7,13,17` and `conv.py go inf17.npz 17:46:0.05:D`, which make the states in a few seconds (not stored).

Both programs and all ten controls gave the same exit codes on an arm64 Mac.
