# I1326-s5exact2-win2: solution 5 at D 6.125, 6.25 and 6.6, continued, by collocation in the logarithm of the radius, with the weak columns in quad-double

https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`v5.jsonl`, `w5.jsonl`: one line per solved D, the record of `solver/inner_conv/log_chain.py solve` with the start cut at 1e-36.
`s5_v.log`: the log of the last run. It closes at D 6.125 and then walks toward D 6, where Newton's steps of 1e-3 to 6e-3 did not
settle the period (10.4654 to 10.4511 in seven steps). That run was stopped by hand on 1 January 2027 and gives no value at D 6.
The earlier logs are in `I1326-s5exact-win2`.
