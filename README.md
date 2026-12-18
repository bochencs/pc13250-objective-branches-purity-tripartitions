# PC-13250: Selecting Objective Branches Without a Prescribed Record Length

Complete resolution of **PC-13250** (*Selecting objective branches without a prescribed record length*, Riedel 2017 / Quantum Views 2025).

## Main Result (`PROOF.md`)

1. **State-Dependent Purity-Weighted Tripartition Test (Affirmative Answer to Riedel's Individual-Criterion Problem):** Draw random three-colorings of the microscopic sites reweighted by the product of the three reduced purities $w = \prod_{h=1}^3 \operatorname{tr}(\rho_{C_h}^2)$ (no length scale, invariant under local basis changes and site permutations). Test each recorded observable (with at least two mutually disjoint nonempty copy regions) individually by requiring: (i) every copy lies intact inside a single color class with probability $> 2/3$, and (ii) all three color classes each contain an entire copy with probability $> 2/3$. By a union bound, any pair of passing observables satisfies Riedel's non-pair-covering condition; therefore **all** passing observables form the unique greatest compatible family under this test, and a uniform small-component tail estimate proves genuine Hilbert-space atomicity even for infinite compatible families.
2. **Multi-Scale Incompatible Records:** Rectangular and nested code constructions show how arbitrarily high redundancy at different scales can encode incompatible observables while the state-dependent test selects the physically supported logical observable without any preset length cutoff (and reverses the selection when the state changes on fixed supports).
3. **Sharp Maximality Classification (Bell-Stabilizer Obstruction & Finite-Site Optimization):** Distinguishes maximality within the screened class from unrestricted inclusion-maximality against arbitrary unscreened additions. For mutually disjoint nonempty copy regions, the two-qubit Bell state $(|00\rangle+|11\rangle)/\sqrt{2}$ and its $U\otimes\overline{U}$ stabilizer prove that **no** basis-independent covariant selector can always output an unrestricted inclusion-maximal family (while distinct unrestricted maximal families also exist). For any finite number of sites, a separate readable-decomposition optimization uniquely selects an inclusion-maximal symmetry-respecting compatible family (and an unrestricted maximal family if an external reference frame breaks ties).

## Contents

- `PROOF.md`: Complete, self-contained mathematical proof.
- `PC13250.lean`: Lean 4.35.0 / Mathlib v4.35.0 companion formalizing 8 core lemmas (`collision_mono`, `collision_strict`, `refinement_strict`, `proper_refinement`, `overlap`, `surprise`, `free_cell`, `separated_iff_label`) with `-DwarningAsError=true`, zero `sorry`, and standard axioms `[propext, Classical.choice, Quot.sound]` only.
- `verify_pc13250.py`: Standard-library offline verifier checking 1,716 event laws, 855 rectangular thresholds, 240 code graphs, 25 incompatible rectangles, 1,000 refinements, 1,008 conditional likelihood cases, and Bell/threshold/fixed-qubit controls.
- `outputs/verification_output.txt`: Recorded verification transcript.
- `trace/session_trace.jsonl` & `AI_TRAJECTORY.md`: Redacted chronological UTC session trajectory.
- `SHA256SUMS.txt`: File integrity manifest.

## Reproducibility

```sh
sh check_lean.sh
python3 -I -B verify_pc13250.py
shasum -a 256 -c SHA256SUMS.txt
```
