# I1326-chaind-dh370: spectra of the growing modes of solutions 2 to 4 at finite D, logs and forecasts of the chaind task

Machine: dh370-fedora (x86-64 Linux, float64, one thread per process), 2026-12-29 00:11 to 05:11 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch `wip/i1326-chaind` of choptuik-large-d (`solver/inner_conv/mode_finite.py`, `solver/newmath/chain_finite.py`, note `notes/CHAIN_FINITE_D.md`).

- `sol3/`, `sol4/`: one JSON per `mode_finite.py spectrum` run on stored states (80 digits, J 170 to 200; they are in the
  raw folder `I1326-ninth-mm5` of this repository's family, not copied here). Block A is J 100, M 33; B is J 120, M 29;
  C is the extra block named in the file (sol3 D 24.4812: J 140 M 25; sol4 D 34.116: J 80 M 41); J110M33 and J100M37 are two more blocks of sol4 at D 34.116 and 30.5369, made on a Mac mini M5 Pro at 04:31 to 04:43 UTC. Names `sN_D<D>_<block>_M<M>_J<J>_s<s>.json`.
  `sol4/` also holds D 30.5369 (made on mm5).
- `sol2/`: solution 2 at D 35.4278, 28.5071, 23.8003, 20.4744, 18.058, made on dh170 with the same program and commit, copied from there.
- `invalid_period/`: spectra of continued J 60 states whose period is off the table (D 28, 40, 44 of solution 3). Not used.
- `states2/`, `states3/`, `states3p/`, `states4/`: the continued 60-harmonic states of the abandoned continuation (inaccurate; kept as a record).
- `logs/`: lane scripts (`lane*.sh`, `chain3.sh`, `j80.sh`, `probe.sh`, `rsswatch.sh`, `stop6.sh`), their logs, the per-block logs `s{k}_D{D}_{A,B,C}.log`, `rss.log`.
- `probe/`, `tools/`: the first memory probes and `pad_state.py`.
- `forecast.md`: every forecast with its time, and the scores.
