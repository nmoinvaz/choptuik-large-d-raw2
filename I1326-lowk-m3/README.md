# I1326-lowk-m3: ln K of the D = infinity source near the center, read from held solves at fixed omega

Machine: macbook-air-m3. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `solves.csv`: one line per saved solve (omega, l, M harmonics, J powers, file).
- `held/`: those solves (`a`, `w`, `Y`; the row after power J is g). `l = ln(2 omega / artanh k)`.
- `low_k.py`: the reading program. It is `solver/inner_conv/low_k.py` of branch wip/i1326-lowk of the code repository and
  imports its neighbours there: build `ladder/`, then from `solver/inner_conv` run `low_k.py low FILE.npz ...`.
- `solves.tar.xz`: the first round's solves with their state files (`.txt`), logs and drivers, the reading at omega
  7.9626 (`wide/`) and a reproduction run (`repro/`).
- `forecast.md`: the forecasts with their scores.
- The stored states it started from are in I1326-law-mm5 and I1326-law2-mm5 of choptuik-large-d-raw.

At omega 9.9960 and 11.4376 the solves with J = 332 and 445 only carry the amplitude to the shape. Their powers do not
reach the range the tail formula covers, so read the ones with J = 480 and more.
