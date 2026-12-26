# I361-modebox2b-mm5: the two lines of the mode count for D from 771.23 to 1113.11 (records, logs, centers)

Machines: macmini-m5-pro (macOS, arm64), dh170, dh370 (Fedora), desktop-pc (Windows); a file's name starts with its machine. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Program: solver/inner_conv/mode_box.py with sha256 c69e7c2db6dc, radii chosen by mode_drive.py. Result: proof/A_all_modes_box.md section 7, review in proof/A_all_modes_box3_review.md.

- lines/b1: the box e in [9/10000, 11/10000] (D 911.09 to 1113.11), J 72. Re lam = -0.1 (*m01*, 57 pieces) and 1.5 (*p15*, 18).
- lines/b2: the box e in [11/10000, 13/10000] (D 771.23 to 911.09), J 84. 61 and 19 pieces.
- center/: the center of the certified box [1/2000, 13/10000] (box2p.poly.json.xz, its join join41.log and record nk_box2.json), the two centers written again for the smaller boxes by solver/inner_conv/sub_box.py (poly_b1.json, poly_b2.json), and the field files made from them (f2b1.npz, f2b2.npz; sha256 3808a4806e6a and b5a9b3850631, first 12 characters).
- checks/: outputs of mode_path.py, mode_box2_check.py and mode_box_review.py with their controls.
