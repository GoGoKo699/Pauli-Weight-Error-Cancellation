# Which pairs must the receiver recover?

Use the [signed Pauli model](optimal-ensemble.md) with identical single-site depolarizing retention α in (0,1]. Require the identity, all one-site Pauli observables and every two-site Pauli observable on an edge of a given finite simple graph with at least one edge. Put r = (3/α − 1)/2. Let f be the largest fraction of edges crossed by a cut. The minimum signed weight norm satisfies

```math
L\ge 1+(r^2-1)/f.
```

Equality holds whenever a random maximum cut can be chosen so that each edge is crossed with probability f. This includes edge-transitive graphs by averaging any maximum cut over automorphisms. It also includes every bipartite graph. For positive noise the value r² is therefore possible exactly for bipartite graphs. For an odd cycle of length m, substitute f = (m−1)/m. This gives a strict penalty for the closing edge even though each individual request concerns only a pair.

### From Pauli choices to cuts

Average the sampler over independent local Clifford conjugations. The request set is invariant and the norm cannot increase. A mask b has sign +1 on identity sites and −1 on sites where a uniformly random nonidentity Pauli is applied independently. The mean conjugation sign for any specified Pauli is (1+2b)/3. Signed mass is one by the identity request. Matching the attenuated single and pair responses now requires signed first moments r and signed edge products r², by expanding the two factors. Conversely these constraints suffice.

The cut fraction of a mask averages (1−bᵢbⱼ)/2 over edges. Its signed mean is (1−r²)/2. Every mask contributes a fraction between zero and f. Thus negative mass must be at least N = (r²−1)/(2f), giving the bound since norm is one plus twice the negative mass.

### A sampler that meets the bound

Give mass −N to the balanced distribution of maximum cuts described above, reversing all signs with probability one half. Place positive masses (1+N+r)/2 and (1+N−r)/2 on the two constant masks, respectively. Both are nonnegative since f ≤ 1 and r ≥ 1. Each first moment is r. Each edge product equals 1+N−N(1−2f) = r². Expand the masks into Pauli choices as above and sample with probability proportional to absolute weight, multiplying the outcome by the sign and L. No vertex permutation has to be implemented. For graphs lacking such a distribution the bound alone does not determine the norm.

[Run the finite check](../verification/check_graph_readout.py) · [Project home](../README.md)
