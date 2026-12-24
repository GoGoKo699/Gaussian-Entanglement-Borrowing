# Exact fidelity at finite mode and photon budgets

A pair with large squeezing is expensive in photons. A collection of weak pairs can cost less, yet each pair takes one mode on each side. With only two available pairs, is it better to put both behind the stronger target or split them between the two targets? [The answer can change when the photon budget changes](#an-allocation-switch).

We use the [pure Gaussian model](model.md). The target has positive Schmidt squeezings $`r_1,\ldots,r_k`$. The cap $`N`$ is a nonnegative integer counting entangled catalyst pairs. Write $`P`$ for the cap on $`E`$, the initial mean photons across both parties. We allow $`P=\infty`$ to remove the photon cap. The score $`F`$ is **squared joint fidelity** with the original catalyst and the desired target together.

## The finite optimization

For each target choose $`n_j`$ interior levels, with $`n_j\ge0`$ integral and $`\sum_j n_j\le N`$. A ladder runs from the target to the vacuum,

```math
r_j=x_{j,0}\ge x_{j,1}\ge\cdots\ge x_{j,n_j+1}=0.
```

Only the interior levels cost catalyst photons. Write $`d_{j,i}=x_{j,i}-x_{j,i+1}`$ for the gaps. With natural logarithms set

```math
\begin{aligned}
L(x)&=\sum_j\sum_{i=0}^{n_j}2\log\cosh d_{j,i},\\
E(x)&=2\sum_j\sum_{i=1}^{n_j}\sinh^2 x_{j,i}.
\end{aligned}
```

**Finite-budget theorem.** Optimizing over all allowed catalysts and Gaussian protocols gives

```math
\boxed{F_*(N,P)=\exp\!\left[-\min_{E(x)\le P}L(x)\right].}
```

The minimum includes the choice of the integers above. Each allocation gives a convex problem on a compact set. The photon sublevel set is convex, and $`2\log\cosh d`$ has strictly positive second derivative. With fixed endpoints, the gaps determine all interior levels, so the loss is strictly convex in those levels. There are finitely many allocations. This gives an attained optimum even when the photon budget is unlimited. It also decides a requested fidelity by comparing the minimum loss with $`-\log(1-\varepsilon)`$. Enumeration can be costly when the number of targets grows.

An optimal catalyst is a product of centered two-mode squeezed vacua, one per positive interior level. The [cyclic permutation](constructions.md#1-exact-cyclic-protocol) attains the optimum deterministically. A zero level can be dropped, and repeating a positive level only adds a zero gap and costs photons. The construction also proves the same optimum if $`N`$ instead caps the physical catalyst modes per party.

## The sharp Gaussian overlap

Let two pure Gaussian states on the same bipartite space have covariances $`V,W`$ in vacuum units $`I/2`$. Write $`a,b`$ for their decreasing Gaussian Schmidt squeezing lists, padded by zeros. We first show that their squared overlap satisfies

```math
F\le\prod_i\mathrm{sech}^2(a_i-b_i).
```

Centered pairs aligned in this order attain equality. In particular this is the best overlap even allowing arbitrary local Gaussian changes of frame.

**Proof.** Set $`A=V^\Gamma`$ and $`B=W^\Gamma`$ by reversing Bob's momenta. Both are positive definite as ordinary matrices, even if a partial transpose fails the quantum uncertainty relation. Denote symplectic eigenvalues in **increasing** order by $`\nu_i`$, one per mode. Let

```math
u_i=\nu_i(A+B),\qquad v_i=\nu_i(A)+\nu_i(B).
```

The symplectic minimum principle of [Bhatia and Jain, Eq. (46)](https://arxiv.org/pdf/1803.04647#page=16) gives $`S_j=\sum_{i=1}^j(u_i-v_i)\ge0`$ for every prefix. Indeed, the minimum symplectic frame trace for the sum is at least the sum of the two separate minima. We need prefix sums only. Individual differences can have either sign.

To pass to the determinant, use $`\log(u_i/v_i)\ge(u_i-v_i)/u_i`$. If there are $`m`$ modes, summation by parts gives

```math
\sum_i\frac{u_i-v_i}{u_i}
=\frac{S_m}{u_m}
+\sum_{j=1}^{m-1}S_j
\left(\frac1{u_j}-\frac1{u_{j+1}}\right)\ge0.
```

Consequently $`\prod_i u_i\ge\prod_i v_i`$. This argument includes repeated values. Partial transposition preserves the determinant of the covariance sum. Williamson's formula and the [pure Gaussian overlap](gaussian_geometry.md#4-pure-gaussian-overlap-and-relative-squeezing) therefore give

```math
F\le\frac1{\sqrt{\det(V+W)}}
=\frac1{\prod_i u_i}\le\frac1{\prod_i v_i}.
```

Relative displacements can only lower the first expression for the overlap. By the [partial-transpose spectrum](gaussian_geometry.md#partial-transpose-symplectic-spectrum), a pair of squeezing $`a_i`$ contributes $`e^{\pm2a_i}/2`$. Sorting matches the two low branches in decreasing squeezing order and the two high branches in the reverse order. Each matched pair contributes to $`\prod_i v_i`$ the factor

```math
\frac{e^{-2a_i}+e^{-2b_i}}{2}
\frac{e^{2a_i}+e^{2b_i}}{2}
=\cosh^2(a_i-b_i).
```

Unpaired vacuum modes contribute one. This proves the bound. The [pair overlap](constructions.md#1-exact-cyclic-protocol) gives equality for the aligned product. ∎

## From Gaussian instruments to sorted matching

Fix a known catalyst with squeezing list $`a`$. Let $`s`$ sort its entries together with $`k`$ zeros, and $`t`$ sort its entries together with the target squeezings, both in decreasing order. Then $`s_i\le t_i`$ at every rank. By the [pure-branch refinement](converse.md#2-physical-gaussian-instruments-and-branch-refinement) and [componentwise Gaussian ordering](converse.md#3-ordered-squeezing-cannot-increase-on-a-fine-branch), almost every fine output has a list $`b`$ with $`b_i\le s_i`$. Thus

```math
F_{\rm branch}
\le\prod_i\mathrm{sech}^2(t_i-b_i)
\le\prod_i\mathrm{sech}^2(t_i-s_i).
```

The right side is independent of the record. Squared fidelity against the pure desired product is affine in the retained state. The same bound therefore covers mixtures, conditioning on any event of positive probability and trace-norm limits at fixed input and target, as in the [uniform ceiling proof](converse.md#4-a-uniform-fidelity-ceiling).

To attain this value, bring the input into local Schmidt frames. Send both halves of each input pair to the output slot of the same sorted rank, then apply the desired catalyst and target frame changes. Common zeros can be added to match physical slots. The output has the aligned overlap, so the second product is the **exact optimum for this catalyst**. These frame changes may be active. For the budget optimization we can choose canonical catalyst pairs from the start, since [local dressing cannot reduce the inventory](gaussian_geometry.md#6-minimum-photon-inventory-at-fixed-gaussian-entanglement).

## Why ladders exhaust the optimum

Give every occurrence its own label, including ties. Draw an arrow from the desired occurrence of rank $`i`$ to the input occurrence of rank $`i`$. Identify the two appearances of each catalyst pair. Each catalyst vertex has one incoming and one outgoing arrow. Each target starts a path and each input vacuum ends one. The only other components are cycles.

Every arrow is nonincreasing in squeezing because $`t_i\ge s_i`$. Hence cycles are constant and contribute zero loss. Dropping them can only free resources. The remaining paths give precisely the ladders in the theorem. Their total loss is the negative logarithm of the sorted optimum, and the canonical interior levels cost at most the original inventory.

Conversely, for any feasible ladders, place the common input vacuum of each block in its target slot and prepare its interior pairs. Move each level into its predecessor's slot, including the vacuum into the last slot. An empty ladder leaves its target in vacuum. The product overlap is exactly $`e^{-L(x)}`$, whether or not these arrows coincide with a globally sorted matching. These two directions prove the theorem. ∎

## Two useful special cases

**No photon cap.** For $`m_j=n_j+1`$ gaps, Jensen's inequality gives equal spacing within each ladder. Its minimum loss is

```math
g_j(m_j)=2m_j\log\cosh(r_j/m_j).
```

Start with one gap per target. Allocate each of the $`N`$ additional gaps to the largest current decrease $`g_j(m_j)-g_j(m_j+1)`$. This is exact. With $`z=r_j/m`$, the continuous derivative is $`2(\log\cosh z-z\tanh z)`$, negative because the expression in parentheses vanishes at zero and has derivative $`-z\,\mathrm{sech}^2 z`$. The second derivative in $`m`$ is $`2z^2\mathrm{sech}^2(z)/m>0`$. Each list of gains is decreasing, so the largest remaining gain is always available as the next step on some ladder.

In particular a single target obeys

```math
F_*(N,\infty)=
\mathrm{sech}^{\,2(N+1)}\!\left(\frac r{N+1}\right).
```

**One target and one available pair.** The unconstrained midpoint is optimal until its inventory exceeds the cap. Convexity and the monotonicity of the photon cost give

```math
\begin{aligned}
x_*&=\min\{r/2,\sinh^{-1}\sqrt{P/2}\},\\
F_*(1,P)&=\mathrm{sech}^2(r-x_*)\,\mathrm{sech}^2 x_*.
\end{aligned}
```

Here $`\sinh^{-1}`$ denotes the inverse function. For $`r=\log4`$ and $`P=1/4`$, the midpoint would spend $`9/8`$ photons. Instead $`x_*=\log\sqrt2`$ gives $`F_*=256/729`$, compared with $`256/625`$ without the photon cap.

## An allocation switch

Take targets $`(\log8,\log2)`$ and $`N=2`$. An allocation records the number of interior pairs on the stronger and weaker ladders, in that order.

**At least $`261/32`$ photons.** Use the levels $`\log4,\log2`$ for the stronger target and none for the weaker. All four gaps equal $`\log2`$. Their sum is fixed at $`\log16`$ for every design, padding with zero gaps if necessary. Strict Jensen equality forces these four equal gaps, hence the allocation $`(2,0)`$. The optimal fidelity is $`(4/5)^8=0.16777216`$.

**A cap of $`225/6272`$ photons.** This equals $`2\sinh^2(\log(8/7))`$, so every interior level is at most $`\log(8/7)`$. If all available pairs are assigned to the stronger target, bounding only the first gap on each ladder gives

```math
F\le\mathrm{sech}^2(\log7)\,\mathrm{sech}^2(\log2)
=\frac{784}{15625}.
```

Using only the weaker ladder gives at most $`\mathrm{sech}^2(\log8)\,\mathrm{sech}^2(\log(7/4))`$, which is smaller. These bounds include unused modes. Split the two pairs instead, using $`\log(9/8)`$ and $`\log(17/16)`$ respectively. Their inventory is $`422293/11985408`$, below the cap. For $`h(z)=(2z/(1+z^2))^2`$ the resulting fidelity is

```math
h(64/9)\,h(9/8)\,h(32/17)\,h(17/16)
>0.05132>0.050176.
```

Thus every optimum needs the split $`(1,1)`$. The displayed split certifies the allocation. Its precise levels need not optimize within that allocation. The [exact arithmetic checks](../verification/check_finite.py) reproduce the comparison.

## What an extra mode buys

At any fixed $`P>0`$, the optimum improves strictly from $`N`$ to $`N+1`$. In an optimal design remove redundant levels. Choose a last gap from a positive value $`z`$ to zero. Insert a new level $`y>0`$ just above zero. The loss decreases by $`2y\tanh z+O(y^2)`$ while the required inventory is $`2\sinh^2 y=O(y^2)`$.

If the cap binds, a positive interior level must already exist. First multiply all interior levels by $`1-Cy^2`$ for a sufficiently large fixed $`C`$. The released inventory has leading coefficient $`2C\sum_{j,i}x_{j,i}\sinh(2x_{j,i})`$ over interior levels, which can exceed two. The loss changes by only $`O(y^2)`$. For sufficiently small $`y`$ the added level fits and the linear improvement survives.

Consequently, for a required fidelity strictly above the vacuum value $`\prod_j\mathrm{sech}^2 r_j`$ and below one, the photon infimum over **all finite** mode counts has no finite minimizer. Any putative minimizer has positive inventory. Add one mode at the same cap, then shrink positive levels slightly to spend fewer photons while retaining the required fidelity. The [asymptotic theorem](tradeoff.md) describes how this infimum scales as the joint error vanishes.
