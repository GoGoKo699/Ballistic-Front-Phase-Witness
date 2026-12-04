# Thirty milestones

The route starts with the tagged orbital, then follows the phase contrast into the detector state and its occupation record. The final milestones compare the depth-limited converse with the passive receiver under the same shot accounting.

## Preparation and front propagation

### M01 · An occupation tag

**Question** What changes at the origin when the tag is prepared?

**Understanding target** Identify the Bernoulli filling ν at every site and the increase δ in mean occupation at the origin. Locate the two physical bounds ν ≤ 1/2 and δ ≤ 1−ν.

**Dependencies and connection** This preparation defines the background and the single tagged orbital used throughout both experiments.

[Science overview](../science/README.md)

### M02 · Free hopping

**Question** What permits a tag initially at the origin to influence another site?

**Understanding target** Connect the nearest-neighbor hopping Hamiltonian with one-particle amplitudes and the motion of the origin's orbital.

**Dependencies and connection** Start from M01. The same free motion carries the tag before and after the pulse.

[Front amplitudes](../science/front-amplitudes.md)

### M03 · Occupation as probability

**Question** How does a one-particle amplitude enter the measured site density?

**Understanding target** Compute the excess mean occupation as δ times the squared amplitude. Identify the phase information that can enter a future density through interference.

**Dependencies and connection** Combine M01 and M02 to connect a wave amplitude to the eventual record.

[Front amplitudes](../science/front-amplitudes.md)

### M04 · The right-moving front

**Question** Why is the detector centered near x=t?

**Understanding target** Relate the chosen hopping normalization to the maximal group velocity and identify the right-moving edge in the coordinate x/t.

**Dependencies and connection** Use M02 to locate the detector within the propagating orbital.

[Front amplitudes](../science/front-amplitudes.md)

### M05 · The front's width

**Question** What changes when x moves by order t^(1/3) from the front?

**Understanding target** Read t^(1/3) as the distance scale of the turning region, with amplitudes of order t^(-1/3) on the selected central lobe.

**Dependencies and connection** Use M04 to see why the detector and pulse can both grow with t while staying inside controlled lobes.

[Front amplitudes](../science/front-amplitudes.md)

### M06 · A phase-only mask

**Question** How does the midpoint pulse change an orbital without changing its occupations at the moment it acts?

**Understanding target** Explain how the on-site phase multiplies a complex amplitude by a unit-modulus number. Predict when this change can affect a later site density.

**Dependencies and connection** Connect M03 to a known pulse that changes the relative phases at t/2.

[Front amplitudes](../science/front-amplitudes.md)

### M07 · Interfering two hops

**Question** How does a single masked site contribute to the detector's amplitude change?

**Understanding target** Factor its midpoint path contribution into the amplitude to reach the masked site and the amplitude to reach the detector from there, times the change of phase factor.

**Dependencies and connection** Use M02 and M06 to build the perturbation as a sum over masked midpoint sites.

[Front amplitudes](../science/front-amplitudes.md)

### M08 · A shared propagation phase

**Question** Why can contributions from different masked sites add coherently near the front?

**Understanding target** Check that the factors i^y and i^(x−y) multiply to i^x. Explain how positive demodulated Bessel lobes then give the contributions a shared direction.

**Dependencies and connection** Use M05 and M07 to distinguish known geometric phase from the signs of the real front envelopes.

[Front amplitudes](../science/front-amplitudes.md)

### M09 · The mask-width gain

**Question** What is the scale of the amplitude change from w marked midpoint sites?

**Understanding target** Use two front factors of scale t^(-1/3) per term to obtain order w t^(-2/3). Explain how a centered π phase mask attains this scale.

**Dependencies and connection** Build on M07 and M08. The same two factors give an upper envelope for other phase choices.

[Front amplitudes](../science/front-amplitudes.md)

### M10 · A common-sign occupation contrast

**Question** How does a small coherent amplitude change become a population signal?

**Understanding target** Factor the difference of the two squared amplitudes. Combine the sum of order t^(-1/3) with the change of order w t^(-2/3) to get order w/t, with a common sign for the chosen mask.

**Dependencies and connection** Use M03 and M09 to identify the occupation contrast collected by the receiver.

