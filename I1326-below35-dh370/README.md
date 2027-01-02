# I1326-below35-dh370: why no step below D 3.5 converged, and the solves of solutions 4 and 5 at D 3.45 and 3.4 (flow_period, G1 and G2)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `forecast.md`: forecasts in the order they were written, with the results.
- `sol/`: mapped starts, predicted starts and solved states (`s4_<D>_G1.txt`, `s5_<D>_G1.txt`, `*_G2.txt`).
- `logs/`: solve logs, `resid_all.txt` (first residual of every start), `done.txt` (solve exit lines), `diff_*.txt` (per-piece difference of a start from the solved state).
- `lanes.sh`, `solve.sh`, `walk4.sh`, `walk5.sh`: the scripts that ran them. `flow_period_new` is built from wip/i1326-below35.
