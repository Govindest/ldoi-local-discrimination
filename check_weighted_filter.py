"""Check the nontrivial one-small-column branch in an exact qutrit example."""
from fractions import Fraction as Q
from itertools import combinations

# The squared entries of the real Householder reflection in (1,1,sqrt(8)).
u_squared = (
    (Q(16, 25), Q(1, 25), Q(8, 25)),
    (Q(1, 25), Q(16, 25), Q(8, 25)),
    (Q(8, 25), Q(8, 25), Q(9, 25)),
)
maximum = [max(column) for column in zip(*u_squared)]
assert [i for i, value in enumerate(maximum) if value <= Q(1, 2)] == [2]
small = 2
heavy = 0
assert maximum[heavy] == min(value for i, value in enumerate(maximum) if i != small)
m = maximum[heavy]
amplitude = 1 / (2 * m)
fraction = amplitude ** 2
assert 0 < fraction < 1
c = 1 / (4 * m)
assert c > maximum[small]
dual = maximum.copy()
dual[small] = c
assert all(dual[i] * dual[j] >= Q(1, 4) for i, j in combinations(range(3), 2))
# Both signed pair inputs are correctly decoded with this probability on the
# matched branch. Per input the unmatched branch guesses a fair sign.
correct_matched = (1 + amplitude) ** 2 / 4
correct_unmatched = (1 - fraction) / 4
off_diagonal_score = 2 + 2 * (correct_matched + correct_unmatched)
diagonal_score = sum(maximum) - maximum[small] - fraction * m
assert (off_diagonal_score + diagonal_score) / 9 == (3 + sum(dual)) / 9
print(f"Qutrit weighted filter matches PPT dual at {(3 + sum(dual)) / 9}.")
