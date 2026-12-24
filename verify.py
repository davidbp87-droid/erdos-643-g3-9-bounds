#!/usr/bin/env python3
"""Independent standard-library verifier for the Erdős #643 package.

Checks the explicit family of 30 triples on 9 vertices directly from
the definition: no two distinct pairs of disjoint triples have the
same union.  Also checks the star-plus-matching count arithmetic and
negative controls.
"""
import itertools
import json
import os
import sys


def violations(F):
    """Count unordered configurations {A,B} != {C,D}, A,B disjoint,
    C,D disjoint, A|B = C|D."""
    pairs = []
    for A, B in itertools.combinations(F, 2):
        if A.isdisjoint(B):
            pairs.append((frozenset(A), frozenset(B), frozenset(A | B)))
    bad = 0
    for (A, B, U), (C, D, V) in itertools.combinations(pairs, 2):
        if U == V and {A, B} != {C, D}:
            bad += 1
    return bad


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "witness.json")) as fh:
        W = json.load(fh)
    assert W["n"] == 9 and W["t"] == 3
    F = [set(t) for t in W["triples"]]
    assert len(F) == 30 and len({frozenset(t) for t in F}) == 30
    assert all(len(t) == 3 and t <= set(range(9)) for t in F)
    v = violations(F)
    print(f"witness: 30 triples on 9 vertices, forbidden configurations={v}")
    assert v == 0

    # Star-plus-matching count: C(8,2) triples through vertex 0 plus
    # floor(8/3) = 2 disjoint triples outside it.
    from math import comb
    assert comb(8, 2) + 8 // 3 == 30
    print("count check: C(8,2) + floor(8/3) = 28 + 2 = 30")

    # Negative controls: families that must contain a configuration.
    controls = {
        "all 84 triples": [set(t) for t in itertools.combinations(range(9), 3)],
        "witness plus triple {1,2,4}": F + [{1, 2, 4}],
        "two complementary pairs on {0..5} plus star":
            F + [{0, 1, 2}],
    }
    # third control duplicates a triple; make it a genuine addition instead
    controls["witness plus {1,4,7}"] = F + [{1, 4, 7}]
    del controls["two complementary pairs on {0..5} plus star"]
    for name, G in controls.items():
        v = violations(G)
        print(f"negative control {name}: triples={len(G)} violations={v} rejected={v > 0}")
        assert v > 0, name

    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
