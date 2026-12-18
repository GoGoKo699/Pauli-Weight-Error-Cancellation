# Unequal noise strengths and bounded-degree spacetime paths

The degree constraint has a useful extension beyond a single homogeneous layer. It counts **active local noise positions along a Pauli path**, not necessarily the number of possible positions across all paths. This section gives an achievable common signed ensemble. It does not assert optimality among arbitrary multi-time quantum instruments.

## Unequal depolarizing strengths

Let there be $m$ local depolarizing positions, numbered $1,\ldots,m$. Position $i$ has attenuation $0\lt \alpha_i\leq 1$ on each nonidentity single-qubit Pauli. Define

```math
r_i=\frac{3/\alpha_i-1}{2},\qquad
R=\max_i r_i.
```

For a correction pattern, choose either identity or a uniformly random nonidentity Pauli at each position. Let $b_i=1$ for identity and $b_i=-1$ for nonidentity. Conditional on these binary labels, the mean conjugation sign on any nonidentity Pauli at position $i$ is

```math
a_i=\frac{1+2b_i}{3}.
```

The nonidentity Pauli choices are independent given the binary pattern. A sufficient moment condition on a real, normalized signed law $q$ is

```math
\mathbb{E}_q\left[\prod_{i\in S}b_i\right]
=\prod_{i\in S}r_i,
\qquad |S|\leq k.
```

Here the expectation denotes a signed linear sum, not a probability average. Expanding the product of the $a_i$ shows that

```math
\mathbb{E}_q\left[\prod_{i\in S}a_i\right]
=\prod_{i\in S}\alpha_i^{-1}.
```

Thus these moments cancel the product of the noise attenuation factors on any subset of at most $k$ positions.

### Constructing a common law by thinning

Suppose $R>1$; if $R=1$, use identity corrections everywhere. Start with the optimal homogeneous signed law on $m$ positions, with target parameter $R$ and degree $k$. Its norm is $G_{\rm hom}(m,k;R)$, where $G_{\rm hom}(m,k;r)=\Gamma_{m,k}(3/(2r+1))$ uses the binary-moment parameter. Sample a homogeneous weight class with probability proportional to the absolute value of its signed weight and then choose a uniform subset of that size.

Independently at each position retain a selected nonidentity correction with probability

```math
s_i=\frac{r_i-1}{R-1}
```

and otherwise replace it by identity. Given the original binary label $b_i$, the new label has conditional mean $1-s_i+s_i b_i$. For any $S$ with $|S|\leq k$, independence of the thinning and the homogeneous moment identities give

```math
\begin{aligned}
\mathbb{E}_q\left[\prod_{i\in S}b'_i\right]
&=\mathbb{E}_q\left[\prod_{i\in S}(1-s_i+s_i b_i)\right]\\
&=\prod_{i\in S}(1-s_i+s_i R)\\
&=\prod_{i\in S}r_i.
\end{aligned}
```

The sign assigned to the run remains the sign of the original weight class. A stochastic transformation cannot increase the total variation of a signed law: each transformed coefficient is a sum of original coefficients multiplied by nonnegative transition probabilities. Consequently, the same implementation gives an overhead bounded by

```math
G_{\rm hom}(m,k;R)\leq T_k(R),
```

where $T_k$ is the ordinary Chebyshev polynomial. The second inequality also follows directly by interpolating the conditional moments of degree $k$ of independent Bernoulli correction masks at Chebyshev extrema in the physical interval, then evaluating at the formal negative Bernoulli probability $(1-R)/2$.

This construction requires $m$ local random choices, one signed weight-class choice, and only sampled local Pauli corrections. It requires no physical realization of a negative probability.

### What can be said about optimal heterogeneous cost?

For a terminal product layer with arbitrary CPTP corrections, Pauli and sitewise Clifford twirling give a signed binary-pattern problem with the moment equations above. Permutation symmetry is generally lost when the attenuations differ. Let $G(\mathbf r;k)$ denote the minimum signed norm in this problem. Testing the bounded function $\prod_{i\in S}b_i$ shows that

```math
G(\mathbf r;k)\geq
\max_{|S|\leq k}\prod_{i\in S}r_i.
```

There is an additional comparison when many positions are appreciably noisy. If a subset of $h$ positions has $r_i\geq r_0\geq1$, marginalizing to that subset and thinning each binary coordinate produces a homogeneous law of degree $\min(k,h)$ with parameter $r_0$, without increasing its signed norm. Therefore

```math
G(\mathbf r;k)\geq
G_{\rm hom}(h,\min(k,h);r_0).
```

The thinning construction gives the complementary upper bound $G(\mathbf r;k)\leq G_{\rm hom}(m,k;R)$. For $k=1$ the two bounds meet at $G(\mathbf r;1)=R$. For larger $k$ they need not coincide. In particular, substituting the weakest local attenuation in an exact homogeneous formula provides an upper bound, **not an exact heterogeneous formula**.

## Applying a common correction history in a circuit

