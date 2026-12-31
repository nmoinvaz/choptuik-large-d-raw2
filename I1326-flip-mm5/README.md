# I1326-flip-mm5: logs of the test of the closed formula for the reversal of the echoing solutions

Machine: macmini-m5-pro

https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The code, the table and the figure are in the code repository: `solver/newmath/reversal.py`, `.csv`, `.svg` and
`notes/REVERSAL_FORMULA.md`. The states read are those of choptuik-large-d-raw at c88f06e8e and choptuik-large-d-raw2
at beb7ba3e.

| File | What it is |
|---|---|
| `forecast.md` | each forecast, written before its run, and its score |
| `fresh_run.sh`, `fresh_run.log` | every command of the note in a fresh copy of the code at b8da9075f, with exit codes; its table and figure equal the committed ones byte for byte |
| `regen_head.sh`, `regen_head.log`, `dirs.head.txt` | the run that wrote the table, and the state folders it read |
| `faults.sh`, `faults.log`, `faults/` | every planted fault on the final table, with its exit code; `collapse --mutate=planted` and `center --mutate=planted` must exit 0, the others 1 |
