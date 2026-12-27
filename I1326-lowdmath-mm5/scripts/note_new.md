# A cheaper method for solutions 4 to 11 at low D (#1326)

*Numerical evidence* throughout. Tools in `solver/inner_conv/`: `log_colloc.py`, one dense matrix, and the tables;
`log_chain.py`, the radius in pieces; `log_inputs.py`, the tests of `--exact`. In `hp/data/`: solved rows
[`points_log_s4.csv`](../hp/data/points_log_s4.csv), [`points_log_s6_s11.csv`](../hp/data/points_log_s6_s11.csv); every
solve quoted `log_colloc_solves.csv`, `log_chain_solves.csv`.

## Verdict

**1. Collocation in ln(1 + U/u0) replaces the power series in u at low D.** The series needs powers in proportion to the distance to the light cone, which explodes toward D 3. A logarithmic radius pays its logarithm.

| solution, D | series, s | this method, s (one solve) | change | period here | minus the series |
|---|---|---|---|---|---|
| 4, 8 | 5734 | 57 | -99.0% | 5.843296296477 | -1.7e-10 |

| 6, 11 | 10405 | 288 | -97.2% | 5.316800078353 (M 81) | +3.6e-10 |

- **2. The radius in pieces removes the memory wall.** One dense matrix needs memory like N^2, 31 GB near D 5.5 for solution 4.
In pieces it goes like N: solution 4 at D 5.18 took 10 GB.
- **3. The residual in quad-double (`--fine`) carries solutions 4 and 5.** Without it solution 5 stalled near 1e-8.
- **4. The weak directions at the light cone in quad-double (`--exact`) open solutions 6 to 11.** @LOWLINE@
- **5. These rows agree with the series** wherever main's table has one (`against`: @AGAINST@).

## Recipe: a solution from its stored series states

**Set up** (Python 3.14, Rust for the last package, access to GitHub):

    git clone --depth 1 -b wip/i1326-lowd-math git@github.com:nmoinvaz/choptuik-large-d.git lowd && uv venv --python 3.14 venv
    uv pip install --python venv numpy==2.5.4 scipy==1.18.1 mpmath==1.3.0 -r lowd/requirements-dd.txt
    export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; mkdir -p st
    export PYTHONPATH=~/Source/md-107a-site        # multidouble with qd_matmul; without it --exact works, about ten times slower
    CHAIN="venv/bin/python lowd/solver/inner_conv/log_chain.py"; TEST="venv/bin/python lowd/solver/inner_conv/log_inputs.py"

**1. Convert and solve, one D at a time,** for the lowest four to six D with a series state. Solution 7:

    gunzip -c RAW/I1326-1326s78/ser7/low/states_txt/M73_J1500_a0.06_D14.75.txt.gz > st/s7_D14.75.txt
    $CHAIN solve st/s7_D14.75.txt 14.75 73:3x32+64:1.3:auto --exact --it=20 --out=st/x7

`73:3x32+64:1.3:auto` is M : pieces : uend : u0 (`auto`: from the light cone of the start). M is the series state's own M, never lower. The state goes to
`st/x7_D14.75_M73_N3x32+64_1.3_*_n1.npz`. Solution 10 needs a longer piece at the cone: `105:2x50+78:1.6:0.121:n1:0.2`, uend 1.6 and the last cut at 0.2.

**2. Walk down.** `st/x7.jsonl` holds the solved states of D 14.75, 15, 16, 17, 18 and 19 (10 min, 6.2 GB):

    $CHAIN walk st/x7 14.25 st/x7.jsonl --exact --harm=15 --cone=64

**3. Test the end** from solution 8 up at every row, for 4 to 7 at the lowest D. It moves the start by 1e-5:

    $TEST back st/x8_D19_M81_N3x40+68_1.3_0.124_n1.npz --off=1e-5 --points=st/x8_points.jsonl

**Solved is** exit code 0 and one `POINT {...}` line for each D, also in `OUT_points.jsonl`, with `M_step` and `N_step` below
1e-6 (the step in points twice where no series value exists), `returns` below 1e-3 where asked, a start or a return at least
1e-5 off, and only positive numbers in `leave`. `log_colloc.py rows` makes the table; `missing` names what a row lacks. **Walk only from a solve whose step in M is below 1e-6**: 6 at D 10 was 2.9e-3 off. 

