# Research roadmap

The roadmap records what has been established, what has only been checked over a finite range, and what remains genuinely open. A green checkbox does not mean a proof-assistant verification unless that is stated explicitly.

## Stage 1 — define and explore the model (complete)

- [x] Define the carrier, three cyclic sign labels, zero, and the two operations.
- [x] Publish the v1.0 explanatory specification.
- [x] Implement a dependency-free Python reference model.
- [x] Exhaustively check pairs and triples through magnitude 8.
- [x] Record the associator outcome counts and minimal counterexamples.
- [x] Establish left and right distributivity directly from the definitions.
- [x] Identify each two-sign additive submagma with the ordinary additive group (Z, +).
- [x] Prove that any non-associative triple must use all three nonzero signs.
- [x] Close the finite-additive-submagma and ordinary Q-algebra embedding questions.
- [x] Clarify the first-order categoricity caveat and the nonstandard status of the label “magma-semiring”.

**Evidence:** [Stage 1 computational results](pleccative_results.md), [reference implementation](pleccative_sandbox.py), and [v1.0 specification](docs/PLECCATIVE_NUMBER_THEORY_V1.md).

## Stage 2 — classify three-term associativity (complete)

**Theorem.** If x = s[a], y = t[b], and z = u[c] have three pairwise distinct signs, then

**(x ⊕ y) ⊕ z = x ⊕ (y ⊕ z) if and only if b ≥ a + c.**

If a triple contains zero or uses at most two distinct nonzero signs, it always associates.

- [x] State the criterion for arbitrary positive integer magnitudes.
- [x] Prove the two-sign case using the isomorphism with (Z, +).
- [x] Derive exact expressions for both bracketings in the three-sign case.
- [x] Prove necessity and sufficiency, including equality boundaries.
- [x] Check all six sign orders over a finite magnitude box in the regression suite.
- [x] Derive the closed-form counts for every magnitude bound N.
- [x] Document the proof and update the interactive explanation.

**Evidence:** [Associativity classification and proof](research/ASSOCIATIVITY_CLASSIFICATION.md). The Python test is an implementation cross-check; it is not the proof of the universal statement.

## Stage 3 — machine-checked formalization (next)

The next major milestone is to encode the definitions and prove the core results in Lean 4 (or another proof assistant).

- [ ] Choose an explicit representation: an inductive zero/nonzero carrier, or a product carrier with a distinguished zero.
- [ ] Define the sign type as a three-element cyclic group.
- [ ] Define positive magnitudes and prove the required order/subtraction lemmas.
- [ ] Define addition and multiplication without relying on overloaded informal notation.
- [ ] Prove additive commutativity and the zero identity.
- [ ] Prove multiplicative associativity, commutativity, identity and zero absorption.
- [ ] Prove both distributive laws.
- [ ] Prove the two-sign associativity lemma.
- [ ] Formalize the three-sign iff criterion, including its boundary cases.
- [ ] Reproduce the closed-form finite-count theorem where practical.
- [ ] Add a documented build command and continuous integration for the proof project.

**Acceptance standard:** a clean proof-assistant build from a pinned toolchain, with no untrusted placeholders or admitted theorem statements in the claimed results.

## Stage 4 — structural questions and generalization

These are research questions, not established claims.

- [ ] Derive a compact associator-defect description that is useful beyond the three-term theorem.
- [ ] Classify automorphisms of the full two-operation structure, distinguishing named-sign and unnamed-sign signatures.
- [ ] Study homomorphisms into other non-associative additive structures.
- [ ] Characterize substructures closed under both operations, not only under addition.
- [ ] Determine which identities weaker than associativity survive (and which fail).
- [ ] Generalize the magnitude set beyond positive integers. State the minimum order, subtraction, and multiplication compatibility assumptions explicitly.
- [ ] Investigate whether the model belongs to an already studied class of distributive non-associative algebras.

## Stage 5 — related work and exposition

- [ ] Search the mathematical literature for close constructions and established terminology.
- [ ] Compare the model with non-associative rings, distributive magmas, quasirings, near-rings, and related systems only where the axioms genuinely match.
- [ ] Record relevant papers, definitions, theorem numbers and exact points of similarity/difference.
- [ ] Revise terminology and novelty claims in light of the literature review.
- [ ] Prepare a self-contained technical note suitable for external mathematical review.

## Important formalization caveat

First-order Peano Arithmetic does not characterize the standard natural numbers up to isomorphism; it has nonstandard models. The explicit set model over the ordinary positive integers is well-defined. A first-order axiomatization using only PA need not be categorical. State the intended magnitude structure explicitly, or use a foundational setting that supports the intended interpretation.

## Evidence labels

Use the labels defined in [CONTRIBUTING.md](CONTRIBUTING.md): **definition**, **proof**, **machine-checked proof**, **bounded computation**, **conjecture**, and **literature note**. Never promote a finite test to a universal proof.
