# I1331-cascade2-dh370: runs of cascade.py and cascade_aim.py, DSS solution 2 with the end point shifted (#1331)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331. Branch: wip/i1331-cascade
(`solver/newmath/cascade.py`, `solver/newmath/cascade_aim.py`, `notes/CASCADE.md` sections 3.8 and 3.9). Started
2027-01-01 01:50 UTC. The states are those of `I1331-cascade-dh370/states/`.

- `r3/plane_b*.npz`: border runs of solution 2 with the strength x1 of the fastest mode bisected at each shift b of the
  end point (x2 = 0). `r3/x2p_b*` and `r3/x2m_b*`: the same with the second mode at x2 = +1e-4 and -1e-4.
- `r3/x2s/`: the bisection of x2 between -1e-4 and +1e-4 (`cascade_aim.py search`), ten rounds of six runs, and its two
  end runs; `r3/x2search.log` is its log.
- `r3/x2s_all_clock.csv`, `r3/x2s_all_reread.txt`: `cascade_aim.py clock` and `reread` over all of them.
- `r3/track_s2`, `r3/track_s3`: the unperturbed runs of solutions 2 and 3 in the frame.
- `forecast2.md`: the predictions, written before the runs, with their addenda.

Each run is `cascade.py border STATE LO HI OUT.npz --amp --b=B --idx=3 --smax=S` with `NIT=45` and `--x2=` for the x2
runs; its log names the call. The runs of the first round in `I1331-cascade-dh370/r2` are superseded where the end point
was not fixed: their end clocks were read in the frame's s.