[Front amplitudes](../science/front-amplitudes.md)

## Detector states and repeated discrimination

### M11 · Reference filling

**Question** Why does the untagged detector state stay fixed under the receiver?

**Understanding target** Describe the Bernoulli product state as a function of total detector number and use number conservation to establish invariance.

**Dependencies and connection** Use M01 to identify the common noise background of every allowed detector circuit.

[Readout converse](../science/readout-converse.md)

### M12 · The detector covariance

**Question** How does restricting the chain to b sites affect the tag?

**Understanding target** Write the restricted covariance as the sum of νI and the outer product of the restricted tag times δ. Interpret the restricted orbital norm as the weight of the tag in the window.

**Dependencies and connection** Combine M03 and M11 to make the local quantum states under the two hypotheses explicit.

[Readout converse](../science/readout-converse.md)

### M13 · One mode above equilibrium

**Question** How many effective modes does the tag perturb in the detector state?

**Understanding target** Rotate the covariance into a basis containing the restricted orbital and identify one shifted occupation eigenvalue. Recognize why the Gaussian likelihood relative to positive filling becomes linear in that mode's number operator.

**Dependencies and connection** Use M12 to pass from a one-particle covariance to a many-body probability law.

[Readout converse](../science/readout-converse.md)

### M14 · Reading every number bit

**Question** What is the observable data after the receiver circuit?

**Understanding target** Identify the full occupation string and explain how its law arises by taking the diagonal of the transformed detector state.

**Dependencies and connection** Use M11 and M13 to connect the quantum model to data retained on every shot.

[Readout converse](../science/readout-converse.md)

### M15 · Two simple hypotheses

**Question** How does trace distance determine success in deciding whether the mask fired?

**Understanding target** Use the equal-prior binary discrimination formula. For diagonal records, translate trace distance into total variation and connect it to the best decision on the record.

**Dependencies and connection** Build on M14. The same success criterion can assess site counting, a folded receiver or an unrestricted measurement.

[Readout converse](../science/readout-converse.md)

### M16 · Fidelity over shots

**Question** Why is a single-shot fidelity deficit a natural unit of statistical information here?

**Understanding target** Explain fidelity multiplication over independent copies and use the trace-distance upper bound to see why constant discrimination advantage requires a constant total deficit scale.