**`--exact` or `--fine`.** `--exact` from solution 6 up, `--fine` for 4 and 5. `$CHAIN exponent D:M:STATE` prints the exponent p of the weak direction: `--fine` works to p 15.8 and stops from 20.3.

**Lowest series states** (raw repository, 10 and 11 in raw2): 6 at D 10, `I1326-six-macm3/states`; 7 at D 14.75,
`I1326-1326s78/ser7/low/states_txt`; 8 and 9 at D 19, `I1326-s89low-surface/walk8/states`, `walk9`; 10 at D 21 and 11 at D 24,
`I1326-s1011low-mm5/walk10/states`, `walk11`. There p is 15.1 to 34.9.

- **D list:** D - 3 goes down by a factor of 0.95 a point, 0.92 for solution 4 (0.91 failed at D 5.5).
- **`--harm`** is the harmonics a period: 12 for solutions 4 and 5, 14 for 6, 15 for 7, 23 for 8. 
- **`--fill`** scales the number of points: 1 for solution 4, 1.2 for 5, 1.4 for 6. From 7 up `--cone=64`.
- **Memory:** GB = 3.2e-8 (M + 1)^2 [29.5 a + c (c + 1)] for the factors, a points inside and c at the cone; the peak is 1.6 to 2.8 times that. Stop the
  walk before the machine's memory. A walk starts at the largest M of its nearest states: give it npz files instead of the jsonl to hold M.
- **A large first step.** Up to 1.7e-2 every start came back, from 0.02 to 0.12 one of three: halve the step in D.
@COST@

## Method

The equations are those of `conv_v.py`. Four things differ.
1. **Radius.** U is the squared radius, scaled so that the light cone is at U = 1 at every angle. The unknowns sit at the Chebyshev points of
   s = ln(1 + U/u0) up to uend, a little past the cone, where no condition is set.
2. **The map past the cone** (shape `n1`) makes the slower characteristics leave at the same rate at every angle.
3. **Float64 factors.** The matrix has about 50 singular values below 1e-6. A random shift of rank 2K + 30, K = (M + 1)/2, is factored in float64 and
   removed by a small system; sweeps over the full residual repair the rest.
4. **Starts** are extrapolated from solved states in ln(D - 3), 7 to 10 times closer than in 1/(D - 2) on solution 3.

