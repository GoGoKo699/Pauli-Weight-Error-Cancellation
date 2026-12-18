# Scientific account

[Repository home](../README.md)

The question is the exact price of an observable-independent signed correction when full channel inversion is unnecessary. The single-layer homogeneous theorem is optimal over arbitrary CPTP correction branches; the extensions have their separately stated scope.

## Reading sequence

1. **[Model and operational meaning](model.md).** Fix the noise cut, the complete low-Pauli-weight span, the common signed-channel contract, the randomized estimator, and the distinction from measuring a known Pauli. A partial-SWAP mixed-weight readout illustrates the interface.
2. **[Optimal common correction ensemble](optimal-ensemble.md).** The proof twirls arbitrary CPTP branches without increasing signed cost, reduces the resulting ensemble to a finite weight distribution, and identifies its constraints with a signed binomial moment functional. A discrete minimax polynomial and alternating interpolation weights certify equal attainable and dual norms. Exact edge cases, degree two, the dimension-independent bound, and the sharp fixed-degree limit follow.
3. **[Unequal noise strengths and bounded-degree spacetime paths](heterogeneous-paths.md).** A thinning construction handles unequal retention rates. The path-moment identity yields common history correction for circuits in which each relevant backward Pauli path encounters a bounded number of active noise positions.
4. **[Relation to prior work](related-work.md).** Distinguish the restricted inverse completion from full-channel PEC, light-cone-specific mitigation, classical noise inversion, noise learning, and polynomial extrapolation.

The [verification suite](../verification/README.md) checks finite rational instances, independently compares signed Pauli coefficient optima, and validates the physical and spacetime constructions. It is complementary to, not a replacement for, the exact proof.

For source citations and BibTeX, see the [bibliography](../references/README.md). For a foundation-first route, start with the [educational anchor and milestone map](../learning/README.md).
