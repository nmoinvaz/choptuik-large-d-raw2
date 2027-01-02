# I1326-exmat-dh610: the matrix step for solution 2 at D = 4, 280 groups: group maps' bounds, S, Z1, the closing test

Machine: dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Code: `solver/rt/cone_matrix.py` of the branch
`wip/i1326-exmat` of choptuik-large-d (commit d5053c648 made these outputs).

What is here:

- `orbit.npz`: the certified orbit (`data/exist2_orbit.json`) as float64 windows (`cone_matrix.py orbit`); `logs/orbit.log`, `logs/check.log`.
- `groups_json/g000.json` to `g279.json`: each group's seconds, Taylor order, largest rounding bound (`maxD`), tail, estimate of the
  interpolation of B. `groups_npz_sha256.txt`: the SHA-256 of each group's matrices `g<c>.npz` (U, D; 19 MB each, 5.1 GB in all), which
  are not in this repository and stay on dh610 at `/home/nathan/Source/out-exmat/r1/groups`; regenerate with `logs/run_groups.sh`
  (about 40 CPU hours) and compare the hashes. The chain products (7.7 GB) and the per-column tables of the sweep (1.3 GB) are not kept either.
- `sw/`: `A.npy` (the approximate inverse of the bordered matrix), `S.json`, `exist2_matrix_S.csv`, `scheck.json`, `z1.json`, `close.json`.
- `interp/`: group 275's matrices with 8, 14 and 20 nodes of B in the time, and `logs/interp.json` (their differences against D).
- `logs/`: every log and control run (`*_dropgroup*`, `scheck_halved.log`, `close_ctl.log`, `interp_same.json` are the runs that must fail).

Commands: see the docstring of `cone_matrix.py` (orbit, check, group, chain, sweep, ssum, z1, mult, scheck, interp, close, cost).
All at `--nc 550 --G 280 --k1 400`, at most 10 processes, nice 10; python-flint 0.9.0, numpy 2.5.4, scipy 1.18.1.

## second_matrices/: the second run (new matrices, class eta_m), logs and small outputs

Folders r1 to r9 of the run, small files only (logs, JSON, scripts, CSV, small npy; no group or chain arrays, which are over 90 MB
together). r4/groups.sha256 holds the SHA-256 of the 280 group files of the new matrices (DN in double-double, cut 1e-30,
8 nodes); r6 holds the chains, the float64 sweep (`ssum_f.log`, `scheck_f.log`, `mult.log`) and the double-double sweep logs;
r9 holds the transport and integral-part measurements of `solver/rt/cone_transport.py` (`r9/repo/*.log` come from that script).
Code: branch `wip/i1326-exmat` of choptuik-large-d.

### second_matrices/r6 (2 January 2027)

z1.json: Z1 of the second run's groups (composed 7.19e-4, absolute values first 0.1259; 8763 s). S_float64.json and ssum_f.log: the float64 sweep's S. compare_modes_c253.csv: block 253 made in fast and in default mode, all six stored arrays bit for bit equal (sha256_timing_blocks.txt holds the hashes of the two block files). driver.sh, driver2.sh, driver3.sh and NEXT.md: the detached drivers of the double-double sweep, their log and what to read.
