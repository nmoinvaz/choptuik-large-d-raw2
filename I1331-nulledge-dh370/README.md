# I1331-nulledge-dh370: runs of the first-departure rule on the scale family of solution 1 and on a fixed-bump family

Machine: dh370-fedora (Linux x86-64, float64 program `solver/matter/null_collapse`, 4 processes of one thread).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331
Branch: `wip/i1331-nulledge` of choptuik-large-d (rule in `solver/matter/near_null_edge.py`).

Folders (each round of runs has its own, void ones say so):

- `r1/`: scans and tunes of `s1:c:1` at N 320 and 640. Files `*_scan`, `*_fine` and `p0_*` were made under the first
  version of the rule (two ratios within 1 %, F 1.1), which decided nothing outside |p| < 5e-6: void for the rule, kept as
  peak data. The tunes `s1c1_N*_tune` were made under the revised rule (one ratio within 2 %, F 1.05).
- `r2/`: N 1280 point and tune, the 16000-node base cone check (`K16000_N640.jsonl`, `mkbase.py` builds the cone).
- `r3/`: program variants and clustered initial nodes at N 640, p = -9.9091e-6 (`var1`, `cl1`). `var2` is void: its
  `rcutf` changes the data, not the node spacing.
- `forecast.md`: forecasts and their scores.

Commands, from the worktree root, with `NULL_BASE_DIR` pointing at the base cones:

    python3 solver/matter/near_null_edge.py selftest
    python3 solver/matter/near_null_edge.py scan s1:c:1 640 -1e-4 1e-4 17 OUT.jsonl 4
    python3 solver/matter/near_null_edge.py tune s1:c:1 640 -1e-4 1e-4 1e-10 OUT.jsonl 4

Rounds added later: r4 (fixed-bump FIXED:s1:a:1:0.1 scans and tunes at N 320 and 640, solution 2 scans at N 320 and 640 with
continuations 0 and 1, gauss10 scans, run under rule revisions 2 and 3 of near_null_edge.py), r5 (relabel.txt: labels that
change with the level condition). Void: r4/g10_N320_scan_void.log. Files named `*_partial` or stopped scans are incomplete.
