# Gaussian Entanglement Borrowing

How many optical modes and photons must a pure Gaussian catalyst contain to lend a fixed amount of entanglement while being returned almost unchanged?

With a fixed number of modes and a fixed initial photon budget, the best squared joint fidelity can be found by optimizing a finite set of squeezing ladders. Both parties can attain it by permuting modes locally in canonical Gaussian frames. Even postselecting a rare measurement outcome cannot improve the optimum.

## Question and main results

Alice and Bob begin with a known pure Gaussian catalyst and local vacuum target modes. They use local Gaussian processing to approximate the product of the **original catalyst and a prescribed pure Gaussian target**. The squared joint fidelity is at least $`1-\varepsilon`$; this single condition includes catalyst return, target preparation and decoupling.

### Which target should get the available modes?

Take two target pairs with squeezings $`\log 8`$ and $`\log 2`$, and allow two entangled catalyst pairs. The initial photon cap counts both parties. [The finite-budget theorem](science/finite.md) gives the following change in optimal design.

| Initial mean photon cap | Optimal use of the two catalyst pairs | Joint fidelity |
|---|---|---|
| $`261/32`$ | Both on the stronger target | Exactly $`(4/5)^8=0.16777216`$ |
| $`225/6272`$ | One on each target | Above 0.05132, while either unsplit design gives at most 0.050176 |

