# I1326-exrig-dh370: logs and data of the rigor pass on solution 2's existence proof (H1, Shells.bound, b and x_tt, center series, interpolation)

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Code: branch wip/i1326-exrig (solver/rt/exrig_*.py),
note notes/SECOND_EXISTENCE_PROOF_STEPS.md.

- `h1_windows.csv`, `h1_s0..3.log`, `h1_mut*`: item 1, c1 = 1 + s c_hat from below on 140 windows (4 shards); controls noone, shift, err, coarse.
- `piv_*.log`: item 4, pivots of the center series (J = 2, 3, 4, 6; controls e1, e2, e3); `e5_*.log`: the parity identity and its controls.
- `shells_*.log`: item 2, margin of the float lines of Shells.bound; controls f32, nog, nolip.
- `tpart_plain2.log` (exit 0): item 3, b and x_tt enclosures and the K2 table; `tpart_coef`, `tpart_nocosh`, `tpart_notau` are controls (exit 1).
  `tpart_k1_factor_k_exit0` is a first control that did not fire (exit 0) and was dropped; `tpart_plain.log` is the first run, before the window cache.
- `interp_*.log`: item 5, the interpolation lemma on planted operators and its controls.
- `forecast.md`: the forecast written before the runs; `exits.txt`: exit codes of the late reruns.
