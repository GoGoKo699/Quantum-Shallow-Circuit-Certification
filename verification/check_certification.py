"""Deterministic small-instance checks for shallow-circuit certification."""

from itertools import product

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
PAULIS = (I, X, Y, Z)
TOLERANCE = 1e-11


def tensor_product(factors):
    matrix = np.array(1, dtype=complex)
    for factor in factors:
        matrix = np.kron(matrix, factor)
    return matrix


def settings(n):
    """Return every product Pauli eigenstate, one normalized vector per row."""
    eigenstates = [vector for pauli in PAULIS[1:] for vector in np.linalg.eigh(pauli)[1].T]
    return np.array([tensor_product(vectors) for vectors in product(eigenstates, repeat=n)])


def pauli_basis(n):
    labels = np.array(list(product(range(4), repeat=n)))
    matrices = np.array([tensor_product(PAULIS[index] for index in row) for row in labels])
    return labels, matrices


def embed_gate(gate, wires, n):
    """Embed a gate on ordered wires in the computational basis."""
    other_wires = tuple(wire for wire in range(n) if wire not in wires)
    column_axis = n
    permutation = wires + other_wires + (column_axis,)
    identity = np.eye(2**n, dtype=complex).reshape((2,) * n + (2**n,))
    columns = identity.transpose(permutation).reshape(2 ** len(wires), -1)
    transformed = (gate @ columns).reshape(identity.shape)
    return transformed.transpose(np.argsort(permutation)).reshape(2**n, 2**n)


def rotation(pauli, angle):
    """Return exp(i angle pauli) for a Pauli product."""
    return np.cos(angle) * np.eye(len(pauli)) + 1j * np.sin(angle) * pauli


def example_circuits(n, rng):
    wires = tuple(range(n))
    dimension = 2**n
    yield np.exp(0.43j) * np.eye(dimension), "global phase"
    yield tensor_product(rotation(Z, rng.uniform(-0.03, 0.03)) for _ in wires), "weak Z rotations"

    first_layer = tensor_product(rotation(X, rng.uniform(-0.8, 0.8)) for _ in wires)
    second_layer = np.eye(dimension, dtype=complex)
    for wire in range(0, n - 1, 2):
        gate = rotation(np.kron(Z, Y), rng.uniform(0.3, 0.8))
        second_layer = embed_gate(gate, (wire, wire + 1), n) @ second_layer
    third_layer = tensor_product(rotation(Z, rng.uniform(0.2, 0.6)) for _ in wires)
    assert np.linalg.norm(first_layer @ third_layer - third_layer @ first_layer) > 1e-2
    yield third_layer @ second_layer @ first_layer, "noncommuting local layers"

    if n > 1:
        raw = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        two_qubit_gate, triangular = np.linalg.qr(raw)
        diagonal = np.diag(triangular)
        two_qubit_gate = two_qubit_gate * (diagonal / np.abs(diagonal))
        yield embed_gate(two_qubit_gate, (n - 1, 0), n) @ first_layer, "nonadjacent two-qubit gate"


def check_readout():
    rng = np.random.default_rng(467)
    comparisons = 0
    settings_checked = 0
    max_return_error = 0.0
    max_gap_error = 0.0
    for n in range(1, 5):
        states = settings(n)
        labels, paulis = pauli_basis(n)
        weights = np.count_nonzero(labels, axis=1)
        return_factors = 3.0 ** (-weights)
        dimension = 2**n

        for unitary, description in example_circuits(n, rng):
            eigenvalues = np.linalg.eigvals(unitary)
            for exponent in (1, 2, 3, 7):
                powered = np.linalg.matrix_power(unitary, exponent)
                coefficients = paulis.conj().reshape(len(paulis), -1) @ powered.ravel() / dimension
                probabilities = np.abs(coefficients) ** 2
                assert abs(np.sum(probabilities) - 1) < TOLERANCE, (n, description, exponent)

                # Enumerate all 6^n settings and compute their return probabilities directly.
                overlaps = np.einsum("si,ij,sj->s", states.conj(), powered, states, optimize=True)
                measured_return = np.mean(np.abs(overlaps) ** 2)
                predicted_return = np.dot(return_factors, probabilities)
                return_error = abs(measured_return - predicted_return)
                assert return_error < TOLERANCE, (n, description, exponent, return_error)
                max_return_error = max(max_return_error, return_error)

                failure = np.sum(probabilities[1:])
                trace_failure = 1 - abs(np.trace(powered) / dimension) ** 2
                phase_powers = eigenvalues**exponent
                differences = phase_powers[:, None] - phase_powers[None, :]
                spectral_failure = np.mean(np.abs(differences) ** 2) / 2
                gap_error = max(abs(failure - trace_failure), abs(failure - spectral_failure))
                assert gap_error < TOLERANCE, (n, description, exponent, gap_error)
                max_gap_error = max(max_gap_error, gap_error)

                mismatch = 1 - measured_return
                assert (2 / 3) * failure - TOLERANCE <= mismatch <= failure + TOLERANCE
                for wire in range(n):
                    marginal = np.sum(probabilities[labels[:, wire] != 0])
                    single_paulis = paulis[(weights == 1) & (labels[:, wire] != 0)]
                    correlations = [
                        np.trace(powered.conj().T @ local @ powered @ local).real / dimension
                        for local in single_paulis
                    ]
                    assert abs(4 * marginal - np.sum(1 - np.array(correlations))) < TOLERANCE
                comparisons += 1
                settings_checked += len(states)
    return comparisons, settings_checked, max_return_error, max_gap_error


