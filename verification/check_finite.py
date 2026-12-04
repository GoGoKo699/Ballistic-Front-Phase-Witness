"""Reproduce the open-chain and finite-hold errors in science/finite-apparatus.md."""

from math import ceil, pi

import numpy as np
from scipy.fft import dst, idst
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv


def infinite_line_contrast(time, detector_sites, mask_sites):
    """Return the ideal pi-mask site contrast after removing the phase i**x."""
    original = jv(detector_sites, time)
    half_time = time / 2
    mask_to_detector = jv(detector_sites[:, None] - mask_sites, half_time)
    kicked = original - 2 * (mask_to_detector @ jv(mask_sites, half_time))
    return original**2 - kicked**2


def open_chain_errors(time, buffer_coefficient, detector_sites, mask_sites, reference):
    """Compare ideal open-chain propagation with the line and a finite hold."""
    buffer = ceil(buffer_coefficient * time ** (1 / 3))
    num_sites = time + 2 * buffer - 1
    source = buffer - 1
    detectors = detector_sites + source
    mask = np.zeros(num_sites)
    mask[mask_sites + source] = 1
    initial = np.zeros(num_sites, dtype=complex)
    initial[source] = 1
    energies = -np.cos(pi * np.arange(1, num_sites + 1) / (num_sites + 1))

    def evolve_free(state, duration):
        modes = dst(state, type=1, norm="ortho")
        return idst(np.exp(-1j * duration * energies) * modes, type=1, norm="ortho")

    midpoint = evolve_free(initial, time / 2)
    original = evolve_free(midpoint, time / 2)[detectors]
    kicked = evolve_free(midpoint * (1 - 2 * mask), time / 2)[detectors]
    contrast = abs(original) ** 2 - abs(kicked) ** 2
    scale = reference.min()
    boundary_error = np.max(abs(contrast - reference)) / scale

    hold_errors = []
    if buffer_coefficient == 3:
        hopping = -0.5 * np.ones(num_sites - 1)
        for strength in (pi, 4 * pi):
            duration = pi / strength
            free_duration = (time - duration) / 2
            hamiltonian = diags((hopping, strength * mask, hopping), (-1, 0, 1), format="csr")
            before_hold = evolve_free(initial, free_duration)
            after_hold = expm_multiply(-1j * duration * hamiltonian, before_hold)
            held = evolve_free(after_hold, free_duration)[detectors]
            hold_errors.append(np.max(abs(abs(held) ** 2 - abs(kicked) ** 2)) / scale)
    return boundary_error, hold_errors


def check_finite_apparatus():
    expected = {
        512: (0.116, 0.000643, 1.062e-6, 0.0270, 0.00170),
        4096: (0.155, 0.000865, 1.393e-6, 0.00144, 0.0000369),
        32768: (0.165, 0.000922, 1.475e-6, 0.000293, 0.00000843),
    }
    print("time\tbuffer 1\tbuffer 2\tbuffer 3\thold pi\t\thold 4 pi")
    for time, expected_row in expected.items():
        # Use the leading edge of each window at the corresponding front.
        width = max(1, int(0.2 * time ** (1 / 3)))
        detectors = time + np.arange(width)
        mask = time // 2 + np.arange(width)
        reference = infinite_line_contrast(time, detectors, mask)
        assert reference.min() > 0
        error_one, _ = open_chain_errors(time, 1, detectors, mask, reference)
        error_two, _ = open_chain_errors(time, 2, detectors, mask, reference)
        error_three, hold_errors = open_chain_errors(time, 3, detectors, mask, reference)
        result = [error_one, error_two, error_three, *hold_errors]
        np.testing.assert_allclose(result, expected_row, rtol=0.006, atol=1e-9)
        print(str(time) + "\t" + "\t".join(f"{value:.6g}" for value in result))


if __name__ == "__main__":
    check_finite_apparatus()
