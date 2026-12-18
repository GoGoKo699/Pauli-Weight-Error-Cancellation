# Optimal common correction ensemble

[Repository home](../README.md)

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

For any promised downstream measurement with outcomes $Y\in[-1,1]$, let $\Gamma=\sum_a|c_a|$. Sample branch $a$ with probability $|c_a|/\Gamma$ and report $Z=\Gamma\,\mathrm{sgn}(c_a)Y$. Exactness implies $\mathbb E[Z]=\mathrm{Tr}(\rho O)$, where $O$ is the effective downstream observable. Since $|Z|\le\Gamma$, averaging $N$ independent trials suffices for additive error $\varepsilon$ and failure probability at most $\delta$ when

```math
N\ge \frac{2\Gamma^2}{\varepsilon^2}
           \log\frac{2}{\delta}.
```

For binary outcomes $Y\in\{-1,1\}$, this sampler has second moment $\Gamma^2$. For a fixed decomposition, sampling with probabilities $s_a>0$ and using weights $c_a/s_a$ instead gives second moment $\sum_a c_a^2/s_a\ge\Gamma^2$ by Cauchy--Schwarz. Our lower bound is therefore on the common signed-CPTP normalization, and on the corresponding scalar-weighted sampling cost. It is not a lower bound on all conceivable error-mitigation or observable-specific estimation schemes.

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

For a randomly chosen mask in this class, define $b_i=1$ if its factor at site $i$ is $I$, and $b_i=-1$ otherwise. Conditional on the support, the nonidentity factors are independently uniform in $\{X,Y,Z\}$. The conditional average conjugation sign of a fixed nonidentity target Pauli at site $i$ is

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

A binomial coefficient is zero when its lower index is out of range. Equivalently, writing $(x)_{\underline\ell}=x(x-1)\cdots(x-\ell+1)$ for the falling factorial, including $(x)_{\underline 0}=1$,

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

## 3. Exact finite-size solution by alternation

For a polynomial $f$ of degree at most $k$, introduce the linear functional

```math
\begin{aligned}
p&=\frac{1-r}{2},\\
L_{m,r}(f)
&=\sum_{w=0}^m\binom mw p^w(1-p)^{m-w}f(w).
\end{aligned}
```

For $r>1$, the parameter $p$ is negative. This is a signed binomial sum, not a physically sampled binomial distribution. The formula is a convenient way of describing the target moment functional: it obeys

```math
L_{m,r}\big((w)_{\underline j}\big)
=(m)_{\underline j}p^j,
\qquad
L_{m,r}(H_j)=r^j.
```

The first identity follows from the binomial theorem after pulling out $j$ factors; the second follows from the falling-factorial expression for $H_j$. Because $H_0,\ldots,H_k$ form a basis for degree-at-most-$k$ polynomials, a feasible signed mass vector $q$ represents $L_{m,r}$ on this entire polynomial space.

Let $C_{m,k}$ denote a degree-$k$ monic minimax polynomial on the grid $\{0,1,\ldots,m\}$ after scaling to have grid supremum norm one and choosing its sign so that its first alternating extremum is positive. Equivalently, choose a real degree-$k$ polynomial with maximum absolute value at most one on that grid that maximizes the magnitude of its leading coefficient, with the stated orientation. This is a discrete **minimax** polynomial, not the discrete orthogonal polynomial sometimes also called a Chebyshev polynomial.

For $k\ge 1$, it admits $k+1$ alternating extremal grid nodes

```math
0\le d_0<d_1<\cdots<d_k\le m,
\qquad C_{m,k}(d_i)=(-1)^i.
```

To see the alternation, start with a monic minimax polynomial. A minimizer exists since the grid has at least $k+1$ distinct points and bounds on its values bound its coefficients. If the extremal grid values had fewer than $k+1$ alternating sign runs, one could place a root between successive runs and form a polynomial of degree at most $k-1$ having the same signs as the extremal values. Subtracting a sufficiently small positive multiple would strictly reduce the maximum absolute value, without changing the leading coefficient. The finitely many nonextremal grid values have a positive gap to the previous maximum, so they do not obstruct the perturbation. This contradicts minimax optimality.