For each allocation, choose descending squeezing levels from each target to vacuum. Every interior level $`x`$ costs $`2\sinh^2 x`$ photons. Every gap $`d`$ adds $`2\log\cosh d`$ to the negative log fidelity. Minimize this convex loss for each allocation and choose the smallest value. Prepare the interior pairs and cyclically shift each ladder by one slot. The [proof and examples](science/finite.md#an-allocation-switch) explain why this search covers all allowed protocols.

With just one target of squeezing $`r`$ and at most $`N`$ catalyst pairs, removing the photon cap gives the exact answer

```math
F_*(N,\infty)=\mathrm{sech}^{2(N+1)}
\left(\frac{r}{N+1}\right).
```

### How the costs grow at high accuracy

Let $`n`$ count the catalyst's nonzero Gaussian Schmidt pairs, and let $`E`$ count its initial mean photons across both parties. The optimal constructions use exactly $`n`$ physical catalyst modes per party. For a fixed target with $`k\ge1`$ nonzero squeezings $`r_1,\ldots,r_k>0`$, define

```math
R=\sum_{j=1}^k r_j,\qquad
K=\sum_{j=1}^k(\cosh r_j-1),\qquad
H=\sum_{j=1}^k\int_0^{r_j}\sinh^2x\,dx.
```

| Result | Sharp small-error statement |
|---|---|
| Minimum catalyst modes, with unrestricted initial photons | $`\varepsilon n_{\min}\to R^2`$ |
| Infimum initial photons, with any finite catalyst mode count | $`\varepsilon E_{\rm opt}\to2K^2`$ |
| Optimal photon coefficient at the minimum mode coefficient | $`\varepsilon n\to R^2`$ requires $`\liminf\varepsilon E\ge2RH`$, attained by uniform ladders |
| Simultaneous finite normalized budgets | $`u\ge R^2`$ and $`v\ge V(u)`$, with the full boundary below |

The separate mode and photon optima use different families. At every finite normalized mode budget, the necessary photon coefficient is strictly above $`2K^2`$.

For $`\lambda\ge0`$, write

```math
A_\lambda=\sum_{j=1}^k\int_0^{r_j}
\sqrt{\sinh^2x+\lambda}\,dx,
\qquad
V(u)=2\sup_{\lambda\ge0}\{A_\lambda^2-\lambda u\}.
```

A finite budget pair $`(u,v)`$ is attainable when protocols exist for every sufficiently small requested $`\varepsilon`$ with fidelity at least $`1-\varepsilon`$ and
$`\limsup\varepsilon n\le u`$, $`\limsup\varepsilon E\le v`$.
The region $`u\ge R^2,\ v\ge V(u)`$ is exact in this asymptotic sense. The [model](science/model.md) states the finite inequality and all quantifiers; the [tradeoff proof](science/tradeoff.md) gives the boundary and its attaining families.

For one target pair of squeezing $`r`$, the individual coefficients are $`r^2`$ and $`2(\cosh r-1)^2`$. At $`r=1`$, the minimum-mode endpoint has normalized costs $`(1,0.813430)`$, while the photon infimum is $`0.589873`$ and requires an unbounded normalized mode count.

![Asymptotic catalyst mode and photon budget boundary for one target with squeezing r equal to one](verification/tradeoff.svg)

## A catalyst prepared before the request

Allow at most $K$ target pairs with total squeezing at most $R$. Here $K$ counts pairs, independently of the photon notation above. With unrestricted photons, preparing one catalyst for every request raises the sharp mode coefficient from $R^2$ to $R^2\sum_{j=1}^K(2j-1)^{-1}$. For two possible pairs the increase is one third. The asymptotic holds for fixed $K,R$ as joint infidelity tends to zero. [Derivation and checks](science/universal.md)

## Reading routes

| Reader's question | Start here |
|---|---|
| What is the scientific argument? | [Scientific overview](science/README.md) |
| How can I learn the ideas in order? | [Learning route](learning/README.md), [Weedbrook bridge](learning/anchor.md), and [30 milestones](learning/milestones.md) |
| What is allowed, charged and returned? | [Model and theorem statements](science/model.md) |
| What is optimal for a given inventory? | [Exact finite optimization](science/finite.md) and [numerical checks](verification/check_finite.py) |
| Why can no allowed Gaussian protocol beat the bound? | [Gaussian geometry](science/gaussian_geometry.md), then [finite-resource converse](science/converse.md) |
| How are the optimal catalysts built? | [Passive constructions](science/constructions.md) |
| How do mode and photon budgets interact? | [Complete asymptotic tradeoff](science/tradeoff.md) |
| What does the result mean for optical resources? | [Physical interpretation and non-Gaussian comparisons](science/interpretation.md) |
| What is inherited from earlier work? | [Related work](references/related_work.md) and [bibliography](references/references.bib) |
| How can the calculations be reproduced? | [Verification guide](verification/README.md) |

For the exact finite result, a determinant bound yields the optimal overlap of two Gaussian Schmidt lists. The asymptotic proof uses a bound on the squared displacement of the lists. Componentwise Gaussian squeezing monotonicity then bounds every refined measurement branch, including branches contributing to rare success events. A weighted integral inequality gives the resource constraints. Cyclically shifting graded squeezing ladders saturates every asymptotic supporting bound.

## Learning the project

The learning route uses **Weedbrook et al., _Gaussian Quantum Information_ (2012)** as its single educational anchor. The [source bridge](learning/anchor.md) identifies the relevant sections, translates quadrature and covariance conventions, and connects the review to the project's joint-return criterion and resource optimization.

The [30-milestone map](learning/milestones.md) develops the background and then the scientific argument, with dependencies and canonical proof pointers. It connects optical modes, photons, Gaussian measurements and state fidelity to the two resource obstructions, the attaining ladders and the complete tradeoff. The [learning entrypoint](learning/README.md) explains how these routes fit together.

## Scope

The catalyst is pure Gaussian and the target is a fixed finite pure Gaussian state. The operations are physical Gaussian LOCC instruments and the trace-norm closure of their normalized retained outputs for a fixed input and target. Local Gaussian ancillary resources, classical communication and positive-probability postselection are allowed.

The photon resource is the **initial catalyst inventory** at a common fixed oscillator frequency. It includes initial local squeezing and displacement. It does not charge catalyst preparation complexity or local control work. For canonical targets, the attaining permutations conserve actual photons exactly.

The exact finite optimization and the small-error frontier both rely on catalyst purity and Gaussian operations. Mixed catalysts and general non-Gaussian controls remain outside the theorem. [Explicit non-Gaussian embeddings](science/interpretation.md#6-why-the-gaussian-model-matters) show why the Gaussian restrictions affect the resource laws.

## Reproduction

The checks use Python 3.12 with pinned numerical dependencies. From the repository root:

```bash
python -m pip install -r verification/requirements.txt
python verification/run_checks.py
python verification/plot_tradeoff.py
```

The suite checks the finite allocation switch, covariance overlaps, sorted matching, the geometric constants, finite resource inequalities, prescribed-error constructions and multimode tradeoff formulas. It writes the documented JSON records and finishes with `PASS: all finite scientific checks completed.` The figure is generated from the analytical boundary. Finite numerical checks support the implementations and normalizations; the proofs in `science/` establish the general results.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

## License

[MIT License](LICENSE).
