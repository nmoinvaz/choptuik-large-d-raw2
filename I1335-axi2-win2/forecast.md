# Forecast (written 2026-12-31 04:49 UTC, before any run of this task)

A surface on a cone u = const has outgoing expansion n exp(-gam)/R, so no horizon lies on a cone. Collapse is read
from gam growing without bound.

Step 1, prolate D = 3.8 (expected time 3 h):
- Round data above threshold, run with no compactness stop, reach gam > 8 while 2m/r goes to 1: 90 %.
- The closest run called a black hole (p = 0.2891381299, radius 0.033) has gam below 5 when its compactness passes
  0.999, and continued it either disperses or collapses at a much smaller radius: 70 %. It is a real collapse at that
  radius: 20 %. Still unclear: 10 %.
- If the ends were wrong, a bisection with the new criterion gives a radius that shrinks with the bracket: 55 %.

Step 2, oblate (expected time 4 h):
- Both D = 3.8 comparisons pass the 0.1 bar once taken to the depth of the first ones: 65 %.
- D = 3.9 at 80 nodes passes: 50 %.

Step 3, eps^2 = 1.5 and 3 at D = 3.8:
- Reached within the 14 h: 60 %. If reached, the distorted part passes a fifth: 70 %; it splits into two centers: 15 %.

## Test of the frozen rule on unseen runs (written 2026-12-31 05:45 UTC, before these runs)

The rule of solver/matter/axi_horizon.py was changed after the 93 round D = 4 runs failed its first form, so those
runs no longer test it. It is frozen at commit 19c28ebaf of wip/i1335-axi2. It is tested once, on the stored
eps^2 = 0.01 bisections at D = 3.9 (56 runs) and D = 3.8 (54 runs), with no change to the code.

Bar: every run on the side that 2 m / r >= 0.85 of the same run gives (axi_horizon.py known exits 0 on both).
A failure is reported as it is, and the rule is not changed again.

Expected to pass: 85 %.
