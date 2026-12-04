# Finite verification

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_front.py
python verification/check_finite.py
```

The script uses deterministic inputs and fails on any violated check. It evaluates the Bessel propagation formula at four times and checks the predicted site-contrast and depth-dependent receiver rates. It compares the exact occupation likelihood with all 32 probabilities from a separate determinant calculation.

The interacting receiver calculation builds a six-mode Fock space and draws fixed-seed number-preserving two-site gates with an interaction phase. It verifies that bilinears beyond the circuit's depth-dependent distance have vanishing occupation diagonals, checks the weighted projection bound, and compares the predicted occupation likelihood difference with direct Gaussian-state propagation. The particle-addition calculation compares the channel output with a Gaussian density evaluated by matrix exponentiation.

The last rates concern one-shot statistical separation. The script evaluates Hellinger distances for the block detector and Bures distances for the two-mode receiver model at vacuum, dilute, and finite background filling. The printed ratios divide those squared distances by the predicted rate. These finite checks illustrate the uniform bounds established in the analysis.

The finite-chain script reproduces the [apparatus table](../science/finite-apparatus.md#finite-numerical-checks) with open-chain sine transforms and sparse evolution during the pulse. It checks the effect of walls at several buffer distances and compares two finite-strength pulses with an ideal mask on the same chain.
