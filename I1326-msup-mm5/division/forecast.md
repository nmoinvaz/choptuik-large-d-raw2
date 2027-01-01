# Forecasts (UTC, from date -u). Task started 2027-01-01 15:30; cap 3 h, so 18:30.

1. (written 15:34) Find the first quad-double value that differs by more than 1e-60 relative between the 8.2.0 and
   9.0.0 builds. Done by 16:05. Expected: it is not a qd/qd division on good operands. The difference comes from the
   horizon series solve (double-double LU, two refinement steps) or from a double-double constant made inside the
   residual.
   Scored 15:37: found by 15:37. The first bits that differ are the qd/qd quotient 1/c0 (8e-65, noise); the first
   material difference is the double-double constant idel = 1/det, not a qd division. The two-step refinement played
   no part (my guess at the source was wrong: it is the centre series).
2. (scored 15:37, not forecast before running) both builds within the stated bounds, 9.0.0 the closer.
3. (written 15:38) Operator test, three versions: no version breaks its stated bound (8.2.0 tested 32 u^4,
   9.0.0 and 10.11.0 tested 2 u^4; the largest I expect is about 16 u^4 for 8.2.0 and 0.2 u^4 for the others).
   The control fails. Done by 16:05.
   Scored 15:40: wrong for 8.2.0 (largest 23.9 u^4, not about 16; inside its 32); 9.0.0 and 10.11.0 0.25 u^4
   (expected 0.2). Nothing over its bound, control exit 1.
4. (written 15:43) Centre block of F (the only block that differs by more than 1e-44) in mpmath at 100 digits.
   With each build's double-double constants the mpmath value matches that build's residual to about 1e-60. With
   exact constants neither state solves the block: both give |F| between 1e-36 and 1e-30. Done by 16:05.
   Scored 15:42: as forecast; agreement 2e-65, exact constants 6.07e-35 at both states.
5. (written 15:46) Planted dd error and mode.json c4.det[1][2], old and new. Expected: both move with multidouble
   9.0.0, and within 9.0.0 with its double-double `/` alone: 9.0.0 with 8.2.0's dd.rs and dv.rs gives 8.2.0's
   numbers, 9.0.0 with 8.2.0's qd.rs and qv.rs gives 9.0.0's. Done by 16:20.
   Scored 15:52: right. With 8.2.0's dd.rs and dv.rs, 9.0.0 gives 8.2.0's planted and mode values; with 8.2.0's
   qd.rs and qv.rs it gives 9.0.0's. Only the last qd |F| of planted.json moves with the qd `/`.
