# I1326-low6-macm3: solution 6 from D 9.4 down to D 8 on a logarithmic radius

Machine: MacBook Air M3 (8 cores, 24 GB), native build of multidouble 10.6.0 with qd_matmul.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `go6.sh`, `go6.log`: the walk with `solver/inner_conv/log_chain.py --exact` (tables of 50 digits, before ce22f9321).
- `st/`: the states (npz), every solve (`r6.jsonl`) and the point records (`r6_points.jsonl`).
- `st6.sh`, `st6.log`, `step11.jsonl`: one Newton solve from each stored state with tables of 80 digits.

D 9.1, 8.8, 8.5 and 8.25 are solved. D 8 is not: two layouts of its points give 7.92799 and 7.92796 with either set of
tables. The layout with 44 points at the cone stalls at D 8.8.

- `end/`: the last runs of solution 6. `back6.log` has the return tests at D 9.4 and 8.5 (both pass), `st6.log` five steps at D 8 on the first layout, `lay8.log` D 8 on a second layout of more points
  (7.9279538935746, 1.5e-6 from the first), `r6.jsonl`, `l8.jsonl` every solve and `r6_points.jsonl` the finished points.
