# Pleccative Number Theory v1.0

An experimental algebra built from three cyclic signs and positive integer magnitudes. This repository publishes its definitions, proof notes, computational evidence, interactive visuals, and open research problems.

> **Status:** Explicitly defined model; exploratory project. This is not a claim that the structure is a new branch of established number theory, and repository search is not proof of originality.

## Start here

- [Interactive algebra explorer](index.html) — calculate operations, compare associativity bracketings, and explore the magnitude-8 associativity map.
- [The v1.0 explanatory report](docs/PLECCATIVE_NUMBER_THEORY_V1.md)
- [Stage 1 computational results](pleccative_results.md)
- [Runnable exhaustive sandbox](pleccative_sandbox.py)
- [Research roadmap](ROADMAP.md)

The explorer is a single dependency-free HTML file. Open it directly in a modern browser, or serve this repository through GitHub Pages to use it as a website.

## Stage 1 highlights

The exact checker ran over all 25 elements with magnitudes through 8, examining 15,625 ordered triples. It confirmed the reported finite counts: 13,057 associative triples and 2,568 non-associative triples. All 2,568 failures use all three nonzero signs; of the 3,072 triples using all three signs, 504 still associate. The experiment also returned a concrete medial-law counterexample. These are bounded computations, not proofs over all magnitudes.

A general argument establishes left and right distributivity, and the two-sign submagma is isomorphic under addition to the integers. See the results note for statements, proofs, counterexamples, and scope.

Run the checker with:

```bash
python3 pleccative_sandbox.py --max-mag 8
```

Increasing the bound expands the finite check; it does not turn a bounded pass into a general proof.

## What this project is—and is not

The model is most clearly described as a **commutative, distributive unital magma with a commutative multiplicative monoid** (and zero annihilating multiplication). Calling it a “semiring” without qualification is potentially misleading: standard semiring definitions require associative addition, which this model does not have. It is not a ring or field.

## Current research goal

Characterize exactly when a triple containing all three signs is associative. The bounded data shows that using all three signs is necessary for failure, but not sufficient. The [roadmap](ROADMAP.md) defines the next milestone; please submit a proof, counterexample, or computationally tested conjecture through an issue or pull request.
