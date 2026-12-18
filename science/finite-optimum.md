# Exact finite optimum

[Repository home](../README.md) · [Scientific account](README.md)

**Proof reading sequence:** [Model and reduction](optimal-ensemble.md#1-the-operational-problem) · **Finite optimum and sampler** · [Chebyshev bound and limit](sharp-limit.md#4-dimension-independent-bound-and-sharp-limit) · [Exact examples and scope](exact-examples.md#5-edge-cases-and-exact-examples)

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

The first identity follows from the binomial theorem after pulling out $j$ factors; the second follows from the falling-factorial expression for $H_j$. Because $H_0,\ldots,H_k$ form a basis for polynomials of degree at most $k$, a feasible signed mass vector $q$ represents $L_{m,r}$ on this entire polynomial space.

Let $C_{m,k}$ denote a monic minimax polynomial of degree $k$ on the grid $`\{0,1,\ldots,m\}`$ after scaling to have grid supremum norm one and choosing its sign so that its first alternating extremum is positive. Equivalently, choose a real polynomial of degree $k$ with maximum absolute value at most one on that grid that maximizes the magnitude of its leading coefficient, with the stated orientation. This is a discrete **minimax** polynomial, not the discrete orthogonal polynomial sometimes also called a Chebyshev polynomial.

For $k\ge 1$, it admits $k+1$ alternating extremal grid nodes

```math
0\le d_0\lt d_1\lt\cdots\lt d_k\le m,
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

the new coefficient of order $j$ is the previous coefficient of order $j-1$ plus $(j-b)$ times the previous coefficient of order $j$. The two contributions have the same required new weak sign for $j\le d$; the leading coefficient remains one. Induction establishes the alternating coefficient property.

Since $`p\lt 0`$, each term $`u_j(m)_{\underline j}p^j`$ has weak sign $`(-1)^k`$ and the leading term is nonzero. Thus $`L_{m,r}(F_i)`$ has strict sign $`(-1)^k`$. The denominator $`\prod_{h\ne i}(d_i-d_h)`$ has sign $`(-1)^{k-i}`$. Dividing proves the stated strict sign $`(-1)^i`$.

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
5. Apply these Pauli gates in parallel, hand off the state, and attach the scalar $`\Gamma\,\mathrm{sgn}(q_{d_i})`$ to the trial.

The correction uses no coherent ancillas, at most $m$ single-qubit Pauli gates in one parallel layer and a classical sample of a subset and its Pauli labels. The finite minimax linear program has $O(k)$ polynomial coefficients and $O(m)$ grid inequalities; computing the weights is a finite classical preprocessing task. The sampler needs $O(m)$ elementary random choices/work to construct a mask after the node draw, apart from the precision needed for its probabilities. This guarantee presumes ideal Pauli controls and the supplied value of $\alpha$; finite-precision probabilities or calibration error may introduce bias and are not included in the exact theorem. A model of noisy corrections or drift would require additional analysis.
