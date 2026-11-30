# Verification

Run the deterministic checks from the repository root with Python 3 and NumPy.

```bash
python verification/check_certification.py
```

The script constructs explicit unitaries and checks the following identities.

| Check | Coverage |
| --- | --- |
| Product readout | Enumerates all $`6^n`$ product Pauli settings for each tested circuit and power on $`1\le n\le4`$ wires. The mean return probability equals the Pauli coefficient sum weighted by $`3^{-\mathrm{wt}(P)}`$. The examples include weak rotations, a global phase, noncommuting layers, and a two-qubit gate on the outermost wires. |
| Bell probabilities | Compares the sum of the nonidentity Pauli probabilities with the trace and pairwise spectral formulas. Also checks the single-wire marginal formula using the three Heisenberg Pauli correlators. |
| Scalar amplification | Averages $`\sin^2(rx)`$ over $`r=1,\ldots,K`$ on a grid of gaps $`x`$ and compares with $`\min\{1,K^2\sin^2x\}`$. The grid includes tiny gaps and angles near $`\pi/2`$. |
| Depth-one hard family | Enumerates all sign strings for $`1\le n\le7`$ at four target diamond distances. It checks the spectral arc, the mean signed oracle, the controlled-query displacement on a fixed state with a reference qubit, and the one-pass product mismatch proportional to $`\epsilon^2/n`$. |

The numerical checks cover finite examples and use a floating-point tolerance of $`10^{-11}`$ for equality checks. The analytic arguments give the guarantees over all promised circuits, gaps, and adaptive protocols.

## Imperfect-report checks

```bash
python verification/check_noisy_readout.py -v
```

The finite checks enumerate noisy mismatch counts and adaptive sign posteriors, compare the two-group score with its analytic moments, and test the local Pauli signal and covariance after replay. The depth-two example exercises a replay whose Heisenberg observable spreads beyond its one-pass cone. See the [analytic argument](../science/noisy-readout.md) for the uniform query bounds.
