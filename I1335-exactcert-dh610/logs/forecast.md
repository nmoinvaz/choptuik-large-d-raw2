# Forecast, I1335 exactcert

## 2026-12-30 15:46 UTC: one window at the production size, D 4

Run: `cone_cert_series.py --D=4 --n=350 --K=54 --cut=12 --prec=256`, one process, `nice -n 10`.

| Quantity | Prediction |
|---|---|
| Sweep time | 1500 s (n 160, K 30 took 42 s; scaled by (350/160)^2.5 x (54/30)^2) |
| Enclosure time | 150 s |
| Peak memory | 3 GB, 1 process |
| Residual bound | above 1e-10, since the data are cut at degree 12 and the enclosure is pessimistic by the lemma amplification |

## 2026-12-30 16:16 UTC: one window at D 3.46, same size

Run: `cone_cert_series.py --D=3.46 --n=350 --K=54 --cut=12`, one process. Predicted: sweep 800 s, enclosure 120 s, memory 0.6 GB (from the D 4 run
above), residual bound below 1e-6 (n 160, K 30 gave 1e-3; the decay per degree is about 0.57 times the D 4 rate).

## Scoring

| Run | Quantity | Predicted | Measured |
|---|---|---|---|
| D 4, n 350, K 54 | sweep | 1500 s | 766 s |
| D 4, n 350, K 54 | enclosure | 150 s | 114 s |
| D 4, n 350, K 54 | peak memory | 3 GB | 0.58 GB |
| D 4, n 350, K 54 | residual bound | above 1e-10 | 2.0e-42 (q), 1.3e-42 (W) |
| D 3.46, n 350, K 54 | sweep | 800 s | 729 s |
| D 3.46, n 350, K 54 | enclosure | 120 s | 87 s |
| D 3.46, n 350, K 54 | peak memory | 0.6 GB | 0.80 GB |
| D 3.46, n 350, K 54 | residual bound | below 1e-6 | 2.8e-26 (q), 9.5e-27 (W) |
