# Sister bridge: exact correction on a continuous phase-moment domain

[Repository home](../README.md) · [Scientific account](README.md) · [Particle-Number Error Cancellation](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation)

The finite-grid certificate in this project transfers as a **method**, not as a depolarization theorem, to a second exact common-correction problem. The companion repository owns the [full proof of the five-site continuous-phase optimum](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/blob/7d953c6c80ec21abc8b4fca25be868e116655260/science/05-local-phase-optimum.md). This page explains the connection and the resulting exact separation of physical correction classes.

## 1. Two different restoration contracts

| | Pauli-weight problem (here) | Particle-number problem (sister) |
|---|---|---|
| Noise | Independent homogeneous local depolarization | Independent homogeneous local dephasing |
| Constraint | Restore the complete Pauli span through weight $`k`$ | Restore every matrix unit of a fixed-excitation sector |
| Input | Arbitrary register state, including entangled states | Arbitrary sector state, including entanglement with an untouched reference |
| Correction class | All CPTP channels, with a local Pauli optimum | Compare all sector CPTP channels, local unit-modulus phases and real sign masks |
| Dual domain | Integer mask-weight grid after twirling | Continuous product-phase moment set after twirling |

In particular, the number of excitations is not a Pauli observable-weight bound. A fixed-excitation projector, or a matrix unit between two such states, can involve many Pauli weights. Conversely, low-Pauli-weight observables need not preserve excitation number. Neither restriction is substituted into the other's theorem. The local phases below are diagonal single-site controls, not the local Pauli-axis mixture of the [main proof](optimal-ensemble.md).

The common method is to identify the moment functions describing all required channel actions, reduce using symmetries that preserve the allowed corrections, and exhibit a bounded dual whose values on the primal support match the signs of the signed weights.

## 2. From a finite grid to two continuous moments

Fix five sites and exactly two excitations. Let $`X,Y`$ be two-element subsets of the five sites and use their corresponding computational basis vectors. Write $`t\geq1`$ for the inverse single-site coherence attenuation. Then the required inverse multiplies each matrix unit by

```math
\mathcal D_t^{-1}(|X\rangle\langle Y|)
=t^{|X\triangle Y|}|X\rangle\langle Y|.
```

A permitted local correction is conjugation by a product of single-site gates $`\mathrm{diag}(1,z_j)`$, with each $`z_j`$ of unit modulus. Shared classical randomness is allowed; no ancilla, entangling gate or postselection is used. Its action on the sector basis is diagonal, with phase $`\prod_{j\in X}z_j`$ on basis vector $`X`$.

Average each correction over coordinate permutations and complex conjugation, which preserve both the target map and the allowed local operations. Each averaged branch then has diagonal multiplier one and two real coherence multipliers $`a,b`$, for Hamming distances two and four. Put

```math
P=\left|\sum_{j=1}^5z_j\right|^2,\qquad
Q=\left|\sum_{1\leq i\lt j\leq5}z_i z_j\right|^2.
```

Counting ordered matrix-unit pairs after twirling gives

```math
a=\frac{P-5}{20},\qquad b=\frac{Q-3P+5}{30}.
```

Define $`\eta=t^2-1`$. An ensemble of signed masses $`w_j`$ at twirled moment points $`(P_j,Q_j)`$ is an exact inverse on the sector if and only if

```math
\begin{aligned}
\sum_j w_j&=1,\\
\sum_j w_jP_j&=P_t=25+20\eta,\\
\sum_j w_jQ_j&=Q_t=100+120\eta+30\eta^2.
\end{aligned}
```

These are complete linear-map constraints on the sector, so equality also holds after tensoring with the identity map on any untouched reference. No truncation of a generic response series is involved.

The optimization minimizes $`\sum_j|w_j|`$ (or the total variation for an ensemble with continuous support). An affine witness $`d(P,Q)`$, bounded in absolute value by one at **every** feasible point, proves the lower bound

```math
d(P_t,Q_t)=\sum_jw_jd(P_j,Q_j)
\leq\sum_j|w_j|.
```

This is the [finite polynomial certificate](finite-optimum.md) in two-dimensional moment form. A numerical check on a mesh of phases cannot establish that the witness is bounded over the whole continuous domain.

## 3. Sharp affine witness and three exact costs

Let $`c_*`$ be the unique root in $`[-1,1]`$ of

```math
4c^3+15c^2+18c+3=0,\qquad
\kappa=2+3(1+c_*)^2=\frac{2(c_*+2)(c_*^2+c_*+3)}{2c_*+3}.
```

The root is approximately $`-0.197442506463`$, and $`\kappa`$ is approximately $`3.932295591299`$. The sister proof establishes the sharp all-phase inequality

```math
\begin{aligned}
L&\le Q-\kappa P\le M,\\
L&=4-9\kappa,\qquad M=100-25\kappa.
\end{aligned}
```

Thus

```math
d(P,Q)=\frac{2(Q-\kappa P)-M-L}{M-L}
```

is an admissible dual. The bound is sharp at the three contact patterns

```math
\begin{aligned}
z_A&=(1,1,1,1,1),\\
z_B&=(1,u,u,\bar u,\bar u),\\
z_C&=(1,1,1,1,-1),\\
u&=c_*+i\sqrt{1-c_*^2}.
\end{aligned}
```