**Theorem (exact common-ensemble normalization).** For all $m\ge 1$, $1\le k\le m$ and $0\lt \alpha\lt 1$,

```math
\boxed{\Gamma_{m,k}(\alpha)=L_{m,r}(C_{m,k}).}
```

Moreover, the optimum is attained by an ensemble supported on the $k+1$ alternating mask weights $d_0,\ldots,d_k$. The nodes depend only on $m,k$, not on the nonzero noise parameter $\alpha$.

**Proof: dual bound.** For every feasible $q$ and every polynomial $f$ of degree at most $k$ satisfying $|f(w)|\le 1$ on the grid,

```math
L_{m,r}(f)=\sum_{w=0}^m q_wf(w)\le \sum_{w=0}^m|q_w|.
```

Taking $f=C_{m,k}$ gives the required lower bound.

**Proof: alternating signed interpolation weights.** Let

```math
\ell_i(w)=\prod_{h\ne i}\frac{w-d_h}{d_i-d_h},
\qquad
q_{d_i}=L_{m,r}(\ell_i),
```

with zero mass on all other grid weights. Lagrange interpolation of every $f$ of degree at most $k$ gives $\sum_i q_{d_i}f(d_i)=L_{m,r}(f)$, so this ensemble satisfies every target moment.

It remains to show that these masses have the correct alternating signs. In fact, for any $k+1$ distinct nonnegative integer interpolation nodes, $L_{m,r}(\ell_i)$ has sign $(-1)^i$. To prove this, consider the numerator $F_i(w)=\prod_{h\ne i}(w-d_h)$. Expand it in falling factorials:

```math
F_i(w)=\sum_{j=0}^k u_j(w)_{\underline j}.
```

Its coefficients satisfy $(-1)^{k-j}u_j\ge 0$, with top coefficient $u_k=1$. Start from the constant polynomial one and multiply by the $k$ factors in order of increasing roots. At an intermediate step of degree $d$, the next root $b$ is a nonnegative integer at least $d$, since all previous roots were distinct smaller integers. Using

```math
w(w)_{\underline j}=(w)_{\underline{j+1}}
                     +j(w)_{\underline j},
```

the new coefficient of order $j$ is the previous order-$j-1$ coefficient plus $(j-b)$ times the previous order-$j$ coefficient. The two contributions have the same required new weak sign for $j\le d$; the leading coefficient remains one. Induction establishes the alternating coefficient property.

Since $p\lt 0$, each term $u_j(m)_{\underline j}p^j$ has weak sign $(-1)^k$ and the leading term is nonzero. Thus $L_{m,r}(F_i)$ has strict sign $(-1)^k$. The denominator $\prod_{h\ne i}(d_i-d_h)$ has sign $(-1)^{k-i}$. Dividing proves the stated strict sign $(-1)^i$.

**Proof: attainment.** The interpolation nodes are alternating extrema of $C_{m,k}$, so

```math
\sum_{i=0}^k|q_{d_i}|
=\sum_{i=0}^k q_{d_i} C_{m,k}(d_i)
=L_{m,r}(C_{m,k}).
```

This achieves the dual lower bound. Together with the CPTP-to-Pauli reduction, it proves the theorem.

### Constructing a trial

1. Solve the minimax problem on the integer grid (a finite linear program minimizing the maximum absolute grid value over the lower coefficients of a monic polynomial of degree $k$).
2. Select $k+1$ alternating extremal nodes, calculate their signed Lagrange masses, and set $\Gamma=\sum_i|q_{d_i}|$.
3. Draw node $d_i$ with probability $|q_{d_i}|/\Gamma$.
4. Choose a uniformly random subset of $d_i$ of the $m$ qubits and independently choose one of $X,Y,Z$ with equal probability for each selected qubit.
5. Apply these Pauli gates in parallel, hand off the state, and attach the scalar $\Gamma\,\mathrm{sgn}(q_{d_i})$ to the trial.

