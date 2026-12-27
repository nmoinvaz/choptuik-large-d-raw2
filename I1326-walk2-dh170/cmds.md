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
