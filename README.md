# Quantum Shallow Circuit Certification

**How many times must a quantum device run before we can rule out a worst-case error in a shallow circuit?**

An unknown, repeatable unitary acts on $`n`$ qubits. It has at most $`h`$ layers of disjoint one- and two-qubit gates, with an unknown layout. We test whether its channel is the identity or at least $`\varepsilon`$ away in unhalved diamond norm.

## Query cost

For fixed $`h`$, the optimal worst-case number of device calls with at most $`L`$ coherent calls per run is

```math
\Theta_h\!\left(\max\!\left\{
  \frac{\sqrt n}{\varepsilon},
  \frac{n}{L\varepsilon^2}
\right\}\right).
```

| Calls kept coherent in one run | Total call scale |
| --- | --- |
| $`L=1`$ | $`\Theta_h(n/\varepsilon^2)`$ |
| $`1\lt L\lt \sqrt n/\varepsilon`$ | $`\Theta_h(n/(L\varepsilon^2))`$ |
| $`L\ge\sqrt n/\varepsilon`$ | $`\Theta_h(\sqrt n/\varepsilon)`$ |

The [test](science/forward-test.md) needs only forward calls. The [lower bound](science/lower-bound.md) permits inverse and controlled calls, arbitrary quantum operations during a run, and adaptive classical decisions between runs. A run ends with fresh quantum initialization for the next one.

## Run the test

1. Draw the repeat count, at most $`\min\{L,\lceil\sqrt n/\varepsilon\rceil\}`$.
2. Prepare each qubit in an independently chosen signed Pauli eigenstate.
3. Repeat the device on the same register, then measure each qubit in its preparation basis.
4. Reject on any sign mismatch. Accept if the prescribed number of runs all return their preparation signs.