The correction uses no coherent ancillas, at most $m$ single-qubit Pauli gates in one parallel layer and a classical sample of a subset and its Pauli labels. The finite minimax linear program has $O(k)$ polynomial coefficients and $O(m)$ grid inequalities; computing the weights is a finite classical preprocessing task. The sampler needs $O(m)$ elementary random choices/work to construct a mask after the node draw, apart from the precision needed for its probabilities. This guarantee presumes ideal Pauli controls and the supplied value of $\alpha$; finite-precision probabilities or calibration error may introduce bias and are not included in the exact theorem. A model of noisy corrections or drift would require additional analysis.

## 4. Dimension-independent bound and sharp limit

Let $T_k$ be the ordinary Chebyshev polynomial of the first kind, with $T_k(\cos\theta)=\cos(k\theta)$. The exact discrete result has the useful dimension-free consequence

```math
r^k\le \Gamma_{m,k}(\alpha)
\le \min\{T_k(r),\,r^m\}.
```

The lower bound follows from the moment of order $k$, since $|H_k(w)|\le 1$. The upper bound $r^m$ is the ordinary full inverse (see below). For the Chebyshev upper bound, one need not solve any discrete minimax problem:

* Set $x_i=\cos(i\pi/k)$ for $i=0,\ldots,k$, and let $h_i$ be the Lagrange polynomial on these real nodes.
* For node $x_i$, use a product correction channel where each site independently has a nonidentity Pauli with probability $(1-x_i)/2$, uniformly chosen from $X,Y,Z$ when nonidentity. This realizes a sign mean $\mathbb E[b_j]=x_i$ at every site.
* Take signed masses $h_i(r)$ on those product channels. For every $j\le k$, $\sum_i h_i(r)x_i^j=r^j$ by interpolation.

These are valid CPTP branches even for negative sign means $x_i$: the underlying one-qubit Pauli eigenvalue is $(1+2x_i)/3$, which ranges from $-1/3$ to $1$. This uses actual randomized Pauli operations, not an extrapolated physical channel at invalid noise strength.

Because $r>1$ exceeds all the interpolation nodes, $h_i(r)$ has sign $(-1)^i$ when the nodes are in the decreasing order displayed. Also $T_k(x_i)=(-1)^i$. Therefore the sum of the absolute interpolation masses is exactly

```math
\sum_{i=0}^k |h_i(r)|
=\sum_{i=0}^k h_i(r)T_k(x_i)=T_k(r).
```

The normalization can be smaller on a finite mask-weight grid, as the exact discrete theorem shows.

**Sharp large-$m$ limit.** Fix $k$ and $0\lt \alpha\lt 1$. Then

```math
\lim_{m\to\infty}\Gamma_{m,k}(\alpha)=T_k(r).
```

For the lower bound, use the permitted dual test polynomial

```math
f_m(w)=T_k(1-2w/m).
```

It is bounded in absolute value by one on the grid. Write $x=1-2w/m=m^{-1}\sum_i b_i$. Under the signed product binomial functional, an ordered tuple of $j$ distinct indices in $x^j$ contributes $r^j$. Tuples with repeated indices reduce to a product over sites of odd multiplicity because each $b_i^2=1$; their moment is $r^s$ with $0\le s\le j$. The fraction with any repeated index is at most $j(j-1)/(2m)$. Hence

```math
\left|L_{m,r}(x^j)-r^j\right|
\le (r^j-1)\frac{j(j-1)}{2m}.
```

Expanding $T_k$ into monomials, this implies

```math
L_{m,r}(f_m)=T_k(r)+O_{k,r}(m^{-1}).
```

The dual lower bound and the preceding upper bound prove the limit. In particular, the convergence statement is for fixed $k,r$; it does not claim an error estimate uniform in growing $k$ or $r$.

The dimension-free expression grows like $(r+\sqrt{r^2-1})^k$ up to a factor of two: precisely,

```math
T_k(r)=\tfrac12\left[
  (r+\sqrt{r^2-1})^k+(r-\sqrt{r^2-1})^k
\right].
```

The exponential parameter is the allowed observable degree rather than the number of qubits. For fixed $k$ and fixed nonzero noise, the optimal normalization remains bounded as $m$ grows, even though the full inverse normalization grows exponentially in $m$.

## 5. Edge cases and exact examples

