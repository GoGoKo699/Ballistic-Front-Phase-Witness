# Detector states and lower bounds

## Exact detector state

For a detector vector $`v`$, the restricted gauge-invariant Gaussian state has one-body matrix $`C_v=\nu I+\delta vv^*`$. This follows because the background covariance is a scalar matrix and the localized excess is a rank-one projector. The free propagators and the phase mask rotate that projector. Restricting a gauge-invariant Gaussian state retains the restricted matrix.

Let $`\tau_\nu`$ be the Gaussian detector state with covariance $`\nu I`$. Its occupation law is iid Bernoulli with parameter $`\nu`$. Write $`d\Gamma(A)=\sum_{ij} A_{ij}a_i^\dagger a_j`$. When $`\nu>0`$, rotating one orbital onto $`v/\|v\|_2`$ changes its mean to $`\nu+\delta\|v\|_2^2`$ while leaving the other orbital occupations independent with mean $`\nu`$. The corresponding one-orbital likelihood gives the operator identity

```math
\rho_v=\tau_\nu\left[I+
 \frac{\delta}{\nu(1-\nu)}
 \big(d\Gamma(vv^*)-\nu\|v\|_2^2 I\big)\right].
```

Here $`\tau_\nu`$ is a function of total detector number, so it commutes with the bracket and with every allowed circuit. For a circuit $`V`$, the likelihood relative to the reference law $`p_*(z)=\langle z|\tau_\nu|z\rangle`$ equals the diagonal of the conjugated bracket in the occupation basis $`z`$. The bracket is bounded below by $`1-\delta\|v\|_2^2/(1-\nu)`$, at least $`1/2`$ for large $`t`$ by the uniform front bounds. In the passive case, the likelihood is explicitly

```math
\frac{p_v(z)}{p_*(z)}
=1+\frac{\delta}{\nu(1-\nu)}
  \sum_i |(Wv)_i|^2 (z_i-\nu),
```

where $`W`$ is the one-particle unitary of $`V`$.

## Depth restricts the observable band

Set $`D=v_1v_1^*-v_0v_0^*`$. Conjugating the charged operator $`a_i^\dagger`$ by a depth-$`d`$ number-conserving nearest-neighbor circuit keeps its fermionic support within distance $`d`$ of $`i`$. To see this directly, a gate on a disjoint bond is even and commutes with the operator. A gate touching the support enlarges it by at most that bond and preserves its definite charge. The same argument applies to $`a_j`$ with opposite charge.

For $`|i-j|>2d`$, the two supports are disjoint. Rotating the charge on the support of the first factor multiplies the operator $`Va_i^\dagger a_jV^*`$ by a single phase, yet leaves each occupation-basis projector invariant. Its occupation-basis diagonal therefore vanishes. Denote by $`D_{[d]}`$ the matrix obtained by keeping only $`|i-j|\le 2d`$. The difference of the two likelihoods now equals the diagonal of

```math
\frac{\delta}{\nu(1-\nu)}V X_{D_{[d]}} V^*,
\qquad X_A=d\Gamma(A)-\nu\operatorname{tr}(A)I.
```

The diagonal map contracts the $`\tau_\nu`$-weighted squared norm, since $`|\langle z|B|z\rangle|^2\le\langle z|B^*B|z\rangle`$ for each $`z`$. The reference commutes with $`V`$. Diagonalize a Hermitian $`A`$ by a mode rotation, under which the reference state is invariant. Then $`X_A`$ is a sum of independent centered occupation variables weighted by the eigenvalues of $`A`$, and

```math
\operatorname{tr}(\tau_\nu X_A^2)=\nu(1-\nu)\|A\|_F^2.
```

Write $`f(p,q)=\sum_z\sqrt{p(z)q(z)}`$ for classical root fidelity. Both likelihoods are at least $`1/2`$, so $`2(1-f(p_0,p_1))`$ is bounded by a constant times the reference expectation of the squared likelihood difference. There are $`O(bm)`$ entries in the retained band for $`m=\min\{b,d+1\}`$. Each has magnitude $`O(w/t)`$ by the [front bounds](front-amplitudes.md). This gives the circuit-depth uniform estimate

