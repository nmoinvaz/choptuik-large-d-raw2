# I1326-rpi5-checks3: the failing rows of data/check_commands.csv, sorted by cause and partly mended

Machine rpi5-ubuntu (aarch64). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1326.

- `r2/`: the table before the mends (`check_commands_after_rerun.csv`) and the reruns with their inputs in place.
- `r3/`: the table run after the mends, and `sort.py` with its output `sort.csv` and `sort.md`.
- `r4/`: the three failing self-checks, every mended command with its mutations (`verify.sh`, `verify.tsv`), and the closing checks
  (`final.sh`, `final.tsv`). `r4/void/` holds runs in broken environments; they are void.
- `stage/`: the exit code, seconds and last line of each rerun with inputs.
- `forecast.md`: the forecasts and their scores.
