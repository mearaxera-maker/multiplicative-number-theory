# Pleccative Number Theory v1.0: explanatory report

## Executive summary

Pleccative Number Theory v1.0 defines a set of signed positive magnitudes together with two operations. Each nonzero element has one of three cyclic signs and a positive integer magnitude. Multiplication follows the cyclic group on signs and ordinary multiplication on magnitudes. Addition uses a dominant-magnitude cancellation rule.

The result is intentionally unusual: multiplication is a commutative monoid operation, but addition is **not associative**. The structure is distributive nonetheless. It is therefore not a ring, field, or semiring under the usual definitions that require associative addition. A precise, safer description is a commutative unital magma under addition, with a commutative multiplicative monoid, a shared zero, and distributive multiplication.

This report explains the proposed model, shows why its headline properties hold, and marks the distinction between an explicit mathematical model and a claim of novelty.

## 1. Why explore this?

The central experiment is simple to state and rich enough to test: what algebraic behavior results when a three-cycle of signs is paired with positive integer magnitudes, and unlike signs cancel by comparing magnitudes? The rule is compact, easy to compute, and produces a concrete failure of additive associativity without sacrificing distributivity.

That makes the model suitable for exploratory work: small proof-assistant formalizations, exhaustive tests over bounded magnitudes, operation visualizations, and comparison with familiar algebraic structures. The value of the project is in making the rules precise and inviting scrutiny—not in presenting a result as established or unprecedented before a literature review.

## 2. Carrier and notation

Let the cyclic group be

\[
C_3=\{1,a,a^2\},\qquad a^3=1.
\]

Name its elements `+ := 1`, `- := a`, and `| := a^2`. These are **labels for group elements**, not ordinary integer signs. Their multiplication is:

| `·` | `+` | `-` | `|` |
|---|---|---|---|
| `+` | `+` | `-` | `|` |
| `-` | `-` | `|` | `+` |
| `|` | `|` | `+` | `-` |

In particular, `(-)(-) = |`, `(-)(|) = +`, and `(|)(|) = -`. Adjoin an absorbing sign `⊥` for the zero element.

The underlying set is the disjoint union

\[
\mathbb P=\{0\}\sqcup(C_3\times\mathbb N_{>0}).
\]

Write `s[m]` for `(s,m)`. Thus every element is either `0`, or is uniquely represented as `s[m]` for one `s ∈ C3` and one positive integer `m`. Define `σ(0)=⊥`, `|0|=0`, and for nonzero `s[m]`, define `σ(s[m])=s` and `|s[m]|=m`.

The brackets are notation for a pair; `s[m]` is not exponentiation. In formal code, names such as `Plus`, `Minus`, and `Bar` avoid overloading arithmetic punctuation.

## 3. Operations

### Multiplication

Zero is absorbing: `0x = x0 = 0`. For nonzero elements,

\[
s[m]\cdot t[n]=(st)[mn].
\]

The identity is `(+)[1]`. Multiplication is associative and commutative because both the `C3` group operation and positive-integer multiplication are associative and commutative.

### Addition

Zero is an identity: `0+x=x+0=x`. For nonzero elements with the same sign,

\[
s[m]+s[n]=s[m+n].
\]

For distinct signs `s ≠ t`,

\[
s[m]+t[n]=\begin{cases}
0 & m=n,\\
s[m-n] & m>n,\\
t[n-m] & n>m.
\end{cases}
\]

This rule is symmetric in the two operands, so addition is commutative. It is not ordinary signed arithmetic: the sign labels belong to `C3`, and the rule is defined here rather than inherited from the real or complex numbers.

## 4. Core properties

### Addition is not associative

The same three elements give different answers under different bracketings:

\[
((+)[1]+(-)[1])+(|)[1]=(|)[1],
\]

because the first pair sums to zero, while

\[
(+)[1]+((-)[1]+(|)[1])=(+)[1].
\]

Therefore addition is not associative. Consequently, this structure is not an additive group or a ring.

### Additive inverses are not unique; cancellation fails

For any nonzero `s[m]`, each of the two other signs at magnitude `m` adds to zero. For example,

\[
(+)[1]+(-)[1]=0=(+)[1]+(|)[1].
\]

Thus there is no unique additive inverse, and additive cancellation fails.

### Multiplication and units

Multiplication is associative, commutative, and has identity `(+)[1]`. Its units are exactly the three elements `s[1]`: each sign has an inverse in `C3`, while a positive integer magnitude has a multiplicative inverse among positive integers only when it is `1`.

