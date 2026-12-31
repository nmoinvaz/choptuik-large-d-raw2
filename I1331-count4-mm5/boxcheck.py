"""The table's rule for a rectangle, with zeros that the table cannot hold given as Newton logs.

usage: boxcheck.py WORKTREE BOXES_CSV [REFINE_LOG ...] [--mutate=drop|extra]
The REFINE_LOGs are of solution 4 at D 4 on 64 points, and their rates go only into its rectangles.
BOXES_CSV is a copy of rt_boxes.csv made by `rt_shoot_modes.py boxes`. The zeros are those of rt_modes.csv and the rates of the
REFINE_LOGs; winding must be zeros less poles, the zeros' sum less the poles' within 0.005 of the measured sum, and the ratio to
the coarser plan below 0.5. drop leaves out the first zero inside each box, extra counts it twice. Exit 1 if a box does not close.
"""
import re
import sys

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
mutate = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)
sys.path.insert(0, f"{pos[0]}/solver/rt")
import rt_shoot_modes as m  # noqa: E402

table = m.load(f"{pos[0]}/solver/rt/data/rt_modes.csv")
RATE = re.compile(r"vector \d+: rate (\S+) (\S+?)i,")
extra = [(float(v[1]), float(v[2])) for p in pos[2:] for v in RATE.finditer(open(p).read())]
bad = 0
for box in m.load(pos[1]):
    rows = table + [dict(solution=box["solution"], D=box["D"], M=box["M"], rate=repr(x), rate_im=repr(y), basis="found") for x, y in extra if (box["solution"], float(box["D"]), box["M"]) == ("4", 4.0, "64")]
    inside, ok = m.closes(box, rows)
    if mutate and inside:
        rows = [r for r in rows if r is not inside[0]] if mutate == "drop" else rows + [inside[0]]
        inside, ok = m.closes(box, rows)
    ok &= float(box["ratio"]) < 0.5
    bad += not ok
    total = sum(complex(float(r["rate"]), float(r["rate_im"])) for r in inside) - complex(float(box["poles_sum"]), float(box["poles_sum_im"]))
    print(f"box {box['re0']}..{box['re1']} + ({box['im0']}..{box['im1']})i: winding {box['winding']}, {len(inside)} zeros, {box['poles']} poles, "
          f"sum off by {abs(total - complex(float(box['sum']), float(box['sum_im']))):.1e}, ratio within {box['ratio']}: {'closes' if ok else 'FAIL'}")
    for r in inside:
        print(f"  zero {float(r['rate']):+.9f} {float(r['rate_im']):+.9f}i {r.get('kind', 'given by a log')}")
sys.exit(1 if bad else 0)
