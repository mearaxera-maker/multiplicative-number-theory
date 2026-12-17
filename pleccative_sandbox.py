#!/usr/bin/env python3
"""Finite exhaustive sandbox for Pleccative Number Theory v1.0.

Elements are None (zero) or (sign, magnitude), where signs are 0,1,2
corresponding to +,-,|.  This is an exact finite checker, not a proof
assistant: a successful check covers only magnitudes <= the chosen bound.
"""

from __future__ import annotations

from collections import Counter
from itertools import product
import argparse

# None represents 0; otherwise (sign, magnitude), with sign in {0,1,2}.
Element = tuple[int, int] | None
SIGN_NAMES = ("+", "-", "|")


def add(x: Element, y: Element) -> Element:
    """The v1.0 dominant-magnitude addition."""
    if x is None:
        return y
    if y is None:
        return x

    sx, mx = x
    sy, my = y

    if sx == sy:
        return (sx, mx + my)
    if mx == my:
        return None
    if mx > my:
        return (sx, mx - my)
    return (sy, my - mx)


def mul(x: Element, y: Element) -> Element:
    """The v1.0 C3-sign / natural-magnitude multiplication."""
    if x is None or y is None:
        return None
    sx, mx = x
    sy, my = y
    return ((sx + sy) % 3, mx * my)


def elements(max_mag: int) -> list[Element]:
    return [None] + [
        (sign, magnitude)
        for sign in range(3)
        for magnitude in range(1, max_mag + 1)
    ]


def show(x: Element) -> str:
    if x is None:
        return "0"
    sign, magnitude = x
    return f"{SIGN_NAMES[sign]}[{magnitude}]"


def first_counterexample(items, predicate):
    for item in items:
        if not predicate(*item):
            return item
    return None


def run(max_mag: int) -> None:
    universe = elements(max_mag)

    # Binary laws.
    pairs = product(universe, repeat=2)
    add_comm = all(add(x, y) == add(y, x) for x, y in pairs)
    add_zero = all(add(None, x) == x and add(x, None) == x for x in universe)
    mul_comm = all(mul(x, y) == mul(y, x) for x, y in product(universe, repeat=2))
    mul_zero = all(
        mul(None, x) is None and mul(x, None) is None for x in universe
    )
    no_zero_divisors = all(
        (mul(x, y) is None) == (x is None or y is None)
        for x, y in product(universe, repeat=2)
    )

    # Ternary laws.  Products can exceed the search bound; that is fine because
    # the operation implementation handles arbitrary positive magnitudes.
    triples = product(universe, repeat=3)
    mul_assoc = all(
        mul(mul(x, y), z) == mul(x, mul(y, z))
        for x, y, z in triples
    )
    triples = product(universe, repeat=3)
    left_distrib = all(
        mul(x, add(y, z)) == add(mul(x, y), mul(x, z))
        for x, y, z in triples
    )
    triples = product(universe, repeat=3)
    right_distrib = all(
        mul(add(x, y), z) == add(mul(x, z), mul(y, z))
        for x, y, z in triples
    )

    associator_counts = Counter()
    at_most_two_signs_associative = True
    all_three_signs = Counter()
    for x, y, z in product(universe, repeat=3):
        left = add(add(x, y), z)
        right = add(x, add(y, z))
        if left == right:
            associator_counts["equal"] += 1
        else:
            associator_counts["unequal"] += 1
            if left is None:
                associator_counts["left_zero_only"] += 1
            elif right is None:
                associator_counts["right_zero_only"] += 1
            else:
                associator_counts["both_nonzero"] += 1

        used_signs = {v[0] for v in (x, y, z) if v is not None}
        if len(used_signs) <= 2 and left != right:
            at_most_two_signs_associative = False
        if len(used_signs) == 3:
            all_three_signs["equal" if left == right else "unequal"] += 1

    # The medial / entropic identity: (x+y)+(z+w) = (x+z)+(y+w).
    medial_example = None
    for x, y, z, w in product(universe, repeat=4):
        lhs = add(add(x, y), add(z, w))
        rhs = add(add(x, z), add(y, w))
        if lhs != rhs:
            medial_example = (x, y, z, w, lhs, rhs)
            break

    # A tempting but false distributive-looking identity.
    a, b, c = (0, 1), (1, 1), (2, 1)
    tempting_lhs = add(a, mul(b, c))
    tempting_rhs = mul(add(a, b), add(a, c))

    print(f"Magnitude bound: 1..{max_mag}; universe size: {len(universe)}")
    print("Exhaustive law checks:")
    print(f"  addition commutative + zero identity: {add_comm and add_zero}")
    print(f"  multiplication commutative + zero absorbing: {mul_comm and mul_zero}")
    print(f"  multiplication associative: {mul_assoc}")
    print(f"  left distributivity: {left_distrib}")
    print(f"  right distributivity: {right_distrib}")
    print(f"  no zero divisors: {no_zero_divisors}")
    print(f"  associator outcomes: {dict(associator_counts)}")
    print(
        "  all triples using <=2 distinct nonzero signs associate: "
        f"{at_most_two_signs_associative}"
    )
    print(f"  triples using all 3 signs: {dict(all_three_signs)}")
    if medial_example:
        x, y, z, w, lhs, rhs = medial_example
        print("  medial law: FALSE; counterexample:")
        print(
            f"    ({show(x)} ⊕ {show(y)}) ⊕ ({show(z)} ⊕ {show(w)})"
            f" = {show(lhs)}"
        )
        print(
            f"    ({show(x)} ⊕ {show(z)}) ⊕ ({show(y)} ⊕ {show(w)})"
            f" = {show(rhs)}"
        )
    print("Tempting identity a+(b*c) = (a+b)*(a+c):")
    print(f"  a=+[1], b=-[1], c=|[1]: {show(tempting_lhs)} != {show(tempting_rhs)}")

    # A compact associativity counterexample with all three signs.
    x, y, z = (0, 1), (1, 1), (2, 1)
    print("Non-associativity witness:")
    print(f"  ({show(x)} ⊕ {show(y)}) ⊕ {show(z)} = {show(add(add(x, y), z))}")
    print(f"  {show(x)} ⊕ ({show(y)} ⊕ {show(z)}) = {show(add(x, add(y, z)))}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-mag", type=int, default=8,
        help="check all elements with magnitudes up to this value (default: 8)",
    )
    args = parser.parse_args()
    if args.max_mag < 1:
        parser.error("--max-mag must be at least 1")
    run(args.max_mag)
