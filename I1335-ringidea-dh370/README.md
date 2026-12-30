# I1335-ringidea-dh370: does a black hole start to form when the first light ring appears (held-still scans, null-cone collapse runs, forecasts)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335 (its title is about non-spherical
perturbations of solution 1, not light rings). Branch `wip/i1335-ringidea` of choptuik-large-d, note `notes/RING_THRESHOLD.md`,
code `solver/newmath/ring_threshold.py`.

- `forecast.md`: the forecasts and their scores, written before the bisections.
- `held/`: `ring_threshold.py held` on the sampled backgrounds, with logs (`r2`, `r2s2`, `r9`; r9 is the final one) and the sampling logs.
- `collapse/`: `ring_threshold.py pstar|pring|angles|conv|pctl|rays|static` logs and tables, one folder per round. `r1` is void; files named `VOID` in them are runs with a wrong setting, kept as a record. The solver work directories are not kept. `r11` is D 3.4, `r12` the summary of the p* table.
- `crate/`: the diff of the private null_collapse build against the build of the branch (`private_patch.diff`, plus the two files it only adds in `new_files/`), the sha256 of the binaries, and the helper scripts `tune.py` and `schw_exact.py`. Not part of the repository.
