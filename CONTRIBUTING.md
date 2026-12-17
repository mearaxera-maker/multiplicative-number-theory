# Contributing to Pleccative

Thank you for taking the rules seriously enough to test them. Mathematical criticism, counterexamples, independent implementations, formal proofs, and careful questions are all welcome.

## Start with the model

Read these in order:

1. [The v1.0 specification](docs/PLECCATIVE_NUMBER_THEORY_V1.md)
2. [The associativity classification](research/ASSOCIATIVITY_CLASSIFICATION.md)
3. [The research roadmap](ROADMAP.md)
4. [The computational results](pleccative_results.md)

The definitions are the source of truth. If an implementation disagrees with them, fix the implementation—not the mathematics by silently changing a rule.

## Evidence labels

Every substantive claim should be identified as one of:

- **Definition** — part of the stated model.
- **Proof** — a mathematical argument intended to cover the full stated domain.
- **Machine-checked proof** — verified by a proof assistant or comparable trusted checker.
- **Bounded computation** — exhaustive only over an explicitly stated finite range.
- **Conjecture** — not yet proved or disproved.
- **Literature note** — a claim about related work that must include traceable references.

A finite test can discover a counterexample, but a finite pass cannot establish a universal theorem. Keep the tested bound, exact command, and relevant output with every computational result.

## Reporting a counterexample

Include:
- the exact operation definitions and version being tested;
- the smallest counterexample you found, if known;
- the two expressions with their parentheses preserved;
- the computed result of each expression;
- a short reproducible script or test.

For example, report \`(x ⊕ y) ⊕ z\` and \`x ⊕ (y ⊕ z)\` separately. Do not flatten a non-associative expression into an unparenthesized sum.

## Code and pull requests

- Keep the core implementation dependency-free unless a dependency is necessary.
- Add regression tests for every reported bug or new theorem.
- Run \`python3 -m unittest discover -s tests -v\` before submitting.
- Keep documentation, tests, and implementation in sync.
- Do not describe the model as a ring, field, or standard semiring.
- Do not claim originality or historical priority without a real literature review.

Small, focused pull requests are easier to review than broad rewrites. Explain what changed, what evidence supports it, and what remains open.
