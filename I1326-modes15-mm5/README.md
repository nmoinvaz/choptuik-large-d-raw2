# I1326-modes15-mm5: growing rates of echoing solution 15 at infinite D

Machine: Mac mini M5 Pro (18 cores, 48 GB).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Written by `solver/inner_conv/mode_field.py`, started beside a forecast (`--start`): lists of rates at the blocks (140, 51) and (150, 55),
the second also from a second state (`state2/`), and winding counts right of the growth rate 2.3 from 48 and 96 pieces a side (`walk_*`).
The states are `n15_*.txt`, the commands `run15c.sh`, the logs `r15q_*.log`. The table is `solver/newmath/chain_high.csv`
(`chain_high.py table --s=15`).
