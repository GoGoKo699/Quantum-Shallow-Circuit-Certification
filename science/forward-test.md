# A forward-only certification circuit

Consider the [identity test](model.md) for a fixed unknown $`n`$-qubit unitary circuit of promised depth at most $`h`$. The separation parameter is $`0\lt \varepsilon\le 1`$, and a coherent block may use at most $`L\ge 1`$ device calls. A far device has unhalved diamond distance at least $`\varepsilon`$ from the identity channel.

## Prepare, repeat, measure

Set $`K=\min\{L,\lceil\sqrt n/\varepsilon\rceil\}`$. Run independent blocks as follows.

1. With probability one half take $`r=1`$. Otherwise draw $`r`$ uniformly from $`\{1,\ldots,K\}`$.
2. Independently for each wire draw one of $`X,Y,Z`$ uniformly and one of its two eigenvalue signs uniformly. Prepare the selected product eigenstate from a fresh zero register using single-qubit Clifford gates.
3. Apply the same device $`r`$ times, leaving the register coherent between calls.
4. Measure each wire in its original Pauli basis and compare the recorded sign with the preparation sign. Reject immediately if any sign differs. Accept if no block rejects within the prescribed number of blocks.

For example, prepare eigenvalue $`(-1)^b`$ by using $`X^b`$ on $`|0\rangle`$ followed by $`I`$, $`H`$, or $`SH`$ for $`Z`$, $`X`$, or $`Y`$, respectively. At readout apply the inverse basis rotations and measure in the computational basis. The identity channel returns every input with certainty, so the exact null never rejects with trusted ideal operations.

## What the circuit measures

For any unitary $`M=\sum_P m_P P`$, the probability that the entire measured string returns, averaged over the random product input $`|\psi\rangle`$, is

```math
\mathbb E_\psi |\langle\psi|M|\psi\rangle|^2
=\sum_P 3^{-\mathrm{wt}(P)}|m_P|^2.
```

For one wire, the Pauli expectation is its chosen sign for its chosen axis, zero for the other two axes, and one for the identity. In the expectation of a product of two Pauli terms, differing local labels average to zero and equal nonidentity labels contribute $`1/3`$. Independence across wires proves the identity. In particular, the failure probability $`f(M)`$ obeys

```math
\tfrac23 (1-|\tau(M)|^2)\le f(M)\le 1-|\tau(M)|^2,
\qquad \tau(M)=2^{-n}\mathrm{Tr}(M).
```

This comparison applies to $`M=U^r`$ even if the depth of the repeated circuit grows with $`r`$.

## Why random repetitions amplify the signal

Let $`\lambda=e^{i\theta},\lambda'=e^{i\theta'}`$ be independent uniform eigenvalues of $`U`$ with multiplicity. Use $`\phi\in[0,\pi/2]`$ for half the shorter angular distance. For integral $`r`$,

```math
1-|\tau(U^r)|^2=2\mathbb E_{\lambda,\lambda'}\sin^2(r\phi),
\qquad |\lambda-\lambda'|^2=4\sin^2(\phi).
```

For every $`\phi\in[0,\pi/2]`$ and integer $`K\ge1`$, a uniform random repeat count satisfies

```math
\frac1K\sum_{r=1}^K\sin^2(r\phi)
\ge c_0\min\{K^2\phi^2,1\},
\qquad c_0=\frac{4}{81\pi^2}.
```

If $`K\phi\le1`$, the lower bound follows from $`\sin x\ge 2x/\pi`$ on $`[0,\pi/2]`$ and $`\sum_{r=1}^K r^2\ge K^3/3`$. If $`1\lt K\phi\le\pi`$ and $`K\ge 2`$, apply the same argument to the first $`\lfloor K/2\rfloor\ge K/3`$ terms, keeping $`K`$ in the denominator. When $`K=1`$, the sine inequality covers the whole domain. Finally, if $`K\phi>\pi`$, the geometric series for $`\sum_r e^{2ir\phi}`$ bounds its absolute mean by $`1/(K\sin\phi)\le \pi/(2K\phi)\lt 1/2`$, so the sine-squared mean is at least one quarter.

Write $`p=1-|\tau(U)|^2`$. For $`0\lt p\le p_*`$, [the locality proof](locality.md#from-a-bell-signal-to-many-separated-eigenphase-pairs) gives $`|\lambda-\lambda'|^2\ge p`$ on at least an $`\alpha_h`$ fraction of eigenvalue pairs. Those pairs have $`\phi\ge\sqrt p/2`$. The uniform branch, the spectral identity, and the Pauli return comparison then give unconditional block failure probability at least $`(c_0\alpha_h/6)\min\{K^2p,1\}`$, including the probability of choosing that branch. For $`p>p_*`$, the explicit one-pass branch alone gives at least $`p_*/3`$. Thus with $`q_h=\min\{p_*/3,c_0\alpha_h/6\}`$, the block rejects with probability at least

```math
q_h\min\{K^2p,1\}
\ge \frac{q_h}{C_h}\min\{K^2\varepsilon^2/n,1\}
```

on every far device, using [the error-to-signal bound](locality.md#from-worst-case-error-to-a-bell-signal). The constants $`p_*,\alpha_h,C_h`$ are specified in the locality proof. Independent repetition makes the probability of accepting a far device at most one third with

```math
B=\left\lceil \frac{C_h\log 3}{q_h\min\{K^2\varepsilon^2/n,1\}}\right\rceil
```

blocks. The block count is fixed in advance, so $`BK`$ bounds the total device calls on every transcript.

## Charged resources and scope

The worst-case call count is $`O_h(\max\{\sqrt n/\varepsilon,n/(L\varepsilon^2)\})`$. The notation allows constants depending on $`h`$ alone. Each block uses at most $`K\le L`$ calls, one $`n`$-qubit register, $`O(n)`$ single-qubit Clifford gates and measurements, and $`O(n)`$ classical bits to store the preparation and compare the readout. The repeat draw uses a classical integer uniform on $`\{1,\dots,K\}`$, with $`O(\log K)`$ expected random bits by rejection sampling. The basis changes parallelize across the wires. If one device call has physical depth $`h`$, the coherent depth of one block is at most $`hK+O(1)`$ in the same gate-layer model. The only quantum operation across calls is keeping the register live. The tester uses forward calls to $`U`$ and no ancillary qubits. The [matching lower bound](lower-bound.md) allows arbitrary probes and additional oracle controls inside each block.

When a known implementable circuit $`V`$ is the target, invoke $`V^\dagger`$ after each unknown call and run the test on $`V^\dagger U`$. Every such inverse reference invocation and its physical overhead is additional. The depth hypothesis now concerns $`V^\dagger U`$, whose depth is at most the sum of the two supplied depth bounds. Throughout, the supplied unknown device is a fixed unitary across calls. The query law above assumes ideal detector reports. The [noisy-readout extension](noisy-readout.md) models independent terminal report flips. Drift and nonunitary faults require a different device model.

The [frequency test](scope.md#a-near-identity-null) uses the same block statistic to tolerate a small nonzero diamond error. Its decision threshold replaces rejection on the first mismatch.
