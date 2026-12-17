# Related work and mathematical positioning

**Status:** Initial literature scan. This is not a complete survey and does not establish originality.

## The short conclusion

Pleccative is a particular, explicitly defined algebraic system. Its broad algebraic type is not unprecedented.

Two established terms are especially relevant:

1. **Additively non-associative semiring (`+-NA semiring`).** Dawood and Megahed (2023) explicitly define this class in Definition 2.9. Their axiom package requires a multiplicative monoid, left and right distributivity, an absorbing zero for multiplication, and a commutative non-associative additive operation with identity zero. Pleccative satisfies those displayed conditions: its multiplication is a commutative monoid, it is bilateral distributive, zero annihilates multiplication, and its addition is commutative with identity zero but is not associative.
2. **Distributive magma.** López-Permouth and Rowen (2018) use this term for a set equipped with two binary operations, one distributing over the other, emphasizing that the term itself need not assume additional algebraic laws. Pleccative also fits this broad description.

These terms should appear in the project's vocabulary and search-facing descriptions. They should not replace the model's own name.

## Sources

### 1. Additively non-associative semirings

Hend Dawood and Nefertiti Megahed, “Automatic differentiation of uncertainties: an interval computational differentiation for first and higher derivatives with implementation,” *PeerJ Computer Science* 9:e1301 (2023).

- DOI: [10.7717/peerj-cs.1301](https://doi.org/10.7717/peerj-cs.1301)
- [Open-access article](https://peerj.com/articles/cs-1301/)
- Relevant location: Section “On theories and structures,” Definitions 2.7–2.10, especially Definition 2.9.

Definition 2.9 names the additively non-associative semiring class (`+-NA semiring`). Its displayed conditions are the relevant comparison point for Pleccative. The paper's own interval-differentiation construction is a different algebraic model; its headline constructed structure is a multiplicatively non-associative S-semiring. Do not describe the paper's interval arithmetic as the same construction as Pleccative.

**Consequence for this project:** the general idea of weakening additive associativity while retaining a multiplicative monoid, bilateral distributivity and an absorbing zero already has a published terminology. Pleccative should be presented as a concrete three-sign model in that class, not as the first algebra with non-associative addition and distributive multiplication.

### 2. Distributive magmas

Sergio López-Permouth and Louis H. Rowen, “Distributive hierarchies of binary operations,” *Contemporary Mathematics* 715 (2018), pp. 225–242.

- DOI: [10.1090/conm/715/14414](https://doi.org/10.1090/conm/715/14414)
- [Publisher/author record](https://cris.biu.ac.il/en/publications/distributive-hierarchies-of-binary-operations/)

The chapter discusses sets with two operations where one distributes over the other, using “distributive magma” to emphasize that the term need not assume further properties. This is a broad umbrella description rather than a classification of the specific Pleccative construction.

## What remains specific to Pleccative

The concrete definitions remain worth studying on their own:

- the carrier `{0} ⊔ (C₃ × ℕ₊)`;
- the cyclic sign multiplication table;
- dominant-magnitude cancellation for distinct signs;
- the exact position-sensitive associativity criterion for three distinct signs:
  `(x ⊕ y) ⊕ z = x ⊕ (y ⊕ z)` iff `b ≥ a + c` when the ordered magnitudes are `a,b,c`;
- the closed-form count of associative and non-associative triples at every finite magnitude bound.

The initial searches used the exact construction vocabulary and nearby class names but did not locate this exact carrier-plus-operation rule or this exact iff criterion. That is a search observation, **not** proof that no equivalent construction exists.

## Required next literature work

Before making any novelty or priority claim:

- Search MathSciNet, zbMATH Open, Google Scholar, Crossref and arXiv for the exact phrases and their variants.
- Follow the reference lists and citing papers of the two works above.
- Search for equivalent operations described without the same terminology: three-state sign systems, cyclic group-labelled magnitudes, dominant-term cancellation, and non-associative additive structures.
- Compare definitions, not just names. Record whether a source has the same carrier, addition, multiplication, and associativity criterion.
- Preserve a dated bibliography with the query, database, date searched, and conclusion for each source.

## Approved wording for now

> Pleccative is an explicit three-sign algebraic model with commutative non-associative addition and commutative distributive multiplication. In the terminology of Dawood and Megahed's 2023 Definition 2.9, its operations satisfy the displayed axioms of an additively non-associative semiring (`+-NA semiring`). This project studies the particular cyclic-sign, positive-magnitude construction and its exact three-term associativity criterion.

This wording identifies the relevant established class while keeping the specific construction and theorem visible.
