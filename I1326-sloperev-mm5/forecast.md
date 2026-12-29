# forecast (date -u 2026-12-29 03:32)
- cert chain (stored J56 run, then r1 x1, x40, x-40 at J48): about 2+3x1.5 = 7 min total. Stored run: a1 = 3.032452167583, half-width 0.489, exit 0. Scaled runs: centre a1 = 3.0325 + (f-1)*0.0758 (f=40: 5.99, f=-40: -0.08), half-width near 0.5-0.8, and the enclosures of f=40 and f=-40 do not contain 3.0325 (exit 1).
- indep_a1 FD n1 e=2.5e-5 and n2/n3 adjoint: about 5 min each when alone.

## 2026-12-29 03:38 (this machine)
- independent adjoint a1 of solution 3 (indep_a1.py, J 130, no finite-e rows): about 10 min, a1 = -3.6631 to about 1e-4 after the extrapolation in eps^2; 8 GB.
- noX1 control on n1 (adjoint only): about 1 min, a1 differs from 3.0325 by more than 0.1.

## score of item 4 (2026-12-29 04:05)
- Time: forecast 7 min, took under 4 (44 s stored run, about 37 s per scaled run at J48).
- Result: centers and half-width of the stored run as forecast. Scaled centers as forecast (5.99, -0.075). Wrong: half-width was 21, not 0.5-0.8, so f=40 and f=-40 still contain 3.0325; the exit 1 comes from a1 > 0 not certified.
