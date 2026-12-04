# From binary state discrimination to a ballistic-front receiver

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018, ISBN 978-1-107-18056-7. Chapter 3 starts on printed p. 124. [Author's text](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=132) · [Publisher's contents](https://assets.cambridge.org/97811071/80567/toc/9781107180567_toc.pdf)

| Source passage | Concept used here | Project continuation |
| --- | --- | --- |
| §3.1.1, p. 125, Theorem 3.4 | The trace distance fixes the best equal-prior success probability for binary state discrimination. | [Readout converse](../science/readout-converse.md) |
| §3.2.1, p. 140, Proposition 3.16 | Root fidelity multiplies over independent copies. | [Readout converse](../science/readout-converse.md) |
| §3.2.3, p. 155, Theorems 3.27 and 3.33 | Fidelity increases under a channel. The Fuchs–van de Graaf inequalities bound trace distance in terms of fidelity. | [Readout converse](../science/readout-converse.md) |

## What the receiver can distinguish

The two hypotheses are free hopping and the same evolution with a known, programmed phase mask at the midpoint. The receiver only accesses a window at the right-moving front. Let $`v_0`$ and $`v_1`$ be the tagged orbital restricted to that window under the two hypotheses. The detector states $`\rho_0`$ and $`\rho_1`$ have one-particle covariances $`\nu I+\delta v_hv_h^\dagger`$. The filling $`\nu`$ contributes occupation fluctuations even when the tagged particle is absent from the window.

For arbitrary access to one copy of the detector state, the textbook trace-distance rule gives the equal-prior success probability.

```math
p_{\mathrm{succ}}=\frac{1+D(\rho_0,\rho_1)}{2},
\qquad
D(\rho_0,\rho_1)=\frac12\|\rho_0-\rho_1\|_1.
```

The depth-limited receiver applies its circuit and reads out all occupations. The resulting probability laws $`P_0`$ and $`P_1`$ can be written as diagonal density matrices. Their trace distance is the total variation distance between the two laws. The same formula gives the success probability of the best decision rule on the recorded occupations.

## From one preparation to the shot bound

Watrous uses root fidelity $`F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1`$. For the diagonal states associated with $`P_0`$ and $`P_1`$, this is simply the overlap of the square roots of their probabilities. Call its deficit $`\kappa=1-F(P_0,P_1)`$. For $`N`$ independent copies of the same readout, multiplicativity and the trace-distance bound give

```math
D(P_0^{\otimes N},P_1^{\otimes N})
\le \sqrt{1-(1-\kappa)^{2N}}
\le \sqrt{2N\kappa}.
```

For fixed nonzero advantage over guessing, the product record therefore needs $`N\kappa`$ of constant order or greater. The same reasoning applies to independent settings with a uniform bound on their respective one-shot deficits. The textbook supplies this conversion. The project estimates the deficit by tracking how the phase intervention and the receiver circuit determine the detector states.

At positive filling, the likelihood relative to the equilibrium occupation law gives one bound. A depth-$`d`$ number-conserving circuit can expose only a band of the input one-particle covariance to diagonal occupation readout. The measured deficit is bounded by the squared signal in that band divided by a scale set by filling. In the dilute regime, compare vacuum and one-particle inputs to a common channel that adds the background. Fidelity monotonicity bounds distinguishability by the change of the tagged orbital and remains useful at $`\nu=0`$.

## Why passive folding reaches the bound

Partition the $`b`$ detector sites into blocks no larger than $`m=\min(b,d+1)`$. In each block, align the known propagation phase and fold the normalized uniform mode onto its endpoint with a sequence of adjacent Givens rotations. Read the endpoint occupations and sum them. The phase intervention produces a mean gap of order $`\delta b w/t`$. The variance has an equilibrium contribution of order $`b\nu/m`$ and a tagged contribution of order $`\delta b t^{-2/3}`$. Averaging independent outcomes until the variance is small on the scale of the squared mean gap gives

```math
N=\Theta\!\left(
\frac{t^2(\nu+\delta m t^{-2/3})}{\delta^2 b m w^2}
\right).
```

This scaling uses the [front assumptions](../science/README.md) and a fixed target error. The preparation, midpoint mask and detector window are part of each shot. The [receiver construction](../science/receiver-construction.md) gives the folding steps, and the [milestones](MILESTONES.md) reconstruct the argument in order.