def check_scalar_amplification():
    angles = np.unique(np.r_[0, np.geomspace(1e-9, np.pi / 2, 300), np.linspace(0, np.pi / 2, 300)])
    minimum_ratio = 1.0
    comparisons = 0
    for cap in (1, 2, 3, 4, 5, 8, 16, 31, 64, 127, 256):
        exponents = np.arange(1, cap + 1)
        averages = np.mean(np.sin(angles[:, None] * exponents[None, :]) ** 2, axis=1)
        scales = np.minimum(1, (cap * np.sin(angles)) ** 2)
        positive = scales > 0
        ratios = averages[positive] / scales[positive]
        # A conservative constant for the two-case proof using sin(y) >= 2y/pi.
        assert np.all(ratios >= 4 / (81 * np.pi**2)), (cap, np.min(ratios))
        assert averages[0] == 0
        minimum_ratio = min(minimum_ratio, np.min(ratios))
        comparisons += len(angles)
    return comparisons, minimum_ratio


def check_hard_family():
    rng = np.random.default_rng(910)
    cases = 0
    min_return_ratio = 1.0
    max_return_ratio = 0.0
    for n in range(1, 8):
        signs = np.array(list(product((-1, 1), repeat=n)))
        z_eigenvalues = np.array(list(product((1, -1), repeat=n)))
        dimension = 2**n

        # A fixed state entangling coherent skip/forward/inverse control, data and reference.
        shape = (3, dimension, 2)
        state = rng.normal(size=shape) + 1j * rng.normal(size=shape)
        state /= np.linalg.norm(state)
        weights = np.sum(np.abs(state) ** 2, axis=2)

        for epsilon in (0.05, 0.4, 0.9, 1.0):
            angle = np.arcsin(epsilon / 2) / n
            phases = angle * (signs @ z_eigenvalues.T)
            eigenvalues = np.exp(1j * phases)
            # The lower supporting line and the midpoint of the extreme pair locate
            # the closest point of the eigenvalue convex hull to zero.
            half_arc = (np.max(phases, axis=1) - np.min(phases, axis=1)) / 2
            assert np.allclose(2 * np.sin(half_arc), epsilon, atol=TOLERANCE, rtol=0)
            assert np.allclose(np.min(eigenvalues.real, axis=1), np.cos(half_arc), atol=TOLERANCE, rtol=0)
            assert np.allclose(eigenvalues.mean(axis=0), np.cos(angle) ** n, atol=TOLERANCE, rtol=0)

            for exponent in (1, 2, 4):
                shifted = np.abs(eigenvalues**exponent - 1) ** 2
                displacement = np.mean(shifted @ (weights[1] + weights[2]))
                expected = 2 * (1 - np.cos(exponent * angle) ** n) * np.sum(weights[1:])
                assert abs(displacement - expected) < TOLERANCE

                mismatch = 1 - (1 - (2 / 3) * np.sin(exponent * angle) ** 2) ** n
                if n <= 4:
                    states = settings(n)
                    overlaps = np.abs(states) ** 2 @ (eigenvalues**exponent).T
                    measured_mismatch = 1 - np.mean(np.abs(overlaps) ** 2, axis=0)
                    assert np.allclose(measured_mismatch, mismatch, atol=TOLERANCE, rtol=0)
                if exponent == 1:
                    ratio = mismatch / (epsilon**2 / n)
                    assert 0.15 <= ratio <= 0.20, (n, epsilon, ratio)
                    min_return_ratio = min(min_return_ratio, ratio)
                    max_return_ratio = max(max_return_ratio, ratio)
                cases += len(signs)
    return cases, min_return_ratio, max_return_ratio


def main():
    comparisons, settings_checked, return_error, gap_error = check_readout()
    print(f"Pauli return and spectral identities: {comparisons} circuits/powers, {settings_checked:,} settings")
    print(f"Maximum return error: {return_error:.2e}; maximum spectral error: {gap_error:.2e}")
    comparisons, minimum_ratio = check_scalar_amplification()
    print(f"Scalar amplification: {comparisons:,} angle/cap cases; minimum sampled ratio {minimum_ratio:.6f}")
    cases, min_ratio, max_ratio = check_hard_family()
    print(f"Depth-one family: {cases:,} sign/epsilon/power cases; one-pass ratios [{min_ratio:.6f}, {max_ratio:.6f}]")


if __name__ == "__main__":
    main()
