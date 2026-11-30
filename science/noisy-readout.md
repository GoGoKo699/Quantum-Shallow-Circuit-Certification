# Shallow-circuit certification with imperfect reports

An unknown, repeatable unitary $`U`$ acts on $`n`$ qubits through at most $`h\ge1`$ layers of disjoint one- and two-qubit gates. Test the identity channel against unhalved diamond distance at least $`\varepsilon\in(0,1]`$. In each fresh block, prepare a product state, apply $`r`$ unchanged forward calls, and obtain at most one destructive local projective report per wire. The detector flips each ideal bit independently with known probability $`q`$. Preparation and basis changes are trusted. The block uses neither extra detector reports nor quantum encoding of its output. The repeat count and settings may depend on previous reports. The converse below also allows a within-block choice of the next wire and its measurement basis based on acquired reports.

Let # Shallow-circuit certification with imperfect reports

An unknown, repeatable unitary $`U`$ acts on $`n`$ qubits through at most $`h\ge1`$ layers of disjoint one- and two-qubit gates. Test the identity channel against unhalved diamond distance at least $`\varepsilon\in(0,1]`$. In each fresh block, prepare a product state, apply $`r`$ unchanged forward calls, and obtain at most one destructive local projective report per wire. The detector flips each ideal bit independently with known probability $`q`$. Preparation and basis changes are trusted. The block uses neither extra detector reports nor quantum encoding of its output. The repeat count and settings may depend on previous reports. The converse below also allows a within-block choice of the next wire and its measurement basis based on acquired reports.

L\ge1`$ be the hardware cap on calls in a block. Write # Shallow-circuit certification with imperfect reports

An unknown, repeatable unitary $`U`$ acts on $`n`$ qubits through at most $`h\ge1`$ layers of disjoint one- and two-qubit gates. Test the identity channel against unhalved diamond distance at least $`\varepsilon\in(0,1]`$. In each fresh block, prepare a product state, apply $`r`$ unchanged forward calls, and obtain at most one destructive local projective report per wire. The detector flips each ideal bit independently with known probability $`q`$. Preparation and basis changes are trusted. The block uses neither extra detector reports nor quantum encoding of its output. The repeat count and settings may depend on previous reports. The converse below also allows a within-block choice of the next wire and its measurement basis based on acquired reports.

R=\sqrt n/\varepsilon`$, $`K=\min(L,\lceil R\rceil)`$, $`g=\min(1,K^2/R^2)`$, $`s=1-2q`$, and $`v=q(1-q)`$. Each reported bit is charged. The hard call budget counts the sum of the replay lengths. For the matching statements the allowed replay lengths are at most $`K`$. For a supplied cap larger than $`\lceil R\rceil`$, the upper bounds below use the smaller cap.

| Access | Total calls |
| --- | --- |
| Any fixed-depth circuit, each wire read in its preparation basis | $`\Theta_h\bigl(K/g+Knv/(s^2g^2)\bigr)`$ for $`0\le q\lt 1/2`$ |
| Any fixed depth, free choice of local output bases | $`\Theta_{h,q}(n^{3/2}/(K\varepsilon^2))`$ for fixed $`0\lt q\lt 1/2`$ |

