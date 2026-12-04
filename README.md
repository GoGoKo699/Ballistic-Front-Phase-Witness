# Ballistic Front Phase Witness

**How many shots does it take to see a phase pulse at a ballistic front?** An onsite phase pulse leaves every instantaneous site occupation unchanged. Propagation after the pulse turns the phase change into a measurable occupation signal. At nonzero filling, coherently mixing nearby detector modes reduces the number of shots needed to resolve that signal.

Consider a nearest-neighbor free-fermion chain with background filling $`\nu`$ and one extra local occupation $`\delta`$ at the source. Let $`t`$ be the propagation time, $`w`$ the number of sites available for a phase mask at time $`t/2`$, and $`b`$ the number of consecutive sites measured near the right front. A receiver may apply $`d`$ layers of local number-conserving gates before reading the final occupations. Write $`m=\min(b,d+1)`$. At fixed testing error, the optimal number of fresh shots is

```math
N_\star=\Theta\!\left(
\frac{t^2(\nu+\delta m t^{-2/3})}{\delta^2 b m w^2}
\right).
```

The law holds for $`0\leq\nu\leq 1/2`$, $`0\lt\delta\leq 1-\nu`$, and $`1\leq b,w\leq c t^{1/3}`$ for a sufficiently small fixed $`c`$ and large $`t`$. Independent preparations, a calibrated pulse and complete per-shot scoring are part of the model.

| Regime, with fixed tag and front-scale pulse and detector widths | Direct site counts | Coherent readout across the detector |
| --- | --- | --- |
| Fixed positive filling | $`\Theta(t)`$ | $`\Theta(t^{2/3})`$ |
| Vacuum background | $`\Theta(t^{1/3})`$ | $`\Theta(t^{1/3})`$ |

A contiguous midpoint $`\pi`$ pulse changes the arrival profile. Divide the detector into blocks of size $`m`$, rotate a phase-aligned mode in each block to one site, and count those sites. The receiver uses $`O(b)`$ neighboring two-mode rotations in at most $`d`$ layers. A depth bound on the off-diagonal correlations accessible to any local number-conserving receiver proves optimality. An unrestricted detector measurement achieves the same shot order as recombining the entire window.

## Read and reproduce

- [Model, results and proofs](science/README.md)
- [Finite chain and apparatus](science/finite-apparatus.md)
- [Watrous bridge](learning/ANCHOR_BRIDGE.md) and [30 milestones](learning/MILESTONES.md)
- [Verification](verification/README.md)
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib)

The shot count compares receivers on the same propagation experiment. Each shot includes preparation, the selected pulse or reference, propagation and readout. Preparation and control latencies enter separately if the comparison is made in elapsed device time.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
