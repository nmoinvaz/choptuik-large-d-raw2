# I89-farcertrev-sprite: review of the certified bounds of the weighted norm at D 100

Machine: Fly sprite (x86-64 Linux, 8 cores, shared); fix/ on dh610-fedora (i7-12700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

The reviewed program is solver/inner_conv/far_weighted_cert.py at c25bfdc09 (raw folder I89-farcert-sprite), the reviewer's is far_weighted_cert_review.py, the note is
proof/A_far_weighted_cert_review.md. The centers, fields (f70.pkl, f90.pkl), K, b and d2 files the commands read are those of I89-farcert-sprite.

runs/: the reviewed program's `check` with each mutation (check_*.log), its `k` (K*.json) and `verify`; the reviewer's own commands: `k` (myK*.json), `cmpm`, `tailcheck`, `cmpf`, `bounds`;
mut_*.out are his commands and their mutations (mutations.sh, mutations2.sh), mut.log and mut2.log their exit codes. mut_first.log and mut2_first.log are earlier passes; mut_final.log is the last one.
plant/, plantout/: two copies of the reviewed program with a remainder left out, and what they give (plant1.sh, plant2.sh). pf70.pkl holds the fields of a planted copy: not a result.
fix/: the program with the review's finding 1 corrected, `all --nocompare=1` for both centers (new70.json, new90.json), and apply.py, which compares them with the stored table: 544 rows equal, 8 changed.
