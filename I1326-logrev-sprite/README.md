# I1326-logrev-sprite: solves of log_colloc.py made for the independent review of #1326

Machine: sprite (Fly, x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

States (npz) and records (jsonl) of the solves of `solver/inner_conv/log_colloc.py` run for `notes/LOW_D_MATH_REVIEW.md`: D 8.5 in N (b85N) and M (b85M),
D 8 (d8N, d8M), D 7.5 in M (d75M), D 7.25 and D 7 (d725, d7), D 10 and D 12 by the walk (d10w), D 12 at N 72 to 96 (d12) and with u0 moved (d12u).
`jobA` to `jobL` are the shell scripts that made them, `job*.log` their logs (jobC to jobI include runs that were stopped or did not converge).
`forecast.md` holds the forecasts written before each run and their scores; `final_checks.txt` the exit codes of the review script.
