# Milestone map

Read the [two-qubit example](README.md) for the physical experiment and the [Watrous bridge](anchor.md) for the textbook prerequisites. The background phase moves from preparing a single sign to formulating the statistical task. The narrative phase follows the signal through the construction and the lower bound, then tests what survives a change of model.

## Background and preliminaries

### M01 · Prepare a local sign

**Question.** What does it mean to prepare a signed eigenstate of a Pauli operator?

**Understanding.** Describe how a chosen axis and sign specify a qubit state, and why independent choices on each site specify a product probe.

**Connection.** Start with one qubit, then tensor the preparation across the device. [Watrous §2.1.2](anchor.md) · [Experiment](README.md)

### M02 · Read the same sign

**Question.** Which measurement outcome counts as a mismatch?

**Understanding.** Predict the result for an unchanged eigenstate and use a Born probability to quantify the chance that a rotated state passes.

**Connection.** Use M01 to turn output states into a bit per qubit and a binary result for a run. [Watrous §2.3.1](anchor.md) · [Forward test](../science/forward-test.md)

### M03 · Identify the channel

**Question.** Why can two different unitary matrices describe the same device for this test?

**Understanding.** Express the channel by unitary conjugation and explain how a global phase disappears. In particular, an unknown scalar unitary is an exact null instance.

**Connection.** Use M02 to connect experimental statistics with a channel equality claim. [Watrous §2.2.1](anchor.md) · [Model](../science/model.md)

### M04 · Separate three norms

**Question.** Which norm captures a largest effect, which measures state distinguishability, and which describes a spectral average?

**Understanding.** Distinguish the operator norm, trace norm and normalized Schatten norms. Explain how support on few qubits controls the conversion from a normalized second moment to operator norm.

**Connection.** Adds quantitative tools to the channel description in M03. [Watrous §1.1.3 and §3.1.1](anchor.md) · [Locality](../science/locality.md)

### M05 · Admit a reference

**Question.** Why does a worst-case promise allow an input entangled with a reference?

**Understanding.** State the unhalved diamond-distance promise and relate it to the best one-call discrimination experiment. Recognize that a valid lower bound may permit stronger probes than the implemented test uses.

**Connection.** Apply the norms in M04 to a channel acting on part of a compound state. [Watrous §2.1.3 and §3.3](anchor.md) · [Model](../science/model.md)

### M06 · Expand in Pauli strings

**Question.** What do the coefficients of a Pauli expansion represent?

**Understanding.** Recover a coefficient by a normalized trace and identify which coefficient selects the identity component. Use orthonormality to turn a squared norm into a sum of squared coefficients.

**Connection.** Combine M01 and M04 to express local and global operators in the same basis. [Watrous §1.1.2–1.1.3](anchor.md) · [Locality](../science/locality.md)

### M07 · Encode one call in a Bell state

**Question.** How does a channel become a state that exposes an average signal?

**Understanding.** Construct its normalized Choi state from Bell pairs, keeping track of the system and reference halves. Contrast this fixed probe with the maximization in the diamond norm.

**Connection.** Combine M03, M05 and M06. The Choi probe enables a proof even though the implemented experiment has no reference. [Watrous §2.2.2](anchor.md) · [Locality](../science/locality.md)

### M08 · Follow a backward light cone

**Question.** How can an arbitrary layout still limit the number of relevant input wires?

**Understanding.** Trace a one-wire observable backward through disjoint one- and two-qubit layers. Explain why each layer can at most double its possible support.

**Connection.** Use M06 to interpret Pauli propagation under the depth promise. [Model](../science/model.md) · [Locality](../science/locality.md)

### M09 · Recognize independent events

**Question.** When do two outputs of an entangling circuit have independent measurement outcomes?

**Understanding.** Explain why disjoint backward cones give factorizable Born probabilities on the product input of Bell pairs, including the local reference part of each measurement.

**Connection.** Combine M02, M07 and M08. This provides independence for a selected collection of outputs even when the full output has correlations. [Watrous §1.2.2 and §2.3.1](anchor.md) · [Locality](../science/locality.md)

### M10 · Accumulate an eigenphase

**Question.** What changes when the same unitary is applied repeatedly?

**Understanding.** Track the relative phase of two eigenvectors after several calls. Explain how repeated calls can enhance a response or make a particular test blind again.

**Connection.** Use the spectral picture in M04 to explain the oscillations in the two-qubit experiment. [Watrous §1.1.3](anchor.md) · [Experiment](README.md)

