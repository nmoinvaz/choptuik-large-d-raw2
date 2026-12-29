# I1326-finite-dd-dh370: double-double spectra of solution 5 at D 35.5 to 49.8 and the controls

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Code: branch `wip/i1326-findd`
of choptuik-large-d, `solver/inner_conv/mode_finite_dd.py` and `finite_dd_meeting.py`.

- `lists/spec_<sol>_D<D>_J<J>_M<M>.json`: the roots of each block with the winding where it was run (`_w` is D 49.7935
  with its winding added). `spec_s5_D49.7935_J100_M33.json` is the block that fails the known modes (0.39, 0.74).
- `logs/`: `build_*` (series and block), `spec_*` (Arnoldi, Newton, known-mode distances), `wind_*` (winding), `cmp_*`
  (the comparisons with float64 rates; `cmp_s4_38_term.log` is the control with a term left out and must fail).
- `run_s5*.sh`: the queue scripts (paths of that machine). `forecast.md`: forecasts written before the runs, with scores.

Commands, from `solver/inner_conv/` with a venv holding multidouble, python-flint 0.9.0, numpy and scipy:

```
python mode_finite_dd.py build STATE --J=160 --M=25 --out=BLOCK --procs=5
python mode_finite_dd.py spectrum BLOCK --list=PREVIOUS.json --procs=5 --out=spec.json
python mode_finite_dd.py winding BLOCK --spec=spec.json --walk=0.5,0.25 --procs=5
python mode_finite_dd.py compare spec.json --ref=2.290089+0j,... 
python mode_finite_dd.py csv spec*.json --out=data/mode_finite_dd.csv
python finite_dd_meeting.py table data/mode_finite_dd.csv; python finite_dd_meeting.py fit data/mode_finite_dd.csv
```

The blocks (T files, 0.7 to 1.4 GB each) are not stored; the states are in `I1326-ninth-mm5/` and `I1326-chaind-dh370`.

`review/`: the checks and controls run again on 29 December 2026. Home folders in the logs are written as ~.
