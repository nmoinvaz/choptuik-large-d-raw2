
## M 37 section at D 100 with a gap (partE/m37/dN_M.py, 04:55 UTC 28 Dec)
J 90, f90r.pkl (D 100), section M2 65 (nc about 3040), 14 threads, M in 33, 37, 41, 45 (float a, a_dag, bN, c, dN). Predicted: section 1500-2700 s (M2 49 took 1365 s at 10 threads, nc 2301; cost grows with nc and the FFT size);
d_N(M 37) 0.3257 +- 0.0003 (the M2 49 value 0.32563 should move by less than the 2e-4 gap guess); bN and c of M 37 within 1e-6 of M 33's; each M after the section 40-100 s. Stop rule: kill at 3500 s without a section line.

### Score of the M 37 section run (finished 05:2x UTC 28 Dec)
Section 1584 s, nc 3037 (predicted 1500-2700: hit). d_N float M 33 0.3523992, M 37 0.3256354, M 41 0.3005232, M 45 0.2771879 (M 37 predicted 0.3257 +- 0.0003: hit; the gap to M2 49 is +5e-7, not +1e-4). b_N 0.5447284 at all M (to 1e-16), c within 9e-10 of M 33's (predicted 1e-6: hit). Each M after the section took 26-29 s (predicted 40-100 s: miss, faster). M 41 moves +1.3e-4 against its M2 49 value, M 45 +5.2e-3: the gap M2 - M is 24 and 20 there.

## Lean d_N peak at the real M 33 shape (partE/lean/peak.sh, 05:2x UTC 28 Dec)
far_box_lean.py peak --m=27362 --n=11442, random complex matrix, 14 threads, lean=1 then lean=0 (old op_upper), same seed. Predicted: lean peak RSS 17-21 GiB (model 19), 400-800 s; old peak 33-37 GiB (stage_mem model 35); the two bounds print equal to the last digit (repr). Stop rule: kill any run at 2400 s.

### Score of the lean peak run (05:35 UTC 28 Dec)
Lean peak 11.43 GiB, 362 s (predicted 17-21 GiB: miss, lower; 400-800 s: just under). Old op_upper alone 26.30 GiB, 369 s (predicted 33-37: miss; the node's 36.03 GiB is this plus about 10 GiB of section, fields and the rest held at that stage). Both bounds 0.3850517123870396 (hit: equal to the last digit). Expected node peak with lean d_N is the section's 8.6 GiB baseline plus 11.4 = about 20 GiB at the d_N stage; certified a at M 37 (about 17 GiB) is then the largest stage: to be measured in the 14-thread node run.

## 2026-12-28 05:39 partE/stages/run_t.sh 14: one D 100 node (J 90, M 37, M2 158, Lm 216, N1 140, lean d_N) at 14 threads, then the same at 20
Predicted (node8 at 8 threads, M 29, old d_N: enclosure 635 s, section 3648 s, cert a 195 s, d_N 557 s, total 5203 s, 36.0 GiB): at 14 threads the section 2800-3200 s (the M2 65 section ran 0.52 s/column at 14 threads against 0.49 at 10: little gain past 10), enclosure 450-600 s (two processes of 14 threads, 28 on 20 cores), cert a 150-250 s (M 37 block is larger), d_N 350-500 s (lean), total 3900-4600 s, peak RSS 17-22 GiB (cert a, the lean d_N stage 8.6 + 11.4). At 20 threads: no better than 14 within 10% (total 3800-4600 s), the enclosure possibly worse (40 threads on 20 cores).

## Score of the 14-thread node (ended 07:07:53 UTC, rc 0, node14.json; peak by /usr/bin/time -v 21970716 kB = 20.95 GiB in-process, 20.95 by stages)
| quantity | forecast | measured | |
|---|---|---|---|
| enclosure | 450-600 s | 628.7 s | missed (+5%) |
| section (FFT) | 2800-3200 s | 3897.5 s | missed (+22%; node8 at 8 threads took 3648 s) |
| cert a | 150-250 s | 251.8 s | at the edge |
| d_N (lean) | 350-500 s | 391.8 s | hit |
| total | 3900-4600 s | 5331.8 s | missed (+16%); node8 at 8 threads, M 29: 5203.5 s |
| peak | 17-22 GiB | 20.95 GiB (d_N stage; cert a 14.77, section 8.63) | hit |
Load beside the run: this agent's cone fault runs, cone check and ends faults (3-4 processes at nice 10 from 05:50 to 06:55) and the other job (about 1 core). So the section time is an upper reading. CPU 1153% of 1400%.
## 20-thread node, started 07:08 UTC (unit i89node20, run_t.sh 20), nothing else of mine running
Predicted: no better than 14 threads within 10% (section 3500-4000 s, total 4900-5600 s), peak 21 GiB (the stages' peaks do not depend on the threads).
