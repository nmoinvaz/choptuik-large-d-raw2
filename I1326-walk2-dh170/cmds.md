# Exact commands of the first round (#1326 walk2), from `~/Source/out-1326walk2` on dh170, after `. ./env.sh` (CHAIN, TEST, PYTHONPATH, threads); S=st

    # 7 at D 11.75 (running 17:10 UTC): ./walk.sh 7 11.75   which is
    $CHAIN walk $S/x7 11.75 $(ls $S/x7_D1[1-3]*_M89_*.npz $S/x7_D14.25_M81_*.npz $S/x7_D1[5-7]_*.npz | paste -sd, -) --exact --harm=15 --cone=64
    # 8 at D 16.9
    $CHAIN walk $S/x8 16.9 $(ls $S/x8_D17.6_M89_*.npz $S/x8_D18.3_M89_N2x39*.npz $S/x8_D19_M81_N3x40*.npz $S/x8_D2[0-3]_*.npz | paste -sd, -) --exact --harm=23 --cone=64
    # 9 at D 21 again (series value exists: the step in points once)
    $CHAIN solve $S/x9_D21_M89_N3x40+70_1.3_0.141_n1.npz 21 89:3x40+70:1.3:0.141 97:3x40+70:1.3:0.141 97:3x44+78:1.3:0.141 --exact --it=20 --out=$S/c9
    # 10 at D 20.2 (no series value: the step in points twice), from the one D 21 state
    $CHAIN solve $S/c10_D21_M113_N2x56+86_1.6_0.121_n1.npz 20.2 105:2x50+78:1.6:auto:n1:0.2 113:2x50+78:1.6:auto:n1:0.2 113:2x56+86:1.6:auto:n1:0.2 113:2x62+96:1.6:auto:n1:0.2 --exact --it=20 --out=$S/c10
    # 11 at D 25, the missing points and the return test
    X=$S/c11_D25_M113_N2x50+104_1.6_0.177_n1.npz; $CHAIN solve $X 25 113:2x56+104:1.6:0.177:n1:0.2 --exact --it=20 --tol=1e-11 --out=$S/c11; $TEST back $X --off=1e-5 --points=$S/c11_points.jsonl

# Round 2 (written 2026-12-27 23:35 UTC), same shell setup (. ./env.sh; S=st). Nothing of it has run on dh170.
# The series states of 11 at D 24 and of 10 at D 22, 23 are in raw2 `I1326-s1011low-mm5/walk11/states/` and `walk10/states/` (t5's brief said they were in no folder).

# 7 at D 11.3 (walk, 8 states of the note's glob plus the three of D 11.75; about 45 min at 6 threads, 11 GB)
$CHAIN walk $S/x7 11.3 $(ls $S/x7_D11.75_M97_N6x39*.npz $S/x7_D12.2_M97_N5x39*.npz $S/x7_D12.7_M97_N5x39*.npz $S/x7_D13.2_M97_N4x39*.npz $S/x7_D13.7_M97_N4x39*.npz $S/x7_D14.25_M89_N4x39*.npz | paste -sd, -) --exact --harm=15 --cone=64
# 8 at D 16.2 (walk, about 19 min, 7 GB, then the return test of the new state: $TEST back STATE --off=1e-5 --points=$S/x8_points.jsonl)
$CHAIN walk $S/x8 16.2 $(ls $S/x8_D16.9_M97_N3x39*.npz $S/x8_D17.6_M97_N3x39*.npz $S/x8_D18.3_M97_N2x42*.npz $S/x8_D19_M81_N3x40*.npz $S/x8_D2[0-3]_*.npz | paste -sd, -) --exact --harm=23 --cone=64
# 9 at D 18.3 (the states of D 19 and 21 are in st/; D 20's pieces state is in no folder: use ST19,ST21 or solve D 20 first; about 25 min plus 16 min for the return test)
$CHAIN solve ST19,ST20,ST21 18.3 89:3x40+70:1.3:auto 97:3x40+70:1.3:auto 97:3x44+78:1.3:auto 97:3x48+86:1.3:auto --exact --it=20 --out=$S/c9
# 10 at D 19.3 after 20.2 has solved: the same with ST20.2, ST21, ST22 and the layouts of 20.2's last grid
# 11 at D 24 (series state of raw2 walk11/states; about 30 min at 13 GB; stop 1e-11 for the return test: python back11.py STATE --off=1e-5 --points=...)
$CHAIN solve $S/s11_D24_M97_J1600_a0.0394.txt 24 105:2x50+94:1.6:auto:n1:0.2 113:2x50+94:1.6:auto:n1:0.2 113:2x56+106:1.6:auto:n1:0.2 --exact --it=20 --tol=1e-11 --out=$S/c11