**Dependencies and connection** Use M15 and the [Watrous bridge](ANCHOR_BRIDGE.md#from-one-preparation-to-the-shot-bound) to translate a one-shot bound into a shot lower bound.

[Readout converse](../science/readout-converse.md)

## Limits on the detector

### M17 · A band of covariance contrast

**Question** What scale controls the matrix entries of the difference between two detector covariances?

**Understanding target** Expand the difference of the two orbital outer products and use the front-amplitude and mask-change bounds to control every entry by order δw/t.

**Dependencies and connection** Combine M09 and M12 to identify how much input contrast each visible coherence can contribute.

[Readout converse](../science/readout-converse.md)

### M18 · The receiver light cone

**Question** How far can d layers carry the support of a local mode operator?

**Understanding target** Count at most one spatial step per nearest-neighbor layer. Relate the reach of each endpoint to overlap of the two cones for a covariance entry.

**Dependencies and connection** Use M14 to relate physical circuit depth to which input terms can reach an occupation record.

[Readout converse](../science/readout-converse.md)

### M19 · Independent charge rotations

**Question** Why can an off-diagonal term with disjoint endpoint cones have no occupation diagonal?

**Understanding target** Use the definite charge of the propagated creation and annihilation operators. An occupation-basis expectation is unchanged by a phase rotation on either disjoint support and the charged term picks up a phase.

**Dependencies and connection** Connect M11 and M18 to remove far-separated coherences even for interacting number-conserving gates.

[Readout converse](../science/readout-converse.md)

### M20 · The number of visible entries

**Question** Why does the geometric factor scale as bm for m=min(b,d+1)?

**Understanding target** Count a band of width of order d+1 across b rows, including the saturation at the full matrix when depth reaches the detector width.

**Dependencies and connection** Use M17 and M19 to recover the detector depth factor in the converse.

[Readout converse](../science/readout-converse.md)

### M21 · Equilibrium-weighted contraction

**Question** How does a matrix-entry bound control the score of a complete occupation record?

**Understanding target** Follow the weighted projection onto the occupation diagonal and the quadratic form of one-body operators in the Bernoulli product state. Track the scale ν in the resulting denominator.

**Dependencies and connection** Build on M11, M13 and M20 to see why additional classical processing cannot recover lost signal.

[Readout converse](../science/readout-converse.md)

### M22 · Dilute detection

**Question** Why does a finite-density estimate alone leave a gap at zero filling?

**Understanding target** Read ν=0 as the vacuum-plus-one-particle regime of the detector. Identify the changing particle weight and changing mode as potential sources of evidence.

**Dependencies and connection** Connect M12 and M21 to motivate a bound based on a different state representation.

[Readout converse](../science/readout-converse.md)

### M23 · A common background channel

**Question** How can a vacuum/one-particle comparison bound the detector state's fidelity?

**Understanding target** Interpret the background-insertion map as one channel used for both hypotheses. Apply fidelity monotonicity and relate the input-state change to the difference of the restricted orbitals.

**Dependencies and connection** Use M16 and M22 to obtain a bound that stays finite at zero filling.

[Readout converse](../science/readout-converse.md)

### M24 · Combining the two limits

**Question** Which limitation determines the shot lower bound at a given filling and depth?

**Understanding target** Compare the finite-filling and vacuum/one-particle bounds on distinguishability. Identify why their joint shot condition is the maximum of two scales, equivalent within constants to their sum.

**Dependencies and connection** Use M21 and M23 to recover the two terms in the theorem.

[Readout converse](../science/readout-converse.md)

## Passive receiver and shot-cost law

### M25 · Block modes

**Question** Which orbital does the attaining receiver use in each detector block?

**Understanding target** Specify the normalized flat mode after accounting for the known phase i^x. Use the common sign of the amplitude change to explain why its components add in the mode overlap.

**Dependencies and connection** Connect M08 and M10 to the receiver's choice of a hypothesis-independent known mode.

[Receiver construction](../science/receiver-construction.md)

### M26 · Folding with adjacent rotations

**Question** How does a block mode reach one endpoint without a long-range gate?

**Understanding target** Follow sequential adjacent Givens rotations through a block of at most m sites. Account for at most m−1 layers, parallel execution across blocks and order b rotations in total.

**Dependencies and connection** Use M18 and M25 to see why the construction fits within the charged detector-depth budget.

[Receiver construction](../science/receiver-construction.md)

### M27 · The summed endpoint signal

**Question** Why does summing the endpoint occupations keep a mean gap of order δbw/t?

**Understanding target** Compute how a coherent block overlap increases the signal per block and combine the contributions over all blocks, including the possible smaller final block.

**Dependencies and connection** Use M10, M25 and M26 to recover the numerator of the receiver's signal-to-noise comparison.

[Receiver construction](../science/receiver-construction.md)

### M28 · Two sources of counting variance

**Question** How does coherent folding change the background and tagged contributions to variance?

**Understanding target** Identify a background contribution of scale bν/m and a tagged contribution of scale δb t^(-2/3). Explain why one selected mode per block reduces the number of background contributions.

**Dependencies and connection** Combine M11, M12 and M27 to derive the performance of the threshold on the averaged endpoint sum.

[Receiver construction](../science/receiver-construction.md)

### M29 · The crossover

**Question** When does a deeper receiver stop improving the leading shot scale?

**Understanding target** Compare ν with δm t^(-2/3). Explain the depth gain on the filling-dominated side, its saturation on the dilute side and the endpoint m=b.

**Dependencies and connection** Use M24 and M28 to interpret the matching lower and upper bounds in the same variables.

[Receiver construction](../science/receiver-construction.md)

### M30 · The full resource comparison

**Question** What does the experiment buy by increasing mask width, detector width or depth?

**Understanding target** Explain the shot law together with its model assumptions and per-shot resources. Identify which mechanism supports each parameter dependence and what the finite-depth and unrestricted-detector endpoints certify.

**Dependencies and connection** Combine M05, M09, M16, M24 and M29. This reconstructs the result from a physical intervention, an observation class and a decision rule.

[Science overview](../science/README.md)
