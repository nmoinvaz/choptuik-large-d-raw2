import sys
sys.path.insert(0, r"D:/choptuik-whytwo/solver/newmath")
sys.path.insert(0, r"D:/choptuik-whytwo/solver")
import why_two as w

dirs = {"in": r"D:/choptuik-whytwo-out/in/states", "d5": None, "mid": None}
D = float(sys.argv[1])
bg = w.Bg(w.state_path(D, dirs))
pts, why = w.follow(bg, "g", w.GAUGES[::-1], 1.002 + 0.001j, lambda g: dict(l=1, J=24, gauge=g), max_miss=0.04,
                    min_step=2e-3, note=f"D {D} shift J24")
print(why, flush=True)
