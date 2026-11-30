# From Watrous to the certification test

The educational anchor is John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018). The section numbers below were checked in the author's standard-layout manuscript. The author supplies the chapters and errata. [Author's book page](https://jhwatrous.github.io/books-and-courses.html) · [Standard-layout manuscript](https://johnwatrous.com/wp-content/uploads/TQI.pdf) · [Publisher edition](https://doi.org/10.1017/9781316848142)

| Read in Watrous | Bring to this project |
| --- | --- |
| §1.1.2–1.1.3, linear operators, decompositions and norms | Use the eigenvalues of a unitary to analyze repeated calls. Keep operator norm, trace norm, and normalized Schatten moments distinct. |
| §1.2.2, probability theory | Use product distributions and compare probability laws on the full sequence of recorded outcomes. The stopped Hellinger argument is supplied in the project. |
| §2.1.2–2.1.3, states, reductions and purifications | Attach a reference to define the worst-case norm. Use a mathematical purification to track the query lower bound. |
| §2.2.1–2.2.2, channels and their representations | Treat the device as a channel and represent its single application on half of a maximally entangled state. |
| §2.3.1 and §3.1.1, measurements and state discrimination | Convert the Born probabilities into a binary decision. Use trace distance to bound the information any measurement can extract. |
| §3.2.1, elementary fidelity properties | Link overlap and detectability for pure states. The lower bound uses the analogous square-root overlap of classical outcome laws. |
| §3.3.1–3.3.3, channel discrimination and the completely bounded trace norm | Interpret the diamond distance as the worst-case difference over probes that can include a reference. |

## Conventions

Watrous writes the Choi operator using an unnormalized maximally entangled vector. Here the normalized vector $`\lvert\Phi\rangle`$ is a product of $`n`$ Bell pairs, so the corresponding Choi state has trace one. The probability of the all-identity Bell label after applying $`U`$ is the squared modulus of $`\mathrm{Tr}(U)/2^n`$. That observable is an average signal. The diamond norm, denoted $`\lVert\cdot\rVert_\diamond`$ here, takes a supremum and is unhalved. In particular, its maximum value between channels is two.

Watrous uses unnormalized Schatten norms in the general linear-algebra discussion. In the spectral-moment step here, a normalized $`p`$-norm is the $`p`$th root of the mean of the singular values raised to power $`p`$. For a normal operator, the fourth power of its normalized Schatten 4-norm is the expected fourth power of the modulus of a uniformly sampled eigenvalue. [Model](../science/model.md) · [Forward test](../science/forward-test.md)

## Steps supplied by this project

1. Bound how far a single local Pauli spreads, using the depth of a possible circuit even when its layout is unknown. This turns local Bell mismatches into a width-dependent lower bound on the average signal of a diamond-far device. [Finite light cones](../science/locality.md)
2. Use the same causal structure to control the tails of Bell label weight. A standard depolarizing hypercontractive inequality then controls the spectral fourth moment. In the weak-signal regime, at least a depth-dependent fraction of eigenphase pairs have a gap large enough for random forward powers to detect. [Spectral argument](../science/forward-test.md) · [Prior work](../science/related-work.md)
3. Convert the comparison into random product preparations and single-qubit measurements. Charge the number of forward calls and count fresh preparations, readouts and coherent calls per run separately. [Circuit procedure](../science/forward-test.md)
4. Compare the full classical transcripts of adaptive schemes. A hidden, fixed pattern of signs supplies hard alternatives, and stopping the likelihood ratio controls how conditioning on previous outcomes affects the comparison. [Converse](../science/lower-bound.md)

5. Use Watrous §§1.2.2 and 2.3.1 to separate Born probabilities from a classical detector channel. Compare the signed local expectation under the two hypotheses, square it with independent groups of runs, and use complete transcripts to bound what adaptive detector choices reveal. [Noisy readout](../science/noisy-readout.md)

Continue through the [milestone map](milestones.md) or return to the [worked example](README.md).
