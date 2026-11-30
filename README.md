# Descent-Counting Polynomial Identity, Zero-Set Expansion, Kitaev–Remmel Identification, and Algebraic Cores for Sundaram's Subword-Order Conjectures 1.1 and 1.2 (Lean 4 Formalization)

Pure core Lean 4 (zero Mathlib imports) formalization packaged for the Palomar Registry.

- **Author / Maintainer:** Tyler B. Hughes
- **Companion page:** https://mathdiscoveries.org/results/subword-order-homology-sundaram
- **Repository:** https://github.com/mathdiscoveries/subword-order-homology-sundaram
- **License:** Apache-2.0

## Verification Scope

- **Companion paper main results (version 4):** 3 of 5 in Lean (60%: Theorem 1 descent-counting polynomial identity, Theorem 4 zero-set positive expansion, and Theorem 5 universal Kitaev–Remmel odd-rank identification) · 2 by written proof (Theorems 2 and 3 resolving Sheila Sundaram's 2021 Conjectures 1.1 and 1.2 using cited homology inputs from Sundaram 2021, Wachs 2007, Stanley 1982 `[to check]`, Björner 1990 `[to check]`, and Björner–Wachs 1983 `[to check]`).
- **Companion paper abstract claims (version 4):** 5 of 8 in Lean (62%, adding Corollaries 38 and 39 for $P_m(1) = E_{2m}$ and $Q_m(1) = (2m+1)E_{2m}$) · 3 by written proof (including the written Frobenius $h_n$ support correction for Sundaram Theorem 7.1(1)).
- **Compared theorems in this package:** 29 of the companion paper's 35 Lean-classified claims (all 29 theorems proved in writing in the companion preprint (version 4) with read primary-source attributions) are exposed in `Challenge.lean` and proved in `Solution.lean` (`comparator.json`). `SubwordOrderHomologySundaram/Verify.lean` prints the axioms of all 184 public theorems in the included library (including the 6 additional auxiliary claims `isSubword_iff_sublist`, `sundaram_thm25_subword_count`, `stanley_full_ranks`, `refutation_E_hn_coeff_nonzero`, `table30_exact_values`, and `table30_aCoeff_exact_values`, omitted from `Challenge.lean` because two correspond to results of Björner 1990 `[to check]` and four are auxiliary definition checks, numeric witness checks, or table verifications outside the core comparison surface), with zero `sorry`, zero `native_decide`, zero Mathlib imports, and only the standard axioms `propext`, `Quot.sound`, and `Classical.choice`.
- **Open question:** Conjecture 24 (log-concavity of $\beta(T)(x)$ for every finite nonempty rank set $T$) remains open.

## Build and Check

```bash
lake build
lake env lean SubwordOrderHomologySundaram/Verify.lean
```

## Provenance and Review Status

Generated and checked by AI systems built and directed by Tyler B. Hughes. No human mathematician has yet refereed the proof. Independent mechanical Lean checking and automated editorial review are performed through the Palomar submission pipeline.
