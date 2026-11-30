"""Finite checks for the noisy product-replay certification bridge."""

from itertools import product
from math import comb, cos, log
from unittest import TestCase, main

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULI = (I, X, Y, Z)


def pauli_rotation(angle, axis):
    return cos(angle) * np.eye(len(axis)) + 1j * np.sin(angle) * axis


def tensor_product(factors):
    result = np.asarray(factors[0])
    for factor in factors[1:]:
        result = np.kron(result, factor)
    return result


def normalized_hilbert_schmidt(operator):
    return np.linalg.norm(operator, ord="fro") / np.sqrt(len(operator))


def binomial_mass(n, p, value):
    if 0 <= value <= n:
        return comb(n, value) * p**value * (1 - p)**(n - value)
    return 0.0


class NoisyReplayTests(TestCase):
    def test_local_signals_for_power_of_entangling_gate(self):
        gate = pauli_rotation(0.23, np.kron(X, Y)) @ pauli_rotation(0.37, np.kron(Z, X))
        rho_one = [(I + sign * axis) / 2 for axis, sign in product(PAULI[1:], (-1, 1))]
        rho_two = [np.kron(left, right) for left, right in product(rho_one, repeat=2)]
        pauli_two = [(left, right, np.kron(PAULI[left], PAULI[right]))
                     for left, right in product(range(4), repeat=2)]
        for repeats in (1, 2, 4):
            with self.subTest(repeats=repeats):
                replay = np.linalg.matrix_power(gate, repeats)
                bell = [(i, j, abs(np.trace(axis @ replay) / 4)**2)
                        for i, j, axis in pauli_two]
                self.assertAlmostEqual(sum(probability for _, _, probability in bell), 1)
                for site in (0, 1):
                    local_squared_norms = 0.0
                    for axis in PAULI[1:]:
                        observable = np.kron(axis, I) if site == 0 else np.kron(I, axis)
                        difference = replay.conj().T @ observable @ replay - observable
                        norm_squared = np.trace(difference @ difference).real / 4
                        local_squared_norms += norm_squared
                        empirical = np.mean([np.trace(state @ difference).real**2 for state in rho_two])
                        expected = sum(3**(-int(i != 0) - int(j != 0))
                                       * abs(np.trace(pauli @ difference) / 4)**2
                                       for i, j, pauli in pauli_two)
                        self.assertAlmostEqual(empirical, expected)
                        self.assertGreaterEqual(empirical + 1e-14, norm_squared / 9)
                        self.assertLessEqual(empirical, 4 * norm_squared + 1e-14)
                    failure = sum(row[2] for row in bell if row[site] != 0)
                    self.assertAlmostEqual(local_squared_norms, 8 * failure)

    def test_short_replay_preserves_local_signal_and_controls_covariance(self):
        circuit = pauli_rotation(0.004, tensor_product((I, X, Y, I)))
        circuit = circuit @ pauli_rotation(0.002, tensor_product((Y, Z, I, I)))
        circuit = circuit @ pauli_rotation(0.006, tensor_product((I, I, X, Y)))
        repeats = 8
        circuit_power = np.linalg.matrix_power(circuit, repeats)
        p = 1 - abs(np.trace(circuit) / len(circuit))**2
        q_axes = (Z, X, Y, X)
        observables = [tensor_product(tuple(axis if i == j else I for j in range(4)))
                       for i, axis in enumerate(q_axes)]
        local_differences = [circuit.conj().T @ q @ circuit - q for q in observables]
        one_pass = local_differences[0]
        several_passes = circuit_power.conj().T @ observables[0] @ circuit_power - observables[0]
        # Site 0's one-pass light cone is wires 0 and 1. Partial trace then lift projects onto it.
        one_pass_projected = np.kron(np.trace(one_pass.reshape(4, 4, 4, 4), axis1=1, axis2=3) / 4,
                                     np.eye(4))
        several_projected = np.kron(np.trace(several_passes.reshape(4, 4, 4, 4), axis1=1, axis2=3) / 4,
                                    np.eye(4))
        np.testing.assert_allclose(one_pass, one_pass_projected, atol=1e-14)
        self.assertGreater(normalized_hilbert_schmidt(several_passes - several_projected), 1e-4)
        one_norm = normalized_hilbert_schmidt(one_pass)
        remainder = normalized_hilbert_schmidt(several_passes - repeats * one_pass)
        self.assertLessEqual(remainder, 2 * np.sqrt(2 * p) * repeats * (repeats - 1) * one_norm)
        self.assertGreater(normalized_hilbert_schmidt(several_projected), repeats * one_norm / 2)

        state = tensor_product((np.array([1, 1]) / np.sqrt(2), np.array([1, 0]),
                                np.array([1, 1j]) / np.sqrt(2), np.array([0, 1])))
        output = circuit_power @ state
        covariances = np.stack([q @ output for q in observables])
        means = (covariances @ output.conj()).real
        covariance = (covariances @ covariances.conj().T).real - np.outer(means, means)
        op_norm_squared = sum(np.linalg.norm(difference, ord=2)**2 for difference in local_differences)
        self.assertLessEqual(np.linalg.norm(covariance, ord=2), 2 * (1 + repeats**2 * op_norm_squared))

        noise = 0.17
        reported_mean = np.zeros(4)
        reported_second = np.zeros((4, 4))
        for ideal in product((-1, 1), repeat=4):
            effect = tensor_product(tuple((I + sign * q) / 2 for sign, q in zip(ideal, q_axes)))
            ideal_probability = np.vdot(output, effect @ output).real
            for reported in product((-1, 1), repeat=4):
                flips = sum(x != y for x, y in zip(ideal, reported))
                probability = ideal_probability * noise**flips * (1 - noise)**(4 - flips)
                reported_mean += probability * np.asarray(reported)
                reported_second += probability * np.outer(reported, reported)
        reported_covariance = reported_second - np.outer(reported_mean, reported_mean)
        visibility = 1 - 2 * noise
        np.testing.assert_allclose(reported_covariance,
                                   visibility**2 * covariance + (1 - visibility**2) * np.eye(4), atol=1e-14)

    def test_quadrature_two_group_moments(self):
        group_size = 3
        n = 2
        for magnitude in (0.0, 0.19, 0.8):
            with self.subTest(magnitude=magnitude):
                mean = second_moment = total = 0.0
                signed_biases = np.repeat([magnitude, -magnitude], 2 * group_size)
                for reported in product((-1, 1), repeat=2 * n * group_size):
                    signs = np.asarray(reported).reshape(n, 2, group_size)
                    sums = signs.sum(axis=2)
                    score = (sums[:, 0] * sums[:, 1]).sum()
                    probability = np.prod((1 + signed_biases * np.asarray(reported)) / 2)
                    mean += probability * score
                    second_moment += probability * score**2
                    total += probability
                expected_variance = n * (group_size**2 * (1 - magnitude**2)**2
                                         + 2 * group_size**3 * magnitude**2 * (1 - magnitude**2))
                self.assertAlmostEqual(total, 1)
                self.assertAlmostEqual(mean, n * group_size**2 * magnitude**2)
                self.assertAlmostEqual(second_moment - mean**2, expected_variance)

    def test_adaptive_posterior_and_transcript_kl(self):
        noise = 0.17
        angle = 0.09
        visibility = 1 - 2 * noise
        signs = np.asarray(list(product((-1, 1), repeat=2)))

        def policy(history):
            """Change readout axis, replay count and second-block wire order."""
            if not history:
                return 0, 2, 0.12, 0.79
            if len(history) == 1:
                return 1, 2, 0.61, 0.51 if history[0] else -0.38
            repeats = 1 + history[1]
            if len(history) == 2:
                return history[0], repeats, -0.19, 0.42
            return 1 - history[0], repeats, 0.31, -0.91 if history[2] else 0.41

        def visit(history, sign_masses, null_mass):
            mixture_mass = sign_masses.sum()
            posterior = sign_masses / mixture_mass
            means = posterior @ signs
            self.assertAlmostEqual(posterior @ (signs[:, 0] * signs[:, 1]), np.prod(means))
            if len(history) == 4:
                return 0.0, mixture_mass * log(mixture_mass / null_mass)

            site, repeats, start_axis, end_axis = policy(history)
            difference = start_axis - end_axis
            phase = 2 * repeats * angle
            null_probability = (1 + visibility * cos(difference)) / 2
            report_probability = (1 + visibility * np.cos(difference + phase * signs[:, site])) / 2
            even = visibility * cos(difference) * (cos(phase) - 1) / 2
            odd = -visibility * np.sin(difference) * np.sin(phase) / 2
            prediction = posterior @ report_probability
            self.assertAlmostEqual(prediction, null_probability + even + means[site] * odd)
            self.assertGreaterEqual(prediction, noise)
            self.assertLessEqual(prediction, 1 - noise)
            self.assertLessEqual(abs(even), visibility * (repeats * angle)**2)
            self.assertLessEqual(abs(odd), visibility * repeats * angle)

            kl = prediction * log(prediction / null_probability)
            kl += (1 - prediction) * log((1 - prediction) / (1 - null_probability))
            self.assertLessEqual(kl, (prediction - null_probability)**2
                                 / (null_probability * (1 - null_probability)) + 1e-14)
            chain_kl = mixture_mass * kl
            leaf_kl = conditional_increment = 0.0
            conditional_mean = np.zeros(2)
            for outcome in (0, 1):
                likelihood = report_probability if outcome else 1 - report_probability
                null_likelihood = null_probability if outcome else 1 - null_probability
                likelihood_mean = prediction if outcome else 1 - prediction
                next_masses = sign_masses * likelihood
                next_means = (next_masses / next_masses.sum()) @ signs
                expected_increment = (1 - means[site]**2) * (2 * outcome - 1) * odd / likelihood_mean
                self.assertAlmostEqual(next_means[site] - means[site], expected_increment)
                self.assertAlmostEqual(next_means[1 - site], means[1 - site])
                conditional_increment += likelihood_mean * (next_means[site] - means[site])**2
                conditional_mean += likelihood_mean * next_means
                child_chain, child_leaf = visit(history + (outcome,), next_masses,
                                                null_mass * null_likelihood)
                chain_kl += child_chain
                leaf_kl += child_leaf
            np.testing.assert_allclose(conditional_mean, means, atol=1e-14)
            self.assertAlmostEqual(conditional_increment,
                                   (1 - means[site]**2)**2 * odd**2 / (prediction * (1 - prediction)))
            return chain_kl, leaf_kl

        chain_kl, leaf_kl = visit((), np.full(4, 0.25), 1.0)
        self.assertGreater(chain_kl, 0)
        self.assertAlmostEqual(chain_kl, leaf_kl)

    def test_noisy_count_conditioned_on_ideal_weight(self):
        for n, noise in ((1, 0.1), (5, 0.17), (7, 0.46)):
            with self.subTest(n=n, noise=noise):
                mode = max(range(n), key=lambda z: binomial_mass(n - 1, noise, z))
                visibility = 1 - 2 * noise
                tail = []
                for ideal_weight in range(n + 1):
                    distribution = [sum(binomial_mass(n - ideal_weight, noise, y - j)
                                        * binomial_mass(ideal_weight, 1 - noise, j)
                                        for j in range(ideal_weight + 1)) for y in range(n + 1)]
                    mean = sum(y * p for y, p in enumerate(distribution))
                    variance = sum(p * (y - mean)**2 for y, p in enumerate(distribution))
                    self.assertAlmostEqual(sum(distribution), 1)
                    self.assertAlmostEqual(mean, n * noise + visibility * ideal_weight)
                    self.assertAlmostEqual(variance, n * noise * (1 - noise))
                    tail.append(sum(distribution[mode + 1:]))
                self.assertAlmostEqual(tail[1] - tail[0],
                                       visibility * binomial_mass(n - 1, noise, mode))
                self.assertTrue(all(left <= right for left, right in zip(tail, tail[1:])))


if __name__ == "__main__":
    main()
