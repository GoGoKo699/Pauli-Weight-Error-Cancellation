# Dimension-independent bound and sharp limit

[Repository home](../README.md) · [Scientific account](README.md)

**Proof reading sequence:** [Model and reduction](optimal-ensemble.md#1-the-operational-problem) · [Finite optimum and sampler](finite-optimum.md#3-exact-finite-size-solution-by-alternation) · **Chebyshev bound and limit** · [Exact examples and scope](exact-examples.md#5-edge-cases-and-exact-examples)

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

**Sharp limit as** $m$ **grows.** Fix $k$ and $0\lt \alpha\lt 1$. Then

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
