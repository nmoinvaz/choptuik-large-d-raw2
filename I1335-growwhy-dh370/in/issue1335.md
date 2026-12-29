# Non-spherical perturbations of solution 1: scalar and vector type, D = 4 up

**What.** The growth or decay of non-spherical perturbations of solution 1 for scalar type and vector type, at D = 4 and up to large D.

**Why.** All counts of growing modes here are for spherical perturbations, plus gravitational waves of tensor type. If a scalar-type mode grew at some D, spherical solution 1 would not be the threshold there for general data. Without spherical symmetry the question is open in the field: Baumgarte, Gundlach and Hilditch (arXiv:2606.27431) find "no evidence for a unique critical solution" for collapsing gravitational waves in vacuum.

**Prior work.** At D = 4 Martín-García and Gundlach (Phys. Rev. D 59, 064031 (1999), gr-qc/9809059, Table 1) find that every non-spherical mode decays. The slowest is polar, ℓ = 2: λ ≈ −0.02 + 0.55i. At D = 5 Porto Veronese and Gundlach (arXiv:2209.08404) find that weak gravitational waves on the scalar solution decay.

**What exists.**
- Tensor type, ℓ ≥ 2: decays in every case computed, with rate −ℓ to within 5×10⁻⁴ for solution 1 (D = ∞ and D from 200 to 10⁴, F1095).
- Scalar type, ℓ = 2, at large D: `notes/L2_MODE.md`. The mode has rate 0 at D = ∞ at leading order (checked symbolically), and c₂/n with c₂ = −3.0324 at finite D (conditional on the hypotheses in the note's section 9). So it should decay, slowly. It has not been computed at finite D here.

**Steps.**
1. The perturbation equations for general n for a scalar field coupled to gravity on a background that depends on r and t: vector type (one wave equation), then scalar type (coupled to the field's own perturbation). Check them with sympy against the covariant equations at D = 5.
2. D = 4: reproduce Table 1 of the 1999 paper for ℓ = 2 and 3.
3. Follow the slowest scalar-type ℓ = 2 mode from D = 4 up to D = 200, and compare λ·(D − 2) with −3.03.
4. The same for solution 2 at D = 8 and 55.

**Acceptance (each can fail).**
- The ℓ = 1 scalar-type modes hold the exact one, λ = 1 (a translation), at every D.
- D = 4 gives κΔ = −0.07 and ωΔ/2π = 0.3 for ℓ = 2, to the printed digits.
- Two grids agree on each rate, and the constraint that is not solved for stays at rounding level.
- Control that must fail: the coupling to the field's perturbation set to zero has to miss the ℓ = 1 translation.

