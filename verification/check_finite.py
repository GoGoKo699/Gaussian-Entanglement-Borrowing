"""Reproduce finite Gaussian borrowing examples, direct overlaps and budget bounds."""

from fractions import Fraction as Q
from itertools import product
from math import cosh, exp, log, prod

import numpy as np
from scipy.linalg import block_diag, expm
from scipy.optimize import minimize


def exact_examples():
    # Rational arithmetic for a level log(z).
    def photons(z):
        return (z - 1 / z) ** 2 / 2

    def overlap(z):
        return (2 / (z + 1 / z)) ** 2

    # Fock overlap with x=log(sqrt(2)): <0|x>=2 sqrt(2)/3,
    # <x|log 4>=4 sqrt(2)/9. Square the joint amplitude.
    assert Q(16, 27) ** 2 == Q(256, 729)
    assert photons(Q(2)) == Q(9, 8)
    assert overlap(Q(2)) ** 2 == Q(256, 625)

    r, q = Q(8), Q(2)
    assert photons(Q(4)) + photons(Q(2)) == Q(261, 32)
    assert overlap(Q(2)) ** 4 == Q(4, 5) ** 8
    a, b, c = Q(9, 8), Q(17, 16), Q(8, 7)
    split_cost = photons(a) + photons(b)
    assert split_cost == Q(422293, 11985408) < photons(c) == Q(225, 6272)
    split = overlap(r / a) * overlap(a) * overlap(q / b) * overlap(b)
    stronger = overlap(r / c) * overlap(q)
    weaker = overlap(q / c) * overlap(r)
    assert split > Q(5132, 100000) > stronger == Q(784, 15625) > weaker


def covariance(a):
    """Centered canonical pairs in q_A, p_A, q_B, p_B blocks."""
    c = np.diag(np.cosh(2 * a))
    s = np.diag(np.sinh(2 * a))
    zero = np.zeros_like(c)
    return np.block([[c, zero, s, zero], [zero, c, zero, -s],
                     [s, zero, c, zero], [zero, -s, zero, c]]) / 2


def dressed(v, n, rng):
    j = np.kron([[0, 1], [-1, 0]], np.eye(n))

    def local():
        a = rng.standard_normal((2 * n, 2 * n)) * 0.1
        return expm(j @ (a + a.T))

    m = block_diag(local(), local())
    return m @ v @ m.T


def direct(v, w):
    sign, logdet = np.linalg.slogdet(v + w)
    assert sign > 0
    return exp(-logdet / 2)


def covariance_tests(rng):
    x, r = log(2) / 2, log(4)
    f = direct(covariance(np.array([x, 0])), covariance(np.array([r, x])))
    assert abs(f - 256 / 729) < 1e-13
    for n in range(1, 6):
        for _ in range(50):
            # Deliberate repeated and zero squeezings on a coarse grid.
            a, b = (np.sort(rng.integers(0, 7, n) * 0.2) for _ in range(2))
            v, w = covariance(a), covariance(b)
            ceiling = prod(cosh(d) ** -2 for d in a - b)
            assert abs(direct(v, w) - ceiling) < 1e-10
            f = direct(dressed(v, n, rng), dressed(w, n, rng))
            assert f <= ceiling + 1e-10


def assignment_tests(rng):
    # Brute force every assignment of the actual labeled input pairs to
    # ladders or unused cycles, independently of matching by sorted rank.
    for n in range(5):
        for k in range(1, 4):
            for _ in range(7):
                targets = rng.integers(1, 7, k) * 0.3
                x = rng.integers(0, 10, n) * 0.3
                best = 0.0
                for assignment in product(range(-1, k), repeat=n):
                    f = 1.0
                    for j, r in enumerate(targets):
                        nodes = [a for i, a in enumerate(x) if assignment[i] == j]
                        levels = [r] + sorted(nodes, reverse=True) + [0.0]
                        for left, right in zip(levels, levels[1:]):
                            f /= cosh(left - right) ** 2
                    best = max(f, best)
                diffs = np.sort(np.r_[x, targets]) - np.sort(np.r_[x, np.zeros(k)])
                assert abs(best - prod(cosh(d) ** -2 for d in diffs)) < 1e-10


