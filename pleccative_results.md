# Pleccative Number Theory v1.0 — Stage 1 Computational Results

**Scope:** exact finite enumeration over all elements whose magnitude is at most 8.  
**Universe size:** 25 elements (`0` plus 3 signs × 8 magnitudes).  
**Important:** exhaustive finite checks are evidence for the tested range, not proofs over all positive integers. Results marked **proved** below have a direct argument from the definitions.

## 1. Core checks

The sandbox checked all pairs and triples in the bounded universe:

| Property | Result |
|---|---:|
| Addition commutative | Pass |
| Additive identity `0` | Pass |
| Multiplication commutative | Pass |
| Multiplication associative | Pass |
| Zero absorbing for multiplication | Pass |
| Left distributivity | Pass |
| Right distributivity | Pass |
| No zero divisors | Pass |

These checks agree with the v1.0 specification. In particular, distributivity did not produce a counterexample.

### Why distributivity is actually provable

Fix a nonzero multiplier `c = s[k]`. Multiplication by `c` sends each nonzero `t[m]` to `(st)[km]`.

The sign map `t ↦ st` is a permutation of the three signs, while the magnitude map `m ↦ km` preserves equality, order, and differences:

- `m = n` iff `km = kn`;
- `m > n` iff `km > kn`;
- `k(m-n) = km-kn` when `m > n`.

Therefore multiplication by `c` preserves every branch of the addition definition: equal signs combine, unequal equal-magnitude terms cancel, and otherwise the dominant sign survives with the magnitude difference. Hence `c(x+y)=cx+cy`. The zero-multiplier case is immediate. Commutativity gives right distributivity.

This is a proof from the definition, not merely a computational conjecture.

## 2. Addition: associativity has a useful boundary

For the 25-element bounded universe, there are 15,625 ordered triples:

| Parenthesized outcomes | Count |
|---|---:|
| Both bracketings agree | 13,057 |
| Bracketings differ | 2,568 |
| Both differing results nonzero | 2,232 |
| Left bracketing zero, right nonzero | 168 |
| Left nonzero, right bracketing zero | 168 |

### Structural theorem: two signs are associative

For any two distinct signs `s,t`, define

`L(s,t) = {0} ∪ {s[m] : m>0} ∪ {t[m] : m>0}`.

This is closed under addition. The map

- `0 ↦ 0`,
- `s[m] ↦ m`,
- `t[m] ↦ -m`

is an isomorphism from this additive structure to the ordinary additive group of integers. Thus addition is associative on every `L(s,t)`.

Consequently, **a triple can fail associativity only if all three distinct signs occur in it**. The converse is not automatic: some triples using all three signs still associate.

At magnitude bound 8, there are 3,072 triples using all three signs: 504 associate and 2,568 do not.

### Examples showing the associator has no simple preserved output

With `⊕` denoting Pleccative addition:

1. Different signs, same magnitude:
   - `(+[1] ⊕ -[1]) ⊕ |[1] = |[1]`
   - `+[1] ⊕ (-[1] ⊕ |[1]) = +[1]`

   The results have the same magnitude but different signs.

2. One bracketing can be zero:
   - `(+[1] ⊕ -[1]) ⊕ |[2] = |[2]`
   - `+[1] ⊕ (-[1] ⊕ |[2]) = 0`

3. Both results can be nonzero with different magnitudes:
   - `(+[1] ⊕ -[1]) ⊕ |[3] = |[3]`
   - `+[1] ⊕ (-[1] ⊕ |[3]) = |[1]`

So the proposed “same magnitude?” conjecture is false, as are same-sign and same-zero-status invariants.

## 3. Medial / entropic law is false

The identity

`(a⊕b)⊕(c⊕d) = (a⊕c)⊕(b⊕d)`

fails. A small counterexample is:

- `(0⊕+[1])⊕(-[1]⊕|[1]) = +[1]`
- `(0⊕-[1])⊕(+[1]⊕|[1]) = -[1]`

Therefore this magma is not medial.

## 4. Other algebraic facts

### Additive inverses

Every nonzero `s[m]` has **exactly two** additive inverses: `t[m]` for each of the two signs `t ≠ s`. Zero has only itself as an additive inverse. This follows directly from the addition rule.

### Idempotents and nilpotents

- Additive idempotents (`x⊕x=x`): only `0`.
- Multiplicative idempotents (`x·x=x`): exactly `0` and `1`.
- Multiplicative nilpotents (`x^n=0` for some positive `n`): only `0`.

### Multiplicative cancellation

