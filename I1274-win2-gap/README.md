# I1274-win2-gap: critical exponents of solution 1 between D 74 and 215 from the stored form-S states

- Machine: desktop-pc (Windows, 20 cores), 27 December 2026.
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1274
- Code: hp/form_s_gamma.py with hp's kernel built from af88a16f6 (the build of I1323-win2), quad-double, 4 threads a run.
- States: `I1177-win2/below216_records/D<D>.0/record/` and, for D 170, `below216_m64/`, of the first raw-data repository; the file names are in `files.txt`. D 169 is `below216_records/D169.0/record/release_ls_h25_D169.0000.npz`.
- Command, one a D: `form_s_gamma.py run g_X.jsonl STATE.npz --threads=4 --kfreeze=23 --start=S --zero=1`, with S from `starts.txt`.
- `starts.txt`: where the search for lam = 1/gamma began, written before the runs: D, a polynomial in 1/(D - 2) through seven values at D 36 to 61 and eight at D 250 to 896,
  and its difference from a second such polynomial. `starts.py` makes it. The readings are 0.5 to 53 times that difference away, since it leaves out the error of the
  seven double-double values.
- `g_A.jsonl`, `g_B.jsonl`: the readings, harmonics above 23 frozen. `g_kf.jsonl`: other cutoffs at D 74 (19, 27, 31) and D 146 (19, 27).
- D 170's reading (state at M 64) is noisy: zero_off 1.8e-11 against 1e-18 or less for the others, 18 determinants against 9 to 13. It is 3.4e-16 off the curve through
  its neighbors, so hp/export_gamma_form_s.py leaves it out.
- `g_C.jsonl`: D 169 (state at M 48), a test of that. `forecast_169.txt` is its value from the 12, 14, 16 and 18 nearest readings without D 170, `rc_169.txt` the
  forecast and its time, written before the run. The reading is 4.5e-23 away.
- `*.log`, `rc.txt`: the runs' output and exit codes.
- `g_kf170.jsonl`, `g_kf170.log`, `rc_kf170.txt`: D 170 again with the harmonics above 19 and above 15 frozen. The readings are 1.4e-19 and 4.0e-20 from the value of the
  neighbors, 2.0169336786918535949647, written down before the runs; with 23 it was 3.4e-16. So the noise sat in harmonics 21 and 23 of the state at M 64.
