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

## Task B: Big<N> for D = infinity (written 2026-12-28 01:39 UTC, before any code change)

N = 5 (320 bits).

- The C++ solve is fixed point with FL = 4 fraction words (cpp_fx writes 79 digits = 19 FL + 3): every number is held to
  2^-256, whatever its size.
- Big<N> is floating point: its error at a value x is |x| 2^(-64 N). To be no coarser than 2^-256 it needs
  64 N >= 256 + log2 |x|.
- The fields reach 8.4e3 < 2^14 (the log), and a part of the elimination reaches up to 2^60 before the parts are
  combined (TOP = 60; the C++ IL = 2 allows the same GROW = 60). So 64 N >= 316, N = 5.
- N = 4 would keep only 2^-196 at a part value near 2^60, 18 digits coarser than the C++.
- Zero cut: values below 2^-256, the fixed point's last bit. Output: 80 digits (C++ 79).

Forecast: Big<5> agrees with the C++ to the C++'s own error (omega within 1e-72). Its wall time is between +20% and +150%
of the C++ time (8.36 s on a loaded machine), so it likely misses the +25% bar.

01:42 UTC, checks108.sh (the ladder checks with 10.8.0, 4 threads): about 20 min; the 5 clean runs exit 0 with the
differences of the 10.7.0 run, the 7 controls exit 1.
01:57 score: 5 clean runs exit 0, 7 controls exit 1, differences as with 10.7.0; took 15 min.
02:03 UTC, check_ladder_dd.py --num=big on s3 D 16 (clean, product, elimination): under 5 min; clean exit 0, both controls exit 1.
Score (acc_big_summary.md, prof_summary.md): N = 5 agrees with C++ to 4.0e-69 and omega to 7.6e-74, and with octo-double to 1.0e-96. Wall +46.8%, inside the forecast +20% to +150%: the +25% bar is missed.
Score of the --num=big check (checks108/big*.log): clean exit 0, product and elimination exit 1, as forecast; took about 10 min, not under 5.

## Task C: Big<5> at large M (written 2026-12-28 02:18 UTC, before any run or code change)

What it should lose. Big<5> keeps 320 bits of each number, relative. If the parts of one elimination reach 2^p and
cancel to order 1, the sum keeps about 2^(p-320). On solution 6 at M 49, p = 62 (15 eliminations over 280 decades).
The C++ took 3 and then 8 integer words at M >= 29 (-DIL=3, -DIL=4), so a row there passed 2^104, up to about 2^168
or 2^232. Then Big<5> keeps 2^-216 (1e-65), 2^-152 (2e-46) or 2^-88 (3e-27). The octo-double holds about 420 bits,
so od against big measures big's loss.
Forecast: at M 57 od and big differ by less than 1e-45 on both states (p below 170): pass. A p above 187 would fail.
Time: 15 min for both states and the control.

States: the largest M stored at D = inf is 57 (solutions 9, 10, 11; raw s11_Dinf_M57_J250, the longest series of the
highest), and at finite D solution 9 at D 56, M 57, J 300.

## score of Task C (large M), 2026-12-28 02:32 UTC (largeM.log, largeM_mutate.log, largeM_other.log, held.log)
Right: od against big passes at M 57 on both states (coefficients 1.0e-96 and 0.0, bar 1e-40). Time about 8 min, forecast 15.
Not tested: the loss at large parts. The mean part at an elimination was 10^18.8 and 10^18.4 (p about 62), not p near 170.
The extra held solve on s11 gave no comparison: octo-double diverged (81 eliminations over 3189 decades, held.log).

## Task D: fixed point in Rust (written 2026-12-28 02:33 UTC, before any code)
Fixed<4,2> with the C++'s column sum. Basis: t5's fxbench, 160-term sums: C++ 9.14-9.57 ns, the same loop in Rust 9.09-9.55,
BigAcc<5> 12.55-12.6 ns a product. The C++ solves s6 at D = inf in 7.91 s, Big<5> in 11.61 s.
Forecast: Fixed solves it in 8.1 s (7.6 to 8.7), +2% of the C++ time (-4% to +10%), at this machine's load.
Its output equals the C++'s bit for bit once the operations are in the C++'s order.

Score (06:22 UTC): bytes equal, as forecast. On an empty machine (acc_fx.log) fixed takes 5.02 s: faster than the 7.6 to
8.7 s forecast, which was for a loaded machine, and +9.6% of the C++'s 4.58 s, inside -4% to +10% but over the +5% bar.
