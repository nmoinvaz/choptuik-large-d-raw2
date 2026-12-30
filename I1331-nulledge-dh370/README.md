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

Rounds added later:

- `r4/`: fixed-bump (`FIXED:s1:a:1:0.1`) scans and tunes at N 320 and 640; the one-parameter bump b on solution 1
  (`s1b1_*`, N 640 tune `s1b1_N640_tuneb`, stopped by hand when its bracket was 6e-15 wide); solution 2 scans and tunes with
  continuations 0 and 1 (`s2a0_*`, `s2a1_*`, `s2b0_*`, `s2b1_*`), the K16000 base-cone checks, the D = 12 Gaussian (`g10_*`:
  narrow scan and tune at N 320 under the final rule). Void: `g10_N320_scan_void.log`. Files named `*_partial` are incomplete.
  The `.sh` files are the run scripts.
- `r5/`: `relabel.txt`, the labels that change with the level condition (no new runs).
- `r6/`: `facts.py` (departure swing against the distance to the edge, by factor F), `mktable.sh` (makes
  `solver/matter/data/near_null_edges.csv`), `gatetable.py`, `exits_edge.txt` and `exits_old.txt` (exit codes), `oldrules.txt`,
  `old6.txt`, the `st_*.log` of the selftest mutations, `trunc*` (the cut-off test of the data beyond R1).

The rule changed four times; the files of r1 to r4 say which revision made them (final: revision 3, F = 1.05, gate ln F,
level 0.5). Commands, from the worktree root:

    python3 solver/matter/near_null_edge.py selftest [--mutate=sign|factor|noplateau|last|nodrop|wide|nolevel]
    python3 solver/matter/near_null_edge.py relabel FILES...
    python3 solver/matter/near_null_edge.py factors FILES...
    bash r6/mktable.sh