Their moment points are $`(25,100)`$, $`((1+4c_*)^2,(4c_*^2+4c_*+2)^2)`$ and $`(9,4)`$. The signs of the witness are respectively $`+1,+1,-1`$. The continuous-domain proof differentiates $`Q-\kappa P`$ on the torus; when the second elementary symmetric polynomial does not vanish, stationary phases satisfy a quartic. Consequently, except for the separately handled zero-polynomial degeneracy, global extrema have at most four distinct phases. This is a finite reduction of stationary *multiplicity cases*, not replacement of the domain by a phase grid. The [full sister proof](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/blob/7d953c6c80ec21abc8b4fca25be868e116655260/science/05-local-phase-optimum.md#all-phase-inequality) handles the degeneracies and all cases.

To attain the lower bound exactly, write $`P_*=(1+4c_*)^2`$. Define

```math
\begin{aligned}
q&=\frac54\eta+\frac{15\eta^2}{8(6-\kappa)},\\
w_B&=\frac{30\eta^2}{(6-\kappa)(25-P_*)},\\
w_A&=1+q-w_B,\qquad w_C=-q.
\end{aligned}
```

The three masses have the desired moments. For example, the $`P`$ moment is $`25+(P_*-25)w_B+16q=P_t`$. The $`Q-\kappa P`$ moment is $`M+q(M-L)`$, which equals $`Q_t-\kappa P_t`$, so the $`Q`$ constraint also holds. For $`t\gt1`$, their signs are respectively positive, positive and negative, since $`0\lt P_*\lt1`$ and $`6-\kappa\gt0`$. (At $`t=1`$ only the identity branch is needed.) Their cost is $`1+2q=d(P_t,Q_t)`$, so the affine lower bound is attained by the same three phase orbits for every inverse attenuation. As in the finite-grid proof, the signs at the contact points are decisive for equality.

For comparison, the unrestricted signed CPTP optimum follows from the trace norm of the ten-dimensional inverse Schur matrix, divided by ten: its nonzero positive and negative Jordan parts have constant diagonal by symmetry; rescaling to unit diagonal gives the two CPTP Schur channels that achieve this norm. The real local sign-mask optimum follows (after identifying global signs and permuting coordinates) from the finite three-point moment set $`(25,100),(9,4),(1,4)`$ and the affine witness $`1-P/4+Q/16`$, which takes values $`+1,-1,+1`$. The companion proof derives both benchmarks explicitly.

The exact minima for the three classes are

```math
\begin{aligned}
\Gamma_{\rm all}(t)&=1+\frac{12}{5}\eta+\frac85\eta^2,\\
\Gamma_{\rm phase}(t)&=1+\frac52\eta+
       \frac{15\eta^2}{4(6-\kappa)},\\
\Gamma_{\rm real}(t)&=1+\frac52\eta+\frac{15}{8}\eta^2.
\end{aligned}
```

For $`t\gt1`$, the unrestricted optimum is strictly smaller than the local phase optimum, which is strictly smaller than the real sign-mask optimum. All three equal one at $`t=1`$. The strict inequalities follow from $`15/4\leq\kappa\lt4`$ and the coefficients above.

At $`t=5/4`$, the comparison is:

| Physical class | Minimum signed norm |
|---|---:|
| Arbitrary sector CPTP | 457/160 = 2.8562500000 |
| Local complex phases | 2.9800861018 |
| Local real masks | 6143/2048 = 2.9995117188 |

An illustrative feasible three-orbit construction using $`(1,1,1,1,1)`$, $`(1,1,\omega,-1,\omega^2)`$ and $`(1,1,1,1,-1)`$ with $`\omega=e^{2\pi i/3}`$ instead costs $`52013/17408\approx2.9878791360`$: feasible, but not optimal. Its three contact points alone do not yield a globally bounded affine witness.

The optimal local-phase implementation samples a phase orbit from the absolute masses, then samples a permutation and a conjugation and applies the five local phases with one signed scalar. All three exact costs are minimum norms for the stated correction class and full sector restoration. They are not unconditional lower bounds on estimation cost for other measurement or side-information models.

## 4. Reading and remaining boundaries

This page provides the transfer map; the [authoritative proof](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/blob/7d953c6c80ec21abc8b4fca25be868e116655260/science/05-local-phase-optimum.md) establishes the full continuous inequality, all contact weights and the benchmarks, and the [sister's reproduction route](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/tree/7d953c6c80ec21abc8b4fca25be868e116655260/verification) provide the implementation checks.

The shared idea is exact signed moments and supporting witnesses. The discrete minimax law of this repository remains unchanged. The continuous result concerns precisely five sites, two excitations and one homogeneous dephasing step; it does not assert a general finite-width complex-phase formula, heterogeneous or multi-step optimality, or the optimum for freely chosen ten-dimensional diagonal unitaries on the sector. For related mathematical literature see [the comparison page](related-work.md#fixed-sector-phase-geometry) and [references](../references/README.md).

[Back to the scientific account](README.md) · [Learning bridge](../learning/ANCHOR_BRIDGE.md)