Each run uses one $`n`$-qubit register and $`O(n)`$ single-qubit preparation gates, measurements and classical comparisons. The run count and the choice of repeat counts appear in the [circuit specification](science/forward-test.md#prepare-repeat-measure). To test a device against a known shallow circuit, apply the known inverse after each device call and charge its gates separately.

The proof connects worst-case error to a return probability using finite light cones. It then shows that a detectable fraction of the circuit's eigenphase pairs can amplify that signal under random forward repetitions. The exact-null theorem assumes stable unitary access and trusted preparation and readout. A [frequency test](science/scope.md) handles a smaller near-identity tolerance.

## Imperfect detector reports

With one independently flipped report per wire, keep the mismatch count or choose a separate measurement basis to retain a signed rotation signal. The [noisy-readout proof](science/noisy-readout.md) gives the sharp fixed-noise cost for product inputs, unchanged forward replays and adaptive local readout. At fixed depth and fixed nonzero detector error below one half, the cost is # Quantum Shallow Circuit Certification

**How many times must a quantum device run before we can rule out a worst-case error in a shallow circuit?**

An unknown, repeatable unitary acts on $`n`$ qubits. It has at most $`h`$ layers of disjoint one- and two-qubit gates, with an unknown layout. We test whether its channel is the identity or at least $`\varepsilon`$ away in unhalved diamond norm.

## Query cost

For fixed $`h`$, the optimal worst-case number of device calls with at most $`L`$ coherent calls per run is

```math
\Theta_h\!\left(\max\!\left\{
  \frac{\sqrt n}{\varepsilon},
  \frac{n}{L\varepsilon^2}
\right\}\right).
```

| Calls kept coherent in one run | Total call scale |
| --- | --- |
| $`L=1`$ | $`\Theta_h(n/\varepsilon^2)`$ |
| $`1\lt L\lt \sqrt n/\varepsilon`$ | $`\Theta_h(n/(L\varepsilon^2))`$ |
| $`L\ge\sqrt n/\varepsilon`$ | $`\Theta_h(\sqrt n/\varepsilon)`$ |

The [test](science/forward-test.md) needs only forward calls. The [lower bound](science/lower-bound.md) permits inverse and controlled calls, arbitrary quantum operations during a run, and adaptive classical decisions between runs. A run ends with fresh quantum initialization for the next one.

## Run the test

1. Draw the repeat count, at most $`\min\{L,\lceil\sqrt n/\varepsilon\rceil\}`$.
2. Prepare each qubit in an independently chosen signed Pauli eigenstate.
3. Repeat the device on the same register, then measure each qubit in its preparation basis.
4. Reject on any sign mismatch. Accept if the prescribed number of runs all return their preparation signs.

Each run uses one $`n`$-qubit register and $`O(n)`$ single-qubit preparation gates, measurements and classical comparisons. The run count and the choice of repeat counts appear in the [circuit specification](science/forward-test.md#prepare-repeat-measure). To test a device against a known shallow circuit, apply the known inverse after each device call and charge its gates separately.

The proof connects worst-case error to a return probability using finite light cones. It then shows that a detectable fraction of the circuit's eigenphase pairs can amplify that signal under random forward repetitions. The exact-null theorem assumes stable unitary access and trusted preparation and readout. A [frequency test](science/scope.md) handles a smaller near-identity tolerance.

\Theta_{h,q}(n^{3/2}/(K\varepsilon^2))`$ with replay cap # Quantum Shallow Circuit Certification

**How many times must a quantum device run before we can rule out a worst-case error in a shallow circuit?**

An unknown, repeatable unitary acts on $`n`$ qubits. It has at most $`h`$ layers of disjoint one- and two-qubit gates, with an unknown layout. We test whether its channel is the identity or at least $`\varepsilon`$ away in unhalved diamond norm.

## Query cost

For fixed $`h`$, the optimal worst-case number of device calls with at most $`L`$ coherent calls per run is

```math
\Theta_h\!\left(\max\!\left\{
  \frac{\sqrt n}{\varepsilon},
  \frac{n}{L\varepsilon^2}
\right\}\right).
```

| Calls kept coherent in one run | Total call scale |
| --- | --- |
| $`L=1`$ | $`\Theta_h(n/\varepsilon^2)`$ |
| $`1\lt L\lt \sqrt n/\varepsilon`$ | $`\Theta_h(n/(L\varepsilon^2))`$ |
| $`L\ge\sqrt n/\varepsilon`$ | $`\Theta_h(\sqrt n/\varepsilon)`$ |

The [test](science/forward-test.md) needs only forward calls. The [lower bound](science/lower-bound.md) permits inverse and controlled calls, arbitrary quantum operations during a run, and adaptive classical decisions between runs. A run ends with fresh quantum initialization for the next one.

## Run the test

1. Draw the repeat count, at most $`\min\{L,\lceil\sqrt n/\varepsilon\rceil\}`$.
2. Prepare each qubit in an independently chosen signed Pauli eigenstate.
3. Repeat the device on the same register, then measure each qubit in its preparation basis.
4. Reject on any sign mismatch. Accept if the prescribed number of runs all return their preparation signs.

Each run uses one $`n`$-qubit register and $`O(n)`$ single-qubit preparation gates, measurements and classical comparisons. The run count and the choice of repeat counts appear in the [circuit specification](science/forward-test.md#prepare-repeat-measure). To test a device against a known shallow circuit, apply the known inverse after each device call and charge its gates separately.

The proof connects worst-case error to a return probability using finite light cones. It then shows that a detectable fraction of the circuit's eigenphase pairs can amplify that signal under random forward repetitions. The exact-null theorem assumes stable unitary access and trusted preparation and readout. A [frequency test](science/scope.md) handles a smaller near-identity tolerance.

K\le\lceil\sqrt n/\varepsilon\rceil`$.

Sister project [Noisy Local Certification](https://github.com/GoGoKo699/Noisy-Local-Certification) studies the same detector model for known states. Its exponential copy law for generic targets contrasts with the polynomial call cost for a stable shallow circuit.

## Read and check

- [Scientific account](science/README.md) gives the proof route and a worked example.
- [Learning route](learning/README.md) connects the result to Watrous and organizes the project into 30 milestones.
- [Related work](science/related-work.md) and the [bibliography](references/references.bib) cover the inherited tools and the closest certification models.
- [Verification](verification/README.md) explains the exact small-circuit checks. With Python and NumPy installed, run `python verification/check_certification.py`.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at gogoko699@gmail.com.