def compositions(total, size):
    if size == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, size - 1):
                yield (first,) + tail


def allocation_bounds(targets, allocation, cap):
    """Floating-point lower and upper bounds on the minimum loss.

    SLSQP proposes levels. A supporting plane over all order simplices
    checks optimality separately, with no reliance on the solver status.
    Intended for small, moderate-squeezing examples.
    """
    parts = []
    start = 0
    for r, n in zip(targets, allocation):
        parts.append((r, slice(start, start + n)))
        start += n

    def loss_and_grad(x):
        loss = 0.0
        grad = np.empty_like(x)
        for r, sl in parts:
            gaps = -np.diff(np.r_[r, x[sl], 0.0])
            loss += 2 * np.log(np.cosh(gaps)).sum()
            grad[sl] = 2 * np.diff(np.tanh(gaps))
        return loss, grad

    def energy(x):
        return 2 * np.sum(np.sinh(x) ** 2)

    def feasible(x):
        x = x.copy()
        for r, sl in parts:
            x[sl] = np.minimum.accumulate(np.clip(x[sl], 0.0, r))
        if energy(x) > cap:
            lo, hi = 0.0, 1.0
            for _ in range(65):
                mid = (lo + hi) / 2
                if energy(mid * x) <= cap:
                    lo = mid
                else:
                    hi = mid
            x *= lo
        return x

    x = np.concatenate([np.linspace(r, 0, n + 2)[1:-1]
                        for r, n in zip(targets, allocation)])
    if cap == 0 or energy(x) <= cap:
        if cap == 0:
            x[:] = 0
        value, _ = loss_and_grad(x)
        return value, value, x

    constraint = dict(type="ineq", fun=lambda z: cap - energy(z),
                      jac=lambda z: -2 * np.sinh(2 * z))
    result = minimize(loss_and_grad, feasible(x), method="SLSQP", jac=True,
                      bounds=[(0, r) for r, n in zip(targets, allocation)
                              for _ in range(n)],
                      constraints=[constraint], options=dict(ftol=1e-13, maxiter=400))
    x = feasible(result.x)
    upper, grad = loss_and_grad(x)
    egrad = 2 * np.sinh(2 * x)
    denom = egrad @ egrad
    mu = max(0.0, -(grad @ egrad) / denom) if denom else 0.0
    tangent = grad + mu * egrad
    lower = upper + mu * (energy(x) - cap) - tangent @ x
    for r, sl in parts:
        lower += r * min(np.r_[0.0, np.cumsum(tangent[sl])])
    assert energy(x) <= cap + 1e-12
    assert -1e-12 <= upper - lower < 2e-6
    return lower, upper, x


def finite_budget(targets, modes, cap):
    # Padding the end of a ladder with zero levels covers unused modes.
    rows = {a: allocation_bounds(targets, a, cap)
            for a in compositions(modes, len(targets))}
    best = min(rows, key=lambda a: rows[a][1])
    low = exp(-rows[best][1])
    high = exp(-min(v[0] for v in rows.values()))
    print(f"N={modes}, P={cap:.9g}, allocation={best}, "
          f"numerical fidelity bounds {low:.10f} to {high:.10f}")
    return best, low, high


def main():
    exact_examples()
    rng = np.random.default_rng(12755)
    covariance_tests(rng)
    assignment_tests(rng)
    _, lo, hi = finite_budget([log(4)], 1, 0.25)
    assert lo - 1e-12 <= 256 / 729 <= hi + 1e-12
    targets = [log(8), log(2)]
    best, lo, hi = finite_budget(targets, 2, 225 / 6272)
    assert best == (1, 1) and lo > 0.05132
    best, lo, hi = finite_budget(targets, 2, 261 / 32)
    assert best == (2, 0) and abs(lo - (4 / 5) ** 8) < 1e-12
    _, base, _ = finite_budget(targets, 0, 0.25)
    for n in range(1, 5):
        _, lo, hi = finite_budget(targets, n, 0.25)
        assert lo > base
        base = hi
    print("PASS: rational examples, 250 covariance pairs, 105 assignments, finite caps.")


if __name__ == "__main__":
    main()
