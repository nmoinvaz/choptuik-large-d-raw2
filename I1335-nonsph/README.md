# I1335-nonsph: logs and states of the vector-type mode table and the scalar-type equation checks (#1335)

Machine: sprite (x86-64 Linux, 8 cores), branch wip/i1335-nonsph from 0f87df92f, run 2026-12-27.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

states/ holds the conv.py states (first_<D>.npz, second_inf.npz) made by the commands of the docstring of
solver/inner_conv/mode_tensor.py; table.log is the output of `mode_vector.py table` (473 s, 3 processes); final_vector.log
and final_scalar_others.log list each check with its exit code. final_scalar_check*.log are the long symbolic check of the scalar-type equations and its two controls.
