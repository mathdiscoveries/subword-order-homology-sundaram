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
- **Anders Bjorner**, *"The Mobius function of subword order"* (`Zbl 0706.06007`) — In Invariant Theory and Tableaux, IMA Vol. Math. Appl. 19, Springer (1990), 118-124. Cited in the companion preprint as secondary background via Sundaram (2021) for dual CL-shellability of intervals of subword order and the word count (paywalled original edition; unread).
- **Anders Bjorner and Michelle L. Wachs**, *"On lexicographically shellable posets"* (`doi:10.1090/S0002-9947-1983-0690055-6`) — Trans. Amer. Math. Soc. 277 (1983), 323-341. Cited in the companion preprint as secondary background via Wachs (2007) for rank selection preserving CL-shellability (original publisher PDF unavailable; unread).
- **Leonard Carlitz and Richard Scoville**, *"Generating functions for certain types of permutations"* (`doi:10.1016/0097-3165(75)90038-2`) — J. Combin. Theory Ser. A 18(3) (1975), 262-275. Cited in the companion preprint as secondary historical background via Han, Kitaev, and Zhang (2026) for the generating function `(sec t)^q` on even down-up alternating permutations (paywalled original edition; unread).
- **Richard P. Stanley**, *"Some aspects of groups acting on finite posets"* (`doi:10.1016/0097-3165(82)90017-6`) — J. Combin. Theory Ser. A 32 (1982), 132-161. Cited in the companion preprint as secondary background via Sundaram (2021) for Stanley's rank-selected homology formula on Cohen-Macaulay posets with a group action (paywalled original edition; unread).
- **Gerard Viennot**, *"Maximal chains of subwords and up-down sequences of permutations"* (`doi:10.1016/0097-3165(83)90035-3`) — J. Combin. Theory Ser. A 34 (1983), 1-14 (`Zbl 0518.05006`). Cited in the companion preprint as secondary background via Gnedin-Olshanski (2006), Tarrago (2018), and Sundaram (2021) for maximal chains of subword order and up-down sequences of permutations (paywalled original edition; unread; whether it contains the descent-counting identity remains unsettled).
- **Anders Björner and Richard P. Stanley**, *"An analogue of Young's lattice for compositions"* (`arXiv:math/0508043`, 2005) — Composition-poset rank-selection shellability (`n = 2` analogue) logged in the companion prior-work search.
- **Yunlong Du (杜云龙)**, *"Three Proofs of an Identity Involving Stirling Numbers of the Second Kind"*, *Advances in Applied Mathematics* 14 (2025) (`https://doi.org/10.12677/aam.2025.141009`) — Cites Sundaram (2021) on Stirling-number identity (24); logged in the companion prior-work search.
- **Sergi Elizalde, Phil Hanlon, and Patricia Hersh**, *"Complexes of pattern-avoiding injective words"* (`arXiv:2610.07303`, 2026) — Complexes of pattern-avoiding injective words logged in the companion prior-work search.

## Provenance and Review Status

Generated and checked by AI systems. No human mathematician has yet refereed the proof. Mechanical Palomar Comparator checking and automated editorial review are performed through the Palomar submission pipeline.

Note: Checksums printed in the paper or companion dossier identify the audited source files; `READER_CHECKSUMS.json` maps each modified file to the reader copy supplied here.
