import sys, time, cProfile, pstats, numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
argv = sys.argv
sys.argv = ["ring_waves"]
import ring_waves as R
bg = R.Bg(argv[1])
g = R.Grid(bg, 16, 0.0002, 0.0075, 6, 0.2, 1000.0, None, 50.0)
print("N", g.N, "nsteps", g.nsteps, "nmap", g.nmap, "implicit", g.implicit, "kept", g.keep, "nk", len(bg.kk), "Nq", bg.Nq1)
rng = np.random.default_rng(1)
W, P = R.start_block(g, 16, rng)
t = time.time(); pr = cProfile.Profile(); pr.enable()
g.echo(W, P)
pr.disable(); print("one half echo %.0f s" % (time.time() - t))
st = pstats.Stats(pr); st.sort_stats("tottime").print_stats(8)
t = time.time(); g.echo(W, P); print("second half echo %.0f s" % (time.time() - t))
