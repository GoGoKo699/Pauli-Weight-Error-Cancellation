# Pauli-Weight Error Cancellation

**How much signed sampling is necessary to cancel one local depolarizing layer when the downstream readout is unknown, but its Pauli weight is bounded?**

A common correction restoring every Pauli observable through weight $k$ has an exact optimum given by a finite discrete minimax polynomial. For fixed $k$, its cost remains bounded as the register grows, even though cancelling the noise as a full quantum channel requires exponentially increasing signed weights.

## Main result

Consider an arbitrary $m$-qubit state followed by a known independent identical depolarizing layer, with retention $0\lt \alpha\leq1$. Each shot applies a sampled physical correction channel and attaches one real scalar weight. The ensemble must restore the ideal mean of every bounded downstream observable in the span of Pauli strings of weight at most $k$, without knowing the eventual observable.

Let $\Gamma_{m,k}(\alpha)$ be the minimum sum of absolute signed coefficients over all feasible CPTP correction ensembles, including arbitrary entangling correction channels. Put

```math
r=\frac{3/\alpha-1}{2}.
```

For $1\leq k\leq m$,

```math
\boxed{
r^k\leq\Gamma_{m,k}(\alpha)
\leq\min\{T_k(r),r^m\}
}
```

where $T_k$ is the ordinary Chebyshev polynomial. The upper bound $T_k(r)$ is asymptotically exact:

```math
\lim_{m\to\infty}\Gamma_{m,k}(\alpha)=T_k(r)
\qquad(k,\alpha\text{ fixed}).
```

At full weight, $\Gamma_{m,m}(\alpha)=r^m$. At finite size and restricted weight, the exact value is

```math
\Gamma_{m,k}(\alpha)=L_{m,r}(C_{m,k}),
```

where $C_{m,k}$ is the oriented, normalized minimax polynomial of degree $k$ on the integer grid $0,\ldots,m$, and $L_{m,r}$ is the signed binomial moment functional defined in the [proof](science/finite-optimum.md#3-exact-finite-size-solution-by-alternation). An alternating-extrema certificate proves that no CPTP correction ensemble can achieve a smaller normalization under this contract.

## Constructive task

- **Input:** a fresh noisy specimen, known retention $\alpha$, register size $m$, and promised maximum readout weight $k$. The preparation may be arbitrary and entangled.
- **Method:** compute the optimal signed masses from $k+1$ alternating grid nodes. Sample a correction weight from their absolute masses, choose a uniformly random subset of that cardinality, and apply a uniformly random nonidentity Pauli on each selected qubit.
- **Output:** a physical sample and its signed scalar. The client performs the later readout and multiplies its bounded outcome by that scalar. The expectation of the result equals the corresponding noiseless expectation.
- **Resources:** at most $k+1$ mask-weight classes, at most $m$ single-qubit Pauli gates in one parallel layer per shot, and no additional coherent qubits. With the usual absolute-weight sampling rule, the second moment for binary outcomes is $\Gamma_{m,k}^2$.

For independent shots and a fixed bounded readout, additive error $\varepsilon$ at constant confidence is achievable with $O(\Gamma_{m,k}^2/\varepsilon^2)$ shots. This is a signed-sampling cost guarantee, not a lower bound for unrestricted estimation methods.

## Exact example

Take four qubits, weight bound two, and retention $\alpha=3/4$, so $r=3/2$. The optimum uses three mask-weight classes:

| Mask weight | Signed mass | Sampling probability |
|---:|---:|---:|
| 0 | $55/32$ | $55/92$ |
| 2 | $-15/16$ | $30/92$ |
| 4 | $7/32$ | $7/92$ |

Their signed masses sum to one. Their absolute masses sum to $23/8$, so each binary outcome is weighted by either $+23/8$ or $-23/8$. The normalization for the full four-qubit inverse is $81/16$ instead. The table is an exact model calculation; the class masses are not themselves physical sampling probabilities.

A later partial-SWAP readout mixes weight-one and weight-two Pauli contributions. The common weight-two correction restores this expectation without knowing the pair or rotation angle. For a known individual Pauli, direct classical rescaling can be cheaper; the [operational model](science/model.md) explains why those are different tasks.

## Beyond one homogeneous layer

Unequal retention parameters admit a shared correction by thinning the mask of a homogeneous optimal ensemble at the largest inverse-retention parameter. The [extension account](science/heterogeneous-paths.md) gives the achievable bound, heterogeneous lower bounds, exact degree one, and a common spacetime correction whenever **every contributing backward Pauli path** is active at at most $k$ noise positions. The latter promise is not guaranteed by small final-observable weight or shallow depth alone.

The exact homogeneous optimum assumes calibrated independent depolarization, ideal correction controls, no noiseless bypass, and a common scalar weighting independent of the downstream setting. It reconstructs statistics, not a noiseless physical state. No claim of optimality under arbitrary noisy controls, general correlated noise, unrestricted measurement-specific estimation, or all heterogeneous and multi-time correction strategies is made.

## Reading routes

- [Scientific account](science/README.md) — definitions, proof, exact examples, extensions, and relation to the literature.
- [Learning route](learning/README.md) — the educational anchor and 30-milestone understanding map.
- [Finite verification](verification/README.md) — exact rational moment checks, independent Pauli-coefficient linear programs, and numerical circuit checks.
- [References and bibliography](references/README.md) — primary literature and structured citations.
- [LLM reading guide](llms.txt) — routes to the authoritative project pages.

Reproduce the finite checks from the repository root:

~~~bash
python3 verification/verify_exact.py
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_channels.py
~~~

The checks corroborate finite instances, while the analytical proof establishes the general signed-norm optimum.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
