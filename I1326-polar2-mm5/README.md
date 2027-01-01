# I1326-polar2-mm5: periods at D = 4 from polar slices, the Rust program (solutions 1 to 3)

Machine: Mac mini M5 Pro (macmini-m5-pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

The runs of `solver/newmath/polar_period` on branch wip/i1326-polar2 of the code repository, one log and one state per
run. From that folder:

    cargo build --release
    python3 runs.py --exe $PWD/target/release/polar_period --flow FLOW --work WORK --solution 1
    python3 runs.py ... --solution 1 --drift

and the same with 2 and 3. FLOW holds s1_4_G3.txt, s2_4_G3.txt and s3_4_G3.txt of raw2 I1326-flow-low-mm5. The
operator files (`*.ops`) are left out: `ops.py` writes them again.

| folder | what it holds |
|---|---|
| r1 | first runs of solution 1 |
| r2 | solution 1 runs, drift and confirm; solution 3 from the flow program's fields at M 320 |
| r3 | void: an aborted solution 3 run |
| r4 | solution 2 runs, drift and confirm |
| r5, r6 | solution 3 on coarse grids; residuals of the starts |
| r7 | the probe of the Newton step, and the drift of solution 3 |
| r8 | solution 3 from moved starts; memory footprints |
| r9 | equation checks; a void first round of controls, run with a tolerance no run reaches |
| r10 | controls |
| r11 | the drift mutation |
| r12 | solution 1 again with the last build, and the table checks |

The state at Δ = 11.3249790 that r7 and r8 start from is `../I1326-polar-mm5/r4/s3_M320.state`.
