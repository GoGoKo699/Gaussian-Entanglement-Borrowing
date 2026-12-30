# Preparing one catalyst before learning the target

A supplier prepares a pure Gaussian catalyst. A customer then specifies a pure Gaussian target with sorted Schmidt squeezings

```math
r_1\ge\cdots\ge r_K\ge0,\qquad \sum_i r_i\le R.
```

Use zeros for unused pairs. In this note $`K\ge1`$ counts target slots and $`R>0`$ is a fixed budget. The parties may choose local Gaussian processing after learning the request. We require squared joint fidelity at least $`1-\varepsilon`$ to the original catalyst times the target for every request, in the same [Gaussian instrument model](finite.md#from-gaussian-instruments-to-sorted-matching) including positive-probability postselection. There is no initial photon cap. This is a single use with free local vacua and known local frames.

Write $`N_*`$ for the fewest nonzero catalyst pairs. Then

```math
\lim_{\varepsilon\downarrow0}\varepsilon N_* =
R^2 \sum_{j=1}^K\frac{1}{2j-1}.
```

For comparison, if preparation can depend on the request the worst leading coefficient is $`R^2`$. A single pair at $`R`$ forces it by the [one-target formula](finite.md). Each positive $`r_i`$ can be served by a separate uniform ladder with $`\lceil Rr_i/\delta\rceil`$ gaps, where $`\delta=-\log(1-\varepsilon)`$. Its squared gaps sum to at most $`\delta r_i/R`$ and each interior point costs one catalyst pair. The extra factor for advance preparation grows as $`\tfrac12\log K+O(1)`$ when $`K`$ increases **after** taking the accuracy limit.

## A set of simultaneous constraints

For a catalyst list of length $`N`$, sort it decreasingly first with $`K`$ zeros added, giving $`s`$, then with the request added, giving $`t`$. The [fixed catalyst theorem](finite.md#from-gaussian-instruments-to-sorted-matching) makes the optimal negative log fidelity

```math
\sum_i 2\log\cosh d_i,\qquad d_i=t_i-s_i\ge0.
```

Local permutations in canonical frames attain this expression. It is bounded above by $`\sum_i d_i^2`$ since $`\tanh d\le d`$ for $`d\ge0`$. Conversely a loss at most $`\delta`$ forces every gap to be $`O(\sqrt\delta)`$ by monotonicity and the quadratic expansion at zero. Applying that expansion again gives $`\sum_i d_i^2\le \delta(1+O(\delta))`$ uniformly.

Set $`b_j=R/j`$ for $`1\le j\le K`$ and $`b_{K+1}=0`$. Define

```math
I_j=(b_{j+1},b_j),\quad \ell_j=b_j-b_{j+1},\quad
z_j=(b_j^2-b_{j+1}^2)/R^2,\quad a_j=\ell_j^2/z_j.
```

For the request consisting of $`m`$ copies of $`R/m`$, the intervals $`(s_i,t_i)`$ cover almost every point of $`I_j`$ exactly $`m`$ times for $`j\ge m`$. Indeed the difference between counts of output and input entries above a level equals the target count above it. Cut each interval at the boundaries. Within $`I_j`$ the positive pieces have total length $`m\ell_j`$ and number at most $`N_j+m`$, where $`N_j`$ counts catalyst entries strictly inside. Each piece starts either at an interior source or at the lower boundary, with at most $`m`$ of the latter by taking a point just above that boundary. Ties and levels outside the budget cause no problem.

Cutting can only decrease the sum of squares. Cauchy–Schwarz therefore gives, with $`A_j=\delta(N_j+K)`$,

```math
\sum_{j=m}^K\ell_j^2/A_j\le (1+O(\delta))/m^2 .
```

Take $`y_0=0`$, $`y_j=(\ell_j/z_j)^2`$. These increase because $`\ell_j/z_j=R^2/(b_j+b_{j+1})`$. Multiply constraint $`m`$ by $`y_m-y_{m-1}`$ and sum. Using $`\sum_{j=m}^K z_j=1/m^2`$ yields

```math
\sum_j a_j^2/A_j\le(1+O(\delta))\sum_j y_j z_j
=(1+O(\delta))\sum_j a_j .
```

A second Cauchy–Schwarz bounds $`\delta(N+K^2)\ge\sum_j A_j\ge\sum_j a_j/(1+O(\delta))`$. Here $`a_K=R^2`$ and $`a_j=R^2/(2j+1)`$ for $`j\lt K`$.

## Why equal requests control the others

Give $`I_j`$ the density $`\rho_j=a_j/\ell_j`$. This density decreases as the squeezing coordinate increases. Consequently $`H(y)=\int_0^y dx/\rho(x)`$ is convex. For $`h(x)=\#\{i:r_i>x\}`$ define

```math
E(r)=\int_0^R h(x)^2\,\frac{dx}{\rho(x)}
=\sum_{i=1}^K (2i-1) H(r_i).
```

The identity uses the sum of the first $`h`$ odd integers. It makes convexity explicit in the **ordered squeezing vector**. Every such vector is a convex combination of zero and the equal requests above, with weights $`m(r_m-r_{m+1})/R`$ for the latter and $`r_{K+1}=0`$. Each equal request has $`E=m^2\sum_{j\ge m}z_j=1`$, so $`E(r)\le1`$.

## A uniform accuracy estimate

Fix $`\eta>0`$. Divide each closed interval into $`M_j=\lceil(1+\eta)a_j/\delta\rceil`$ equal cells and put one catalyst pair at each cell's upper endpoint. Thus all positive grid points occur once. Use sorted matching for the actual request.

Write $`D`$ for the largest cell size, of order $`\delta`$ for fixed $`R,K,\eta`$. Insertion of at most $`K`$ entries gives $`d_i\le KD`$. Indeed $`t_i\le s_{i-K}`$ for $`i>K`$, while $`t_i\le R`$ at earlier ranks. Consecutive input values down to the padded zeros differ by at most $`D`$.

Integrate the sum of the lengths of gaps crossing $`x`$ to get $`\sum_i d_i^2`$. Exclude bands of radius $`2KD`$ about all grid **region** boundaries $`b_j`$ and all request levels. These bands contribute $`O(\delta^2)`$ since at most $`K`$ gaps cross almost everywhere and their lengths are at most $`KD`$. Elsewhere both endpoints of each crossing gap are catalyst points in the same uniform region. There are $`h(x)`$ inserted levels above either endpoint and none between. The rank shift is exactly $`h(x)`$, hence each of the $`h(x)`$ crossing gaps has length $`h(x)\ell_j/M_j`$. This proves uniformly over all requests

```math
\sum_i d_i^2\le \frac{\delta}{1+\eta}E(r)+O(\delta^2)\le\delta
```

for sufficiently small $`\delta`$. Counting the $`\sum_j M_j`$ pairs, using $`\delta/\varepsilon\to1`$ and sending $`\eta`$ down to zero proves the claim. The estimate does not give uniformity in growing $`K`$.

## Sources and verification

The sorted fidelity result is proved [here](finite.md#from-gaussian-instruments-to-sorted-matching). Related questions include [general pure-state entanglement embezzlement](https://arxiv.org/abs/2303.17749) and [fermionic Gaussian embezzlement](https://arxiv.org/abs/2509.15749). The mode count here uses bosonic Gaussian operations and a bounded family of requested squeeze spectra.

Run `python3 verification/check_universal.py` from the repository root with Python 3.10 or later. The script compares uniform and piecewise grids, checks all equal requests through the selected ranks, and sweeps a mesh of unequal requests. The finite comparison uses zero slack and a three percent tolerance. Successful completion prints PASS. These are finite diagnostics for the [derivation](universal.md).

[Check script](../verification/check_universal.py) · [Science map](README.md) · [Overview](../README.md)
