# Scientific account

The problem is to certify an unknown shallow circuit from device calls. Diamond distance measures the largest error on any input, including one entangled with an external register. The protocol instead prepares independent qubits and checks whether their labels return after repeated calls. Finite-depth structure links these two experiments.

| Question | Source |
| --- | --- |
| What is supplied, what counts as a call, and how is the target defined? | [Certification model](model.md) |
| How does a worst-case error produce a signal in the one-pass Pauli distribution? | [Light cones and spectral moments](locality.md) |
| Why do forward repetitions help, and how do we run the test? | [Forward test](forward-test.md) |
| Why can arbitrary adaptive probes do no better at this call budget? | [Lower bound](lower-bound.md) |
| How do tolerance and the depth promise change the result? | [Scope](scope.md) |
| What changes when detector reports can flip? | [Noisy readout](noisy-readout.md) |
| Which tools and access models are inherited from earlier work? | [Related work](related-work.md) |

## Worked example

Suppose the device applies the same coherent rotation to four qubits, with unitary $`U=\bigotimes_{i=1}^4 e^{iaZ_i}`$ where $`0\lt a\le\pi/8`$. The balanced superposition of all-zero and all-one basis strings acquires opposite phases on its two components. It certifies an unhalved diamond error $`2\sin(4a)`$, which is of order $`a`$ at fixed width. More generally this phase accumulation is linear in the width for small total angle.

For one random product state, a $`Z`$ preparation always returns its sign. Either transverse basis fails with probability $`\sin^2(ra)`$ after $`r`$ calls. Independent basis choices and independent sites give an all-return probability of

```math
\left(1-\tfrac23\sin^2(ra)\right)^4.
```

For small $`ra`$, four sites give failure probability of order $`4r^2a^2`$. The same quadratic growth holds for small angles with arbitrary fixed on-site signs, although the input maximizing the channel error depends on those signs. The experiment has no need to identify them. The [locality proof](locality.md) extends the mechanism to entangling layers for which the local product calculation no longer applies.

## Reproduce

Run the [finite checks](../verification/README.md) to compare the product experiment, Pauli distribution and spectral formula on explicit circuits. The analytical arguments give the uniform bounds.
