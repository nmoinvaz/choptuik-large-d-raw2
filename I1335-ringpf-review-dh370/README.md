# I1335-ringpf-review-dh370: second run of the certificate of the place where the two light rings meet

Machine: dh370-fedora (Linux, 12 threads)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

solver/proof/ring_end_cert.py, ring_end_twist_float.py and ring_end_fielddiff.py run again on the states of I1335-ringpf-dh610, with the program as it stood before its controls printed
PASS or FAIL. rc.txt: each part with its exit code, FAIL lines and tracebacks. ring_sign, ring_field, derivs_mut, twist_mutT and family_field are controls and exit 1. henon_mutT exited 0:
the program did not judge that control then, and does now. r/: logs and JSON files. The bounds equal the study's, up to the last digits where the rerun starts 1e-17 from the study's
start. The planted field planted_m-6.npz is left out; `plant --m=-6` makes it again in a second. Not run again: the exclusions, the off-root box and the two larger planted fields.
