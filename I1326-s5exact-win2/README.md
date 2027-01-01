# I1326-s5exact-win2: solution 5 at D 6.125 to 9.5 on a grid in ln x with a long piece at the light cone, exact step

A Windows desktop, https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Output of solver/inner_conv/log_colloc.py with --exact, started from stored states of the same program. Each line `D ... Delta` is an end value with the tails in N (points) and M (harmonics).

| log | D |
|---|---|
| s5_x7.log, s5_x7.sh, s5_y7_near.log, s5_y7_own.log | 7, from neighbors and from its own state, 125 and 133 harmonics |
| s5_z.log | 7.5 to 9.5 |
| s5_w.log | 6.6 and 6.25 |
| s5_v.log | 6.125, first passes; the run was not finished when this was copied |

The accepted values are D 7: 8.2782861852458 (s5_y7_own.log, 133 harmonics), 7.5: 7.5087868349211, 6.6: 9.0317519486929 and 6.25: 9.8186308576636.
