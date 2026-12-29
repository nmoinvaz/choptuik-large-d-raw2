# I1335-lightring-dh610: backgrounds of solution 1 at D = 3.1 to 6 for the search for light rings

Machine: dh610 (Fedora 45, i7-12700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- `bg/NAME_nqN.npz`: samples of `solver/newmath/light_rays.py sample STATE.npz --Nq=N --refine=20`: F (5, N + 1, times) = p, m, a, c, g on
  Chebyshev nodes in x^2 and equal steps of tau, with omega and n. The states are the stored ones: `lift1231_*` in the folders of #1231 of the
  first raw-data repository, `d4hm_D4.0000_M96` in `hp/data/lowD_states/` of the main one.
- The nq56 sample of D = 3.4 is the one that is too coarse near the center (notes/LIGHT_RAYS.md, section 3a), kept for comparison.

`light_rays.py rings`, `light_rays_check.py rings`, `turns` and `caught` read these files.