**In pieces:** pieces inside, of equal length in s, and one that holds the light cone, from U = `cut` to uend. Outward cross Y, Z, F (E's own first-order equation) and ln c; inward only the characteristic that travels inward. ln h
and w are M + 3 columns seen by every piece. At a cut the characteristic from the cone takes its derivatives from the outer
piece alone, the other from the inner piece alone; mixing them failed. A piece whose 1/condition is below 1e-12 gets a random
shift of its own, the piece at the cone always.

## Rounding at the light cone

Past the cone the equations have irregular solutions |U - 1|^p, with the real part of p equal to (D/2 - 2 + g)/(1 - g) and g the mean over the cone of
gamma u E (formula from the run on solution 6). The tangent's weakest singular value falls like (length of the piece / points)^p Gamma(p + 1): 1e-29 for solution 6 at D 12, 8e-47 for 10 at D 21 with 3x44+68. An inconsistent error of 1e-32 then moves the solution by 1e14.

**What must be exact** is what has to fit together from point to point. An error of 2^-113 in one entry moves the period of
solution 6 at D 12, to first order (`$TEST plant`), by -8.6e-6 for U d/dU at the cone (full solve: -8.2e-6), -4.3e-7 for the
bend's profile, -9.8e-8 for one point's u and +2.4e-9 for the integral, but by 1e-32 or less for D, u0, uend, the cut, the
bend, the mix at a cut and the projection on harmonics. So the points, U d/dU, the integral and the bend's profile are formed
in quad-double. `$TEST tables` makes both grids in the order of a solve and compares every array of the quad-double one with
the same made with 110 digits: largest relative error 6.7e-76. Its bound is that error over the weakest singular value, below 1e-12: 6.7e-30 for 1e-46. 

**Tables of 50 digits spoiled solutions 9 to 11 until ce22f9321.** The Chebyshev tables were cached by their number of points. The double-double grid made them first, with 50 digits, and the quad-double grid took those: 2.7e-50 off, over a
weakest value near 1e-46. The step in points showed it; new factors, known vectors and the old check, whose reference took the same tables, did not. `--mutate=cache` is that fault. In `log_chain_solves.csv` solves before
2026-12-27 06:21 UTC have it. One step with 80 digits from the stored states moves 8 at D 17.6 by +4.2e-11 (`table_step`), 8
at D 18.3 and 19, 7 at D 12.7 and 12.2 and 6 at D 9.4 by less than 1e-14. Solved again:

@FIXED@

Then 94 and 104 points at the cone move 11 by -4.1e-10 and +4.7e-11, M 113 by +1.7e-10: 3.279531670131, -1.3e-8 from the
series, whose own step in M is 4.1e-7. It lacks more points inside and a return test, so it has no `error`.

**The solver can be blind.** At solution 10's start (raw2 `I1326-lowdmath-mm5/st/w10_qd.npz`, M 89) a known vector came back 1.9e12 times itself off, while the sweeps' own test said 7e-5: the small system's columns were right to 1e-27 only. In quad-double (e297dc4f2) it comes back within 2e-16. Control: `$TEST solver START --mutate=double`.

**Where Newton stops.** With `--exact` at 1e3 times the rounding of the residual's own sums (`floor`, about 1e-58), or when the
next step with the same factors is not ten times smaller. `residual` over `floor` bounds nothing. A last step does only where the solver gives known vectors back.

**Errors that no residual shows.** (1) Points: with 40 at the cone solution 8 at D 19 is 6.1e-5 off at a last step of 5e-16.
(2) M: solution 6 at D 12, M 65 had 1.5e-8 from its step in points; its step to M 73 is -3.05e-8. (3) The map
past the cone: gam times 1.01 is `map_step`, @MAPS@.

**The ratio at the cone is a warning, not an error estimate.** `tail_ratio` is `cone_tail`, the last Chebyshev coefficients of
the cone's piece, over `weakest`, the smallest singular value of the small system (`$TEST tails STATE`). It does not order the
errors: it is 44 for 11 at D 25 (steps below 5e-10) and 1e-9 for 8 at D 18.3 (2.2e-8).


## Solved points

`error` is the largest of three times the step in M into the row, the step in points and, where measured, `map_step` and
`table_step`, the rule of an independent review of `--exact` (branch `wip/i1326-chainrev`). **Not a bound**.

@TABLE@

Solution 3 agrees with the RT solver to 4e-11 at D 12 and 3.6e-9 at D 5.4. The stored solution 4 at
D 12, 3.881116833604, is 2.8e-8 too high: 3.881116805639 at M 57, J 800.

**Checks,** all exit 0, and their controls, all exit 1: `log_chain.py check` (the tangent, M 9), `--mutate=lnc`; `compare` (the
step against one dense matrix) `--plant=1+2`, `--mutate=noshift` and `nosmall`; `exact` (M 9: tangent 9e-37, step 4e-56), `--mutate=round`; `$TEST tables`, `--mutate=entry` and `cache`; `$TEST solver`, `--mutate=blind` and `double`; `$TEST tails` and `log_colloc.py rows`, `--mutate=one`; `log_colloc.py against`, `--mutate=shift`.

**Fewer harmonics in the outer pieces failed** (`--thin`): at D 12 a drop from M 45 to 41 moves the period by -1.1e-5. 

## Forecast to D 3

`log_colloc_forecast.py laws --leave` and `... pieces`: the light cone's distance is ln(radius/0.054) = 14.35/sqrt(D - 3) - 2.24 for solution 4 (largest
miss 0.02), and the harmonics grow by about 5 a period for each unit of ln(D - 3). Solution 4 with both steps then takes 14 GB and 1 h at D 5, 72 GB
and 9 h at D 4, 210 GB and 38 h at D 3.55; at D 5 solution 5 takes 43 GB and 3.5 h, solution 6 100 GB and 9.4 h (weaker).


## RESUME

@RESUME@