```math
1-f(p_0,p_1)\le C\frac{\delta^2\|D_{[d]}\|_F^2}{\nu(1-\nu)}
\le C'\frac{\delta^2 b m w^2}{\nu t^2}.
```

## Lower bound at low filling

There is a common channel from a source space consisting of vacuum and one detector particle to $`\rho_v`$. Put $`q=\delta/(1-\nu)\le 1`$ and feed the channel with

```math
\eta_v=(1-q\|v\|_2^2)|\mathrm{vac}\rangle\langle\mathrm{vac}|+q|v\rangle\langle v|.
```

Dephase between vacuum and one particle, send vacuum to $`\tau_\nu`$, and send a one-particle matrix unit $`|i\rangle\langle j|`$ to $`a_i^\dagger\tau_\nu a_j/(1-\nu)`$. The one-particle map is completely positive by expanding $`\tau_\nu`$ as a positive weighted sum of occupation projectors. Its trace on a matrix unit is $`\delta_{ij}`$ by the canonical anticommutation relations and the scalar covariance. For $`\nu>0`$, the output on $`\eta_v`$ gives the operator identity above using $`a_i^\dagger \tau_\nu=\frac{1-\nu}{\nu}\tau_\nu a_i^\dagger`$. At $`\nu=0`$ the same channel maps $`\eta_v`$ to the exact vacuum and one-particle mixture of the detector.

Purify $`\eta_v`$ with a common flag for vacuum versus one particle. The squared distance between the two purifications is

```math
q\|v_0-v_1\|_2^2+
\left(\sqrt{1-q\|v_0\|_2^2}-\sqrt{1-q\|v_1\|_2^2}\right)^2
\le Cq\|v_0-v_1\|_2^2.
```

The inequality uses $`q\le1`$ and $`\|v_h\|_2^2\le1/2`$. Monotonicity under the common channel gives $`1-f(\rho_0,\rho_1)\le C\delta b w^2 t^{-4/3}`$, with quantum root fidelity $`f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1`$. Monotonicity under measurement yields the same bound for any one-shot circuit and readout. [Watrous, *The Theory of Quantum Information*, §3.2](https://cs.uwaterloo.ca/~watrous/TQI/)

## Combining the information bounds

Root fidelity multiplies over independent copies. The trace-distance upper bound $`\tfrac12\|\rho-\sigma\|_1\le\sqrt{1-f(\rho,\sigma)^2}`$ applies also to classical distributions. Error at most $`\epsilon`$ requires total variation at least $`1-2\epsilon`$. For a per-shot bound $`1-f\le I`$, the $`N`$-shot distance is at most $`\sqrt{2NI}`$. Taking both information bounds gives the lower estimate

```math
N\ge c_\epsilon \max\!\left\{
\frac{t^2\nu}{\delta^2 b m w^2},\quad
\frac{t^{4/3}}{\delta b w^2}
\right\}.
```

At zero filling only the second term is needed. The maximum is within a factor of two of the sum in the theorem.

## Unrestricted quantum endpoint

At positive filling, the relative entropy $`D_{\rm rel}(\rho_1\|\rho_0)`$ is at most $`\operatorname{tr}[(\rho_1-\rho_0)^2\rho_0^{-1}]`$. In their eigenbases, Jensen's inequality bounds the relative entropy by $`\log \operatorname{tr}(\rho_1^2\rho_0^{-1})`$. Apply $`\log x\le x-1`$ and use that both states have trace one. Since $`\rho_0\succeq\tau_\nu/2`$, its inverse is at most $`2\tau_\nu^{-1}`$. The exact operator likelihood and the reference variance identity then give

```math
D_{\rm rel}(\rho_1\|\rho_0)
\le \frac{2\delta^2}{\nu(1-\nu)}\|D\|_F^2
\le C\frac{\delta^2 b^2 w^2}{\nu t^2}.
```

Quantum root fidelity is at least $`\operatorname{tr}(\sqrt{\rho_1}\sqrt{\rho_0})\ge \exp(-D_{\rm rel}/2)`$, the latter inequality again following from Jensen in the two eigenbases. Both this estimate and the low-filling channel bound hold on the full detector states. Tensorizing therefore gives the same lower bound with $`m=b`$ against an arbitrary joint detector measurement across shots. The explicit depth-$`b-1`$ circuit attains that order.
