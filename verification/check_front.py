"""Finite checks for the ballistic-front phase witness."""

import numpy as np
from scipy.linalg import expm
from scipy.special import jv


def front_amplitudes(time, detector_width, mask_width):
    """Return the front amplitudes after removing the common phase i**x."""
    sites = round(time) + np.arange(detector_width) - detector_width // 2
    half_time = time / 2
    mask = round(half_time) + np.arange(mask_width) - mask_width // 2
    original = jv(sites, time)
    change = 2 * (jv(sites[:, None] - mask, half_time) @ jv(mask, half_time))
    return original, original - change


def bright_amplitudes(amplitudes, depth):
    """Retain the flat orbital from each complete receiver block."""
    block_size = min(len(amplitudes), depth + 1)
    full_blocks = len(amplitudes) // block_size
    complete = amplitudes[: full_blocks * block_size]
    return complete.reshape(full_blocks, block_size).sum(axis=1) / np.sqrt(block_size)


def check_front_scaling():
    for time in (4096, 32768, 262144, 2097152):
        width = round(time ** (1 / 3) / 4)
        original, kicked = front_amplitudes(time, width, width)
        contrast = original**2 - kicked**2
        assert np.all((original > kicked) & (kicked > 0))
        scaled_contrast = time * contrast / width
        assert np.all((0.2 < scaled_contrast) & (scaled_contrast < 0.8))

        scaled_scores = []
        for depth in (0, width // 3, width - 1):
            bright_original = bright_amplitudes(original, depth)
            bright_kicked = bright_amplitudes(kicked, depth)
            score = np.sum((bright_original**2 - bright_kicked**2) ** 2)
            block_size = min(width, depth + 1)
            scaled_score = score * time**2 / (width**3 * block_size)
            assert 0.08 < scaled_score < 0.7
            scaled_scores.append(round(float(scaled_score), 4))

        print(
            f"t={time:>7}, b=w={width:>2}, scaled site contrast "
            f"[{scaled_contrast.min():.4f}, {scaled_contrast.max():.4f}], "
            f"scaled detector scores {scaled_scores}"
        )


def occupation_patterns(width):
    return (np.arange(2**width)[:, None] >> np.arange(width)) & 1


def occupation_law(probabilities, filling, tag):
    """Evaluate the optional forced-occupation law for a passive receiver."""
    occupations = occupation_patterns(len(probabilities))
    if filling == 0:
        law = np.zeros(len(occupations))
        law[0] = 1 - tag * probabilities.sum()
        law[2 ** np.arange(len(probabilities))] = tag * probabilities
        return law

    num_occupied = occupations.sum(axis=1)
    product_law = filling**num_occupied * (1 - filling) ** (
        len(probabilities) - num_occupied
    )
    likelihood = 1 + tag * ((occupations - filling) @ probabilities) / (
        filling * (1 - filling)
    )
    return product_law * likelihood


def check_exact_occupation_law():
    rng = np.random.default_rng(523)
    width = 5
    direction = rng.normal(size=width) + 1j * rng.normal(size=width)
    direction *= 0.3 / np.linalg.norm(direction)
    filling, tag = 0.2, 0.4
    covariance = filling * np.eye(width) + tag * np.outer(direction, direction.conj())
    determinant_law = []
    for occupied in occupation_patterns(width):
        empty = 1 - occupied
        determinant_law.append(
            ((-1) ** empty.sum() * np.linalg.det(covariance - np.diag(empty))).real
        )

    explicit_law = occupation_law(abs(direction) ** 2, filling, tag)
    np.testing.assert_allclose(determinant_law, explicit_law, atol=1e-14, rtol=0)
    np.testing.assert_allclose(explicit_law.sum(), 1, atol=1e-14, rtol=0)
    error = np.max(abs(np.asarray(determinant_law) - explicit_law))
    print(f"{2**width}-outcome determinant law, maximum discrepancy {error:.2e}")


def annihilation_operators(width):
    """Build the CAR matrices in the ordered occupation basis."""
    dimension = 2**width
    operators = np.zeros((width, dimension, dimension))
    for site in range(width):
        bit = 1 << site
        for incoming in range(dimension):
            if incoming & bit:
                parity = (incoming & (bit - 1)).bit_count() % 2
                operators[site, incoming ^ bit, incoming] = 1 - 2 * parity
    return operators


def second_quantize(matrix, bilinears):
    return np.einsum("ij,ijab->ab", matrix, bilinears, optimize=True)


def gaussian_density(covariance, bilinears):
    """Build the Gaussian density from its logarithmic one-body odds."""
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)
    log_odds = np.log(eigenvalues / (1 - eigenvalues))
    quadratic = second_quantize((eigenvectors * log_odds) @ eigenvectors.conj().T, bilinears)
    density = expm(quadratic)
    return density / np.trace(density)


