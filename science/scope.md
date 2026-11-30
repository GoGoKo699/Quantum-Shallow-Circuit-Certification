# Tolerance and circuit depth

[The query law](model.md#query-law) assumes a fixed unitary for all calls. It measures worst-case channel distance while the tester averages over preparation and replay length. This section quantifies how much error the null can tolerate and how the depth promise enters the guarantee.

## A near-identity null

Let $`R=\sqrt n/\varepsilon`$, $`K=\min(L,\lceil R\rceil)`$, and $`s=\min(1,K^2/R^2)`$. The [forward test](forward-test.md) gives a depth-dependent $`a_h=q_h/C_h\in(0,1]`$ such that one block detects a mismatch with probability at least $`a_hs`$ whenever $`\|\mathcal U-\mathcal I\|_\diamond\geq\varepsilon`$.

Suppose the null permits $`\|\mathcal U-\mathcal I\|_\diamond\leq\delta_0`$. Telescoping the channels and using unitary invariance of the diamond norm gives $`\|\mathcal U^r-\mathcal I\|_\diamond\leq r\delta_0`$. The output for any prepared pure state $`|\psi\rangle`$ is again pure. Its unhalved trace distance from $`|\psi\rangle`$ is twice the square root of the mismatch probability $`1-|\langle\psi|U^r|\psi\rangle|^2`$. The mixture over bases and replay lengths therefore has block mismatch probability at most $`K^2\delta_0^2/4`$. Since $`R\geq1`$, we have $`K^2/R^2\leq4s`$. This bounds the null mismatch probability by $`a_hs/8`$ when

```math
\delta_0\leq\sqrt{a_h/8}\,\frac{\varepsilon}{\sqrt n}.
```

Run $`B=\lceil 12/(a_hs)\rceil`$ independent blocks and reject if the mismatch fraction is at least $`a_hs/2`$. Markov's inequality bounds the null rejection probability by $`1/4`$. For an alternative with block mismatch probability $`q\geq a_hs`$, the mismatch count has mean $`Bq`$ and variance at most $`Bq`$. The threshold for this count is at most $`Bq/2`$, so Chebyshev's inequality bounds its probability of falling below threshold by $`4/(Bq)\leq1/3`$. The hard cap $`BK`$ has the same order as for the exact null. The lower bound still applies because exact identity remains in the null class.

## Limits of the one-bit statistic

With $`L=1`$, consider $`U_{\rm far}=\exp(i aZ)^{\otimes n}`$ where $`a=\arcsin(\varepsilon/2)/n`$. This channel is at diamond distance $`\varepsilon`$ by the [short-arc argument](lower-bound.md#hidden-local-signs). The probability of any mismatch in the product-Pauli return test is

```math
q_{\rm far}=1-\left[1-\tfrac23\sin^2(a)\right]^n
\leq \tfrac23 n a^2.
```

A single-qubit rotation $`U_{\rm near}=\exp(i b Z_1)`$ has mismatch probability $`(2/3)\sin^2 b`$. Choosing $`b=\arcsin\sqrt{3q_{\rm far}/2}`$ matches the far case exactly, while its diamond distance is $`2\sin b\leq2\sqrt n\,a=O(\varepsilon/\sqrt n)`$. Thus, for any fixed positive fractional tolerance of $`\varepsilon`$, the two devices produce identical sequences of independent mismatch bits at sufficiently large width. The example concerns the aggregated bit averaged over Pauli choices. The identities of the Pauli choices and which sites mismatched contain additional information that this decision rule discards.

## Dependence on depth

The [light-cone estimates](locality.md) use a cone size of at most $`2^h`$ and at most $`\chi_h=2^h(2^h-1)+1`$ colors. The single-use comparison costs a factor of order $`2^{2^h}\chi_h`$, and the fourth-moment bound and small-signal cutoff use fixed powers of $`3^{\chi_h}`$. Substituting these estimates into the forward test gives a query overhead bounded by $`\exp(O(4^h))`$ times the depth-one query law. In particular, the main result is uniform in the width at each fixed depth.

The depth overhead cannot be uniformly small. For integers $`1\leq m\lt n`$, partition the wires into $`g=\lfloor n/(m+1)\rfloor`$ disjoint groups of $`m`$ control wires and one target wire. Leave leftover wires idle. On group $`j`$, choose an independent uniform marked string $`x_j\in\{0,1\}^m`$ and sign $`s_j\in\{-1,1\}`$. Apply $`e^{i s_j a Z}`$ to the target exactly when the controls equal $`x_j`$, where $`a=\arcsin(\varepsilon/2)/g`$. All hidden choices remain fixed across calls. Each controlled rotation belongs to $`\mathrm{SU}(2)`$ on the target and admits an exact $`O(\log(m+1))`$-depth decomposition on its own group wires, with no auxiliary qubits (Silva and da Silva, Theorem 3 and Fig. 8). Conjugation by parallel single-qubit $`X`$ gates on the zero bits of the marked string adds at most two layers. The groups run in parallel. [Silva and da Silva, arXiv:2507.00400v2](https://arxiv.org/abs/2507.00400v2)

Every eigenphase lies between $`-ga`$ and $`ga`$. Both extremes occur, by taking all controls in their marked states and independently choosing the target eigenstate in each group. The short-arc formula gives diamond distance $`2\sin(ga)=\varepsilon`$. The average over signs and marked strings sends each group unitary and its inverse to $`[1-2^{-m}(1-\cos a)]I`$. Averaging the tensor product gives the corresponding scalar to power $`g`$. The averaged squared single-slot motion of any fixed query state, including a reference and coherent direction controls, is therefore bounded by

```math
2\left(1-[1-2^{-m}(1-\cos a)]^g\right)
\leq g\,2^{-m}a^2
= O\!\left(\frac{\varepsilon^2}{g2^m}\right).
```

The [hybrid and stopped transcript arguments](lower-bound.md) use only this motion bound and the distance promise. They give the lower bound

```math
\Omega\!\left(\max\!\left\{
\frac{\sqrt{g2^m}}{\varepsilon},
\frac{g2^m}{L\varepsilon^2}
\right\}\right)
```

for depth budgets admitting the stated logarithmic-depth decomposition. Since $`g\geq n/[2(m+1)]`$, this incurs a doubly exponential dependence in depth when width permits $`m`$ to grow exponentially with depth. At depth $`O(\log n)`$, setting $`m=n-1`$ already gives the dimension-dependent lower bound for this family. The upper and lower depth dependences leave a gap.

## Relative circuits and apparatus assumptions

A trusted known reference $`V`$ may be inserted after every forward call as $`V^\dagger`$. The powers then replay $`V^\dagger U`$, whose channel distance to identity is exactly $`\|\mathcal U-\mathcal V\|_\diamond`$. The relevant depth bound is $`h+h_V`$ for a known depth-$`h_V`$ realization of $`V`$. There is one known inverse execution per device invocation, with its local gates and duration charged separately. The clean analysis uses ideal trusted preparation and readout, and a repeatable unitary on the data interface. The [noisy-readout result](noisy-readout.md) treats a known independent flip probability after each final local measurement. A noisy channel or drift across calls changes the return probabilities and requires a separate model.

[Model](model.md) · [Forward test](forward-test.md) · [Science reading map](README.md)
