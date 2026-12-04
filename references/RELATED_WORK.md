# Related work

## Propagation and interventions

Bhandari and Durganandini derive the local Airy scaling of extremal fronts in continuous-time quantum walks, using the same turning-point mechanism as the free kernel here. The Bessel bounds used in our proof are standard. We use them on both legs of propagation to bound how much one in-flight control can change the signal over an entire detector window. [Bhandari and Durganandini](https://doi.org/10.1103/PhysRevA.99.032313) · [Landau](https://doi.org/10.1112/S0024610799008352) · [DLMF §10.19](https://dlmf.nist.gov/10.19)

Sur and Subrahmanyam study how a local instantaneous operation interferes with spin-chain state transfer. Their calculation also factors the evolution into two propagation legs and an intervening operation. Here the pulse is diagonal in site occupation, and the statistical task is discriminating two terminal occupation laws under a charged receiver-depth constraint. [Sur and Subrahmanyam](https://arxiv.org/abs/1805.11795)

## Fermionic measurements and statistics

Gluza and Eisert use densities after a quench to reconstruct fermionic covariances. Naldesi and coauthors use programmable beam splitters and imaging to estimate correlation functions. We use related readout operations to collect a single binary-testing signal from each detector block. The rank-one model and a converse for local number-conserving circuits give a matched shot bound for this task. [Gluza and Eisert](https://doi.org/10.1103/PhysRevLett.127.090503) · [Naldesi et al.](https://arxiv.org/abs/2205.00981)

Fock-space trace and determinant identities for quadratic fermion systems are standard. The additive likelihood used here follows from the special covariance consisting of a uniform background plus a rank-one update. State discrimination, tensor-product fidelity and quantum data processing enter the sampling converse. [Klich](https://arxiv.org/abs/cond-mat/0209642) · [Watrous, Ch. 3](https://johnwatrous.com/theory-of-quantum-information/)

## Related lattice problems

[Ballistic Density Monitoring](https://github.com/GoGoKo699/Ballistic-Density-Monitoring) asks how far continuous monitors must reach at fixed gain to avoid changing a long-wavelength density covariance. [Ballistic Quantum Capacity Delay](https://github.com/GoGoKo699/Ballistic-Quantum-Capacity-Delay) uses the Airy front to locate the first positive-capacity time for a passive channel between apertures. Here the readout acts only after propagation and detects a phase intervention at the front. The noise comes from the occupation background and the depth limits access to correlations in the receiver.

[Quantum Flux Observability](https://github.com/GoGoKo699/Quantum-Flux-Observability) uses phase controls to distinguish fixed flux assignments on short-time hopping graphs. Here the hopping Hamiltonian is common, and the varied operation is the applied phase pulse. The shot law depends on the moving front and the extent of mode mixing in the detector.
