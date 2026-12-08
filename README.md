# Descent-Counting Polynomial Identity, Zero-Set Expansion, Kitaev–Remmel Identification, and Algebraic Cores for Sundaram's Subword-Order Conjectures 1.1 and 1.2 (Lean 4 Formalization)

Pure core Lean 4 (zero Mathlib imports) formalization packaged for the Palomar Registry.

- **Author / Maintainer:** Tyler B. Hughes
- **Companion page:** https://mathdiscoveries.org/results/subword-order-homology-sundaram
- **Repository:** https://github.com/mathdiscoveries/subword-order-homology-sundaram
- **License:** Apache-2.0

## Verification Scope

- **Companion paper main results (version 4):** 3 of 5 in Lean (60%: Theorem 1 descent-counting polynomial identity, Theorem 4 zero-set positive expansion, and Theorem 5 universal Kitaev–Remmel odd-rank identification) · 2 by written proof (Theorems 2 and 3 resolving Sheila Sundaram's 2021 Conjectures 1.1 and 1.2 using cited homology inputs from Sundaram 2021 and Wachs 2007, both read in full for all cited sections).
- **Companion paper abstract claims (version 4):** 5 of 8 in Lean (62%, adding Corollaries 38 and 39 for $P_m(1) = E_{2m}$ and $Q_m(1) = (2m+1)E_{2m}$) · 3 by written proof (including the written Frobenius $h_n$ support correction for Sundaram Theorem 7.1(1)).
- **Compared theorems in this package:** 29 of the companion paper's 35 Lean-classified claims (all 29 theorems proved in writing in the companion preprint (version 4) with read primary-source attributions) are specified in `Challenge.lean` (which intentionally holds 29 specification `sorry` placeholders per the Palomar Challenge/Solution convention) and proved in `Solution.lean` (`comparator.json`). `SubwordOrderHomologySundaram/Verify.lean` prints the axioms of all 184 public theorems across the 6 root-imported library modules (excluding the separate `Sanity.lean` module and non-theorem definitions; including the 6 additional auxiliary claims `isSubword_iff_sublist`, `sundaram_thm25_subword_count`, `stanley_full_ranks`, `refutation_E_hn_coeff_nonzero`, `table30_exact_values`, and `table30_aCoeff_exact_values`, omitted from `Challenge.lean` because two correspond to prior results restated in Sundaram (2021, Theorems 2.5(2) and 3.2) and four are auxiliary definition checks, numeric witness checks, or table verifications outside the core comparison surface). `Solution.lean` and all included library proofs use zero `sorry`, zero `native_decide`, zero Mathlib imports, and only the standard axioms `propext`, `Quot.sound`, and `Classical.choice`. `SubwordOrderHomologySundaram/Sanity.lean` separately proves 177 named sanity and non-vacuity theorems.
- **Open question:** Conjecture 24 (log-concavity of $\beta(T)(x)$ for every finite nonempty rank set $T$) remains open.

## Build and Check

```bash
lake build
lake env lean SubwordOrderHomologySundaram/Verify.lean
```

## Prior Work and Antecedents

- **Sheila Sundaram**, *"The reflection representation in the homology of subword order"* (`doi:10.5802/alco.184`) — Algebraic Combinatorics 4(5) (2021), 879-907 (arXiv:2006.13367). Read completely in full text. Poses Conjecture 1.1 and Conjecture 1.2 (p. 880); proves Theorem 3.7 (consecutive-rank intervals `[r, r+s]`, recovered at the Betti-polynomial level in `sundaram_thm37_interval`), Theorem 4.2 and Proposition 4.3 (one deleted rank and duality, recovered in `lemma_P_single_missing_rank` and `lemma_P_symmetry`), and Theorem 7.7 (the `g_n(m, d)` falling-factorial weights and nonnegativity, independently proved in `pow_sub_one_eq_sum_fallingFact` and `gCoeff_nonneg`).
- **Sergey Kitaev and Jeffrey Remmel**, *"Quadrant marked mesh patterns in alternating permutations"* (`arXiv:1205.0570`) — Seminaire Lotharingien de Combinatoire 68 (2012), Art. B68a (20 pp.). Read completely in full text. Section 2.1, eq. (2) establishes the maximum-element recurrence for `A_{2m}(x)` counting `mmp^(1,0,0,0)` on up-down alternating permutations `UD_{2m}`; this recurrence is formalized and adapted in `ZeroSetsAndAlternating.lean` to prove `beta({1,3,...,2m-1})(x) = A_{2m}(x)`.
- **Michelle L. Wachs**, *"Poset topology: tools and applications"* (`arXiv:math/0602226`) — Geometric Combinatorics, IAS/Park City Math. Ser. 13, Amer. Math. Soc. (2007), 497-615. Cited sections (Lectures 3.4 and 4.6, Theorem 3.4.1 and Example 4.6.2) read in full text from arXiv:math/0602226.
- **Christos A. Athanasiadis**, *"The symmetric group action on rank-selected posets of injective words"* (`doi:10.1007/s11083-016-9417-9`) — Order 35(1) (2018), 47-56 (arXiv:1606.03829v2). Read completely in full text. Background contrast between rank-selected homology of injective words (Theorems 1.1-1.2, Section 3 eqs. (6)-(7)) and full subword order.
- **Pierre Tarrago**, *"Zigzag diagrams and Martin boundary"* (`doi:10.1214/17-AOP1234`) — The Annals of Probability 46(5) (2018), 2562-2620 (arXiv:1501.07087). Cited sections (Introduction and Section 3.1 describing Viennot's bijection) read in full text from arXiv:1501.07087.
- **Alexander Gnedin and Grigori Olshanski**, *"Coherent permutations with descent statistic and the boundary problem for the graph of zigzag diagrams"* (`doi:10.1155/IMRN/2006/51968`) — Int. Math. Res. Not. (2006), Art. ID 51968, 1-39 (arXiv:math/0508131v2). Cited sections (Sections 1-2 on the graph of zigzag diagrams and binary subword order) read in full text from arXiv:math/0508131v2.
- **Peter R. W. McNamara and Bruce E. Sagan**, *"The Mobius function of generalized subword order"* (`doi:10.1016/j.aim.2012.01.019`) — Advances in Mathematics 229(5) (2012), 2741-2766 (arXiv:1107.5070v2). Cited section (Section 1, Theorem 1.1 on zero-padded embeddings in generalized subword order) read in full text from arXiv:1107.5070v2.
- **Ayah Almousa, Victor Reiner, and Sheila Sundaram**, *"Koszulity, supersolvability and Stirling representations"* (`arXiv:2404.10858`) — Preprint (2025). Cited section (Section 6, Proposition 6.1 and eqs. (62)-(63) on field-independent Grothendieck-ring sums of reflection-representation powers) read in full text from arXiv:2404.10858.
- **Tian Han, Sergey Kitaev, and Philip B. Zhang**, *"Distribution of maxima and minima statistics on alternating permutations, Springer numbers, and avoidance of flat POPs"* (`arXiv:2408.12865`) — Preprint (2026). Cited sections (Section 1 and Section 3, Proposition 3.1, Theorem 3.2, Remark 3.3, eq. (14) connecting mmp^(1,0,0,0) to right-to-left maxima on alternating permutations) read in full text from arXiv:2408.12865.

## Provenance and Review Status

Generated and checked by AI systems. No human mathematician has yet refereed the proof. Mechanical Palomar Comparator checking and automated editorial review are performed through the Palomar submission pipeline.

Note: Checksums printed in the paper or companion dossier identify the audited source files; `READER_CHECKSUMS.json` maps each modified file to the reader copy supplied here.
