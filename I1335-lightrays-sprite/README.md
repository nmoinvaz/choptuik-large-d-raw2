# I1335-lightrays-sprite: raw output of the light-ray survey and the wave-grid rates at D = 4 and 10

Machine: choptuik-sprite1 (Fly sprite, x86-64 Linux).

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335 (also #1326). Code: `solver/newmath/light_rays.py` and
`light_rays_check.py`; note `notes/LIGHT_RAYS.md`.

- `waves/D10_all.csv`, `waves/D4_vector_all.csv`: every eigenvalue of `mode_wave_grid2.py modes ... --all=1` (commands in the docstring of light_rays.py); logs `D10b.log`, `D4.log`. `D10_tensor.csv`, `D10_vector.csv`, `D10.log` are the first run without `--all`.
- `bg/`: the backgrounds of the ten stored states of solution 1 sampled at 40 nodes (and D = 4, 10 at 56), made by `light_rays.py sample`.
- `logs/`: survey and table logs, sampling logs, `commands.log` (every check with its exit code), `forecast.md`.
