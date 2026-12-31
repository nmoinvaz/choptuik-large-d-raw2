# I1326-quiet-mm5: D = 4 states of solutions 1 to 4 for the overlay of their reversals

Machine: macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `s1_D4_M48.rts`: copy of `I1328-modes-dh170/got/d4_M48.rts` of the first raw repository.
- `s2_start_D4.rts`: quadratic interpolation in D of solution 2 at D 3.93125, 3.98125 and 4.03125.
- `s2_D4_M64.rts`, `.log`: `rtshoot newton s2_start_D4.rts s2_D4_M64.rts --iter=10`.
- `s2_D4_M96.rts`, `.log`: `rtshoot regrid s2_D4_M64.rts START --M=96`, then `rtshoot newton START s2_D4_M96.rts --iter=10`.
- `s3_D4_M96.rts`, `s4_D4_M128.rts`: copies of the solution 3 and 4 states at D 4 made by earlier tasks.

The overlay reads these with `solver/newmath/quiet_interval.py overlay` of the code repository.

The same overlay on finer grids, for solutions 3 and 4:

- `s3_D4_M128.rts`, `.log`: `rtshoot regrid s3_D4_M96.rts START --M=128`, then `rtshoot newton START s3_D4_M128.rts --iter=10`.
- `s4_D4_M192.rts`, `.log`: `rtshoot regrid s4_D4_M128.rts START --M=192`, then `rtshoot newton START A --jac=f64 --iter=10`
  (`s4_D4_M192_first.log`), then `rtshoot newton A s4_D4_M192.rts --jac=f64 --iter=10`. |F| stops at 2.1e-20, above the
  1e-24 bar of rtshoot, so its log says NOT SOLVED.
- `fine_compare.log`: the largest change of each value of the overlay and the quiet interval against the coarser states.
