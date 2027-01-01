| cause | rows | passes now | was prose | now left out | time limit | still fails |
| :-- | --: | --: | --: | --: | --: | --: |
| missing raw or input file | 25 | 0 | 0 | 0 | 0 | 25 |
| missing package, build or third-party input | 7 | 0 | 0 | 0 | 0 | 7 |
| needs arguments | 23 | 2 | 0 | 0 | 0 | 21 |
| usage line or prose that does not run as written | 18 | 5 | 5 | 4 | 0 | 4 |
| data or machine moved on | 2 | 2 | 0 | 0 | 0 | 0 |
| documented exit 1 | 8 | 0 | 0 | 0 | 0 | 8 |
| real failure | 3 | 0 | 0 | 0 | 0 | 3 |
| all | 86 | 9 | 5 | 4 | 0 | 68 |

22 missing-input rows were run again with their inputs: 21 exit 0, 1 over the 2 GB cap.

**missing raw or input file**

- `raw_sources.py check` (hp): fails; with its inputs, exit 0
- `join2_band.py --selftest` (solver/factored_s): fails; with its inputs, exit 0
- `far_inverse.py check` (solver/inner_conv): fails; with its inputs, exit 0
- `far_weighted.py check` (solver/inner_conv): fails; with its inputs, exit 0
- `far_weighted_whole.py check` (solver/inner_conv): fails; with its inputs, exit 0
- `mode_finite_dd.py check` (solver/inner_conv): fails; with its inputs, exit 0
- `nk_box_numbers.py check` (solver/inner_conv): fails
- `nk_box_second_table.py --parts=centre_hi.json.gz:box3:3 --start=21/5000 --out=data/nk_box_` (solver/inner_conv): fails; with its inputs, exit 0
- `growth_mp.py check 7` (solver/inner_pert): fails
- `complex_amp_jac.py check` (solver/inner_stokes): fails; with its inputs, exit 0
- `part2.py selftest` (solver/lowd_law): fails; with its inputs, exit 0
- `mode_reaction.py check` (solver/newmath): fails; with its inputs, exit 0
- `mode_tones_finite.py check` (solver/newmath): fails; with its inputs, exit 0
- `why_two.py check` (solver/newmath): fails; with its inputs, exit 143
- `b3_chain_check.py check` (solver/proof): fails; with its inputs, exit 0
- `j1_h2_M3.py check` (solver/proof): fails; with its inputs, exit 0
- `j1_h2_M3.py check --M=1` (solver/proof): fails; with its inputs, exit 0
- `j1_h2_M3.py check --M=3` (solver/proof): fails; with its inputs, exit 0
- `j1_h2_path_M3.py check` (solver/proof): fails; with its inputs, exit 0
- `lemma6b1_cover.py check --tag=_repro` (solver/proof): fails
- `lemma6b1_cover_M.py check` (solver/proof): fails; with its inputs, exit 0
- `lemma6b1_cover_M.py check --M=3` (solver/proof): fails; with its inputs, exit 0
- `route3_late.py --check tables_K13_J800.json` (solver/proof): fails; with its inputs, exit 0
- `start_cover_lemmas_M.py check` (solver/proof): fails; with its inputs, exit 0
- `theorem_A_sets_M.py --selftest` (solver/proof): fails; with its inputs, exit 0

**missing package, build or third-party input**

- `solver/cauchy/outer_patch.py check --fast` (.): fails
- `solver/matter/axi_tests.py --check` (.): fails
- `cascade.py --check` (solver/newmath): fails
- `cascade_aim.py --check` (solver/newmath): fails
- `cascade_aim.py check` (solver/newmath): fails
- `../flow_period.py selftest` (solver/newmath/flow_period): fails
- `solver/newmath/size_curves.py --b18=1807.10342.pdf --gbh=2404.15839.pdf --check` (.): fails

**needs arguments**

- `gen_react.py --check` (lean/review): passes
- `solver/inner_conv/box_code_review.py selftest` (.): fails
- `far_weighted_defect.py check` (solver/inner_conv): fails
- `large_d_rates.py check` (solver/inner_conv): fails
- `large_d_series.py check` (solver/inner_conv): fails
- `mode_box.py check` (solver/inner_conv): fails
- `nk_box_record.py --check` (solver/inner_conv): fails
- `solver/inner_conv/review_points_89.py check` (.): fails
- `solver/inner_conv/six_poly.py --check --write --main=main.csv` (.): fails
- `complex_imag.py check` (solver/matter): fails
- `ell_b12rs.py check` (solver/matter): fails
- `ell_fastm.py check` (solver/matter): fails
- `one_strength.py check` (solver/matter): fails
- `cone_match.py check` (solver/newmath): fails
- `front_slope.py check` (solver/newmath): fails
- `ring_map.py check` (solver/newmath): fails
- `b7_adjoint.py check` (solver/proof): fails
- `jarc_cert.py check` (solver/proof): fails
- `m7_zero_mp.py check` (solver/proof): fails
- `m7_zero_mp.py check --out` (solver/proof): fails
- `route3_late.py --check` (solver/proof): fails
- `theorem_A_sets_M.py --M=7 --selftest` (solver/proof): fails
- `series_digits.py --check` (solver): passes

**usage line or prose that does not run as written**

- `m_wall.py --selftest` (hp/i1153): no longer read as a command
- `published_table3.py --check` (hp): no longer read as a command
- `rich_family.py check --kind arc3 --data` (solver/independent_second_zero): names its input, so left out
- `nk_box_numbers.py --check` (solver/inner_conv): no longer read as a command
- `review_box_tau.py selftest` (solver/inner_conv): names its input, so left out
- `complex_amp.py check` (solver/inner_stokes): no longer read as a command
- `axi_compare.py --check` (solver/matter): fails
- `axi_converge.py --check` (solver/matter): passes
- `axi_growth.py check solver/matter/data/axi_growth.csv solver/matter/data/axi_growth_runs.c` (solver/matter): fails
- `axi_rates.py --check` (solver/matter): passes
- `axi_thresholds.py --check` (solver/matter): passes
- `compare_published_matter.py --check` (solver/matter): no longer read as a command
- `wave_lobes.py check --out=solver/newmath/wave_lobes_checks.csv` (solver/newmath): passes
- `b7_M3.py check` (solver/proof): passes
- `lemma6b1_cover.py check --drop=j,k` (solver/proof): names its input, so left out
- `route3_abs.py --check` (solver/proof): names its input, so left out
- `algfit.py check` (solver/quadform): fails
- `rt_low.py check` (solver/rt): fails

**data or machine moved on**

- `hp/parts_quoted.py --selftest` (.): passes
- `plot_one_strength.py --check` (solver/matter): passes

**documented exit 1**

- `proof_status_lint.py --selftest` (.): fails
- `readme_bars.py --selftest` (.): fails
- `axi_growth.py check data/axi_growth.csv data/axi_growth_runs.csv` (solver/matter): fails
- `near_tuned.py check` (solver/matter): fails
- `near_tuned.py check --part=ab` (solver/matter): fails
- `near_tuned.py check --part=step` (solver/matter): fails
- `lemma6b1_cover.py check --drop=5,6` (solver/proof): fails
- `solver/rt/rt_mpsolve.py --selftest --inner gcr --precond lu_f64` (.): fails

**real failure**

- `pade_second_zero.py --selftest` (solver/inner_amp): fails
- `inner_nb.py check 1 3 5 7` (solver/inner_stokes): fails
- `ell_orth.py selftest` (solver/matter): fails
