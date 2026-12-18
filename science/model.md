# Model and operational meaning

## The noise cut and the readout promise

There are $m$ qubits at a specified cut in a computation. The ideal state at that cut is an arbitrary density operator $\rho$, possibly entangled across the register. Independent identical single-qubit depolarizing noise acts once on these qubits. We use the retention parameter $0\lt \alpha\leq 1$:

```math
D_\alpha(A)=\alpha A+(1-\alpha)\frac{\mathrm{Tr}(A)}{2}I,
\qquad
N=D_\alpha^{\otimes m}.
```

Thus the correction module receives $N(\rho)$, not $\rho$. On a Pauli string $P$, the adjoint noise has eigenvalue $\alpha^{|P|}$, where $|P|$ is the number of nonidentity factors. In particular, the identity is unchanged. The retention parameter is known; estimating it is not part of the theorem.

Write $\mathcal V_k$ for the real linear span of all Hermitian $m$-qubit Pauli strings of weight at most $k$, including the identity. After the correction, a client requests a readout with bounded numerical outcome $Y\in[-1,1]$. Its Heisenberg observable at the cut is $A\in\mathcal V_k$, so its ideal mean is $\mathrm{Tr}(A\rho)$. For a POVM with effects $E_y$ and numerical outcomes $y$, $A=\sum_y yE_y$. A later circuit may be absorbed into the Heisenberg observable; the weight promise applies **at the noise cut**, not necessarily to the measurement made at the end of that circuit.

The client can choose a setting after the correction is designed, or after each shot's correction branch is sampled, provided that choice is independent of the sampled branch for the state and setting under consideration. The correction has no need to learn the setting, a Pauli decomposition of $A$, or $\rho$. It is not required to support an adversary selecting a different observable as a function of its hidden random mask.

## A shared signed correction

A correction ensemble is a real linear combination

```math
C=\sum_j c_j\Phi_j
```

of completely positive, trace-preserving (CPTP) maps on the affected register. Each $\Phi_j$ is a legal quantum channel; the entire signed sum is generally not a physical channel. We require one correction to work for every $\rho$ and every $A\in\mathcal V_k$:

```math
\mathrm{Tr}(A C N(\rho))=\mathrm{Tr}(A\rho).
```

Equivalently, by duality,

```math
N^\dagger C^\dagger(A)=A
\quad\text{for every }A\in\mathcal V_k.
```

The identity constraint implies $\sum_j c_j=1$. Define the cost of a decomposition as $\Gamma=\sum_j|c_j|$, and define $\Gamma_{m,k}$ as its minimum over all feasible shared ensembles.

The admissible branches may be arbitrary CPTP maps, including entangling correction operations on the register. The optimal construction needs only classically correlated single-qubit Pauli operations. No encoded input, retained ideal specimen, environmental access, pre-noise modification, postselection, or bypass of the noisy register is granted. A branch's physical output can be handed to the client, but the restored statistics arise only from the signed average.

Here and throughout, the optimization applies to this specific channel-interface contract. It is not an optimization over unrestricted quantum algorithms or over all classical estimators of a single known observable.

## Why a common correction, rather than rescaling each Pauli?

For a specified Pauli string $P$ of weight $j$, the raw noisy result can simply be multiplied by $\alpha^{-j}$. If the task permits measuring and weighting each term of a known expansion separately, this may be much cheaper than a universal signed correction. Nothing here rules out that strategy.

Instead, the correction is a reusable randomized module between a known noise layer and a later client readout. A single scalar weight, fixed by the sampled branch, accompanies the outcome. The module cannot ask the client to split a mixed-weight observable into different quantum measurements, or choose different weights for different Pauli components. It must expose the same virtual corrected expectation functional for the entire promised span.

A small example makes the distinction concrete. Let $a,b$ be two qubits. A client applies a partial SWAP followed by measuring $Z_a$:

```math
U_\theta=\exp(-i\theta S_{ab}),
\qquad
S_{ab}=\frac{I+X_aX_b+Y_aY_b+Z_aZ_b}{2}.
```

Here $S_{ab}$ is the ordinary two-qubit SWAP. With $c=\cos\theta$ and $s=\sin\theta$, the client's Heisenberg observable is

```math
\begin{aligned}
A_\theta
&=U_\theta^\dagger Z_a U_\theta\\
&=c^2Z_a+s^2Z_b+cs(Y_aX_b-X_aY_b).
\end{aligned}
```

It has eigenvalues $\pm1$ and, when $cs\neq 0$, contains both weight-one and weight-two terms. Its uncorrected noisy expectation is