For fixed nonzero report noise and a replay budget at most $`\lceil R\rceil`$, the free-basis law is a factor of order $`\sqrt n`$ above the clean query law. At $`q=1/2`$ every terminal report is an independent fair bit, so these experiments cannot distinguish the hypotheses. The [clean query law](model.md#query-law) covers a broader coherent interface and remains a lower bound with imperfect reports since an ideal tester can simulate the flips.

## Counting all the reported mismatches

Use the preparation and replay distribution of the [forward test](forward-test.md#prepare-repeat-measure). Denote the ideal mismatch string in block $`j`$ by $`X_j`$ and its Hamming weight by $`W_j`$. For every far device, the forward proof gives $`\Pr(W_j>0)\ge p`$, where $`p=a_hg`$ for the same known depth-dependent constant $`a_h`$. Under identity $`W_j=0`$. The original all-return decision has false rejection probability $`1-(1-q)^n`$ even after one block.

Keep the individual reported mismatch bits long enough to count them. Let $`H`$ be their total in $`B`$ independent blocks. Conditional on all the ideal strings, the reported bits are independent with success probabilities $`q`$ at true matches and $`1-q`$ at true mismatches. Therefore

```math
\begin{aligned}
\mathbb E[H\mid X_1,\ldots,X_B]&=Bnq+s\sum_j W_j,\\
\operatorname{Var}(H\mid X_1,\ldots,X_B)&=Bnv.
\end{aligned}
```

Reject if $`H\ge Bnq+sBp/4`$. Under identity, Chebyshev bounds the rejection probability by $`16nv/(Bs^2p^2)`$. Under a far device the number of nonzero ideal strings is binomial with success probability at least $`p`$. It is below $`Bp/2`$ with probability at most $`4/(Bp)`$ by Chebyshev. Off that event, the conditional mean of $`H`$ is at least $`Bnq+sBp/2`$, and the conditional variance bound gives the same $`16nv/(Bs^2p^2)`$ error term. For example,

```math
B=\left\lceil\max\left\{\frac{32}{p},\frac{192nv}{s^2p^2}\right\}\right\rceil
```

suffices. The test uses at most $`BK`$ calls, $`nB`$ detector reports, one $`n`$-qubit register, and $`O(n)`$ local preparations, measurements and classical steps per block. The analysis does not require the ideal bits within a block to be independent.

For the converse in the paired-basis class, set $`a=\arcsin(\varepsilon/2)/n`$ and take $`U=\bigotimes_i e^{iaZ_i}`$. This depth-one device has the promised distance by the [short-arc argument](lower-bound.md#hidden-local-signs). For a local input with Bloch vector $`u_i`$, the ideal paired mismatch probability is $`(1-u_{i,z}^2)\sin^2(ra)`$. Thus the total variation distance of each conditional block law from the identity law is at most $`nr^2a^2`$: couple all alarms to zero before applying the same detector noise. For $`q>0`$, the relative entropy of the same laws is at most $`ns^2r^4a^4/v`$ by the Bernoulli chi-square bound and conditional product structure. These estimates hold also for any recorded settings or adaptive acquisition order. Under a hard budget $`T`$, a sequential coupling sums the first bounds along the shared prefix, and the relative entropy chain rule sums the second under the alternative. Since $`\sum r^2\le KT`$ and $`\sum r^4\le K^3T`$, obtaining constant decision separation requires both

```math
T=\Omega\!\left(\frac{n}{K\varepsilon^2}\right),
\qquad
T=\Omega\!\left(\frac{n^3v}{s^2K^3\varepsilon^4}\right) \quad(q>0).
```

For $`q=0`$ the first bound suffices. These are the two upper-bound terms because $`K\le\lceil R\rceil\le 2R`$.

## Repeating a setting with independent output axes

For a fixed replay length $`r`$, draw a product of independent, uniformly signed Pauli eigenstates $`|\psi\rangle`$ and choose an independent uniform axis $`Q_i\in\{X_i,Y_i,Z_i\}`$ for each output. Keep this setting for two groups of $`M`$ fresh blocks. Center each recorded signed result by its known identity mean $`s\langle\psi|Q_i|\psi\rangle`$. Let $`A,B`$ be the vectors of sums in the two groups and take $`Z=A^{\mathsf T}B`$. For this setting define

```math
D_{i,Q}(r)=(U^r)^\dagger Q_i U^r-Q_i,\qquad
\delta_i=s\langle\psi|D_{i,Q_i}(r)|\psi\rangle,\qquad
S=\sum_i\delta_i^2.
```

Write $`C`$ for the covariance matrix of one recorded vector at the fixed setting. Centering by the identity mean leaves that covariance unchanged. The two groups are independent, each sum has mean $`M\delta`$ and covariance $`MC`$, and hence

```math
\begin{aligned}
\mathbb E Z&=M^2 S,\\
\operatorname{Var}(Z)&=M^2\operatorname{Tr}(C^2)+2M^3\delta^{\mathsf T}C\delta.
\end{aligned}
```

Expand the score into the constant term, the two linear terms in the mean-zero group fluctuations and their inner product. These three random terms are uncorrelated by independence and centering. The next two steps control the squared mean and covariance even when the support of $`D_{i,Q}(r)`$ expands with replay.

### The short-replay signal stays visible to product probes

Use the normalized Schatten norms and Pauli expansion from the [light-cone proof](locality.md). Put $`k=2^h`$, $`\chi=k(k-1)+1`$, $`p_{\rm Bell}=1-|\tau(U)|^2`$ and $`F=\sum_{i,Q}\|D_{i,Q}(1)\|_2^2`$. The one-pass Bell marginal identities give $`F=8\sum_i p_i\ge8p_{\rm Bell}`$. When $`p_{\rm Bell}\le 1/2`$, their cone-coloring bound gives $`F\le16\chi p_{\rm Bell}`$. For a far device the same proof gives $`p_{\rm Bell}\ge\varepsilon^2/(C_h n)`$, where $`C_h=12\,2^k\chi`$.

Assume first that $`p_{\rm Bell}\le1/2`$. Choose $`\lambda=\tau(U)/|\tau(U)|`$. Then $`\|U-\lambda I\|_2^2=2(1-|\tau(U)|)\le 2p_{\rm Bell}`$ and telescoping gives $`\|U^j-\lambda^j I\|_2\le j\sqrt{2p_{\rm Bell}}`$. For fixed $`i,Q`$, set $`D=D_{i,Q}(1)`$, whose support lies in the one-pass backward cone and has size at most $`k`$. The identity $`D_{i,Q}(r)=\sum_{j=0}^{r-1}(U^j)^\dagger D U^j`$ yields

```math
\begin{aligned}
\|D_{i,Q}(r)-r D\|_2
&\le \sum_{j=0}^{r-1}2\|D\|_\infty\|U^j-\lambda^j I\|_2\\
&\le 2^{k/2}r(r-1)\sqrt{2p_{\rm Bell}}\|D\|_2.
\end{aligned}
```

Fix a depth-dependent $`\eta_h>0`$ with $`\eta_h^2\le1/2`$ and $`2^{k/2}\sqrt 2\,\eta_h\le1/2`$. When $`r\sqrt{p_{\rm Bell}}\le\eta_h`$, the Hilbert–Schmidt projection of $`D_{i,Q}(r)`$ onto the Pauli strings supported in that original cone has norm at least $`r\|D\|_2/2`$. This uses contraction of the projection and the fact that it fixes $`D`$. For any Hermitian $`E`$, the random product inputs give $`\mathbb E_\psi\langle\psi|E|\psi\rangle^2=\sum_P 3^{-\mathrm{wt}(P)}|\tau(PE)|^2`$. The cone terms have weights at most $`k`$. Averaging also over the output axes and using $`\|D_{i,Q}(r)\|_\infty\le r\|D_{i,Q}(1)\|_\infty`$ gives

```math
\mathbb E S\ge s^2\,3^{-k}r^2 F/12,
\qquad
S\le s^2\,2^k r^2 F
\quad\text{for every setting}.
```

For $`r=1`$ these same inequalities hold at any $`p_{\rm Bell}`$, using the original cone directly. For either case the ratio of the pointwise bound to the mean lower bound is at most $`12\cdot6^k`$. Thus for $`F>0`$, at least a depth-dependent fraction $`\beta_h=1/(24\cdot6^k)`$ of settings satisfy $`S\ge \mathbb E S/2`$.

### A weighted covariance bound for the whole report

For real coefficients $`x_i`$, let $`L_x=\sum_i x_i Q_i`$. The ideal measurement variance of the weighted report is the operator variance of $`L_x`$. This uses commuting local observables. Write $`\mu_0=\langle\psi|L_x|\psi\rangle`$. The product input has variance at most $`\|x\|_2^2=\sum_i x_i^2`$, so

```math
\begin{aligned}
\sqrt{\operatorname{Var}_{U^r\psi}(L_x)}
&\le \|(L_x-\mu_0)U^r|\psi\rangle\|\\
&\le \|x\|_2+\|[L_x,U^r]\|_\infty,\\
\|[L_x,U^r]\|_\infty
&\le r\sum_i |x_i|\|D_{i,Q_i}(1)\|_\infty
 \le r\,2^{k/2}\sqrt{F}\,\|x\|_2.
\end{aligned}
```

The first inequality evaluates the second moment around $`\mu_0`$ instead of the true mean. The second uses the commutator and the last line uses telescoping and Cauchy–Schwarz. Since $`F\le16\chi p_{\rm Bell}`$ in the short-replay regime, the variance is at most a depth-dependent constant times $`\|x\|_2^2`$. For $`r=1`$ at any $`p_{\rm Bell}`$, variances of weighted sums within each of the $`\chi`$ cone colors add by independence. Cauchy–Schwarz across colors bounds the total weighted variance by $`\chi\|x\|_2^2`$.

The independent sign flips give $`C=s^2 C_{\rm ideal}+(1-s^2)I_n`$, as follows from their conditional means and variances given the ideal bits. Thus $`\|C\|_\infty=O_h(1)`$ in both cases, uniformly over settings, and $`\operatorname{Var}(Z)=O_h(nM^2+M^3S)`$. Under identity the covariance is bounded at every replay length because the output stays product.

### Choosing the replay length and charging every report

Use the deterministic schedule $`r_j=\lfloor K/2^j\rfloor`$, for $`j=0,\ldots,\lfloor\log_2 K\rfloor`$. It begins at $`K`$ and ends at one. Use signal targets $`S_{*,j}=b_h s^2 w_j`$, where $`w_0=g`$, $`w_j=1`$ for $`j>0`$, and $`b_h>0`$ is sufficiently small and depends only on depth.

Every far device has a scale where at least a $`\beta_h`$ fraction of settings satisfy $`S\ge S_{*,j}`$ and the covariance bound applies. For $`p_{\rm Bell}\le\eta_h^2`$, take the first index with $`r_j\sqrt{p_{\rm Bell}}\le\eta_h`$. If it is zero, then $`r_j^2p_{\rm Bell}\ge g/C_h`$. Otherwise the previous length failed the cutoff and the ratio of successive lengths is at most three, so $`r_j^2p_{\rm Bell}>\eta_h^2/9`$. For $`p_{\rm Bell}>\eta_h^2`$, take the last scale, where $`r_j=1`$. At the selected scale the expected signal is at least a depth-dependent constant times $`s^2w_j`$, by the lower bound on $`F`$. The fraction estimate for $`S\ge\mathbb E S/2`$ then gives the claim for all sufficiently small $`b_h`$.

At scale $`j`$, use $`M_j=\lceil A_h\sqrt n/(s^2w_j)\rceil`$ blocks per group and mark a setting if $`Z\ge M_j^2 S_{*,j}/2`$. Taking $`A_h`$ sufficiently large makes the conditional false-mark probability under identity at most $`\beta_h/8`$, by Chebyshev and the null variance bound. For a setting with $`S\ge S_{*,j}`$ and bounded covariance, the mean is above threshold by at least $`M_j^2 S/2`$. The variance divided by the square of this gap is $`O_h(n/(M_j^2 S^2)+1/(M_j S))`$, so the setting marks with probability at least $`3/4`$ for sufficiently large $`A_h`$.

At each scale draw $`N_j=\lceil B_h(j+1)\rceil`$ independent settings and reject identity if at least a $`\beta_h/2`$ fraction of settings mark at some scale. Under identity every setting marks with probability at most $`\beta_h/8`$. At the good scale under a far device each setting marks with probability at least $`3\beta_h/4`$. The Bernoulli Hoeffding bound, with $`B_h`$ large enough, bounds the null rejection probability at scale $`j`$ by $`2^{-j}/12`$ and the acceptance probability at the good scale by $`1/12`$. Summing the null bounds keeps its total error below one third.

The full schedule caps the circuit calls at $`2\sum_j r_j M_jN_j`$. Since $`\sum_j r_j(j+1)=O(K)`$, this is $`O_h(K\sqrt n/(s^2g))`$, which is $`O_{h,q}(n^{3/2}/(K\varepsilon^2))`$ at fixed noise for $`K\le\lceil R\rceil`$. There are $`2\sum_j M_jN_j`$ fresh blocks, each with exactly $`n`$ destructive reports. This gives a hard report cap $`O_h(n^{3/2}[g^{-1}+(1+\log K)^2]/s^2)`$. Each block uses one $`n`$-qubit register, $`O(n)`$ single-qubit preparation and basis-change gates, and coherent depth at most $`hr_j+O(1)`$. Classical processing uses $`O(n)`$ operations per block and $`O(n)`$ counters of logarithmic size to retain group sums for one setting.

## A lower bound for adaptive product readout

Consider the same [hidden-sign depth-one family](lower-bound.md#hidden-local-signs), $`U_\sigma=\bigotimes_i e^{ia\sigma_i Z_i}`$, with independent equiprobable signs fixed across the entire experiment. The tester may choose arbitrary product preparations and local bases, with feedback. A single report of wire $`i`$ with replay length $`r`$ is Bernoulli with identity parameter $`p_0\in[q,1-q]`$. Under sign $`\sigma_i`$ its parameter is $`p_0+e+\sigma_i o`$. The Bloch rotation by angle $`\pm2ra`$ gives $`|e|\le s r^2a^2`$ and $`|o|\le sra`$, using the cosine and sine terms respectively.

Expose the independent classical coins and condition on the full acquired prefix. For each realized transcript the choice of settings and wire order is fixed, so the likelihood factors over the hidden signs: each observation is of one unmeasured wire in a product output for its block. The posterior signs remain independent. Thus at a report of wire $`i`$, only its posterior mean $`m_i=\mathbb E[\sigma_i\mid\text{prefix}]`$ changes. The conditional alternative's report parameter is $`p=p_0+e+m_io`$. From Bayes' rule, the two posterior-mean increments are $`(1-m_i^2)o/p`$ and $`-(1-m_i^2)o/(1-p)`$ for bit one and zero. Since $`p\in[q,1-q]`$, the conditional squared increment is at most $`o^2/v`$ when $`q>0`$.

Pad after stopping by deterministic empty reports. Each site has at most one report per block, so $`\sum r^2\le KT`$ pathwise for that site. Orthogonal martingale increments and Doob's squared maximal inequality give

```math
\mathbb E\sup_t m_i(t)^2\le \frac{4s^2 a^2KT}{v}.
```

For one Bernoulli report, the conditional KL divergence to identity is at most $`(e+m_io)^2/v`$. Sum these bounds by the transcript chain rule. The even contribution uses $`\sum r^4\le K^3T`$ per wire. The odd contribution uses $`\sum r^2 m_i^2\le KT\sup_t m_i(t)^2`$ pathwise. If $`P`$ denotes the mixture over the fixed signs and $`P_0`$ the null, the result is

```math
D(P\Vert P_0)\le 2na^4\left(\frac{s^2 K^3 T}{v}
+\frac{4s^4 (KT)^2}{v^2}\right).
```

At fixed # Shallow-circuit certification with imperfect reports

An unknown, repeatable unitary $`U`$ acts on $`n`$ qubits through at most $`h\ge1`$ layers of disjoint one- and two-qubit gates. Test the identity channel against unhalved diamond distance at least $`\varepsilon\in(0,1]`$. In each fresh block, prepare a product state, apply $`r`$ unchanged forward calls, and obtain at most one destructive local projective report per wire. The detector flips each ideal bit independently with known probability $`q`$. Preparation and basis changes are trusted. The block uses neither extra detector reports nor quantum encoding of its output. The repeat count and settings may depend on previous reports. The converse below also allows a within-block choice of the next wire and its measurement basis based on acquired reports.

Let # Shallow-circuit certification with imperfect reports

An unknown, repeatable unitary $`U`$ acts on $`n`$ qubits through at most $`h\ge1`$ layers of disjoint one- and two-qubit gates. Test the identity channel against unhalved diamond distance at least $`\varepsilon\in(0,1]`$. In each fresh block, prepare a product state, apply $`r`$ unchanged forward calls, and obtain at most one destructive local projective report per wire. The detector flips each ideal bit independently with known probability $`q`$. Preparation and basis changes are trusted. The block uses neither extra detector reports nor quantum encoding of its output. The repeat count and settings may depend on previous reports. The converse below also allows a within-block choice of the next wire and its measurement basis based on acquired reports.

L\ge1`$ be the hardware cap on calls in a block. Write # Shallow-circuit certification with imperfect reports

An unknown, repeatable unitary $`U`$ acts on $`n`$ qubits through at most $`h\ge1`$ layers of disjoint one- and two-qubit gates. Test the identity channel against unhalved diamond distance at least $`\varepsilon\in(0,1]`$. In each fresh block, prepare a product state, apply $`r`$ unchanged forward calls, and obtain at most one destructive local projective report per wire. The detector flips each ideal bit independently with known probability $`q`$. Preparation and basis changes are trusted. The block uses neither extra detector reports nor quantum encoding of its output. The repeat count and settings may depend on previous reports. The converse below also allows a within-block choice of the next wire and its measurement basis based on acquired reports.

R=\sqrt n/\varepsilon`$, $`K=\min(L,\lceil R\rceil)`$, $`g=\min(1,K^2/R^2)`$, $`s=1-2q`$, and $`v=q(1-q)`$. Each reported bit is charged. The hard call budget counts the sum of the replay lengths. For the matching statements the allowed replay lengths are at most $`K`$. For a supplied cap larger than $`\lceil R\rceil`$, the upper bounds below use the smaller cap.

| Access | Total calls |
| --- | --- |
| Any fixed-depth circuit, each wire read in its preparation basis | $`\Theta_h\bigl(K/g+Knv/(s^2g^2)\bigr)`$ for $`0\le q\lt 1/2`$ |
| Any fixed depth, free choice of local output bases | $`\Theta_{h,q}(n^{3/2}/(K\varepsilon^2))`$ for fixed $`0\lt q\lt 1/2`$ |

For fixed nonzero report noise and a replay budget at most $`\lceil R\rceil`$, the free-basis law is a factor of order $`\sqrt n`$ above the clean query law. At $`q=1/2`$ every terminal report is an independent fair bit, so these experiments cannot distinguish the hypotheses. The [clean query law](model.md#query-law) covers a broader coherent interface and remains a lower bound with imperfect reports since an ideal tester can simulate the flips.

## Counting all the reported mismatches

Use the preparation and replay distribution of the [forward test](forward-test.md#prepare-repeat-measure). Denote the ideal mismatch string in block $`j`$ by $`X_j`$ and its Hamming weight by $`W_j`$. For every far device, the forward proof gives $`\Pr(W_j>0)\ge p`$, where $`p=a_hg`$ for the same known depth-dependent constant $`a_h`$. Under identity $`W_j=0`$. The original all-return decision has false rejection probability $`1-(1-q)^n`$ even after one block.

Keep the individual reported mismatch bits long enough to count them. Let $`H`$ be their total in $`B`$ independent blocks. Conditional on all the ideal strings, the reported bits are independent with success probabilities $`q`$ at true matches and $`1-q`$ at true mismatches. Therefore

```math
\mathbb E[H\mid X_1,\ldots,X_B]=Bnq+s\sum_j W_j,
\qquad \operatorname{Var}(H\mid X_1,\ldots,X_B)=Bnv.
```

Reject if $`H\ge Bnq+sBp/4`$. Under identity, Chebyshev bounds the rejection probability by $`16nv/(Bs^2p^2)`$. Under a far device the number of nonzero ideal strings is binomial with success probability at least $`p`$. It is below $`Bp/2`$ with probability at most $`4/(Bp)`$ by Chebyshev. Off that event, the conditional mean of $`H`$ is at least $`Bnq+sBp/2`$, and the conditional variance bound gives the same $`16nv/(Bs^2p^2)`$ error term. For example,

```math
B=\left\lceil\max\left\{\frac{32}{p},\frac{192nv}{s^2p^2}\right\}\right\rceil
```

suffices. The test uses at most $`BK`$ calls, $`nB`$ detector reports, one $`n`$-qubit register, and $`O(n)`$ local preparations, measurements and classical steps per block. The analysis does not require the ideal bits within a block to be independent.

For the converse in the paired-basis class, set $`a=\arcsin(\varepsilon/2)/n`$ and take $`U=\bigotimes_i e^{iaZ_i}`$. This depth-one device has the promised distance by the [short-arc argument](lower-bound.md#hidden-local-signs). For a local input with Bloch vector $`u_i`$, the ideal paired mismatch probability is $`(1-u_{i,z}^2)\sin^2(ra)`$. Thus the total variation distance of each conditional block law from the identity law is at most $`nr^2a^2`$: couple all alarms to zero before applying the same detector noise. For $`q>0`$, the relative entropy of the same laws is at most $`ns^2r^4a^4/v`$ by the Bernoulli chi-square bound and conditional product structure. These estimates hold also for any recorded settings or adaptive acquisition order. Under a hard budget $`T`$, a sequential coupling sums the first bounds along the shared prefix, and the relative entropy chain rule sums the second under the alternative. Since $`\sum r^2\le KT`$ and $`\sum r^4\le K^3T`$, obtaining constant decision separation requires both

```math
T=\Omega\!\left(\frac{n}{K\varepsilon^2}\right),
\qquad
T=\Omega\!\left(\frac{n^3v}{s^2K^3\varepsilon^4}\right) \quad(q>0).
```

For $`q=0`$ the first bound suffices. These are the two upper-bound terms because $`K\le\lceil R\rceil\le 2R`$.

## Repeating a setting with independent output axes

For a fixed replay length $`r`$, draw a product of independent, uniformly signed Pauli eigenstates $`|\psi\rangle`$ and choose an independent uniform axis $`Q_i\in\{X_i,Y_i,Z_i\}`$ for each output. Keep this setting for two groups of $`M`$ fresh blocks. Center each recorded signed result by its known identity mean $`s\langle\psi|Q_i|\psi\rangle`$. Let $`A,B`$ be the vectors of sums in the two groups and take $`Z=A^{\mathsf T}B`$. For this setting define

```math
D_{i,Q}(r)=(U^r)^\dagger Q_i U^r-Q_i,\qquad
\delta_i=s\langle\psi|D_{i,Q_i}(r)|\psi\rangle,\qquad
S=\sum_i\delta_i^2.
```

Write $`C`$ for the covariance matrix of one recorded vector at the fixed setting. Centering by the identity mean leaves that covariance unchanged. The two groups are independent, each sum has mean $`M\delta`$ and covariance $`MC`$, and hence

```math
\mathbb E Z=M^2 S,\qquad
\operatorname{Var}(Z)=M^2\operatorname{Tr}(C^2)+2M^3\delta^{\mathsf T}C\delta.
```

Expand the score into the constant term, the two linear terms in the mean-zero group fluctuations and their inner product. These three random terms are uncorrelated by independence and centering. The next two steps control the squared mean and covariance even when the support of $`D_{i,Q}(r)`$ expands with replay.

### The short-replay signal stays visible to product probes

Use the normalized Schatten norms and Pauli expansion from the [light-cone proof](locality.md). Put $`k=2^h`$, $`\chi=k(k-1)+1`$, $`p_{\rm Bell}=1-|\tau(U)|^2`$ and $`F=\sum_{i,Q}\|D_{i,Q}(1)\|_2^2`$. The one-pass Bell marginal identities give $`F=8\sum_i p_i\ge8p_{\rm Bell}`$. When $`p_{\rm Bell}\le 1/2`$, their cone-coloring bound gives $`F\le16\chi p_{\rm Bell}`$. For a far device the same proof gives $`p_{\rm Bell}\ge\varepsilon^2/(C_h n)`$, where $`C_h=12\,2^k\chi`$.

Assume first that $`p_{\rm Bell}\le1/2`$. Choose $`\lambda=\tau(U)/|\tau(U)|`$. Then $`\|U-\lambda I\|_2^2=2(1-|\tau(U)|)\le 2p_{\rm Bell}`$ and telescoping gives $`\|U^j-\lambda^j I\|_2\le j\sqrt{2p_{\rm Bell}}`$. For fixed $`i,Q`$, set $`D=D_{i,Q}(1)`$, whose support lies in the one-pass backward cone and has size at most $`k`$. The identity $`D_{i,Q}(r)=\sum_{j=0}^{r-1}(U^j)^\dagger D U^j`$ yields

```math
\begin{aligned}
\|D_{i,Q}(r)-r D\|_2
&\le \sum_{j=0}^{r-1}2\|D\|_\infty\|U^j-\lambda^j I\|_2\\
&\le 2^{k/2}r(r-1)\sqrt{2p_{\rm Bell}}\|D\|_2.
\end{aligned}
```

Fix a depth-dependent $`\eta_h>0`$ with $`\eta_h^2\le1/2`$ and $`2^{k/2}\sqrt 2\,\eta_h\le1/2`$. When $`r\sqrt{p_{\rm Bell}}\le\eta_h`$, the Hilbert–Schmidt projection of $`D_{i,Q}(r)`$ onto the Pauli strings supported in that original cone has norm at least $`r\|D\|_2/2`$. This uses contraction of the projection and the fact that it fixes $`D`$. For any Hermitian $`E`$, the random product inputs give $`\mathbb E_\psi\langle\psi|E|\psi\rangle^2=\sum_P 3^{-\mathrm{wt}(P)}|\tau(PE)|^2`$. The cone terms have weights at most $`k`$. Averaging also over the output axes and using $`\|D_{i,Q}(r)\|_\infty\le r\|D_{i,Q}(1)\|_\infty`$ gives

```math
\mathbb E S\ge s^2\,3^{-k}r^2 F/12,
\qquad
S\le s^2\,2^k r^2 F
\quad\text{for every setting}.
```

For $`r=1`$ these same inequalities hold at any $`p_{\rm Bell}`$, using the original cone directly. For either case the ratio of the pointwise bound to the mean lower bound is at most $`12\cdot6^k`$. Thus for $`F>0`$, at least a depth-dependent fraction $`\beta_h=1/(24\cdot6^k)`$ of settings satisfy $`S\ge \mathbb E S/2`$.

### A weighted covariance bound for the whole report

For real coefficients $`x_i`$, let $`L_x=\sum_i x_i Q_i`$. The ideal measurement variance of the weighted report is the operator variance of $`L_x`$. This uses commuting local observables. Write $`\mu_0=\langle\psi|L_x|\psi\rangle`$. The product input has variance at most $`\|x\|_2^2=\sum_i x_i^2`$, so

```math
\begin{aligned}
\sqrt{\operatorname{Var}_{U^r\psi}(L_x)}
&\le \|(L_x-\mu_0)U^r|\psi\rangle\|\\
&\le \|x\|_2+\|[L_x,U^r]\|_\infty,\\
\|[L_x,U^r]\|_\infty
&\le r\sum_i |x_i|\|D_{i,Q_i}(1)\|_\infty
 \le r\,2^{k/2}\sqrt{F}\,\|x\|_2.
\end{aligned}
```

The first inequality evaluates the second moment around $`\mu_0`$ instead of the true mean. The second uses the commutator and the last line uses telescoping and Cauchy–Schwarz. Since $`F\le16\chi p_{\rm Bell}`$ in the short-replay regime, the variance is at most a depth-dependent constant times $`\|x\|_2^2`$. For $`r=1`$ at any $`p_{\rm Bell}`$, variances of weighted sums within each of the $`\chi`$ cone colors add by independence. Cauchy–Schwarz across colors bounds the total weighted variance by $`\chi\|x\|_2^2`$.

The independent sign flips give $`C=s^2 C_{\rm ideal}+(1-s^2)I_n`$, as follows from their conditional means and variances given the ideal bits. Thus $`\|C\|_\infty=O_h(1)`$ in both cases, uniformly over settings, and $`\operatorname{Var}(Z)=O_h(nM^2+M^3S)`$. Under identity the covariance is bounded at every replay length because the output stays product.

### Choosing the replay length and charging every report

Use the deterministic schedule $`r_j=\lfloor K/2^j\rfloor`$, for $`j=0,\ldots,\lfloor\log_2 K\rfloor`$. It begins at $`K`$ and ends at one. Use signal targets $`S_{*,j}=b_h s^2 w_j`$, where $`w_0=g`$, $`w_j=1`$ for $`j>0`$, and $`b_h>0`$ is sufficiently small and depends only on depth.

Every far device has a scale where at least a $`\beta_h`$ fraction of settings satisfy $`S\ge S_{*,j}`$ and the covariance bound applies. For $`p_{\rm Bell}\le\eta_h^2`$, take the first index with $`r_j\sqrt{p_{\rm Bell}}\le\eta_h`$. If it is zero, then $`r_j^2p_{\rm Bell}\ge g/C_h`$. Otherwise the previous length failed the cutoff and the ratio of successive lengths is at most three, so $`r_j^2p_{\rm Bell}>\eta_h^2/9`$. For $`p_{\rm Bell}>\eta_h^2`$, take the last scale, where $`r_j=1`$. At the selected scale the expected signal is at least a depth-dependent constant times $`s^2w_j`$, by the lower bound on $`F`$. The fraction estimate for $`S\ge\mathbb E S/2`$ then gives the claim for all sufficiently small $`b_h`$.

At scale $`j`$, use $`M_j=\lceil A_h\sqrt n/(s^2w_j)\rceil`$ blocks per group and mark a setting if $`Z\ge M_j^2 S_{*,j}/2`$. Taking $`A_h`$ sufficiently large makes the conditional false-mark probability under identity at most $`\beta_h/8`$, by Chebyshev and the null variance bound. For a setting with $`S\ge S_{*,j}`$ and bounded covariance, the mean is above threshold by at least $`M_j^2 S/2`$. The variance divided by the square of this gap is $`O_h(n/(M_j^2 S^2)+1/(M_j S))`$, so the setting marks with probability at least $`3/4`$ for sufficiently large $`A_h`$.

At each scale draw $`N_j=\lceil B_h(j+1)\rceil`$ independent settings and reject identity if at least a $`\beta_h/2`$ fraction of settings mark at some scale. Under identity every setting marks with probability at most $`\beta_h/8`$. At the good scale under a far device each setting marks with probability at least $`3\beta_h/4`$. The Bernoulli Hoeffding bound, with $`B_h`$ large enough, bounds the null rejection probability at scale $`j`$ by $`2^{-j}/12`$ and the acceptance probability at the good scale by $`1/12`$. Summing the null bounds keeps its total error below one third.

The full schedule caps the circuit calls at $`2\sum_j r_j M_jN_j`$. Since $`\sum_j r_j(j+1)=O(K)`$, this is $`O_h(K\sqrt n/(s^2g))`$, which is $`O_{h,q}(n^{3/2}/(K\varepsilon^2))`$ at fixed noise for $`K\le\lceil R\rceil`$. There are $`2\sum_j M_jN_j`$ fresh blocks, each with exactly $`n`$ destructive reports. This gives a hard report cap $`O_h(n^{3/2}[g^{-1}+(1+\log K)^2]/s^2)`$. Each block uses one $`n`$-qubit register, $`O(n)`$ single-qubit preparation and basis-change gates, and coherent depth at most $`hr_j+O(1)`$. Classical processing uses $`O(n)`$ operations per block and $`O(n)`$ counters of logarithmic size to retain group sums for one setting.

## A lower bound for adaptive product readout

Consider the same [hidden-sign depth-one family](lower-bound.md#hidden-local-signs), $`U_\sigma=\bigotimes_i e^{ia\sigma_i Z_i}`$, with independent equiprobable signs fixed across the entire experiment. The tester may choose arbitrary product preparations and local bases, with feedback. A single report of wire $`i`$ with replay length $`r`$ is Bernoulli with identity parameter $`p_0\in[q,1-q]`$. Under sign $`\sigma_i`$ its parameter is $`p_0+e+\sigma_i o`$. The Bloch rotation by angle $`\pm2ra`$ gives $`|e|\le s r^2a^2`$ and $`|o|\le sra`$, using the cosine and sine terms respectively.

Expose the independent classical coins and condition on the full acquired prefix. For each realized transcript the choice of settings and wire order is fixed, so the likelihood factors over the hidden signs: each observation is of one unmeasured wire in a product output for its block. The posterior signs remain independent. Thus at a report of wire $`i`$, only its posterior mean $`m_i=\mathbb E[\sigma_i\mid\text{prefix}]`$ changes. The conditional alternative's report parameter is $`p=p_0+e+m_io`$. From Bayes' rule, the two posterior-mean increments are $`(1-m_i^2)o/p`$ and $`-(1-m_i^2)o/(1-p)`$ for bit one and zero. Since $`p\in[q,1-q]`$, the conditional squared increment is at most $`o^2/v`$ when $`q>0`$.

Pad after stopping by deterministic empty reports. Each site has at most one report per block, so $`\sum r^2\le KT`$ pathwise for that site. Orthogonal martingale increments and Doob's squared maximal inequality give

```math
\mathbb E\sup_t m_i(t)^2\le \frac{4s^2 a^2KT}{v}.
```

For one Bernoulli report, the conditional KL divergence to identity is at most $`(e+m_io)^2/v`$. Sum these bounds by the transcript chain rule. The even contribution uses $`\sum r^4\le K^3T`$ per wire. The odd contribution uses $`\sum r^2 m_i^2\le KT\sup_t m_i(t)^2`$ pathwise. If $`P`$ denotes the mixture over the fixed signs and $`P_0`$ the null, the result is

```math
D(P\Vert P_0)\le 2na^4\left(\frac{s^2 K^3 T}{v}
+\frac{4s^4 (KT)^2}{v^2}\right).
```

0\lt q\lt 1/2`$, substitute $`a=O(\varepsilon/n)`$ and $`K\le 2\sqrt n/\varepsilon`$. If $`T=c\,n^{3/2}/(K\varepsilon^2)`$, the two terms are $`O_q(c/\sqrt n)`$ and $`O_q(c^2)$`. Choose $`c`$ small enough and use Pinsker's inequality. Any test of error at most one third for every fixed sign would separate the mixture from identity by total variation at least one third. Therefore $`T=\Omega_q(n^{3/2}/(K\varepsilon^2))`$, including adaptive settings, replay lengths, stopping and site order. The depth-one family lies in every fixed-depth promise with depth bound at least one, so this matches the free-basis upper bound for the full fixed-depth class. The posterior factorization uses the product probes and the unmodified replays. Entangled probes, within-replay controls and quantum readout encodings require other bounds.

For an explicit signal on this family, prepare $`+X`$ everywhere, take $`r=K`$ and read $`Y`$. Each site's signed report has an unknown fixed mean with magnitude $`s|\sin(2Ka)|`$. The two-group statistic squares that mean without learning the signs. Using the preparation basis instead sees only $`\sin^2(Ka)`$ and incurs the paired-basis cost.

## Relation to noisy local state certification

[Noisy Local Certification](https://github.com/GoGoKo699/Noisy-Local-Certification) supplies the one-report acquisition model and compares whole transcripts with enriched readout interfaces. Its exponential law concerns a supplied generic target state versus the maximally mixed state. Here the data are generated by actively preparing inputs and replaying a stable shallow device. Locality and the preservation of a fixed signed signal across fresh blocks are what allow the polynomial tests. Count all mismatch bits if the apparatus uses the original return bases. If it supports changing the local output bases, use the repeated settings and geometric replay schedule to retain the local rotation signal.

The score uses the independent-sample inner-product idea of high-dimensional mean testing, as in [Chen and Qin](https://arxiv.org/abs/1002.4547). Product-distribution identity testing also uses quadratic statistics for unknown coordinate biases, as in [Canonne et al.](https://proceedings.mlr.press/v65/canonne17a.html) and [Bhattacharyya et al.](https://proceedings.mlr.press/v132/bhattacharyya21a.html). Here the one-pass light cones preserve a measurable signal under short replays and bound the weighted covariance. The adaptive converse accounts for the changing signed and even responses of the quantum experiment. [Ferracin et al.](https://doi.org/10.1103/PhysRevA.104.042603) use Clifford traps for output accreditation. [Zhang et al.](https://arxiv.org/abs/2406.01470) analyze noisy verification of known states. Their guarantees use different supplied operations and hypotheses.

[Science reading map](README.md) · [Watrous bridge](../learning/anchor.md) · [Finite checks](../verification/README.md)