def random_charge_gate(rng):
    """Use a generic interacting two-site gate with three charge blocks."""
    mixing, _ = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    gate = np.zeros((4, 4), dtype=complex)
    gate[0, 0] = 1
    gate[1:3, 1:3] = mixing
    gate[3, 3] = 1j * np.linalg.det(mixing)
    return gate


def embed_adjacent_gate(gate, site, width):
    dimension = 2**width
    full_gate = np.zeros((dimension, dimension), dtype=complex)
    for incoming in range(dimension):
        local_incoming = (incoming >> site) & 3
        outside = incoming & ~(3 << site)
        for local_outgoing in range(4):
            outgoing = outside | (local_outgoing << site)
            full_gate[outgoing, incoming] = gate[local_outgoing, local_incoming]
    return full_gate


def check_interacting_receiver():
    rng = np.random.default_rng(317)
    width = 6
    filling, tag = 0.21, 0.53
    annihilators = annihilation_operators(width)
    creators = annihilators.transpose(0, 2, 1)
    bilinears = creators[:, None] @ annihilators[None, :]
    identity = np.eye(2**width)
    occupations = occupation_patterns(width).sum(axis=1)
    background = filling**occupations * (1 - filling) ** (width - occupations)
    directions = rng.normal(size=(2, width)) + 1j * rng.normal(size=(2, width))
    directions *= 0.42 / np.linalg.norm(directions, axis=1, keepdims=True)
    perturbations = [np.outer(direction, direction.conj()) for direction in directions]
    contrast = perturbations[0] - perturbations[1]
    sites = np.arange(width)
    separation = abs(sites[:, None] - sites)
    receiver = identity.astype(complex)

    gaussian_states = [
        gaussian_density(filling * np.eye(width) + tag * perturbation, bilinears)
        for perturbation in perturbations
    ]
    for perturbation, state in zip(perturbations, gaussian_states):
        centered = second_quantize(perturbation, bilinears) - (
            filling * np.trace(perturbation) * identity
        )
        likelihood = identity + tag * centered / (filling * (1 - filling))
        np.testing.assert_allclose(state, background[:, None] * likelihood, atol=1e-14)

    for depth in range(3):
        if depth:
            for site in range((depth - 1) % 2, width - 1, 2):
                gate = embed_adjacent_gate(random_charge_gate(rng), site, width)
                receiver = gate @ receiver

        transform = receiver.conj().T
        far_diagonals = []
        for left, right in zip(*np.nonzero(separation > 2 * depth)):
            conjugated = receiver @ bilinears[left, right] @ transform
            far_diagonals.append(np.max(abs(np.diag(conjugated))))
        far_error = max(far_diagonals, default=0)
        assert far_error < 1e-14

        band = np.where(separation <= 2 * depth, contrast, 0)
        centered = second_quantize(band, bilinears) - filling * np.trace(band) * identity
        score = np.diag(receiver @ centered @ transform).real
        norm_squared = np.dot(background, score**2)
        bound = filling * (1 - filling) * np.linalg.norm(band, "fro") ** 2
        assert norm_squared <= bound + 1e-14

        state_difference = gaussian_states[0] - gaussian_states[1]
        measured_difference = np.diag(receiver @ state_difference @ transform).real
        predicted_difference = tag * background * score / (filling * (1 - filling))
        np.testing.assert_allclose(measured_difference, predicted_difference, atol=1e-14)
        print(
            f"interacting receiver depth {depth}, largest forbidden diagonal "
            f"{far_error:.2e}, weighted contraction ratio {norm_squared / bound:.4f}"
        )


