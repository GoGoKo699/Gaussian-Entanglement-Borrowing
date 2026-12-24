# Reproducing the scientific checks

The written proofs establish the exact finite optimization, the Gaussian-LOCC converse and the asymptotic frontier. These numerical calculations check constants, formulas, finite constructions and their normalization. They use no downloaded data.

## Environment and commands

The stored results used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The expanded suite also runs on Python 3.12.16 with the same NumPy and SciPy versions. The library versions are pinned in [requirements.txt](requirements.txt).

From the repository root:

```bash
python -m pip install -r verification/requirements.txt
python verification/run_checks.py
```

Run Python without `-O`: assertions implement the scientific inequalities, and the runner rejects optimized mode. Each script exits unsuccessfully if a checked inequality fails. A successful full run ends with:

```text
PASS: all finite scientific checks completed.
```

## Scope and stored outputs

| Script | What it checks | Output |
|---|---|---|
| [check_finite.py](check_finite.py) | Exact allocation switch, one-pair fidelity, 250 covariance comparisons, 105 labeled assignment problems and small finite budgets | Terminal results |
| [check_geometry.py](check_geometry.py) | 360 positive-matrix pairs and 240 pure Gaussian pairs challenge the dimension-free symplectic metric and state-fidelity constants; aligned and photon-endpoint examples record approach to equality | [geometry_results.json](geometry_results.json) |
| [check_ladders.py](check_ladders.py) | 45 graded-ladder cases and 300 random ladders check squared-gap fidelity and finite weighted resource bounds | [ladder_results.json](ladder_results.json) |
| [check_tradeoff.py](check_tradeoff.py) | 99 contacts for three fixed target lists check strict parameter ordering and supporting inequalities; 27 multimode ladders compare finite-size results with the predicted limits; three independent covariance determinants check the pair-overlap formula | [tradeoff_results.json](tradeoff_results.json) |
| [check_prescribed_errors.py](check_prescribed_errors.py) | 76 cases for each of three requested-error constructions, including empty catalyst blocks, check the explicit mesh, mode and photon estimates; 108 contact comparisons check the support bounds | [prescribed_error_results.json](prescribed_error_results.json) |

The positive-matrix, pure-state and prescribed-error comparisons use seed `20261106`; the random ladder test uses seed `773`. The remaining sweeps specify their target squeezings, parameters and step sizes in source. Numerical integration uses explicit absolute and relative tolerances.

The stored geometry run has maximum tested left/right bound ratios of approximately `0.927107` for general positive matrices and `0.661473` for the sampled pure states. Separate aligned cases approach equality. The smallest finite weighted-bound ratios in the ladder and multimode sweeps are approximately `1.000238` and `1.000763`, respectively, on the permitted side of the inequality. These are finite observations, not estimates of the optimal constants.

## Finite budget checks

Run `python verification/check_finite.py` on its own for the [finite theorem](../science/finite.md). The two-target allocation switch uses rational arithmetic in the exponentials of the levels. The one-pair test compares the joint Fock overlap with the full covariance determinant. With seed `12755`, the script checks both aligned and locally transformed covariances, including repeated squeezings. It also compares sorted matching with an enumeration assigning each labeled pair to a target ladder or leaving it unused. Absolute tolerances are $`10^{-13}`$ for the one-pair comparison and $`10^{-10}`$ for the randomized tests.

For a small numerical example, `finite_budget(targets, modes, cap)` takes positive target squeezings, the pair limit and a nonnegative mean photon cap. It enumerates allocations using zero padding. Given a candidate from SciPy, it enforces descending levels and scales down to fit. Each feasible point gives an upper bound on the minimum loss. A separate check bounds that loss from below.

At a fixed allocation let $`D`$ be the set of ordered levels between the ladder endpoints. For any $`\mu\ge0`$, put $`G=L+\mu(E-P)`$ using the notation of the theorem. For any feasible $`y`$ and any candidate $`x`$, convexity gives

```math
L(y)\ge G(x)+\nabla G(x)\cdot(y-x).
```

Minimize the right side over $`D`$. Each ladder's vertices have a prefix equal to the target and remaining levels zero. This follows by expressing a decreasing list as a mixture of these step functions, using its consecutive gaps divided by the target. The minimum linear term follows from the smallest prefix sum of gradient entries, including the empty prefix. The code picks a nonnegative multiplier by a least-squares fit to the stationarity condition. Validity of the inequality requires only its sign.

The example suite checks a loss gap below $`2\times10^{-6}`$ for the numerical allocations, allowing $`10^{-12}`$ for roundoff in the ordering of the bounds. The tighter two-target cap gives a numerical optimum near 0.05146212. The printed bounds use floating point without directed rounding. The exact proof of the allocation change uses only the rational comparison.

## Analytical tradeoff figure

Run:

```bash
python verification/plot_tradeoff.py
```

This evaluates the boundary at 400 positive tradeoff parameters for one target with squeezing $`r=1`$, adds the exact minimum-mode endpoint, and writes [tradeoff.svg](tradeoff.svg) and [tradeoff_curve.json](tradeoff_curve.json). The SVG displays the attainable upper-budget region and the photon infimum. Its plotted values come from the analytical integrals in [the tradeoff theorem](../science/tradeoff.md), with no fitted parameters.

The minimum-mode point is $`(u,v)=(1,0.8134302039\ldots)`$, and the photon infimum is $`0.5898731518\ldots`$. These coordinates use the **total** photon inventory across both parties. The plot generator also writes a temporary PNG preview in the parent directory of the repository.

## What the checks establish

The calculations can detect a missing factor of two in the fidelity or photon convention, a wrong endpoint coefficient, inconsistent multimode normalization, and finite discretization errors in the explicit catalysts. The covariance determinant check evaluates the full pure-state overlap independently of the product-of-pair formula.

The general Gaussian-instrument reduction, degenerate symplectic perturbation argument, closure under normalized postselection limits and continuum optimality are analytical statements proved in [Gaussian geometry](../science/gaussian_geometry.md), [the converse](../science/converse.md), [constructions](../science/constructions.md) and [the tradeoff account](../science/tradeoff.md). Random samples cannot establish them. The [finite-budget proof](../science/finite.md) gives the general optimum for pure catalysts. Mixed catalysts are outside the model.

