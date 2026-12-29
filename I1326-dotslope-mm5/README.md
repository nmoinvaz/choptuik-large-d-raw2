# I1326-dotslope-mm5: logs of the growth rates' first slopes from D = infinity

Machine: macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Logs, forecasts and control outputs of `solver/newmath/dot_slope.py` (branch `wip/i1326-dotslope`). The inputs are the
D = infinity states of `I1326-slopeproof-sprite/states/`. The CSVs the runs write are in the code repository, in
`solver/newmath/dot_slope*.csv`.

From the code repository's root, with `STATES` that folder, `FIN` the stored states at finite D (not in this
repository: they were made by earlier runs on the same machine) and `SOL6` the folder of solution 6's solves:

    python3 solver/newmath/dot_slope.py table STATES --csv=solver/newmath/dot_slope.csv
    python3 solver/newmath/dot_slope.py second STATES --csv=solver/newmath/dot_slope_second.csv
    python3 solver/newmath/dot_slope.py cone STATES --csv=solver/newmath/dot_slope_cone.csv
    python3 solver/newmath/dot_slope.py compare --sol6=SOL6 --csv=solver/newmath/dot_slope_compare.csv
    python3 solver/newmath/dot_slope.py check STATES/n2.txt --states=FIN
    python3 solver/newmath/dot_slope.py compare --order=2 --sol6=SOL6 --csv=solver/newmath/dot_slope_compare2.csv
    python3 solver/newmath/dot_slope.py meet FIN --csv=solver/newmath/dot_slope_meet.csv

`second` was run one solution per process (`--solutions=K`, files `second_K.csv` and `second_K.log`) to stay under 8 GB;
its CSV is those seven joined. `second.log`, `table_blocks1.log` and `compare_blocks1.log` are earlier runs (a pencil
scale of 0.6, smaller blocks) that the CSVs do not use. `noise.py` fits solution 5's solves with a1 held at the derived
value (output `noise.log`), and `guard.log` is the control that the table refuses solution 6 at `--s=0.6`.

`review/`: the checks and controls run again on 29 December 2026, and the slopes of solution 8 (`slopes_8.log`). Home folders in the logs are written as ~.
`review/slopes_8c.log`: solution 8 from `review/states_inf/n8.txt` (41 harmonics, 90 powers). `review/solves/`: the `mode_finite.py` spectra of solutions 7 to 9 behind `solver/newmath/dot_slope_blind_solves.csv`.
