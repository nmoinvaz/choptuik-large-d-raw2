# I1335-lightpage: light rings, test waves and swings behind the interactive page of light rings

Machines: MacBook Air M5 and dh610 (Fedora), one thread per process. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- `states/`: the Reiterer-Trubowitz states used, `sK_D.rts` for solution K (copies from I1335-ringend-dh170, I1335-hidring-macm3 and I1335-waves2-surface)
- `rays/`: every light ring of solutions 1 to 3 at each D, followed over half a period, and the rays that leave above the end of their pair (`programs/rays.py`); logs with turns and traces
- `waves/`: the leading test wave of solutions 1 and 2 for l = 2 to 32, in the coordinates of the states (`programs/light_and_waves.py`)
- `swings/swings.txt`: small oscillations of light around its ring in the gravity averaged over half a period, against the number of pairs (`programs/swings.py`)
- `programs/`: the scripts, as run
