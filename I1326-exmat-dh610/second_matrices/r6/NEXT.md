# Next steps of the second-run matrix step (dh610, folder r6)

STATUS: 1 waiting for the dd sweep
STATUS3: waiting for the fast sweep to end

Detached drivers (started 2027-01-02 ~04:00 UTC with setsid; nothing needs a session):
- `driver.sh`: dd sweep to its end (restarted with 14 procs at 03:49 UTC; restartable per block, `sw_dd/sNNN.npz`), then ssum (dd S, margin,
  default-mode margin, noise table), kappa on 13 groups from the group files, extra, the closing numbers. Each step only if the one
  before passed; STATUS above and `driver.log` say where it stands. Restart after a stop: `nohup setsid ./driver.sh > driver.out 2>&1 &`
  (it resumes the sweep by itself).
- `driver2.sh`: after Z1, addition 2 (S twice, 14 and 8 nodes, float64; `addition2.log`, `sw_A/S.json`, `sw_B/S.json`).
- Z1 runs as `cone_matrix.py z1` (4 threads, log `z1.log`, output `z1/z1.json`, started 03:49 UTC).

Read, in this order:
1. `driver.log` (one line per step), `NEXT.md` STATUS.
2. `ssum_dd.log` (last line: S_float, margin, S_plus_margin, S_rows, default-mode columns, worst block) and `ssum_dd_halved.log` (control).
3. `kappa_new.log` with `tail_new.log` (kappa on the new groups; the matrices are read from r4/groups).
4. `z1/z1.json` (parts of Z1), `extra.log`, `close_dd.log` (closing numbers, with b = 1.5356e4 given in `tlog_b.log`, not enclosed).
5. `addition2.log`.
Float64 S of today (estimates): S_float 5.1696e5 at block 253, S_rows 2.0633e5; `sw_f/S.json`, `ssum_f.log`.
Not built: extra in default mode (<= 127 columns at a time), the coupling column block, an enclosure of U_T and of W_a.

## The two dd sweeps (driver3.sh, added 2027-01-02 07:30 UTC)

`driver3.sh` waits for driver.sh to start its step 2 (= the fast sweep has 280 blocks), then runs the same 280 blocks in default mode
(`cone_matrix_dd.py sweep --mode default`, 12 procs at nice 19, 24 blocks per call) into `sw_dd_def/`. After each call it compares
the blocks present in both folders (`compare_dd_modes.py sw_dd sw_dd_def`, the largest relative difference of each stored array;
tolerance 1e-15, 4.5 ulp). A difference above it is the alarm: the script stops and STATUS3 says so; the sweep is not restarted and
nothing is overwritten. At the end it runs the dd `ssum` of the default sweep (`ssum_dd_def.log`, `sw_dd_def/S.json`).
Block c = 253 was run in both modes alone first: all six arrays bit for bit equal (`compare_modes_c253.csv`); times 1218 s (default)
and 1737 s (fast).

Which one the final bound uses: the default-mode sweep, `sw_dd_def/S.json`, with its default-mode margin (`G_DEFAULT`: |computed -
exact| <= 2^-106 |sum| + 2^-143 sum|x y| per entry, multidouble 10.12.0, its constant proved). The fast sweep's margin (128 2^-106 of
sum|x y| per entry, which the proved 88 2^-106 of `fastDot_53` covers, in a branch not released yet) is the fallback, and its S
is the one the driver.sh closing numbers use. If the two sweeps agree (they must, within the tolerance), quote the default one's
margin, say which sweep it is, and keep the fast one as the cross-check (same code, a different rounding mode, so not independent
in anything else).

Read both: `driver.log`; `ssum_dd.log` (fast) and `ssum_dd_def.log` (default): S_float, the margin, S_plus_margin, worst block;
`compare_modes.log`/`.csv` (per block).
Stop: `process-arriba kill --full --mine "driver3.sh"` then `process-arriba kill --full --mine "cone_matrix_dd.py sweep"` (every block
is a finished file; a restart resumes). Windows: kill the process tree.