For nonzero `x`, `xy=xz` implies `y=z`: cancel the sign in the group `C3` and cancel the positive magnitude in `N_{>0}`. Thus the nonzero multiplicative monoid is cancellative and is exactly the direct-product monoid `C3 × (N_{>0}, ×)`.

## 5. The “small substructures” experiment is already settled

There are no finite nontrivial additive submagmas.

If an additive submagma contains `s[m] ≠ 0`, closure under addition forces it to contain

`s[m], s[2m], s[3m], s[4m], ...`,

which are all distinct. Therefore the only finite additive submagma is `{0}`.

If “substructure” means a subalgebra in the signature containing the constant `1`, then `{0}` is not an eligible subalgebra, and there are no finite subalgebras: repeated addition of `1=+[1]` already generates every `+[n]`.

## 6. The proposed embedding into a Q-algebra is obstructed

An ordinary algebra over `Q` has an underlying vector space, so its addition is associative. Any injective homomorphism preserving Pleccative addition into such an algebra would force Pleccative addition to be associative:

`f((x⊕y)⊕z) = (f(x)+f(y))+f(z) = f(x)+(f(y)+f(z)) = f(x⊕(y⊕z))`.

Injectivity would then imply `(x⊕y)⊕z = x⊕(y⊕z)` for all elements, contradicting the explicit counterexample. Thus **there is no addition-preserving embedding into an ordinary Q-algebra**, even if that algebra has a non-associative multiplication.

A possible representation target would have to allow non-associativity in its addition operation itself; that is not a vector-space algebra over `Q`.

## 7. Corrections to the roadmap

1. **Keep computational exploration**, but prioritize the now-proved two-sign structure and the counterexamples above.
2. **Skip finite-submagma enumeration:** it has the immediate answer `{0}` (or no finite subalgebras if the constant `1` must be included).
3. **Skip ordinary Q-algebra embedding searches:** the additive associativity obstruction rules them out.
4. **Do not call the theory categorical merely from the normal form theorem if the magnitude sort uses first-order Peano Arithmetic.** First-order PA has nonstandard models. If the magnitude sort is fixed to the standard natural numbers externally, the intended model is unique up to the expected isomorphism; full second-order Peano axioms would also give categoricity.
5. **Treat “magma-semiring” as a deliberately nonstandard label.** A standard semiring requires an associative additive operation, which v1.0 intentionally does not have.
6. **Make the formal signature many-sorted or spell out the encodings.** The current signature needs explicit sorts/operations for magnitudes and signs, including the absorbing sign `⊥`, and the sign multiplication table. This avoids treating `C3` and `N` as unexplained external sets inside a purported first-order signature.

## 8. Reproduce

Run:

```bash
python3 pleccative_sandbox.py --max-mag 8
```

Increase `--max-mag` to expand the finite check. The number of ordered quadruples grows as `(1+3N)^4`, so medial-law enumeration becomes the expensive part. A counterexample remains a global disproof; a pass at a finite bound is never a global proof.


## 9. General associativity theorem and exact counts

The complete three-term classification is stated and proved in [research/ASSOCIATIVITY_CLASSIFICATION.md](research/ASSOCIATIVITY_CLASSIFICATION.md).

For three nonzero elements with pairwise distinct signs, in their given order, x = s[a], y = t[b], and z = u[c], the criterion is:

**(x ⊕ y) ⊕ z = x ⊕ (y ⊕ z) if and only if b ≥ a + c.**

Triples containing zero or using at most two distinct nonzero signs always associate.

For a positive integer magnitude bound N:
- Ordered triples in the full universe: (3N + 1)³.
- Ordered triples using all three signs: 6N³.
- Associative triples using all three signs: N³ − N.
- Non-associative triples in total: 5N³ + N.
- Associative triples in total: (3N + 1)³ − (5N³ + N).

At N = 8, these yield 15,625 total triples, 13,057 associative triples, and 2,568 non-associative triples. Exactly 504 of the 3,072 all-three-sign triples associate.

The count follows by summing the number of positive pairs (a,c) with a + c ≤ b over middle magnitudes b = 1,...,N. It is a theorem-derived formula, not an extrapolation from the finite enumeration.

## 10. Regression suite

Run the implementation checks with:

```bash
python3 -m unittest discover -s tests -v
```

The suite checks commutativity, identities, multiplication associativity, distributivity, absence of zero divisors, the two-sign case, all six orders of the distinct signs over magnitudes 1 through 12, and the exact boundary. These tests are finite checks of the code; the general result is established by the written proof.
