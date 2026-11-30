# What finite light cones buy

The proof uses a Bell measurement to define a probability distribution on Pauli strings. The circuit in [the forward test](forward-test.md) can obtain the required signal using single-qubit preparation and readout. The [model](model.md) specifies the depth promise and the diamond norm convention.

## From worst-case error to a Bell signal

Write $`\tau(A)=2^{-n}\operatorname{Tr}(A)`$ and $`\|A\|_q=\tau(|A|^q)^{1/q}`$ for normalized Schatten norms with finite $`q`$. The operator norm is $`\|A\|_\infty`$. Expand the unknown unitary as $`U=\sum_P u_P P`$ in the Hermitian Pauli basis with $`u_P=\tau(PU)`$. For $`n`$ Bell pairs with $`U`$ applied to one half of each, the Bell outcome on each pair labels the corresponding Pauli. The string $`P`$ has probability $`|u_P|^2`$ because the Pauli-transformed maximally entangled states form an orthonormal basis. Let $`W`$ be the weight of this string, $`p_i`$ the probability of a nonidentity label at site $`i`$, and

```math
p=\Pr(W>0)=1-|\tau(U)|^2.
```

Put $`k_h=2^h`$ and $`\chi_h=k_h(k_h-1)+1`$. A backward light cone for a single output wire contains at most $`k_h`$ input wires. Any given input wire lies in at most $`k_h`$ output cones by the forward light cone bound. Thus the graph that connects intersecting backward cones has maximum degree at most $`k_h(k_h-1)`$ and can be colored with $`\chi_h`$ colors. Within a color the Bell failure indicators are mutually independent. To see this, conjugate each output Bell projector by $`U\otimes I`$. It then acts on its system input cone and the reference at its own site. Enlarging its support to the full input Bell pairs at those sites gives disjoint pair sets for a color. The input is a product over pairs, so every joint probability factors. The tester takes only the depth bound as input for this analysis.

For any one color class $`C`$, $`\prod_{i\in C}(1-p_i)\ge 1-p`$. Consequently, writing $`S=\sum_i p_i`$, for $`p\lt 1`$,

```math
S\le \chi_h[-\log(1-p)].
```

For a one-site Pauli $`Q_i\in\{X_i,Y_i,Z_i\}`$ put $`a_Q=\tau(U^\dagger Q_i UQ_i)`$, which is real. The Bell projector on pair $`i`$ is $`(I+X_iX_i^{\mathsf T}+Y_iY_i^{\mathsf T}+Z_iZ_i^{\mathsf T})/4`$, with each transpose on the reference. Therefore $`4p_i=\sum_{Q_i}(1-a_Q)`$. The operator $`U^\dagger Q_i U-Q_i`$ lives in the backward cone of site $`i`$, which includes the straight wire path through each layer. Its normalized Hilbert–Schmidt norm is $`\sqrt{2(1-a_Q)}`$. Comparing norms on this support gives

```math
\|[U,Q_i]\|_\infty=\|U^\dagger Q_i U-Q_i\|_\infty
\le 2^{k_h/2}\sqrt{2(1-a_Q)}.
```

The one-site Pauli average $`E_i(A)=\tfrac14(A+\sum_{Q_i}Q_i A Q_i)`$ is an operator-norm contraction. All such averages together send $`U`$ to $`\tau(U)I`$. Telescoping the averages, bounding each $`U-E_i(U)`$ by one quarter of the three commutator norms, and applying Cauchy–Schwarz twice gives

```math
\|U-\tau(U)I\|_\infty
\le \sqrt{3\,2^{k_h}/2}\sum_i\sqrt{p_i}
\le \sqrt{(3\,2^{k_h}/2)n S}.
```

For any scalar $`c`$, $`\|\mathcal U-\mathcal I\|_\diamond\le 2\|U-cI\|_\infty`$. Indeed, with an arbitrary reference, the difference on an input $`A`$ is $`[U\otimes I,A](U^\dagger\otimes I)`$, and scalar subtraction leaves the commutator unchanged. For $`p\le 1/2`$ this gives $`\|\mathcal U-\mathcal I\|_\diamond^2\le 12\,2^{k_h}\chi_h n p`$. For $`p>1/2`$ the same inequality follows from the maximum diamond distance of two. In particular, with $`C_h=12\,2^{k_h}\chi_h`$,

