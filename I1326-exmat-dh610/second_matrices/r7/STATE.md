# State of the one-group test (group 252), 2027-01-02
1. Question: where does the 1e-10 between node counts of the group maps come from? Answer: the float64 evaluation of the orbit state x(t) (4e-16, times 8e5 in B); done, files cmp_*.json, xnoise*.json, statecheck.log.
2. Running (1 process each, fast mode): mapx.sh 8 (log mapx_n8.log, U_nx8.npz): full double-double map with x in double-double; asks what the float64 recurrences add to the hybrid map (U_hyx8.npz).
3. Running: map_only.sh 8 (log map8.log, U_n8.npz): full double-double map with the float64 state; asks the same against the float64 map r5/n8_c252/g252.npz. Stopped: the 14 and 20 node runs (not needed).
4. Compare with: cone_group_dd.py compare --out FILE.json A.npz B.npz (bar 1e-14 on the difference from the hybrid map decides whether the 14 and 20 node runs are needed).
5. Next: default-mode sweep (r6/driver3.sh, STATUS3 in r6/NEXT.md) ends first; then all groups with x in double-double and float64 recurrences (about 33 CPU-h); details in r6/NEXT.md.