There are no zero divisors. A product of two nonzero elements has positive magnitude `mn`, so it cannot be zero; hence `xy=0` exactly when `x=0` or `y=0`.

### Distributivity

For a fixed nonzero `t[k]`, multiplication sends each nonzero `s[m]` to `(ts)[km]`. Multiplying signs by `t` permutes `C3`, so it preserves whether two signs are equal or distinct. Multiplying magnitudes by `k>0` preserves equality and order, and scales differences by `k`. Therefore this map preserves each branch of the addition rule, including the equal-magnitude cancellation case, and sends zero to zero. It follows that

\[
a(b+c)=ab+ac.
\]

The zero multiplier case is immediate, and commutativity of multiplication gives right distributivity as well.

This is distributivity over a **non-associative** addition. It does not make the structure a semiring under definitions that require addition to be associative.

### Cubes

For nonzero `x=s[m]`,

\[
x^3=(s^3)[m^3]=(+)[m^3],
\]

because every element of `C3` has cube `+`. Also `0^3=0`.

### Bracketed sums must be evaluated recursively

There is no parenthesization-independent reduction rule for an arbitrary finite multiset of terms: addition is non-associative. The multiset `{(+)[1],(-)[1],(|)[1]}` evaluates to different results under the two bracketings shown above. To decide equality for a particular expression, evaluate it recursively using its given parentheses, then compare the resulting normal forms (`0` or a unique `s[m]`).

## 5. Classification and terminology

The explicit model has:

- an additive identity and commutative, non-associative addition;
- a commutative multiplicative monoid with identity `(+)[1]`;
- zero absorbing for multiplication;
- left and right distributivity;
- nonunique additive inverses and failed additive cancellation;
- no zero divisors.

The structure is not a classical semiring, ring, or field because its addition is not associative. However, there is established terminology for this broader kind of object.

Dawood and Megahed (2023), in Definition 2.9 of their paper on interval automatic differentiation, define an **additively non-associative semiring** (abbreviated `+-NA semiring`). Their displayed conditions require a multiplicative monoid, left and right distributivity, an absorbing zero for multiplication, and a commutative non-associative addition with identity zero. The Pleccative operations satisfy those conditions. The paper's own interval-differentiation construction is a different algebra; the relevant point here is its general Definition 2.9, not an identity of the two models.

The structure also fits the broad label **distributive magma** used by López-Permouth and Rowen (2018) for sets with two operations where one distributes over the other. “Commutative distributive magma-semiring” remains an informal project label, not a standard name. See the [related-work note](RELATED_WORK.md) for citations and scope.

It is not a field, ring, or classical semiring in the usual associative-addition sense.

## 6. Formalization notes

A many-sorted first-order presentation can make the carrier, `C3`, `C3^⊥`, and `N0` explicit, with functions for sign, magnitude, addition, and multiplication. It should state the unique nonzero decomposition and encode the piecewise operation rules exactly. Peano arithmetic can specify the magnitude sort.

The construction is an explicit model of the stated definitions, so those definitions are consistent relative to the ordinary foundations used to define the sets and operations. A proof-assistant development would be valuable for checking the laws mechanically and for clarifying the exact axiom signature. The model's existence does not establish that the construction is novel or that it constitutes a new branch of classical number theory.

## 7. Prior-art note

An initial literature scan identified established classes relevant to the model: the additively non-associative semiring class defined by Dawood and Megahed (2023), and the broader “distributive magma” terminology used by López-Permouth and Rowen (2018). These sources establish that the general combination of non-associative addition and distributive multiplication is not itself unprecedented. They do not, from the material compared so far, identify the exact Pleccative carrier, dominant-magnitude operation, or the position-sensitive criterion proved in this project. That narrower novelty question remains open and requires a systematic literature review. See [RELATED_WORK.md](RELATED_WORK.md).

## 8. Open questions and ways to contribute

- Independently verify the distributivity proof and search for any overlooked edge case.
- Formalize the carrier and laws in Lean, Rocq, Isabelle, or another proof assistant.
- Build a small reference implementation and exhaustive finite-bound tests for all operation pairs and selected triples.
- Visualize addition and multiplication tables, sign cycles, and non-associativity witnesses.
- Explore which additional identities hold, and characterize the automorphisms that preserve both operations.
- Review the classification and suggest terminology that clearly distinguishes the structure from a standard semiring.
- Add references and a careful related-work survey before making historical novelty claims.

Contributions should state whether they are definitions, proof sketches, machine-checked results, computations, or conjectures. That distinction will help the project stay both welcoming and mathematically reliable.
