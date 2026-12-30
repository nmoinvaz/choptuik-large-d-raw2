# I1335-hidring-macm3: light rings of low dimensions at real and complex radius

Machine: macbook-air-m3 (arm64 macOS). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: `solver/newmath/ring_map.py` on branch `wip/i1335-hidring` of the code repository (its docstring has the commands).
The tables are `solver/newmath/ring_map_*.csv` there, and the note is `notes/RING_MAP.md`.

## Contents

- `states/rt/`: every `.rts` state (second gauge) that `ring_map.py complex`, `above` and `lower` read, under the names
  they look for. Pass it as `--rt=`. Some are copies of files stored elsewhere (table below).
- `states/in/`: the sample state at D = 3.1. Pass it as `--extra=` to `ring_map.py low`.
- `states/` other: states used by single runs that are in neither raw repository.
- `rt/`: samples of those states, made by `light_rays_higher.py sample` and `ring_map.py window`.
- the other folders and `*.log`: logs, run scripts and output tables, by run.
- `forecast.md`: forecasts written before the runs, with their scores at the end.
- `omitted_samples.txt`: size and path of the sample caches left out (about 1.4 GB). `ring_map.py sample`, `window` and
  `interp`, and the commands that call them, make them again from the stored states. They are on the machine's disk.

## States used that are already stored

| file used (path in the run folder) | raw repository | path there |
|---|---|---|
| pairs/rts/s1_low.rts | second | I1328-rt-low-grids/win2/states_M256/D3.000009748481_M256.rts |
| pairs/rts/s3_3.01.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M192/3.01.rts |
| pairs/rts/s3_3.02.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M192/3.02.rts |
| pairs/rts/s3_3.05.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M192/3.05.rts |
| pairs/rts/s3_3.1.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M192/3.1.rts |
| pairs/rts/s3_3.2.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M192/3.2.rts |
| pairs/rts/s3_3.22.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M192/3.22.rts |
| pairs/rts/s3_3.26.rts | first | I1326-lowd-mm5/rt/rtwalk/M192_oldnodes/3.26.rts |
| pairs/rts/s3_3.3.rts | first | I1326-lowd-mm5/rt/rtwalk/M192_oldnodes/3.3.rts |
| pairs/rts/s3_3.35.rts | first | I1326-lowd-mm5/rt/dh370/w5/s3/M96/3.35.rts |
| pairs/rts/s3_3.4.rts | first | I1326-lowd-mm5/rt/dh370/w5/s3/M96/3.4.rts |
| pairs/rts/s3_3.45.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.45.rts |
| pairs/rts/s3_3.5.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.5.rts |
| pairs/rts/s3_3.55.rts | first | I1326-lowd-mm5/rt/dh370/w5/s3/M96/3.55.rts |
| pairs/rts/s3_3.6.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.6.rts |
| rtin/s10.rts | first | I1328-modes-dh610/sol/d10_M48.rts |
| rtin/s3_3.75.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.75.rts |
| rtin/s3_3.8.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.8.rts |
| rtin/s3_3.85.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.85.rts |
| rtin/s3_3.9.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.9.rts |
| rtin/s3_3.95.rts | first | I1326-lowd-mm5/rt/rtwalk/s3/M96/3.95.rts |
| rtin/s4.rts | first | I1328-modes-dh170/got/d4_M48.rts |
| rtin/s6.rts | first | I1328-modes-dh610/sol/d6_M48.rts |
