# Optimal common correction ensemble

[Repository home](../README.md) · [Scientific account](README.md)

**Proof reading sequence:** **Model and reduction** · [Finite optimum and sampler](finite-optimum.md#3-exact-finite-size-solution-by-alternation) · [Chebyshev bound and limit](sharp-limit.md#4-dimension-independent-bound-and-sharp-limit) · [Exact examples and scope](exact-examples.md#5-edge-cases-and-exact-examples)

## 1. The operational problem

Let $m\ge 1$, $0\le k\le m$, and $0\lt \alpha\le 1$. The input is an arbitrary, possibly entangled $m$-qubit state $\rho$. Its preparation need not be known to the correction procedure. One layer of independent, identical single-qubit depolarizing noise acts on it:

```math
\mathcal D_\alpha(A)
=\alpha A+(1-\alpha)\frac{\mathrm{Tr}(A)}{2}I,
\qquad
\mathcal N=\mathcal D_\alpha^{\otimes m}.
```

The noise parameter is supplied exactly. For a Hermitian Pauli string $P$, write $|P|$ for its number of nonidentity factors. The noise acts diagonally on the Pauli basis: $\mathcal N^\dagger(P)=\alpha^{|P|}P$.

A correction provider wants to hand the noisy state to a downstream readout. The provider learns neither the eventual readout nor its outcome before selecting the correction. The promise on the downstream observable is that it belongs to the real linear span $\mathcal V_k$ of all Pauli strings of weight at most $k$, including $I$. For instance, the downstream user may choose any subset of at most $k$ qubits, perform a unitary on that subset, and take a bounded measurement there. Its effective observable on the supplied state belongs to $\mathcal V_k$.

The provider has ideal correction operations: it may sample a completely positive, trace-preserving (CPTP) map $\mathcal C_a$, apply it to the noisy state, and attach a real signed scalar to the trial. The sampling ensemble and its weights must be common to all promised downstream observables. There is no conditioning on the input, outcome-based postselection, noiseless bypass of the given noise layer, or observable-dependent choice of correction. In particular, replacing this task by post hoc rescaling of a previously known Pauli expectation would change the interface.

The required signed linear map and its exactness condition are

```math
\mathcal C=\sum_a c_a\mathcal C_a,
\qquad
(\mathcal C\circ\mathcal N)^\dagger(P)=P
\quad\text{for every }P\in\mathcal V_k.
```

Here $c_a$ are real numbers. The condition on $I$ implies $\sum_a c_a=1$; $\mathcal C$ is trace-preserving but need not be positive. The correction is an estimator construction, not physical restoration of a state on every trial. Its cost is the minimum common quasiprobability normalization

```math
\Gamma_{m,k}(\alpha)
=\min\left\{\sum_a|c_a|:
   (\mathcal C\circ\mathcal N)^\dagger\big|_{\mathcal V_k}
     =\mathrm{id}\big|_{\mathcal V_k}
   \right\}.
```

This cost allows arbitrary CPTP correction branches, including entangling branches. The construction below attains it using only correlated choices of single-qubit Pauli gates.

For any promised downstream measurement with outcomes $Y\in[-1,1]$, let $\Gamma=\sum_a|c_a|$. Sample branch $a$ with probability $|c_a|/\Gamma$ and report $`Z=\Gamma\,\mathrm{sgn}(c_a)Y`$. Exactness implies $\mathbb E[Z]=\mathrm{Tr}(\rho O)$, where $O$ is the effective downstream observable. Since $|Z|\le\Gamma$, averaging $N$ independent trials suffices for additive error $\varepsilon$ and failure probability at most $\delta$ when

```math
N\ge \frac{2\Gamma^2}{\varepsilon^2}
           \log\frac{2}{\delta}.
```

For binary outcomes $`Y\in\{-1,1\}`$, this sampler has second moment $\Gamma^2$. For a fixed decomposition, sampling with probabilities $s_a>0$ and using weights $c_a/s_a$ instead gives second moment $\sum_a c_a^2/s_a\ge\Gamma^2$ by Cauchy--Schwarz. Our lower bound is therefore on the common signed-CPTP normalization, and on the corresponding scalar-weighted sampling cost. It is not a lower bound on all conceivable error-mitigation or observable-specific estimation schemes.

## 2. Reduce the optimization to Pauli-mask weights

Put

```math
t=\alpha^{-1},
\qquad
r=\frac{3t-1}{2}.
```

In the nontrivial noisy case, $0\lt \alpha\lt 1$, both $t$ and $r$ exceed one. Since $\mathcal N$ is invertible in the Pauli basis, exactness is equivalent to

```math
\mathcal C^\dagger(P)=t^{|P|}P
\quad (|P|\le k).
```

**Pauli twirling loses no optimality.** Conjugate every correction channel by each tensor-product Pauli and average. Because conjugation preserves every Pauli string up to sign, the exactness constraints remain unchanged. Twirling a CPTP channel yields a stochastic Pauli channel: expanding each Kraus operator in the Pauli basis, the twirl removes the off-diagonal products, leaving nonnegative squared-coefficient weights whose sum is one by trace preservation. Consequently, a twirled signed CPTP combination has a signed Pauli distribution of total variation no greater than its original normalization. Conversely, each deterministic Pauli conjugation is an allowed CPTP correction branch.

Further average the signed Pauli distribution over qubit permutations and independent single-qubit Clifford conjugations. These transformations preserve weight and exactness, and averaging cannot increase total variation. The result is uniform among all Pauli masks of any given weight. Its signed mass on masks of weight $w$ is $q_w$ for $0\le w\le m$. Thus it has normalization $\sum_{w=0}^m|q_w|$, and no optimality is lost by working with these $m+1$ signed masses.

For a randomly chosen mask in this class, define $b_i=1$ if its factor at site $i$ is $I$, and $b_i=-1$ otherwise. Conditional on the support, the nonidentity factors are independently uniform in $`\{X,Y,Z\}`$. The conditional average conjugation sign of a fixed nonidentity target Pauli at site $i$ is

```math
a_i=\frac{1+2b_i}{3}
=\begin{cases}
1,&b_i=1,\\
-1/3,&b_i=-1.
\end{cases}
```

For a target Pauli with support $S$, its eigenvalue under the signed mask ensemble is $\mathbb E_q[\prod_{i\in S}a_i]$. Here $\mathbb E_q$ is a linear weighted sum over the signed distribution, not a probability expectation. The constraints for all $|S|\le k$ are equivalent to

```math
\mathbb E_q\!\left[\prod_{i\in S}b_i\right]=r^{|S|}
\qquad (|S|\le k).
```

Indeed, expand $b_i=(3a_i-1)/2$ over subsets of $S$ and use the required moments $t^{|S|}$; the inverse implication follows by expanding $a_i=(1+2b_i)/3$. The empty product gives normalization one.

At mask weight $w$, the moment for a fixed set of $j$ distinct sites is the normalized binary Krawtchouk polynomial

```math
H_j(w)=\frac{1}{\binom mj}
\sum_{u=0}^j(-1)^u\binom wu\binom{m-w}{j-u}.
```

A binomial coefficient is zero when its lower index is out of range. Equivalently, writing $`(x)_{\underline\ell}=x(x-1)\cdots(x-\ell+1)`$ for the falling factorial, including $`(x)_{\underline 0}=1`$,

```math
H_j(w)=\sum_{\ell=0}^j
  \binom j\ell(-2)^\ell
  \frac{(w)_{\underline\ell}}{(m)_{\underline\ell}}.
```

This second identity follows by expanding the product of $j$ signs as a product of $1-2$ times the nonidentity indicator. It shows that $H_j$ is a polynomial of degree exactly $j$ for $0\le j\le m$.

We have thus proved the exact finite-dimensional reduction

```math
\boxed{
\Gamma_{m,k}(\alpha)=
\min_{q_0,\ldots,q_m\in\mathbb R}
\left\{\sum_{w=0}^m|q_w|:
\sum_{w=0}^m q_wH_j(w)=r^j,\quad 0\le j\le k
\right\}.}
```

In particular, this is not a restriction of the lower bound to predetermined Pauli correction channels: the reduction applies to any CPTP branch ensemble at the supplied correction location.
