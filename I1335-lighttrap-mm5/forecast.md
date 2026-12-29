# Light trap (#1335): expectations, written before any run of items 2 and 3

Written 2026-12-29 19:15 UTC. Seen already: the first message and its pulse.py, pulse_rays2.py and logs; my item 1 not yet run.

## Item 2: the real flow against the frozen wall
- While the trap is open and deepening (gravity rising), the real flow turns rays back from farther out than the frozen
  wall allows, because the wall moves in the ray's favor while the ray travels; before the trap closes, from less far out,
  because it closes under the ray.
- In the closed spell the real flow still turns rays back from a range of x: a ray that starts then is caught by the next
  opening. So "closed, nothing is held" is where the frozen picture misleads most.
- One turn of light is about one half echo, so I expect differences of tens of percent, not percent.

## Item 3: does the closed spell lose the ray?
- No, not by itself. D 3.4 and 3.45 have the same closed spell (about 0.3 of each pulse) and hold rays for ever.
- At D 3.45 the ring ray returns to the same (x, y) at every reopening. At 3.475 I expect it to stay in the set for one or
  two pulses and drift; at 3.5 to drift faster and be outside the set after one pulse. The drift is steady over the whole
  pulse (the closed ray has disappeared by merging with its unstable partner), not a kick in the closed spell.
- A sign I would be wrong: x(tau) at 3.5 leaves the 3.45 ray only inside the closed spell.

Cost: item 1 minutes; items 2 to 4 under 10 minutes of runtime each, one process, under 2 GB.
19:28:51 rays forecast: table 2 s, march 4000 rays x 8 half echoes about 1-3 min per D and setting, 7 D x 2 = under 30 min
20:50 rerun of trap, rays, turn, drift from HEAD, one process: forecast 10 to 35 min
