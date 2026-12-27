# I1336 forecast and acceptance bars

## Bars (written 2026-12-27 16:30 UTC, before any run)

1. Checks. Rust against C++ (double-double, float64 first steps): omega and the coefficients of every power agree
   to 1e-12 (the check scripts' measure). Rust double-double against Rust high precision: the same 1e-12.
   Every control (`product`, `elimination`, `equation`, `sum`, `nan`, `accept`, the blown-up state) exits non-zero
   in the Rust build for its own reason.
2. Stored solves. All four converge with exit 0. omega agrees with the stored or documented value to its quoted
   digits; solution 4 at D 12 gives 3.881116805639 to 1e-11.
3. Time and memory. Median wall of three Rust runs <= 1.05 x median of three C++ runs, alternating in one session,
   same threads. Largest peak RSS of the three <= 1.10 x the C++ one. The machine is shared, so CPU time is
   recorded beside wall time.
4. LU. Same winding number and the same determinants to the note's accuracy; controls fail.

## Forecasts

- 16:30, kernel bench: the Rust double-double convolution takes between 0.85 and 1.10 of the C++ one's time.

## checks, written 16:42 UTC
Rust against C++ and Rust dd against Rust od pass (exit 0); all seven controls exit 1. About 25 min.

## acceptance 2 and 3 (acc_all.sh), written 16:55 UTC, before the run
35 min in all. The three double-double solves pass: Rust wall 0.60 to 0.90 of C++, peak RSS <= 1.10 x, same step counts.
Solution 6 at D = inf (octo-double against the C++ fixed point) fails: Rust wall 4 to 5 x, peak RSS about 1.3 x.
Solution 4 at D 12 gives Delta 3.881116805639 to 1e-11.

## scores, 16:59 UTC
- kernel bench: missed low, the Rust convolution took about 0.67 of the C++ time.
- checks: right, 5 clean runs exit 0 and 7 controls exit 1; 17 min against 25.

## acceptance 4 (LU), written 2026-12-27 17:15 UTC, before any walk
Bars:
- solution 4, block (96,31), mode_walk_dd.py with multidouble's HessenbergCLu: counts 2 (right 1.2) and 9 (whole line), PASS, the two
  scalings within 1e-2 (the walk's own bar; stored 2.3e-10). Every ln det of both scalings within 1e-9 of the stored point (mod 2 pi i).
- solution 2, block (60,31): count 5 with the C++ kernel of 645e0ec79 and with the new one, every ln det of the two within 1e-9.
  Its stored count 5 is float64; there is no stored double-double determinant for it.
- controls on the third solution at (30,15): --claim=3 and --mutate=scale|coarse|fill|pivot each exit non-zero.
- the comparison script fails on one value shifted by 2e-9.
Forecast: all pass. Differences <= 1e-11. The (96,31) walks take 30 to 60 min together on 4 processes at this load.

## scores of acceptance 2 and 3, 17:25 UTC (acc_all.log, acc_summary.md)
Right: the three double-double solves pass time and memory, s6_inf fails both, s4_D12 gives Delta 3.881116805639 (|diff| < 1e-12).
Right: s6_inf wall 4.6x. Memory at s6_inf was 1.38x, forecast 1.3x. Whole run 9 min, forecast 35.

- 18:42 UTC forecast, refine.sh (--factor=dd at (60,31), both kernels): under 20 min, both exit 0, refined values equal within 1e-18.

## scores of acceptance 4, 18:46 UTC
Wrong on one control: --mutate=pivot passes the walk (exit 0), with the C++ kernel too; the other controls exit non-zero. Counts, determinants (<= 1.09e-11, forecast <= 1e-11: missed by 9%) and the shifted-value control as forecast. The (96,31) walks took 39 min, forecast 30 to 60.
## score of refine.sh
Right: both exit 0, about 4 min in all, the 7 refined values within 8.2e-23.
