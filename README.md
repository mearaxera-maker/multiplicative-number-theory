# Pleccative Number Theory v1.0

An experimental algebra built from three cyclic signs and positive integer magnitudes. This repository presents the proposed rules, explains what follows from them, and invites careful mathematical and computational review.

> **Status:** Explicitly defined model; exploratory project. This is not a claim that the structure is a new branch of established number theory, and the exact-name repository search is not proof of originality.

## Start here

- **[The v1.0 report](docs/PLECCATIVE_NUMBER_THEORY_V1.md)** — definitions, examples, theorem sketches, terminology, and ways to contribute.

## The idea in brief

Every nonzero element is a pair `s[m]`: a sign `s` from the cyclic group `C3 = {+, -, |}` and a positive integer magnitude `m`. Multiplication multiplies signs in `C3` and magnitudes as integers. Addition is deliberately different from ordinary integer or complex addition: equal signs add magnitudes; different signs cancel when magnitudes match, otherwise the larger magnitude's sign remains with the difference as magnitude.

This produces an unusual combination: multiplication is associative and commutative, while addition is commutative but not associative. Distributivity still holds.

## What this project is—and is not

The model is most clearly described as a **commutative, distributive unital magma with a commutative multiplicative monoid** (and zero annihilating multiplication). Calling it a “semiring” without qualification is potentially misleading: standard semiring definitions require associative addition, which this model does not have. It is not a ring or field.

The project is a proposal to explore and formalize a rule-defined algebra—not a claim that its terminology or construction is historically unprecedented. See the report for the exact non-associativity witness and a proof sketch of distributivity.

## Help shape it

Contributions that would make this project stronger include checking every claimed law, formalizing the model in Lean or another proof assistant, writing a small exhaustive reference implementation, finding useful visualizations or examples, and improving the terminology and references. Please explain assumptions and distinguish verified results from conjecture when opening an issue or pull request.
