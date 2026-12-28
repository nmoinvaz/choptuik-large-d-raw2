import sys; sys.argv = ["x"]
exec(open("table.py").read().split('if __name__')[0])
import far_box_close as fc2
print("| N | Bg | d | factor | margin dH x1 | margin dH x1.05 |")
for bg in (1e4, 5e4):
    fc.BG = bg
    for N in (41, 43, 45, 47, 49, 53, 57, 61):
        r = row("one", 1 / 173, 1 / 98, N, "rho3"); print(f"| {N} | {bg:.0e} | {r['d']} | {r['f']} | {r['m']} | {r['m5']} |")
