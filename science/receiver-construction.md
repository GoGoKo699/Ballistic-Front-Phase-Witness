# Receiver construction

Use the [centered sign flip](front-amplitudes.md#centered-sign-flip) for the phase mask. On the $`b`$ detector sites, partition the interval into consecutive blocks of size $`m=\min\{b,d+1\}`$, with a possibly shorter final block.

## Fold each block into one mode

For a block $`B`$ of length $`l`$, use the normalized orbital with components $`i^x/\sqrt l`$ at $`x\in B`$. A chain of $`l-1`$ adjacent two-mode Givens rotations maps this orbital to the right endpoint of $`B`$. At each bond, the rotation collects the amplitudes accumulated so far into the next site. The complex phases can be incorporated into the two-mode rotations. Different blocks run in parallel, so the depth is at most $`m-1\le d`$. One-site blocks need only the occupation measurement. The gate count is $`b-\lceil b/m\rceil`$.

The endpoint component under hypothesis $`h`$ is, up to a fixed complex phase,

```math
s_h(B)=\frac{1}{\sqrt l}\sum_{x\in B}a_h(x),
\qquad a_h(x)=i^{-x}v_h(x).
```

The front estimates give $`s_0(B),s_1(B)\asymp\sqrt l\,t^{-1/3}`$ and $`s_0(B)-s_1(B)\asymp\sqrt l\,w t^{-2/3}`$, all positive. The excess occupations at the folded endpoints are $`\delta s_h(B)^2`$. The difference of those means is $`\Theta(\delta l w/t)`$ in each block, with the same sign across blocks.

## Count the selected sites

Let $`Y`$ be the number of occupied block endpoints in a single shot. The detector state remains Gaussian under the passive circuit. The difference of the two expectations is $`\Theta(\delta b w/t)`$. Under either hypothesis the variance is bounded by the mean. Indeed, the law of the number in the retained subspace is the law of a sum of independent occupied orbitals after diagonalizing the restricted one-body matrix. Every such Bernoulli term has variance bounded by its mean. It follows that

```math
\operatorname{Var}_h(Y)\le \mathbb{E}_h Y
\le C\left(\frac{b}{m}\nu+\delta b t^{-2/3}\right),
\qquad h=0,1.
```

Use the midpoint of the two known expectations as a threshold for the sample mean of $`Y`$. Chebyshev's inequality gives error at most the prescribed fixed constant in each hypothesis with

```math
N\le C_\epsilon\left(
\frac{t^2\nu}{\delta^2 b m w^2}
+\frac{t^{4/3}}{\delta b w^2}
\right)
```

shots, rounded up to an integer. The rule uses every shot. The mask, receiver circuit and threshold are calculated from the specified dynamics, geometry and input parameters before the experiment.

## What receiver depth buys

At fixed positive filling, coherent folding concentrates the excess amplitude into one readout channel per block. It also cuts the number of background occupation bits in the score to order $`b/m`$. The shot order is $`t^2/(b m w^2)`$ for fixed tag strength. At zero filling, the score noise comes from the tagged particle itself and the shot order is independent of $`m`$. For a varying filling the crossover is at $`\nu\asymp\delta m t^{-2/3}`$. Reaching full-detector coherence requires linear depth in $`b`$ with this nearest-neighbor gate geometry. Each shot still includes the free propagation time $`t`$ and the separate receiver operation.