```math
p\ge \frac{\|\mathcal U-\mathcal I\|_\diamond^2}{C_h n}.
```

## From a Bell signal to many separated eigenphase pairs

Random repetitions amplify the signal when sufficiently many eigenvalue pairs are separated. A fourth-moment bound will quantify that fraction.

For each color let $`W_c`$ count its nonidentity outcomes, adding empty color classes as needed. Hölder's inequality and independence *within* each color give, for $`t\ge 0`$ and $`p\lt 1`$,

```math
\begin{aligned}
\mathbb E e^{tW}
&\le \prod_c (\mathbb E e^{\chi_h t W_c})^{1/\chi_h}\\
&= \prod_i \bigl(1+(e^{\chi_h t}-1)p_i\bigr)^{1/\chi_h}\\
&\le \exp((e^{\chi_h t}-1)S/\chi_h)
\le (1-p)^{-(e^{\chi_h t}-1)}.
\end{aligned}
```

Define $`A_h=3^{\chi_h}-1`$, $`p_*=1/[4(A_h+1)]`$, and assume $`0\lt p\le p_*`$. At $`t=\log 3`$, the preceding expression is at most $`e^{2A_h p}\le 1+4A_h p`$. Hence, defining

```math
F=\sum_{P\ne I}3^{\operatorname{wt}(P)/2}u_P P,
\qquad \|F\|_2^2=\mathbb E 3^W-(1-p)\le (1+4A_h)p,
```

the tensor-product depolarizing map with multiplier $`1/\sqrt{3}`$ on each single-site traceless operator sends $`F`$ to $`V=U-\tau(U)I`$. The qubit $`2\to4`$ hypercontractive inequality applies to Hermitian inputs. Apply it separately to the real and imaginary Hermitian parts of $`F`$, use the triangle inequality, and note that the sum of the squares of their normalized $`2`$-norms is $`\|F\|_2^2`$. This yields

```math
\|V\|_4\le \sqrt{2}\|F\|_2,
\qquad \|V\|_4^4\le 4(1+4A_h)^2p^2.
```

Let $`\lambda,\lambda'`$ be independent, uniformly sampled eigenvalues of $`U`$ with multiplicity. Then $`\mathbb E|\lambda-\lambda'|^2=2p`$. Since $`V`$ is normal, $`\mathbb E|\lambda-\tau(U)|^4=\|V\|_4^4`$, and $`(a+b)^4\le 8(a^4+b^4)`$ for $`a,b\ge 0`$ gives

```math
\mathbb E|\lambda-\lambda'|^4
\le 16\|V\|_4^4\le 64(1+4A_h)^2 p^2.
```

Paley–Zygmund applied to $`|\lambda-\lambda'|^2`$ at half its mean now gives a depth-dependent constant fraction of separated pairs:

```math
\Pr(|\lambda-\lambda'|^2\ge p)\ge \alpha_h,
\qquad \alpha_h=\frac{1}{64(1+4A_h)^2}.
```

These constants are explicit and loose. They isolate the dependence on the promised depth, while the signal lower bound and the eigenphase-pair probability are uniform in the width and the unknown gate layout. The case $`p>p_*`$ already gives a detectable one-pass signal and uses no fourth-moment bound.

## Related tools

The Pauli/Bell distribution is the global and local Hilbert–Schmidt test used in [Khatri et al., *Quantum-assisted quantum compiling*](https://doi.org/10.22331/q-2019-05-13-140). The depolarizing estimate is Theorem 40 of the published version of [Montanaro and Osborne, *Quantum boolean functions*](https://cjtcs.cs.uchicago.edu/articles/2010/1/cj10-01.pdf). [Huang et al.](https://arxiv.org/abs/2401.10095) and [Bravyi, Parham, and Tran](https://arxiv.org/abs/2401.16525) use shallow-circuit locality to learn or classically compare full unitaries. Here locality supplies both a width-dependent error-to-signal bound and a fourth-moment bound for the fixed forward-repeat experiment.
