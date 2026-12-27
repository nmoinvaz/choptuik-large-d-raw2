"""diff.py REF.npz TEST.npz: at each kept time, the test against the reference (the run from 1.15) at the same radii, at
cells 32 or more inside the REFERENCE's end, by the number of cells from the TEST's own end (negative: its margin)."""
import sys
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt
ref, test = np.load(sys.argv[1]), np.load(sys.argv[2])
BINS = (("margin", -99, -1), ("0-7", 0, 7), ("8-15", 8, 15), ("16-31", 16, 31), ("32-63", 32, 63), ("64-127", 64, 127),
        ("128+", 128, 10**9))
i = 0
while f"t{i}" in ref.files and f"t{i}" in test.files:
    ra, rb, inside = ref[f"r{i}"], test[f"r{i}"], int(test[f"in{i}"])
    deepest = ra[int(ref[f"in{i}"]) - 1 - 32]           # the reference counts up to here, 32 of its cells inside its end
    n = int(np.searchsorted(rb, deepest, side="right"))
    if n <= len(ra) and np.array_equal(ra[:n], rb[:n]):
        sa, ma, how = ref[f"s{i}"][:, :n], ref[f"mu{i}"][:n], "the same radii"
    else:
        sa = nt.interpolate(ra, np.ascontiguousarray(ref[f"s{i}"]), rb[:n], 8)
        mm = np.zeros((6, len(ra)))
        mm[2] = ref[f"mu{i}"]                               # a row with even parity at the centre
        ma, how = nt.interpolate(ra, mm, rb[:n], 8)[2], "the reference interpolated, 8 points"
    sb, mb = test[f"s{i}"][:, :n], test[f"mu{i}"][:n]
    size = max(np.abs(sa[2, :inside]).max(), np.abs(sa[4, :inside]).max())
    field = np.maximum(*(np.abs((sb[j] - sa[j]) + (sb[j + 1] - sa[j + 1])) for j in (2, 4))) / size
    depth = inside - 1 - np.arange(n)
    print(f"t {float(test[f't{i}']):.6f}: the test's end at r = {rb[inside - 1]:.5f}, {inside} cells up to it, "
          f"{len(rb) - inside} in its margin; the reference's end at r = {ra[int(ref[f'in{i}']) - 1]:.5f}; {how}")
    print(f"   {'cells from end':>14s} {'2m/r test':>10s} {'2m/r ref':>9s} {'worst diff':>10s} {'X, Pt diff':>10s}")
    for name, lo, hi in BINS:
        w = (depth >= lo) & (depth <= hi)
        if not w.any():
            continue
        mbw, maw = mb[w], ma[w]
        print(f"   {name:>14s} {np.nanmax(mbw):10.6f} {maw.max():9.6f} {np.nanmax(np.abs(mbw - maw)):10.2e} "
              f"{np.nanmax(field[w]):10.2e}" + ("  (not finite)" if not np.isfinite(field[w]).all() else ""))
    i += 1
