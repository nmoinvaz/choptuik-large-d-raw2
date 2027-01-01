# I1326-source-macm3: check logs for the inner problem at -S0, which has no series

Machine: macbook-air-m3
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The script is `solver/inner_conv/source_inner.py` of the code repository (branch `wip/i1326-source`, commits 9df7d6a4a to
c6bec22ef); the note is `notes/SOURCE_INNER.md`.  Its table is committed there, so nothing here is needed to read it.
Each round is `sh checks.sh`: the script's `--check`, plain and once with each `--mutate`, one log each, and
`exits.log`.

- `r1/`: void.  The plain check failed on the tail check, which read the tail where roundoff was too large (`VOID.txt`).
- `r2/`: the residual test did not fail under `odd`: it differenced the summed series.
- `r3/`: `quad` failed by an assertion and not by a named check (`final_quad.log`, `final_plain.log`: after the fix).
- `r4/`: the final script.  Plain exits 0 and each of the ten controls exits 1.  `write.log` of `r3/` is the run that
  wrote the table.
- `r5/`: after the script began to refuse unknown arguments and the figure to give S/S0 (commit 8d3d4f439).  Plain and
  `--check` exit 0, each of the ten controls exits 1, and the table is unchanged.

`forecast.md`: no run was longer than 10 minutes, and no size of the source is forecast.
