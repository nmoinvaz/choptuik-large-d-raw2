# Forecast (15:45 UTC 29 Dec)
- Build: 15-20 min, peak below 10 GB, exit 0.
- loop_check.py: all cases agree, exit 1 with "did not reach ['switch_dd']"; f64floor retries but the retry converges, so no switch.

## Scored 17:25 UTC
- Build: forecast 15-20 min, <10 GB. Result 96 min (1:36:13 by /usr/bin/time), 16.1 GB peak rss (the largest process), exit 0. Miss: multishoot 15.0.0 builds far heavier than multishoot 5.3.2.

# Forecast 17:27 UTC: full loop_check.py on the new build, threads 6
- About 60-90 min (each case pair took 10-20 min at 1 thread on an older build); exit 1 with "did not reach ['switch_dd']"; all other cases agree.

# Forecast 17:36 UTC: six single-thread partial runs (split_1..6.log) of the 17 cases
- The first full run at 6 threads took 327 s for case `delta` alone (3 steps), so a single-process run of 17 cases would take ~3 h and pass the cap. Split instead: each process ends in 40-70 min.
- Result: every case "bit for bit" or "within the bound"; f64hcut reaches switch_dd at its step 6 (lam 1/16) in both engines; the rest of the old cases as on main. Partial runs with fewer than all cases skip the `need` check, so they exit 0 or 1 only on DIFFERS.
