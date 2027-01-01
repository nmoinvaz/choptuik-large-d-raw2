# Forecast of the estimate by hand, written 2027-01-01 07:17 UTC, before it was compared with the table

The table had been seen in outline (the constants 0.726 and 0.639, and the CSV's values). The forecast's code reads no table.
Mean: the core's shift of GROWTH_LOW_D.md section 5. Difference: 2|R|/pi, one reflected part of size |R|. Its sign is not fixed by hand.

solution 4 at D 4: rate, c_mean, c_odd - c_even (size; the sign is not fixed)
  0.5  0.703  0.148
  1.0  0.705  0.146
  1.5  0.703  0.151
  2.0  0.699  0.168
  2.5  0.695  0.211
solution 4 at D 5: rate, c_mean, c_odd - c_even (size; the sign is not fixed)
  0.5  0.769  0.119
  1.0  0.766  0.104
  1.5  0.765  0.101
  2.0  0.766  0.107
  2.5  0.769  0.127

## Run of 07:17 UTC

phase_curves.py run: forecast 25 minutes on 3 processes; D 4 wall rows reproduce the scratch runs (odd above even), no wave at D 5 and 6.

## Run of 07:43 UTC (with the frozen-metric rows)

Forecast: 20 minutes; the earlier rows unchanged bit for bit; no real frozen growing rate at D 4 (s3, s4 seen in a scratch run), none at D 5 s4 and D 4 s5 (not seen).

## Scores

- Run of 07:17: time 13 minutes against 25. Results as forecast.
- Run of 07:43: time 9 minutes against 20. Earlier rows unchanged (none of the 314 old rows is missing). No real frozen growing
  rate above 0.01; D 4 solution 5 has one at 0.006, which the forecast did not allow for.
- The estimate by hand against the table: mean within 0.035 at D 4, high by 0.060 to 0.096 at D 5; difference 1.1 to 2.4
  times the table's.