### M11 · Compare experimental records

**Question.** What can the complete classical record tell a final decision rule?

**Understanding.** Treat the transcript as a probability law, use total variation for its possible decision advantage, and interpret squared Hellinger distance as the squared distance between square-root probability vectors.

**Connection.** Extend the binary readout in M02 to adaptive records and relate their separation to the discrimination principle in M05. [Watrous §1.2.2 and §3.1.1](anchor.md) · [Converse](../science/lower-bound.md)

### M12 · Specify the complete testing task

**Question.** Which resources define the two sides of the theorem?

**Understanding.** State the unknown stable unitary promise, null and alternative, per-block coherent call cap, total call cap, and classical memory available across blocks. Distinguish the oracle's circuit depth from how many times it can be called coherently.

**Connection.** Combine the channel promise in M05, locality in M08, repeated calls in M10 and transcript in M11 into a single minimax problem. [Model](../science/model.md)

## Narrative and innovation

### M13 · Interpret the Bell labels

**Question.** What is the probability of observing a given Pauli string in the Bell experiment?

**Understanding.** Derive it as the squared modulus of the corresponding Pauli coefficient. Read the global Bell mismatch probability as the mass on all nonidentity labels.

**Connection.** Join M06 and M07 to obtain the all-return statistic that anchors the upper bound. [Locality](../science/locality.md)

### M14 · Translate a local mismatch

**Question.** What does one site's Bell mismatch reveal about a local Pauli?

**Understanding.** Express its mismatch probability by averaging three Pauli autocorrelations. Relate each defect to the squared normalized norm of the Heisenberg-transformed Pauli minus its original value.

**Connection.** Combine M04, M08 and M13 to put each output defect in a causal neighborhood. [Locality](../science/locality.md)

### M15 · Combine the local defects

**Question.** Why does nearly preserving all single-qubit Paulis constrain the whole unitary?

**Understanding.** Explain how a local Pauli twirl removes dependence on one wire. Telescope successive twirls to bound the distance from a scalar operator and then bound the diamond distance.

**Connection.** Use M03–M06 and M14 to move from per-site defects to a worst-case channel claim. [Locality](../science/locality.md)

### M16 · Recover the width factor

**Question.** Why can a whole-device mismatch have probability only of order squared diamond error divided by width?

**Understanding.** Color the overlapping cones and use independence within a color to compare the sum of marginal defects with the global mismatch. See how Cauchy–Schwarz introduces the number of sites.

**Connection.** Combine M09, M13 and M15 to get the universal single-call detection scale. [Locality](../science/locality.md)

### M17 · Control the full Bell weight

**Question.** How does locality constrain strings with many nonidentity labels?

**Understanding.** Apply Hölder's inequality across colors while retaining independence inside each color. Explain why this controls an exponentially weighted sum of Pauli coefficients when mismatch is small.

**Connection.** Reuse the coloring in M16 to obtain information about the distribution beyond its total nonidentity mass. [Locality](../science/locality.md) · [Forward test](../science/forward-test.md)

### M18 · Turn Pauli weight into a fourth moment

**Question.** Why can a unitary with arbitrarily high Pauli degree still have a controlled fourth moment?

**Understanding.** Follow the comparison with its depolarizing preimage, then apply the standard hypercontractive inequality for separately Hermitian parts. The preimage is a proof device.

**Connection.** Use M04, M06 and M17 to transfer a weighted Pauli estimate to the centered unitary's spectrum. [Forward test](../science/forward-test.md) · [Research attribution](../science/related-work.md)

### M19 · Find enough separated eigenpairs

**Question.** Could the entire single-call signal be confined to a very rare pair of eigenphases?

**Understanding.** Read the eigenpair squared separation as a nonnegative random variable. Combine its first and second moments to place a depth-dependent constant probability on a gap at the useful scale.

**Connection.** Combine M10, M13 and M18 to find enough eigenpairs for powers to amplify a signal. [Forward test](../science/forward-test.md)

### M20 · Mix repeat counts

**Question.** How does randomization avoid a blind coherent duration?

**Understanding.** Explain the two regimes of the averaged squared sine. Small gaps accumulate almost quadratically in the repeat count, while large gaps give a constant averaged signal. A one-call branch covers large initial mismatch.

**Connection.** Convert the eigenpair mass of M19 into a probability of detecting a fault in one coherent block. [Forward test](../science/forward-test.md)

### M21 · Implement the same test with product probes