def check_filling_crossover():
    tag = 0.5
    for time, width in ((4096, 4), (32768, 8), (262144, 12)):
        mask_width = width
        original, kicked = front_amplitudes(time, width, mask_width)
        ratios = []
        for depth in (0, 1, width - 1):
            block_size = min(width, depth + 1)
            bright_original = bright_amplitudes(original, depth) ** 2
            bright_kicked = bright_amplitudes(kicked, depth) ** 2
            crossover = tag * block_size * time ** (-2 / 3)
            for filling in (0.0, crossover / 10, crossover, 10 * crossover, 0.2):
                original_law = occupation_law(bright_original, filling, tag)
                kicked_law = occupation_law(bright_kicked, filling, tag)
                hellinger_squared = np.sum((np.sqrt(original_law) - np.sqrt(kicked_law)) ** 2)
                predicted_rate = tag**2 * width * block_size * mask_width**2 / (
                    time**2 * (filling + crossover)
                )
                ratio = hellinger_squared / predicted_rate
                assert 0.008 < ratio < 0.5
                ratios.append(ratio)
        print(f"t={time}, Hellinger crossover ratio [{min(ratios):.4f}, {max(ratios):.4f}]")


def check_particle_addition_channel():
    rng = np.random.default_rng(732)
    width, filling, tag = 3, 0.13, 0.7
    direction = rng.normal(size=width) + 1j * rng.normal(size=width)
    direction *= 0.35 / np.linalg.norm(direction)
    annihilators = annihilation_operators(width)
    creators = annihilators.transpose(0, 2, 1)
    bilinears = creators[:, None] @ annihilators[None, :]
    occupations = occupation_patterns(width).sum(axis=1)
    background = np.diag(filling**occupations * (1 - filling) ** (width - occupations))
    particle_addition = np.einsum("i,iab->ab", direction, creators)
    particle_weight = tag / (1 - filling)
    vacuum_weight = 1 - particle_weight * np.vdot(direction, direction).real
    output = vacuum_weight * background + particle_weight * (
        particle_addition @ background @ particle_addition.conj().T / (1 - filling)
    )
    covariance = filling * np.eye(width) + tag * np.outer(direction, direction.conj())
    expected = gaussian_density(covariance, bilinears)
    np.testing.assert_allclose(output, expected, atol=1e-14, rtol=0)
    print(f"particle-addition channel, maximum discrepancy {abs(output - expected).max():.2e}")


def two_mode_density(direction, filling, tag):
    signal = tag * np.outer(direction, direction.conj())
    weight = np.trace(signal).real
    density = np.zeros((4, 4), dtype=complex)
    density[0, 0] = (1 - filling) * (1 - filling - weight)
    density[1:3, 1:3] = filling * (1 - filling - weight) * np.eye(2) + signal
    density[3, 3] = filling * (filling + weight)
    return density


def matrix_square_root(matrix):
    values, vectors = np.linalg.eigh(matrix)
    assert values.min() >= -1e-14
    return (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.conj().T


def bures_squared(first, second):
    first_root = matrix_square_root(first)
    second_root = matrix_square_root(second)
    left, _, right = np.linalg.svd(first_root @ second_root)
    alignment = (left @ right).conj().T
    return np.linalg.norm(first_root - second_root @ alignment, "fro") ** 2


def check_quantum_receiver():
    tag = 0.5
    for time, width in ((32768, 8), (262144, 12)):
        original, kicked = front_amplitudes(time, width, width)
        span, _ = np.linalg.qr(np.column_stack([original, kicked]))
        original = span.T @ original
        kicked = span.T @ kicked
        crossover = tag * width * time ** (-2 / 3)
        ratios = []
        for filling in (0.0, crossover / 10, crossover, 10 * crossover, 0.2):
            first = two_mode_density(original, filling, tag)
            second = two_mode_density(kicked, filling, tag)
            predicted_rate = tag**2 * width**4 / (time**2 * (filling + crossover))
            ratio = bures_squared(first, second) / predicted_rate
            assert 0.008 < ratio < 0.6
            ratios.append(ratio)
        print(f"t={time}, two-mode Bures crossover ratio [{min(ratios):.4f}, {max(ratios):.4f}]")


if __name__ == "__main__":
    check_front_scaling()
    check_exact_occupation_law()
    check_interacting_receiver()
    check_filling_crossover()
    check_particle_addition_channel()
    check_quantum_receiver()
