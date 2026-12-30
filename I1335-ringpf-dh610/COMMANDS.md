# commands of I1335-ringpf-dh610

Machine dh610-fedora, worktree `wip/i1335-ringpf` of the main repository, `solver/proof/` as the working directory, Python of venv-1326n,
`OPENBLAS_NUM_THREADS=1`, `nice -n 10`. Inputs (not stored here, 11 + 6 samples of `solver/newmath/light_rays_higher.py sample`):
`IN/samp/D<D>_nq160.npz` and `IN/samp2/D3.45986328125_{h24_nq160,nq240,nq40}.npz`. `S=IN/samp/D3.45986328125_nq160.npz`.

Folders r1 to r3 are claim 1 and the planted fields, r5 and r6 the runs before the a_xxx sign fix (81d028e88) and r7 and r8 the runs after.
The r5 and r6 claim 2, claim 4 and fielddiff files are kept as the record of the defect and are not results.

```
# claim 1 (r2)
ring_end_cert.py ring $S --z=0.356671648,-0.8146579981 --r=2e-10 --csv=D3.45986328125_nq160:stable --json=r2/ring_stable.json
ring_end_cert.py ring $S --z=0.3826679987,-0.9998134717 --r=2e-10 --csv=D3.45986328125_nq160:unstable --json=r2/ring_unstable.json
ring_end_cert.py ring $S --z=<centre> --iters=0 --mutate=field        # r2/mut_field.json
ring_end_cert.py ring $S --z=<centre> --iters=0 --mutate=sign         # r2/mut_sign.log, exit 1 as a crash
# planted fields (r2, r3)
ring_end_cert.py plant r2/planted_m-6.npz --m=-6; ring_end_cert.py plant r2/planted_m3.npz --m=3
ring_end_cert.py ring r2/planted_m$m.npz --z=$z0 --r=1e-8 --iters=8 --exact=r2/planted_m$m.npz.exact.json --json=r3/ring_planted_m$m.json
# remainder control (r5)
ring_end_cert.py dropcheck $S --z=0.356671648025142988,-0.814657998108928329 --lo=12 --hi=36
# claim 2 (r7); W is the centre in the JSON
W=0.369938800866359824978155178526,-0.903662612875745168236591273968,3.46265560834619170738204562750
ring_end_cert.py family IN/samp --w=$W --order=32 --nsteps=64 --iters=0 --r=1e-9 --rD=1e-9 --json=r7/family_o32.json
ring_end_cert.py family IN/samp --w=$W --order=32 --nsteps=64 --iters=0 --r=1e-9 --rD=1e-9 --mutate=field --json=r7/family_mut_field.json
#   r7/family_offD.json: the same with D of W moved by 2e-4
# claim 3 (r5, r6, r7)
ring_end_cert.py exclude IN/samp/D3.46689453125_nq160.npz --z=0.37,-0.9 --r=3e-5 --order=24 --nsteps=64 --json=r7/excl_3e-5.json
ring_end_cert.py exclude IN/samp/D3.46689453125_nq160.npz --z=0.37,-0.9 --r=1e-4 --order=24 --nsteps=128
ring_end_cert.py exclude $S --z=<stable centre> --r=1e-5 --order=24 --nsteps=64 --json=r6/excl_control_stable.json
# claim 4 (r7): DELTA, R and the centre z of the ring in the table of proof/RING_END_PROOF.md section 6
ring_end_cert.py ring $S --z=<centre> --iters=0 --r=$R --delta=$DELTA --marg=1e-5 --json=r7/delta_<kind>_$DELTA.json
ring_end_fielddiff.py $S IN/samp2/D3.45986328125_nq240.npz --x0=0.30 --x1=0.46 --nx=9 --nt=24 --json=r7/fielddiff_nq240.json   # also h24_nq160, nq40
# claim 5 (r7, r8)
ring_end_cert.py twist $S --z=<stable centre> --r=2e-10 --order=24 --nsteps=128 --json=r7/twist_stable.json
ring_end_cert.py twist $S --z=<stable centre> --r=2e-10 --order=24 --nsteps=128 --mutate=T --json=r7/twist_stable_mutT.json
ring_end_cert.py twist --henon=0.9 --orbit=2000000 --json=r8/henon.json
ring_end_cert.py twist --henon=0.9 --mutate=T --orbit=1000 --json=r8/henon_mutT.json
ring_end_twist_float.py $S --z=0.356671648025,-0.814657998109 --json=r7/twist_float.json
ring_end_cert.py derivs $S; ring_end_cert.py derivs $S --mutate=derivs      # r8/derivs.log, r8/derivs_mut.log
```
