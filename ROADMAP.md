# Research roadmap

This roadmap separates proved statements from finite evidence and keeps the next open question concrete.

## Stage 1 — computational exploration (complete)

- [x] Add an executable finite checker for the v1.0 operations.
- [x] Exhaustively check pairs and triples through magnitude 8 and record the results in [Stage 1 results](pleccative_results.md).
- [x] Confirm a medial-law counterexample.
- [x] Prove distributivity from the operation definitions.
- [x] Prove every two-sign additive submagma is isomorphic to `(Z,+)`.
- [x] Use that theorem to show any non-associative triple must use all three signs.
- [x] Correct the finite-submagma, ordinary Q-algebra embedding, and first-order categoricity roadmap items.

## Stage 2 — characterize associativity (active)

**Problem:** Give a necessary and sufficient condition, stated in terms of the signs and magnitudes of `x`, `y`, and `z`, for

`(x+y)+z = x+(y+z)`.

The condition must cover zero entries, repeated signs, equal magnitudes, and all permutations of the three signs. It should explain why triples using at most two nonzero signs always associate, while some triples using all three signs associate and others do not.

**Acceptance criteria:**

- State a precise iff criterion for arbitrary positive magnitudes, not just a pattern observed up to a finite bound.
- Prove both directions directly from the piecewise addition rule.
- Check the criterion against the exhaustive data through magnitude 8, including all 3,072 triples using all three signs.
- Add minimal counterexamples for boundary cases and update the results note.

A bounded search can help discover the criterion, but is not a proof of it.

## Deferred / closed directions

- **Finite additive submagmas:** closed by the repeated-sum argument; no enumeration needed.
- **Embedding into ordinary Q-algebras preserving addition:** impossible because their additive operation is associative and Pleccative addition is not.
- **Proof-assistant formalization:** defer as the immediate milestone; first settle the exact associativity criterion, then formalize the definitions and laws.

## Formalization caveat

A first-order Peano Arithmetic magnitude sort is not categorical; it has nonstandard models. To claim categoricity, specify the standard natural numbers externally or use full second-order Peano axioms. The intended explicit set model remains well-defined, but a first-order axiomatization may describe additional models.

## Contribution standard

Label results as one of: definition, proof, machine-checked proof, bounded computation, or conjecture. For computational claims, include the exact command, bounds, and output or a reproducible script.