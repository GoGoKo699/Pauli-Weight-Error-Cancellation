# Edge cases, examples and scope

[Repository home](../README.md) · [Scientific account](README.md)

**Proof reading sequence:** [Model and reduction](optimal-ensemble.md#1-the-operational-problem) · [Finite optimum and sampler](finite-optimum.md#3-exact-finite-size-solution-by-alternation) · [Chebyshev bound and limit](sharp-limit.md#4-dimension-independent-bound-and-sharp-limit) · **Exact examples and scope**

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
