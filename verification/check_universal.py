"""Sorted Gaussian losses for equal and unequal requests at R=1."""
from math import ceil, cosh, log
from itertools import combinations_with_replacement


def losses(grid, request):
    s = sorted(grid + [0.] * len(request))
    t = sorted(grid + list(request))
    gaps = [b-a for a, b in zip(s, t)]
    return sum(2*log(cosh(x)) for x in gaps), sum(x*x for x in gaps)


for k in (1, 2, 3, 5):
    delta = .001
    grid = []
    for j in range(1, k+1):
        hi = 1/j
        lo = 1/(j+1) if j < k else 0.
        cells = ceil(1000*(hi-lo)/(hi+lo))
        grid.extend(lo + (hi-lo)*i/cells for i in range(1, cells+1))
    cost = sum(1/(2*j+1) for j in range(k))
    assert abs(len(grid)*delta-cost) < k*delta + 1e-12
    for m in range(1, k+1):
        loss, sq = losses(grid, [1/m]*m)
        assert .97 < loss/delta <= sq/delta+1e-9 < 1.03
    for r in combinations_with_replacement(range(9), k):
        if sum(r) <= 8:
            assert losses(grid, [v/8 for v in r])[1] < 1.03*delta
    flat = [j/1000 for j in range(1, 1001)]
    assert abs(losses(flat, [1/k]*k)[1]/delta - k) < .03*k

print('PASS')