* $k=0$: only the identity is required. The identity correction has normalization one, and every trace-preserving signed decomposition has normalization at least one. Thus $\Gamma_{m,0}=1$.
* $\alpha=1$: there is no physical noise, so $\Gamma_{m,k}(1)=1$. The noisy-case strict sign proof is not needed.
* $k=1$: use only mask weights $0$ and $m$ with masses $(1+r)/2$ and $(1-r)/2$. These satisfy the required first moment, and the lower bound $r$ is attained exactly.
* $k=m$: all Pauli strings must be restored. The inverse is uniquely fixed on a full operator basis. In the reduced problem the moment basis fills all functions on the grid, so $q$ must equal the signed binomial masses in $L_{m,r}$. Their total variation is

```math
\Gamma_{m,m}(\alpha)=(1-2p)^m=r^m.
```

This also equals ordinary tensor-product inverse PEC: the one-qubit inverse Pauli coefficients are $(1+3t)/4$ for the identity and $(1-t)/4$ for each of $X,Y,Z$, giving normalization $(3t-1)/2=r$.

For $k=2$ an explicit finite-size formula is available:

```math
\boxed{
\Gamma_{m,2}(\alpha)=
\begin{cases}
1+\dfrac{2(m-1)}{m}(r^2-1),&m\text{ even},\\[4pt]
1+\dfrac{2m}{m+1}(r^2-1),&m\text{ odd},
\end{cases}
\qquad m\ge 2.}
```

To verify it directly, put $x=1-2w/m$, so $L_{m,r}(x)=r$ and

```math
M_2=L_{m,r}(x^2)=\frac{1+(m-1)r^2}{m}.
```

For even $m$, feasible $x$ values include zero. The polynomial $2x^2-1$ has values $+1,-1,+1$ at the two endpoints and the central node, and is bounded in absolute value by one on the grid. Put total positive mass $A=M_2$ on the endpoints, with difference of endpoint masses $r$, and total negative mass $-(A-1)$ at the center. The endpoint masses are nonnegative because $A\ge r$. This construction realizes the moments and attains the dual bound $2M_2-1$.

For odd $m$, the minimum absolute grid value is $s=1/m$. The bounded polynomial is $2(x^2-s^2)/(1-s^2)-1$. Put total positive mass $A=(M_2-s^2)/(1-s^2)=(1+mr^2)/(m+1)$ at the endpoints, again with mass difference $r$. Put total negative mass $-(A-1)$ equally on the two central nodes $x=\pm s$. Since $A\ge r$, the endpoint masses are nonnegative and the dual value $2A-1$ is attained. These two cases give the claimed formula and recover $T_2(r)=2r^2-1$ as $m$ tends to infinity.

For example, take $\alpha=3/4$ (hence $r=3/2$). For $m=4$ and $k=2$, the mask-weight masses are $55/32$ at weight zero, $-15/16$ at weight two, and $7/32$ at weight four. Their normalization is $23/8$, compared with $81/16$ for the full inverse. Other exact rational examples are:

| Qubits $m$ | Degree $k$ | Optimal normalization | Full inverse normalization |
|---:|---:|---:|---:|
| 4 | 2 | $23/8$ | $81/16$ |
| 5 | 2 | $37/12$ | $243/32$ |
| 6 | 3 | $99/16$ | $729/64$ |
| 10 | 3 | $57/8$ | $59049/1024$ |
| 10 | 4 | $1803/128$ | $59049/1024$ |

These are illustrative exact model calculations, not experimental results.

## 6. What the theorem does and does not establish

The correction is common to all promised low-weight observables: a downstream operation may choose its measurement after the correction has been sampled, so a single supplied state-and-weight ensemble is reusable as an interface. This differs from attenuating and then rescaling the expectation of a known Pauli string. Known-observable classical rescaling, different measurements, or postprocessing allowed to depend on downstream details can be cheaper for other tasks; they are not competitors within the stated single-scalar handoff.

The optimum concerns a single given independent depolarizing layer, ideal correction operations, exact known $\alpha$, and unbiased scalar-weighted estimation of all promised readouts. It neither claims physical state purification nor implies that arbitrary noisy quantum dynamics have bounded Pauli weight. Full recovery of all measurement statistics still has the exponential cost $r^m$. No quantum computational advantage or experimental hardware improvement is claimed by this mathematical normalization result.