**Question.** Why is the Bell reference unnecessary in the actual circuit?

**Understanding.** Average the local preparation axes and signs to remove cross terms in the Pauli expansion. Interpret the resulting weight as the probability that a Pauli string is invisible to the chosen bases.

**Connection.** Carry M01, M02 and M13 into the forward repeat procedure of M20 using one data register and single-qubit readout. [Forward test](../science/forward-test.md)

### M22 · Spend coherence and calls separately

**Question.** At what point does extending one coherent block stop improving the total cost?

**Understanding.** Balance the calls per block with the number of fresh blocks needed for constant success. Identify the crossover where a single block already has constant detection probability up to depth-dependent factors.

**Connection.** Combine the access model of M12 and the block experiment of M20–M21 to derive the achievable query law. [Forward test](../science/forward-test.md)

### M23 · Hide a far error in local signs

**Question.** How can a fixed product circuit be diamond-far while a single call reveals little about it?

**Understanding.** Describe the hard ensemble of weak rotations with signs fixed throughout the test. Explain how a suitable eigenvector superposition witnesses the diamond distance and why averaging over the signs makes general probes weak.

**Connection.** Reuse M05 and M10 to construct a hard family within the depth promise of M12. [Converse](../science/lower-bound.md)

### M24 · Compare a coherent block with the null

**Question.** Which intermediate states can be averaged over the hidden signs?

**Understanding.** Build the hybrid from states of the null computation, which are independent of the signs after the previous classical history is held fixed. Convert the per-slot vector change to a quadratic-in-length bound on the block's outcome distance.

**Connection.** Combine the purification viewpoint of M07, the distances of M11, and the ensemble of M23. [Converse](../science/lower-bound.md)

### M25 · Stop before a rare history dominates

**Question.** Why cannot the one-block estimate simply be averaged under the alternative's adaptive history?

**Understanding.** Explain how observing outcomes reweights the signs. Describe stopping the transcript at a large likelihood ratio and how the square-root transcript weight is then bounded by its null probability.

**Connection.** Join M11 and M24 to keep a valid estimate across all classically chosen blocks. [Converse](../science/lower-bound.md)

### M26 · Recover the full transcript bound

**Question.** What information might be hidden by stopping, and how much can it change the decision?

**Understanding.** Account for all the omitted suffixes using the overlap of the stopped probability laws. Use the high likelihood ratio to charge lost overlap to the Hellinger distance.

**Connection.** Complete M25 and map the stopped estimate back to the actual experiment of M12. [Converse](../science/lower-bound.md)

### M27 · See why the two lower bounds match

**Question.** Which physical constraint controls the cost on each side of the crossover?

**Understanding.** Use the sum of squared block lengths to recover the coherence-limited term. Use a fully coherent hybrid for the other term, and match both to the achievable schedule.

**Connection.** Combine M22, M24 and M26 to obtain the sharp query frontier. [Converse](../science/lower-bound.md) · [Forward test](../science/forward-test.md)

### M28 · Compare against a known shallow target

**Question.** How can the identity test certify a device against a known unitary target?

**Understanding.** Compose each unknown forward call with the compiled inverse of the known target. Track the relative depth and the extra trusted gate costs.

**Connection.** Extend M03 and M22 with a new known gate sequence while retaining the same certification criterion. [Scope](../science/scope.md)

### M29 · Separate near-null error from apparatus noise

**Question.** What changes when an accepted device may have a small nonzero error?

**Understanding.** Use channel telescoping to bound near-null mismatches after several calls. Compare an acceptance threshold for this stable coherent offset with the assumptions on trusted preparation and readout.

**Connection.** Revisit the certainty of M02 and the budget of M22. For a detector that flips each terminal bit independently, count the full record when using the preparation bases, then explain why repeated settings with separate output axes retain a signed signal. [Scope](../science/scope.md) · [Noisy readout](../science/noisy-readout.md)

### M30 · Explain when forward replay helps

**Question.** What makes forward replay sufficient for this worst-case certification task?

**Understanding.** Explain the full chain from finite causal support to an observable return signal, from eigenphase gaps to amplification, and from stopped transcripts to optimality. State what the fixed-depth and stable-unitary assumptions buy and what the finite checks can corroborate.

**Connection.** Synthesize M12, M16, M22 and M27–M29 into a complete experimental and mathematical account. Explain the role of an original light cone in the imperfect-report test, and why a shallow-unitary call and a copy of a known state are different resources. [Model](../science/model.md) · [Verification](../verification/README.md)
