"""Exact checks of the phase-twirled finite-round LOCC effects."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def verify(n):
    pairs = list(combinations(range(n), 2))
    membership = Counter(i for pair in pairs for i in pair)
    alice_coefficient = Fraction(1, n - 1)
    assert all(membership[i] * alice_coefficient == 1 for i in range(n))
    effects = {}
    for i, j in pairs:
        outside_multiplicity = sum(
            pair != (i, j) and ((i in pair) != (j in pair)) and i in pair
            for pair in pairs
        )
        assert outside_multiplicity == n - 2
        for sign in (-1, 1):
            e = {}
            for position in product((i, j), repeat=2):
                e[position, position] = alice_coefficient / 2
            # Shared averaging kills the diagonal-to-diagonal cross terms.
            for position in ((i, j), (j, i)):
                e[position, position] += outside_multiplicity * alice_coefficient / 2
                e[position, position[::-1]] = sign * alice_coefficient / 2
            for position in ((i, j), (j, i)):
                assert e[position, position] == Fraction(1, 2)
                assert e[position, position[::-1]] == Fraction(sign, 2 * n - 2)
            effects[(i, j, sign)] = e
    for u in product(range(n), repeat=2):
        for v in product(range(n), repeat=2):
            assert sum(e.get((u, v), 0) for e in effects.values()) == (u == v)
    successes = []
    for (i, j, sign), e in effects.items():
        coefficients = {(i, j): 1, (j, i): sign}
        success = sum(
            a * b * e.get((u, v), 0) / 2
            for u, a in coefficients.items() for v, b in coefficients.items()
        )
        assert success == Fraction(n, 2 * n - 2)
        successes.append(success)
    assert sum(successes) / n**2 == Fraction(1, 2)
    print(f"n={n}: phase-twirled effects complete; success=1/2")


if __name__ == "__main__":
    for dimension in range(2, 13):
        verify(dimension)
