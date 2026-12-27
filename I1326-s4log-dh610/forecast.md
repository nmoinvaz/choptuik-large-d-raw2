# Forecast, written before the first solve (26 Dec 2026, 23:05 UTC)

Source: notes/LOW_D_MATH.md "Forecast to D 3" and "Memory" (solution 4, period rows marked (e) are estimates).

| D | M | N | unknowns | peak GB | s per solve (note, 6 threads) |
|---|---|---|---|---|---|
| 7.5 | 73 | 148 | 21904 | 5.5 | 92 |
| 6 | 73 | 204 | 30123 | 10 | 180 |
| 5.5 | 83 | 261 | 43718 | 21 | 400 |

My expectations on this machine (3 threads at load 13, so about 2.5 times the note's seconds):
- D 7.5 repeat gives the stored period within 1e-8 (the note's own M and N steps there are 1.5e-8 and 2.4e-9).
- Each point takes three to five solves. D 6 about 15 minutes per solve at the last size, D 5.5 about 35.
- Peak at D 5.5 near 21 GB: under 24 GB only if rss counts, not address space. If `ulimit -v 24000000`
  stops D 5.5, that is a known cause and a stop.
- Steps in ln(D - 3): 7.5 to 6.6 is 0.22 (over the 0.2 cap), so a point at D 7 comes first.
- The (e) periods rest on solution 4 = 2 x solution 3 - solution 2 below D 7. I expect the first miss in the period
  of that rule to show at D 6 or lower, of order 1e-3 relative.