```math
\alpha\,\mathrm{Tr}[(c^2Z_a+s^2Z_b)\rho]
+\alpha^2cs\,\mathrm{Tr}[(Y_aX_b-X_aY_b)\rho].
```

For $0\lt \alpha\lt 1$ and a nondegenerate angle, no single scalar on that raw outcome can restore both coefficients for every input state. Nevertheless, the common $k=2$ correction restores the entire expectation without being told the pair, angle, or readout axis. The client executes precisely one ordinary readout per corrected shot.

If the readout is open to inspection and reformulation, separate measurement of the constituent terms is again a valid alternative. The example demonstrates the distinction between the two interfaces, not a universal superiority claim.

## One signed shot

For any feasible decomposition, sample branch $j$ with probability

```math
\pi_j=\frac{|c_j|}{\Gamma}
```

(omitting coefficients equal to zero), apply $\Phi_j$ to a fresh noisy specimen, run the client readout, and return

```math
Z=\Gamma\,\mathrm{sgn}(c_j)\,Y.
```

The weight is determined by the correction branch, not by the identity of the readout or its outcome. Then

```math
\mathbb E[Z]
=\sum_j c_j\,\mathrm{Tr}(A\Phi_j N(\rho))
=\mathrm{Tr}(A\rho).
```

Since $|Y|\leq1$, $|Z|\leq\Gamma$ and $\mathbb E[Z^2]\leq\Gamma^2$. For a binary $\pm1$ readout, the second moment is exactly $\Gamma^2$; the variance is $\Gamma^2-(\mathrm{Tr}(A\rho))^2$. For a fixed decomposition and binary readout, the choice $\pi_j$ above minimizes the second moment of the ordinary branch-sampling estimator: for any positive branch probabilities $p_j$, Cauchy–Schwarz gives

```math
\sum_j\frac{c_j^2}{p_j}
\geq
\left(\sum_j|c_j|\right)^2.
```

The optimal shared signed norm therefore supplies an optimal second-moment factor within this sampling convention, not a lower bound on the copy complexity of all possible estimators.

For $M$ independent fresh shots of a fixed state and client readout, the sample mean has variance at most $\Gamma^2/M$. For additive error $\varepsilon>0$ and failure probability $0\lt \beta\lt 1$, Hoeffding's inequality gives the sufficient count

```math
M\geq \frac{2\Gamma^2}{\varepsilon^2}
\log\frac{2}{\beta}.
```

Incompatible settings still require their own measurements. The same signed ensemble may be reused, but a single readout result does not provide all those settings at once.

## What the theorem buys

Let

```math
r=\frac{3/\alpha-1}{2},
```

and let $T_k$ denote the ordinary Chebyshev polynomial, defined by $T_k(\cos t)=\cos(kt)$. For the exact common correction,

```math
\Gamma_{m,k}\leq T_k(r),
\qquad
\lim_{m\to\infty}\Gamma_{m,k}=T_k(r)
\quad (k,\alpha\text{ fixed}).
```

The finite-register optimum is characterized by a discrete minimax polynomial, rather than only by this asymptotic bound. At full weight $k=m$, the optimum is $\Gamma_{m,m}=r^m$, the cost of the unrestricted inverse. The fixed-weight result replaces an exponential dependence on the whole register by a bound depending on the allowed observable weight. It still grows with $k$ and becomes costly for strong noise. When $\alpha=1$, the identity correction has unit cost for every $k$.

The minimizing ensemble can be realized with at most $k+1$ fixed-cardinality Pauli-mask classes. To perform a shot, first sample a class with the prescribed absolute signed weight. Then choose a uniformly random subset of its prescribed cardinality and apply an independently uniform element of $`\{X,Y,Z\}`$ on each selected qubit, acting as identity on the others. The construction uses shared classical mask correlations to reduce the signed norm in the restricted-weight regime; quantum entangling correction gates are not needed.

Operational charges are as follows.

- Each shot consumes one fresh noisy $m$-qubit preparation and one client readout.
- Mask generation and bookkeeping require a classical pass over the register, and the quantum correction uses at most $m$ local Pauli gates (one parallel layer when such ideal controls are available), without additional coherent qubits.
- Exact coefficient calculation is an offline step. The signed-norm theorem does not bound finite-precision coefficient errors or guarantee an efficient offline implementation for all parameters.
- The client's subsequent computation and measurement are not free. Calibration, noise in the correction gates, noise after the cut, and state-preparation or measurement imperfections are not absorbed into the certified single-layer model.

No individual corrected branch produces a certified ideal state. The signed ensemble reconstructs expectations in the promised span. For a client POVM whose individual effects belong to that span, the same argument reconstructs its outcome probabilities in expectation; it does not restore the postmeasurement quantum state.

[Back to the project overview](../README.md)
