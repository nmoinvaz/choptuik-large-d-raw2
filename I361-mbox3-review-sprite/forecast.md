# Forecast (written 19:45 UTC, before the runs over 10 minutes)
- count (review count, each e and line): about 3-10 min each on one core; result 3 at a = -0.1 and 1 at a = 1.5 at e = 9/10000, 1/1000, 11/10000 (b1), 11/10000, 12/10000, 13/10000 (b2); want=2 exits 1.
- norms --J=30 at 8-10 pieces: within 1% of the records' X (earlier box: worst 0.174%); expect worst 0.2-0.4% on b2, where X is larger.
- poly: 7 e values, ~2 min each, difference ~2.3e-32 (earlier box 1.67e-32).
- covers (mode_path, cover): exit 0 on b1; b2 -0.1 only after B2_COMPLETE (about 20:40 UTC).
