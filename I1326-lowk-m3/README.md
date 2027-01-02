# I1326-lowk-m3: ln K of the D = infinity source near the center, read from held solves at fixed omega

Machine: macbook-air-m3. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `solves.csv`: one line per saved solve (omega, l, M harmonics, J powers, file).
- `held/`: those solves (`a`, `w`, `Y`; the row after power J is g). `l = ln(2 omega / artanh k)`.
- `low_k.py`: the reading program. It is `solver/inner_conv/low_k.py` of branch wip/i1326-lowk of the code repository and
  imports its neighbours there: build `ladder/`, then from `solver/inner_conv` run `low_k.py low FILE.npz ...`.
- `solves.tar.xz`: the first round's solves with their state files (`.txt`), logs and drivers, the reading at omega
  7.9626 (`wide/`) and a reproduction run (`repro/`).
- `forecast.md`: the forecasts with their scores.
- Two walks can reach the same omega, l and J with different states.  The second NPZ in `held/` carries its run folder
  (w10.00_g and so on) in its name; `solves.csv` lists both.
- `NEXT.md`: what still runs, how to restart it and how to read a result.  `auto.py`, `direct.py`, `after.sh`: the
  detached runners.  `readings.txt`: the readings they made.  `diag-j800.log`: a J = 800 solve that stalled with 5 words.
- The stored states it started from are in I1326-law-mm5 and I1326-law2-mm5 of choptuik-large-d-raw.

At omega 9.9960 and 11.4376 the reading keeps only powers with S/S0 <= 0.72, and one value needs S/S0 from 0.72 down to
0.59 or so.  S/S0 at the top power falls as J grows.  The solves with J = 332 and 445, J = 480 at omega 9.9960 and J = 600
at omega 11.4376 stop at S/S0 0.70 or higher: they hold the state and give no value of ln K.  Take the larger J.