Consider a finite ideal unitary circuit with specified local depolarizing noise positions interleaved with ideal gates. Each position refers to one qubit at one occurrence in time; repeated noise on the same qubit counts as distinct positions. The correction history is sampled before each run, with the corresponding Pauli conjugation inserted at its noise position. The correction and the local depolarizing map commute. We assume these inserted corrections and the final measurement are ideal.

Expand the final observable in Pauli strings and propagate backwards through the ideal gates, inserting Pauli-basis expansions wherever a gate mixes strings. A **Pauli path** is one resulting sequence of Pauli labels, with the product of ideal expansion coefficients. Its active set $S$ consists of precisely those noise positions at which the local Pauli label is nonidentity. Define the path-degree promise as follows:

> Every nonzero path contributing to the chosen class of observables has at most $k$ active noise positions.

This promise is about the maximum size of an individual active set, not the size of the union of active sets. It can be checked or proved from the circuit and the observable family; it is not an assumption about circuit depth alone.

A noise-and-correction history multiplies the ideal coefficient of a path by the product, over its active set, of the attenuation and Pauli conjugation sign. Let $\chi_i$ denote that sign for the path's local Pauli and the sampled correction. The moment construction therefore gives, for each promised path,

```math
\left(\prod_{i\in S}\alpha_i\right)
\mathbb{E}_q\left[\prod_{i\in S}\chi_i\right]
=1.
```

All paths are restored in the signed average, irrespective of interference between their ideal coefficients. Linearity then restores the ideal expectation for every input state and every observable satisfying the promise. The ensemble need not depend on which of these observables is selected.

For an observable with spectrum in $[-1,1]$, record its measured outcome multiplied by the sampled sign and the homogeneous norm used for sampling. The estimator is unbiased and has second moment no greater than $G_{\rm hom}(m,k;R)^2$. Relative to the bounded-outcome ideal estimator, this is a worst-case variance-bound overhead, not a guarantee of an actual variance ratio for every input.

### Example: two noise visits per module

Take $n$ independent qubits. Each undergoes two local depolarizing occurrences, with an arbitrary ideal one-qubit rotation between them, and arbitrary ideal one-qubit gates before or after them. The occurrences may be scheduled at different times and may have different attenuations. There are $m=2n$ local noise positions.

As a concrete final observable, take

```math
O=\frac{1}{n}\sum_{j=1}^{n}Z_j.
```

Its spectrum is in $[-1,1]$. The same ensemble also works for any bounded final observable in the linear span of identity and single-site Paulis. Each one-site Pauli branch stays on that site when propagated through one-qubit rotations. Its active set contains the two noise occurrences of that module: the path degree is $k=2$. Across the summands, however, the union of active sets contains all $2n$ positions.

For homogeneous attenuation with binary parameter $R$, the signed norm bound tends to

```math
T_2(R)=2R^2-1
```

as $n$ grows. Inverting the whole product of local noise occurrences at the level of complete Pauli paths would instead use the product of the single-position inverse costs, $R^{2n}$. This is a comparison against the full, common layer-by-layer inverse, not against a protocol that computes one independently known Pauli expectation by a better observable-specific estimator. The bounded-degree construction restores all promised observables with one measurement-independent correction history; no full-state inverse is required.


### Example: branching within entangled modules

For a nontrivial path expansion, take $n$ disjoint two-qubit modules. Put one local depolarizing occurrence on each qubit both before and after the module gate

```math
U_\theta=\exp(-i\theta X\otimes X/2),
\qquad 0<\theta<\pi/2.
```

The observable is the normalized sum of single-site $Z$ operators over all $2n$ qubits. Backward propagation through the module gate gives

```math
U_\theta^\dagger(Z\otimes I)U_\theta
=\cos\theta\,Z\otimes I+\sin\theta\,Y\otimes X,
```

```math
U_\theta^\dagger(I\otimes Z)U_\theta
=\cos\theta\,I\otimes Z+\sin\theta\,X\otimes Y.
```

There are $4n$ noise positions. Every path is active at exactly one of the two output noise positions in its own module and at one or two input positions there. Hence the maximum path degree is $3$, while the union across paths consists of all $4n$ positions. This gives a common norm bound $T_3(R)=4R^3-3R$ independent of the number of entangling modules. Full per-occurrence inversion has the much larger product norm $R^{4n}$ in the homogeneous case. This example illustrates a guarantee based on actual path branching rather than the absence of entangling gates.

## Boundaries of the extension

- The path-degree promise is exact. Generic entangling circuits may create paths of large degree, even from a final observable of small Pauli weight.
- All attenuation factors and active-position indexing must be known. Correlated noise not diagonal in the chosen Pauli basis need not satisfy the path multiplier identity.
- The signed law is a classical simulation device. It does not produce a coherently corrected density operator or make negative weights physical.
- The spacetime construction is an upper bound for specified Pauli insertion histories. A lower bound against arbitrary time-dependent CPTP controls, adaptive instruments, noiseless bypasses, or access to the input state requires a different model.
- Direct target-specific rescaling can be cheaper for simple known observables. The benefit quantified here is the cost of a **single reusable signed correction ensemble** under an explicit degree promise.
