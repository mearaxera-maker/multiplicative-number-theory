# Pleccative Number Theory

![Pleccative — three signs, one precise boundary](social-preview.svg)

### A three-sign algebra with non-associative addition and distributive multiplication.

Pleccative is an explicitly defined algebraic model built from a cyclic group of three sign labels and positive-integer magnitudes. Its addition is commutative but non-associative. Its multiplication is a commutative monoid operation that distributes over addition.

The central question is no longer merely *whether* associativity fails. We now have an exact answer to **when it fails**.

[**Open the research site →**](index.html) · [Explore the model](model.html) · [Read the theorem](theorem.html) · [Try worked examples](examples.html)

The site now has dedicated pages for the [model](model.html), [theorem](theorem.html), [worked examples](examples.html), [computational evidence](evidence.html), [related literature](related-work.html), [formalization plan](formalization.html), and [FAQ](faq.html). A separate [social preview artwork](social-preview.svg) is included as the source for the published PNG.

---

## The result in one line

For three nonzero elements with pairwise distinct signs, in their given order, let x = s[a], y = t[b], and z = u[c]. Then

**(x ⊕ y) ⊕ z = x ⊕ (y ⊕ z) if and only if b ≥ a + c.**

The middle magnitude controls the boundary. If it equals the sum of the outer magnitudes, both bracketings are zero. If it is larger, both produce the middle sign with the remaining difference. If it is smaller, the bracketings differ.

Triples involving zero or at most two distinct nonzero signs always associate.

## Why this is interesting

The operation rules are compact:

- **Three cyclic signs:** C₃ = {+, −, |}, with cyclic sign multiplication.
- **Positive integer magnitudes:** each nonzero element has one sign and one magnitude.
- **Dominant-magnitude addition:** equal signs add magnitudes; distinct signs cancel by subtracting the smaller magnitude from the larger.
- **Cyclic multiplication:** signs multiply in C₃, magnitudes multiply in the positive integers.

The result is a deliberately non-classical combination: addition is not associative, but multiplication remains associative and distributes over it. It is not a classical ring, field, or ordinary semiring.

**Classification matters:** Dawood and Megahed (2023, Definition 2.9) define an *additively non-associative semiring* (`+-NA semiring`) using the same broad package of laws: multiplicative monoid, bilateral distributivity, absorbing zero, and commutative non-associative addition with identity. Pleccative satisfies those displayed conditions. It is also a **distributive magma** in the broad sense used by López-Permouth and Rowen (2018). The particular three-sign construction and its associativity theorem are the focus here; see the [related-work note](docs/RELATED_WORK.md).

## Exact counts, not just a single example

For a magnitude bound N:

| Quantity | Exact count |
|---|---:|
| All ordered triples | (3N + 1)³ |
| Triples using all three signs | 6N³ |
| Associative triples using all three signs | N³ − N |
| Non-associative triples | 5N³ + N |

At N = 8, this gives 15,625 ordered triples, 13,057 associative triples, and 2,568 non-associative triples. Of the 3,072 triples using all three signs, exactly 504 associate.

The formula is a mathematical consequence of the classification theorem. The Python tests independently check the implementation over finite ranges.

## Explore the model

| Start here | What you will find |
|---|---|
| [Research site](index.html) | Landing page, live operations, theorem overview and navigation |
| [Model page](model.html) | Definitions and the two operations |
| [Theorem page](theorem.html) | Necessary-and-sufficient associativity criterion |
| [Worked examples](examples.html) | Step-by-step arithmetic and boundary cases |
| [Evidence page](evidence.html) | Computational checks and reproducibility |
| [FAQ](faq.html) | Direct reader questions |
| [v1.0 specification](docs/PLECCATIVE_NUMBER_THEORY_V1.md) | Carrier, notation, operations, algebraic laws and terminology |
| [Associativity classification](research/ASSOCIATIVITY_CLASSIFICATION.md) | The iff theorem, proof, and closed-form counts |
| [Computational results](pleccative_results.md) | Exact bounded checks, counterexamples and reproducibility |
| [Python sandbox](pleccative_sandbox.py) | Dependency-free reference implementation and exhaustive checker |
| [Regression tests](tests/test_pleccative.py) | Tests for the operations and associativity criterion |
| [Related work](docs/RELATED_WORK.md) | Established terminology and the current novelty boundary |
| [Discoverability plan](docs/DISCOVERABILITY_AND_REACH.md) | Search intent, metadata and ways to reach relevant readers |
| [Research roadmap](ROADMAP.md) | Completed work and the next proof-assistant milestone |
| [Contribution guide](CONTRIBUTING.md) | How to submit evidence, counterexamples and proofs |

## Reproduce the checks

Requires Python 3.10 or newer. The checker and regression suite use only the Python standard library.

```bash
python3 pleccative_sandbox.py --max-mag 8
python3 -m unittest discover -s tests -v
```

A finite pass is evidence only for the tested range. A finite counterexample can disprove a universal identity. The universal associativity criterion is supported by the written proof, not inferred from the test bound.

## Research status

| Area | Status |
|---|---|
| Explicit v1.0 model | Defined |
| Distributivity | Proved from the definitions |
| Associativity on at most two signs | Proved via an isomorphism with (Z, +) |
| Three-sign associativity criterion | Proved; see the dedicated proof |
| Closed-form finite counts | Derived from the theorem |
| Executable reference implementation | Available |
| Regression suite | Available; finite implementation checks |
| Lean / proof-assistant formalization | Next major milestone |
| Initial related-work scan | Completed; wider literature review remains open |

## Scope and intellectual honesty

This repository presents an explicit algebraic model and investigates its properties. It does **not** claim that the model is a new branch of established number theory or that the construction has historical priority. Search results and an absence of exact-name matches cannot establish originality. A serious novelty claim would require a documented review of the mathematical literature and comparison with established non-associative and distributive structures.

The project distinguishes definitions, mathematical proofs, machine-checked proofs, bounded computations, conjectures and literature notes. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

Citation metadata is provided in [CITATION.cff](CITATION.cff). The repository URL is:

`https://github.com/mearaxera-maker/multiplicative-number-theory`

---

*Define precisely. Test exhaustively. Prove generally. Formalize independently.*
