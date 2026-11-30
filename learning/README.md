# Learn shallow circuit certification

Suppose a device claims to leave its input unchanged. A computational-basis check can miss a phase error entirely, while reconstructing the whole circuit answers a much larger question. This route develops a test that prepares random Pauli eigenstates, calls the device several times, and checks whether the prepared signs returned.

Start with the experiment below, then use the [Watrous bridge](anchor.md) and the [30-milestone map](milestones.md). The first 12 milestones connect preparation, channel distance, locality and experimental records. The remaining 18 follow the test and its converse from the single-call signal to the total query cost. The [scientific model](../science/model.md) has the exact theorem and access assumptions.

## A two-qubit experiment

Consider the fixed depth-one unitary

```math
U=e^{i a Z}\otimes e^{-i a Z},\qquad a=\pi/8.
```

Choose one possible product probe, $`\lvert+\rangle\otimes\lvert0\rangle`$, using the $`X`$ basis on the first qubit and $`Z`$ on the second. Prepare it from two zeros with a Hadamard on the first. Apply $`U`$ a total of $`r`$ times, then measure $`X`$ and $`Z`$. In a computational readout circuit, put a second Hadamard on the first qubit just before measuring both qubits.

The second sign returns with certainty. The first sign changes with probability $`\sin^2(ra)`$. At $`r=1`$, a single test usually misses the error. At $`r=4`$, the first sign changes with certainty. At $`r=8`$, it returns with certainty because both local rotations have become scalar. The available duration of a coherent run matters, and a single fixed repeat count may be blind. The implemented test resamples the sitewise probes and mixes repeat counts. This gives a uniform guarantee over all circuits under the depth promise. [Forward test](../science/forward-test.md)

## Continue

- [Exact distance and access model](../science/model.md)
- [From finite light cones to a detectable signal](../science/locality.md)
- [Forward-only experiment and query budget](../science/forward-test.md)
- [Why adaptive experiments need the same order of calls](../science/lower-bound.md)
- [Scope, known targets and near-identity tolerance](../science/scope.md)
- [Certification with imperfect detector reports](../science/noisy-readout.md)
- [Reproduce the finite checks](../verification/README.md)
