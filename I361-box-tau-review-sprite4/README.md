# I361-box-tau-review-sprite4: logs, norms and runs of the review of the raised cutoff N0 (#361)

Machine: choptuik-sprite4 (x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
Review note: proof/A_all_second_box_tau_review.md; code: solver/inner_conv/review_box_tau.py (branch wip/i361-taurev).

- `logs/`: my norms stage (`norms_13.log`, `norms2_0.log`, `norms2_26.log`), the tau stage (`tau_*.log`), the dense test (`direct*.log`),
  `selftest.log`, the author's program on a copy (`author_26.log`, `fault_none13.log`) and the planted faults (`fault_*.log`), forecast.md.
- `data/`: the norms of the fields at weights (`norms_*.npz`, `ellnorms_13.npz`) and `X13.npy`, a stand-in for the 2 GB inverses that holds only the
  norms of the Chebyshev coefficients of X' (solved from the stored B at 210; its Xround matches the stored tV to 12 digits).
- `author/`: the samples the copy of nk_box_tau.py wrote at --freeze=300 (they equal the stored f300 files to 1e-13).
- `author_copy/`: the copy of nk_box_tau.py with the tag assertion removed (`nk_box_tau.py`), and with `FAULT` hooks (`nk_box_tau_fault.py`).
  The stand-in X.npy has shape (K, 1, 1) and replaces `X.npy` of the box folder; poly.json is the stored one (not copied here, 53 MB).
