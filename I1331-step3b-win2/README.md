# I1331-step3b-win2: each growing mode added alone to the data (#1331, step 3)

Machine desktop-pc (win2), 2026-12-26 and 27. https://github.com/nmoinvaz/choptuik-large-d/issues/1331.
Code: branch wip/i1331-step3b of choptuik-large-d (solver/matter/rt_shape.py, near_start.py).

- `s1/`: solution 1 at D = 20.043653. Its mode from rtshoot (`s1.bin`, from state I1328-modes-dh610/sol/d20_M32.rts),
  the shape `shape.npz`, and the passes `m_4096`, `m_8192`, `m10_4096` (ten times the amplitude). Their control runs are
  in I1331-control-win2.
- `s2/`: solution 2 at D = 12. Data (`init_N`, `initpw_N`), control runs (`in_N`, `ctrlpw_N`), shapes of the three modes
  (`shape_m1..3`, from 32 points in t `_M32`), the controls `shape_rate` and `shape_sign`, and the passes
  `m<k>_N`, `m<k>10_4096`, `rate_4096`, `sign_4096`. The state is I1326-ninth-mm5/newton/nodes/s2/s2_D12_M33_J200_a0.08;
  the vectors are I1328-modes-dh170/bey/r_d12e1..3_M48.bin on s2/s2_d12_M48.rts.
- `scripts/`: what was run, with their logs.
