# Scratch build for widths above 960 bits

The branch's `Big<N>` stops at N = 15 (`MAX_N`, and an ln 2 table of 16 limbs). The widths 1152, 1536 and 1792 bits of
cmp/scaling_wide.txt ran on a copy of the multidouble branch (tip 3beca1ccd2ebc7bfe41b0f87f1e4d5333a2795c6) with two edits:

    sed -i 's/pub const MAX_N: usize = 15;/pub const MAX_N: usize = 32;/; s/2 <= N <= 15/2 <= N <= 32/' md/src/big.rs
    # the LN2 table of src/big.rs replaced by floor(ln 2 * 2^(64*36)) as 36 little-endian limbs (mpmath, 2560 bits)

and outer_fast's main.rs dispatching 16, 18, 20, 22, 24, 28 and 32 limbs, with `multidouble = { path = "../md" }`.
Without the longer table the loop panics at big.rs:154 for N = 16 (build_wide.log has the const-assert failure of the
first attempt, cmp/scaling_wide_panicked.txt the timings of the second, which ran the panicking binary).
The scratch build is not on the branch.
