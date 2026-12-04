# Ballistic-front phase detection

A phase pulse midway through a free-fermion walk preserves all site occupations at the moment of application. The pulse changes how amplitudes interfere at the right-moving front. The detector observes a weak local occupation signal on top of a particle background. Coherent mixing of the detector sites before counting can increase the signal-to-noise ratio.

## Model and resources

Fermions hop on the infinite integer line. The one-particle Hamiltonian has matrix elements $`h_{j,j+1}=h_{j+1,j}=-1/2`$. The occupation at each site is initially independent, with mean $`\nu`$ except at site zero, where it is $`\nu+\delta`$. Assume $`0\le\nu\le 1/2`$ and $`0<\delta\le 1-\nu`$. The input is the gauge-invariant product state with these means.

Each independent shot runs for free propagation time $`t`$. The two hypotheses are free propagation and the same propagation with an instantaneous phase mask at $`t/2`$. The mask is programmed once and consists of onsite phase shifts on at most $`w`$ sites. The receiver sees only the $`b`$ consecutive sites centered on the nearest integer to $`t`$, with either convention for half-integer ties. It uses at most $`d`$ layers of disjoint nearest-neighbor, two-site, number-conserving gates inside the detector, then reads the site occupations. The circuit and mask are fixed across shots. Preparation, evolution and occupation detection are charged in every shot, including every empty snapshot. The decision rule has equal priors and must reach error at most a fixed $`\epsilon\in(0,1/2)`$.

## Sharp shot law

There are numerical constants $`c>0`$ and $`t_0`$ such that for $`t\ge t_0`$, integers $`1\le b,w\le c t^{1/3}`$, and integer depth $`d\ge 0`$, the optimal number of shots is

```math
N_* = \Theta_\epsilon\!\left(
\frac{t^2(\nu+\delta m t^{-2/3})}{\delta^2 b m w^2}
\right),\qquad m=\min\{b,d+1\}.
```

The constants are uniform in the displayed widths, depth, filling and tag strength. The lower bound permits arbitrary interacting gates under the stated locality and number constraints and any classical decision on the full occupation data. The explicit receiver uses a centered $`\pi`$ mask, at most $`b-1`$ number-preserving Givens rotations and one retained occupation bit per block of detector sites. The unrestricted receiver, with arbitrary measurements on the detector states of all shots jointly, has the same shot order as $`m=b`$.

At fixed positive filling and tag, choosing both widths proportional to $`t^{1/3}`$ gives $`\Theta(t)`$ shots for direct site counting and $`\Theta(t^{2/3})`$ with coherent access across the detector. At zero filling the shot order is independent of depth. The two terms in the formula resolve the crossover when $`\nu`$ is comparable to $`\delta m t^{-2/3}`$.

## Proof and checks

- [Front amplitudes and phase mask](front-amplitudes.md) gives uniform bounds for every mask and a matching centered construction.
- [Detector states and lower bounds](readout-converse.md) derives the exact occupation likelihood, depth converse and unrestricted endpoint.
- [Receiver construction](receiver-construction.md) gives the attaining circuit, decision rule and resource count.
- [Finite apparatus](finite-apparatus.md) treats finite chains and control effects.
- [Verification](../verification/README.md) has the reproducible finite checks.
