# Lower bounds with adaptive coherent blocks

The same random family yields both terms in the [query law](model.md#query-law). Each device in the family is a product of single-qubit rotations. Its directions are fixed for the entire experiment, so classical history can be informative about subsequent queries.

## Hidden local signs

For independent uniform signs $`s_i\in\{-1,1\}`$, set

```math
a=\frac{\arcsin(\varepsilon/2)}{n},
\qquad
U_s=\bigotimes_{i=1}^n \exp(i a s_i Z_i).
```

Its eigenphases lie between $`-na`$ and $`na`$, and both endpoints occur for every $`s`$. Since $`na\leq\pi/6`$, the eigenvalues lie on a short arc. The minimum modulus of an expectation of $`U_s`$ is $`\cos(na)`$. Indeed, the expectation is a convex combination of eigenvalues and has real part at least $`\cos(na)`$, while the equal mixture of the endpoints attains this value. For any pure data-reference input the unhalved trace distance of the two pure channel outputs is twice the square root of one minus the squared modulus of that expectation. Optimizing it gives

```math
\|\mathcal U_s-\mathcal I\|_\diamond=2\sin(na)=\varepsilon.
```

The signs also give $`\mathbb E_s U_s=\mathbb E_s U_s^\dagger=(\cos a)^n I`$. In the stronger oracle model, a slot can act as $`U_s`$, $`U_s^\dagger`$ or the identity on orthogonal control subspaces. Write $`O_s`$ for this slot operation and $`O_0=I`$ for its null counterpart. For any normalized state $`|\psi\rangle`$ independent of the signs, including ancillas and control, the average displacement satisfies

```math
\mathbb E_s\|(O_s-O_0)|\psi\rangle\|^2
\leq q,
\qquad
q=2[1-(\cos a)^n]\leq na^2=O(\varepsilon^2/n).
```

The first inequality follows by expanding the squared norm and averaging on each orthogonal control subspace. For the second, use $`1-x^n\leq n(1-x)`$ for $`0\leq x\leq1`$ and $`1-\cos a\leq a^2/2`$.

## Hybrid bound for a block

Fix a pre-block classical history $`x`$ and its declared number $`m=m(x)`$ of slots. Purify the state preparation and all operations within the block, keeping outcome records to implement any intervening classical control. On this common conditional experiment, the states before each null query are independent of $`s`$. Expand the difference of the final pure states $`|\psi_s(x)\rangle`$ and $`|\psi_0(x)\rangle`$ as a telescoping sum of hybrids. The term for slot $`j`$ has norm $`\|(O_{s,j}-O_{0,j})|\psi_{0,j}(x)\rangle\|`$, since every subsequent step in that hybrid is an isometry. By Cauchy–Schwarz,

```math
\mathbb E_s\big\|\,|\psi_s(x)\rangle-|\psi_0(x)\rangle\,\big\|^2
\leq m(x)^2q.
```

The expectation uses the uniform prior on signs. The fixed history selects the same conditional experiment under both hypotheses, even if the history has different probabilities. No assertion about the posterior distribution of signs is needed.

For transcript distributions, write $`H^2(P,Q)=\sum_y(\sqrt{P(y)}-\sqrt{Q(y)})^2`$. Let $`P_s(\cdot\mid x)`$ and $`P_0(\cdot\mid x)`$ be the conditional distributions of the next block outcome. Under a common measurement, their Hellinger square is at most the squared norm of the corresponding pure state displacement. To see this, apply the reverse triangle inequality to $`\|\sqrt{E_y}|\psi_s(x)\rangle\|`$ and $`\|\sqrt{E_y}|\psi_0(x)\rangle\|`$ for each POVM effect $`E_y`$, square and sum. In particular,

```math
\mathbb E_s H^2\big(P_s(\cdot\mid x),P_0(\cdot\mid x)\big)
\leq m(x)^2q.
```

The displayed sums may be interpreted as integrals with respect to common dominating measures for general classical outcome spaces.

## Fully coherent converse

With at most $`T`$ calls, purify the entire strategy and pad shorter branches with bypass slots. The same hybrid estimate applies with $`m=T`$, even if quantum state persists between experimental stages. The total variation distance between the final decision distributions is at most the pure-state trace distance with the conventional factor of one half, which is bounded by the pure state displacement. Its average over signs is therefore at most $`T\sqrt q`$.

A tester with error at most $`1/3`$ must have decision total variation distance at least $`1/3`$ from the null for every sign vector. This implies $`T=\Omega(\sqrt n/\varepsilon)`$.

## Reset-block converse

Let $`P_0`$ and $`P_s`$ be the complete classical transcript laws, including the decision bit. For each fixed sign vector, use a stopped version of both transcripts. Truncate at the first prefix $`x`$ whose likelihood ratio $`P_s(x)/P_0(x)`$ exceeds $`4`$, with an infinite ratio for positive alternative mass and zero null mass. This is the same truncation rule for both laws at a fixed $`s`$. It is an analytical device, with no changes to the experiment.

The Hellinger-square increment when a live prefix is resolved into its child outcomes equals its conditional Hellinger square times $`\sqrt{P_0(x)P_s(x)}`$. This follows by expanding the squares: the parent squared Hellinger contribution is $`P_0(x)+P_s(x)-2\sqrt{P_0(x)P_s(x)}`$, and the child contributions replace the last term by its product with the conditional affinity. At a live prefix this weight is at most $`2P_0(x)`$. After using that bound we may discard the live-prefix restriction, which depends on the signs. Averaging over signs yields

```math
\mathbb E_s H^2(P_0^{\rm stop},P_s^{\rm stop})
\leq 2q\sum_x P_0(x)m(x)^2
\leq 2qLT.
```

The last sum is a null expectation of a sum along the actual path. There, $`m(x)^2\leq Lm(x)`$ and the slot counts sum to at most $`T`$. Purely classical choices with common conditional distribution contribute zero squared Hellinger.

To recover the original transcript distance, consider a stopped prefix with masses $`p=P_0(x)`$ and $`r=P_s(x)`$. The extra total variation revealed by untruncating its descendants is at most $`\min(p,r)`$. At a stopped prefix, $`r>4p`$ gives $`\min(p,r)=p\leq(\sqrt r-\sqrt p)^2`$. Thus, putting $`H_s^2=H^2(P_0^{\rm stop},P_s^{\rm stop})`$,

```math
\mathbb E_s\,\operatorname{TV}(P_0,P_s)
\leq \mathbb E_s(H_s+H_s^2)
\leq \sqrt{2qLT}+2qLT.
```

Success on every sign vector forces the left side to be at least $`1/3`$, so $`T=\Omega(n/(L\varepsilon^2))`$. Taking the maximum with the coherent converse proves the lower bound. The argument allows arbitrary within-block entanglement and measurements and arbitrary adaptation between blocks. All its alternatives already have depth one.

[Model](model.md) · [Forward tester](forward-test.md) · [Science reading map](README.md)
