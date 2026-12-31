# I1335-sph3-dh610: the nonspherical modes of solution 3 near four dimensions, continued on dh610-fedora

Machine: dh610-fedora (Fedora 45, 7 processes at one thread each, nice 10). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335 (task of the branch wip/i1335-sph3b).

- `dh170/`: the files dh170-fedora made before its kernel crashed (sampling logs, `sc_*.csv` of solution 3 at x_min 0.0016, forecast.md). Copied as they were.
- `r3/s/`: scalar rates of this machine (`sc_<background>[x<x_min>]_l<l>.csv` and `.log`); `r3/v/`: vector and test rates (`vec_`, `tes_`); `r3/ctl/`: the solution 1 controls; `r3/logs/`: `sw bg` checks of the backgrounds.
- `scripts/`: the shell scripts that ran them. `forecast.md`: forecasts and their scores.
- The backgrounds (`*_nq2400.npz`, 141 to 376 MB each) are not stored here; `bg_sha256.txt` lists their sha256. dh170 sampled them from the states `pol_4.1`, `f96_4.55`, `f96_5`, `f96_6` of solution 3.
