# Certification model

An unknown device acts on $`n\geq1`$ data qubits by the same unitary $`U`$ on every call. The promise is that $`U`$ has a circuit of at most $`h\geq1`$ layers. Within a layer, the one- and two-qubit gates have disjoint supports. Gates may connect arbitrary pairs of wires. The tester receives the width and a depth bound. The layer layout and gate descriptions need not be available.

## Decision task

Write $`\mathcal U(A)=UAU^\dagger`$ and let $`\mathcal I`$ denote the identity channel. For a supplied $`0\lt \varepsilon\leq1`$, the promises are

```math
H_0:\ \mathcal U=\mathcal I,
\qquad
H_1:\ \|\mathcal U-\mathcal I\|_\diamond\geq\varepsilon.
```

The diamond norm is unhalved. It optimizes trace-norm error over inputs with a reference system. For the difference of the channels here, a reference of dimension $`2^n`$ is sufficient. A global phase of $`U`$ has no effect on the task. The tester outputs one classical decision bit. Its error must be at most $`1/3`$ on every device satisfying either promise.

## Coherent blocks

A block starts with fresh quantum registers and a classical history of earlier outcomes. At its start, the tester selects an integer number $`m`$ of query slots using that history and any fresh classical randomness. Include the random choices in the history when conditioning on the next block. The tester may carry quantum state across the slots of a block, perform trusted quantum operations, and obtain intermediate classical outcomes. At the end of the block, only classical records pass to the next block. The tester can use them to choose later input states, operations, block sizes and whether to stop.

The coherence cap is an integer $`L\geq1`$ with $`m\leq L`$ for every block. A slot may bypass the oracle, and the schedule still counts the slot towards its budget. Simultaneous applications to distinct ports each occupy a slot. A total budget $`T`$ bounds the sum of the scheduled slot counts on every transcript, including early stopping and every outcome of the tester's classical randomness. A block that uses no slots can be incorporated into the surrounding classical processing.

The attaining tester uses bare forward calls to $`U`$. For the converse we also allow $`U^\dagger`$ and coherent control of the direction or bypass in each slot, with arbitrary clean ancillas and trusted interleaving operations. These extra capabilities strengthen the lower bound. The stronger access is never required by the algorithm.

## Query law

For every fixed $`h\geq1`$, the optimal worst-case total number of slots is

```math
\Theta_h\!\left(\max\!\left\{
  \frac{\sqrt n}{\varepsilon},
  \frac{n}{L\varepsilon^2}
\right\}\right).
```

The constants are uniform in $`n,\varepsilon,L`$ and can depend on $`h`$. The [forward tester](forward-test.md) independently prepares signed Pauli eigenstates, repeats the device on that register, and measures each qubit in its original Pauli basis. The tester uses one $`n`$-qubit data register, $`O(n)`$ local basis choices and comparisons, and $`O(n)`$ single-qubit Clifford gates and measurement outcomes per fresh block. The gate count of a device invocation belongs to the supplied circuit. There is no auxiliary coherent reference and no controlled or inverse call to the unknown device.

The [adaptive lower bound](lower-bound.md) gives the two terms with one common depth-one family. The first term remains necessary if the block restriction is lifted entirely. The second quantifies the cost of resetting after at most $`L`$ coherent calls. The crossover occurs at $`L`$ of order $`\sqrt n/\varepsilon`$.

## Known reference circuit

If the target is a known unitary $`V`$ with a depth-$`h_V`$ one- and two-qubit circuit, the tester can use $`V^\dagger U`$ in place of $`U`$. A call to the relative circuit costs one unknown forward call followed by one execution of the known inverse circuit. Its depth is at most $`h+h_V`$ and channel distance to identity is $`\|\mathcal U-\mathcal V\|_\diamond`$. In this comparison, the known circuit's gates and time are additional implementation costs. The proof uses trusted preparations and readout, a fixed unitary device, and the declared depth bound. The task does not cover general noisy channels or drift between replays.
