# #1331 forecast (written 2026-12-26 20:28 UTC, before any run)

Physical growing modes, counted by `kinds` = physical (constraint falls with M), gauge zeros not counted.

F1  Solution 2 near D 4 (D 4.13125): 3 growing modes. Chance 55%. Alternatives: 2 (20%), 4 or more (20%), 1 (5%).
    Reason: sol 1 has 1 from D 4 to infinity, sol 2 has 3 at D 8 and (2n-1) at D = infinity; no sign of a change in D.
F2  Solution 3 at D 4: 5 growing modes. Chance 35%. Alternatives: 3 (25%), 4 (15%), 6 or more (20%), 2 or less (5%).
    Reason: same pattern, but nothing is known at D 4 or D 8 for sol 3 and the third solution is far from the others in Delta.
F3  Sol 2 rates (rate = lambda Delta / 4 pi): inside 0.2 to 1.0, largest near 0.9 as at D 8 (0.864). Sol 3 largest rate under 1.2.
F4  Sol 1 control box M 16 reproduces the winding numbers of rt_boxes.csv (2, 0, 0 for 0.05-1.1, 0.2-0.7, 1.1-2.5): 95%.
F5  Time of one determinant: sol 2 M 32 about 5 s, M 48 about 15 s; sol 3 M 64 about 20 s, M 96 about 70 s (cubic-ish in M).
    Box at M 32 (about 250 values, as the D 8 box of 245) under 3 h; sol 3 box at M 96 over 4 h (so ellipses only).
F6  Solution 3 has more modes than solution 2 and both have the rates of the physical ones below 1.2.
