# Scientific account

[Repository home](../README.md)

The question is the exact price of an observable-independent signed correction when full channel inversion is unnecessary. The single-layer homogeneous theorem is optimal over arbitrary CPTP correction branches; the extensions have their separately stated scope.

## Which pairs must the receiver recover?

For one-site observables and selected pairs, a maximum-cut bound gives the exact cancellation norm on every edge-transitive graph and characterizes when the bipartite cost is possible.

[Read the argument](graph-readout.md) · [Check the example](../verification/check_graph_readout.py)

## Reading sequence

1. **[Model and operational meaning](model.md).** Fix the noise cut, the complete low-Pauli-weight span, the common signed-channel contract, the randomized estimator, and the distinction from measuring a known Pauli. A partial-SWAP mixed-weight readout illustrates the interface.
2. **Optimal common correction ensemble.** Read the four proof pages in order:
   - [Model and symmetry reduction](optimal-ensemble.md). Twirl arbitrary CPTP branches without increasing signed cost and derive the weight-distribution constraints.
   - [Exact finite optimum and sampler](finite-optimum.md). Identify the signed binomial moment functional. Discrete minimax polynomials and alternating interpolation weights certify the matching attainable and dual norms.
   - [Dimension-independent bound and sharp limit](sharp-limit.md). Establish the Chebyshev bound and the fixed-degree asymptotic result.
   - [Edge cases, exact examples and scope](exact-examples.md). Check full inverse PEC, degree two and numerical examples, and delimit the theorem.
3. **[Unequal noise strengths and bounded-degree spacetime paths](heterogeneous-paths.md).** A thinning construction handles unequal retention rates. The path-moment identity yields common history correction for circuits in which each relevant backward Pauli path encounters a bounded number of active noise positions.
4. **[Sister bridge: exact continuous-phase correction](fixed-sector-phase-bridge.md).** Transfer the common signed-moment and contact-witness method to five-site two-excitation dephasing, and compare arbitrary sector CPTP, local complex-phase and real-mask costs. The original depolarization result is not altered.
5. **[Relation to prior work](related-work.md).** Distinguish the restricted inverse completion from full-channel PEC, light-cone-specific mitigation, classical noise inversion, noise learning, and polynomial extrapolation.

The [verification suite](../verification/README.md) checks finite rational instances, independently compares signed Pauli coefficient optima, and validates the physical and spacetime constructions. It is complementary to, not a replacement for, the exact proof.

For source citations and BibTeX, see the [bibliography](../references/README.md). For a foundation-first route, start with the [educational anchor and milestone map](../learning/README.md).
