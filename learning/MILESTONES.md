# Project understanding map: 30 milestones

The first 12 milestones build the physical setting and optimization framework: why a signed expectation-value inverse is not a physical inverse, and what common correction must accomplish. The next 18 follow the new argument from symmetry to exact finite optimality, then connect its asymptotic meaning and extension boundaries, with a final comparison against the fixed-sector continuous phase result. This allocation gives the proof's mathematical structure room without reproducing the textbook's table of contents.

**Source key:** W1, W2, W3 and W4 are Chapters 1, 2, 3 and 4 of Watrous's *The Theory of Quantum Information* (2018); [exact sections, links and notation bridge](ANCHOR_BRIDGE.md). The canonical project sources are the [model](../science/model.md), [optimal-ensemble proof](../science/optimal-ensemble.md), [extensions](../science/heterogeneous-paths.md), [related work](../science/related-work.md), and [reproduction notes](../verification/README.md). Each milestone is a common understanding target, not a personal assessment.

## Phase I — Background and preliminaries

### M01. State of the affected register
- **Central question:** What describes an arbitrary multi-qubit preparation?
- **Understanding target:** Distinguish a density operator from a state vector and recognize that the model includes mixed and entangled states.
- **Dependencies and story role:** None; establishes the input freedom the theorem must tolerate.
- **Conceptual connection:** A claim valid on all density operators cannot quietly assume independent prepared qubits.
- **Sources:** W2 Section 2.1.2; [model](../science/model.md).

### M02. Readout as a bounded observable
- **Central question:** What quantity is the experiment actually estimating?
- **Understanding target:** Interpret a bounded readout expectation as the trace pairing of an effective observable and the state, including an ideal readout circuit followed by a measurement; locate the weight promise at the pre-correction noise cut.
- **Dependencies and story role:** M01; defines the output rather than assuming state reconstruction.
- **Conceptual connection:** The mean is linear in state and observable, enabling signed postprocessing.
- **Sources:** W2 Sections 2.3.1–2.3.2; [model](../science/model.md).

### M03. Tensor-product Pauli basis and weight
- **Central question:** How do observable components differ in their spatial support?
- **Understanding target:** Explain the tensor-product Pauli basis; distinguish Pauli weight from register size and the number of terms in an observable.
- **Dependencies and story role:** M01–M02; specifies the protected operator space.
- **Conceptual connection:** A large-register bounded readout can involve components of several different weights.
- **Sources:** W1 Sections 1.1.2–1.1.3; W4 Section 4.1.2; [model](../science/model.md).

### M04. Depolarization at one site
- **Central question:** What does a local depolarizing survival parameter mean?
- **Understanding target:** Distinguish identity and replacement components and understand why the parameter represents the surviving traceless-Pauli factor, not the error probability.
- **Dependencies and story role:** M01, M03; establishes elementary noise.
- **Conceptual connection:** Identity stays unchanged, whereas all traceless Pauli axes attenuate equally.
- **Sources:** W2 Sections 2.2.1, 2.2.3; [model](../science/model.md).

### M05. Independent noise on a Pauli string
- **Central question:** Why does the attenuation depend on the Pauli string's weight?
- **Understanding target:** Explain multiplication of local eigenvalues under tensor-product noise even when the input state is entangled.
- **Dependencies and story role:** M03–M04; connects local attenuation to the multi-site task.
- **Conceptual connection:** Inverting low-weight attenuation is an operator-space condition, not a separability assumption.
- **Sources:** W1 Section 1.1.2; W2 Section 2.2; [model](../science/model.md).

### M06. What a correction branch may physically do
- **Central question:** Which maps are allowed on individual shots?
- **Understanding target:** Explain complete positivity, trace preservation, and the role of the Choi and Kraus representations in identifying physical channels.
- **Dependencies and story role:** M01, M04; defines feasible corrections before relaxing the coefficients.
- **Conceptual connection:** Arbitrary CPTP branches are allowed; the later local-Pauli protocol competes against this larger class.
- **Sources:** W2 Sections 2.2.1–2.2.2; [model](../science/model.md).

### M07. Pauli conjugation and sign characters
- **Central question:** Why is conjugation by a Pauli easy to track on Pauli observables?
- **Understanding target:** Explain identity or sign-flipped action according to commutation or anticommutation; understand the sign character of conjugation.
- **Dependencies and story role:** M03, M06; prepares covariance reduction.
- **Conceptual connection:** Pauli conjugations affect observable signs without modifying support.
- **Sources:** W4 Section 4.1.2; [optimal-ensemble proof](../science/optimal-ensemble.md#2-reduce-the-optimization-to-pauli-mask-weights).

### M08. Physical mixtures are not signed inverses
- **Central question:** What changes when channels are combined using ordinary probabilities?
- **Understanding target:** Distinguish convex mixtures of physical channels from linear combinations with negative coefficients.
- **Dependencies and story role:** M06–M07; connects random physical operations to linear-map geometry.
- **Conceptual connection:** A negative coefficient labels classical postprocessing, not a negative circuit probability.
- **Sources:** W4 Section 4.1.1, Definition 4.2; W1 Section 1.2.1; [model](../science/model.md).

### M09. The common signed estimator
- **Central question:** How does a signed ensemble become an implementable estimator?
- **Understanding target:** Explain sampling proportional to coefficient magnitudes, the sign and common normalization, and the second-moment bound for a bounded measurement.
- **Dependencies and story role:** M02, M08; translates linear algebra into a repeated experiment.
- **Conceptual connection:** Correction norm measures a resource of this sampling architecture.
- **Sources:** W1 Section 1.2.2; [model](../science/model.md).

### M10. Common correction versus direct rescaling
- **Central question:** Why is one shared correction stronger than correction of a specified Pauli observable?
- **Understanding target:** Explain when a known single Pauli can be rescaled and when one shared ensemble is needed for an eventual promised readout whose Pauli decomposition is unavailable, such as the mixed-weight partial-SWAP readout in the model.
- **Dependencies and story role:** M02–M05, M09; isolates the actual task from term-specific alternatives.
- **Conceptual connection:** The required action covers an entire observable subspace rather than one number.
- **Sources:** W2 Section 2.3.2; [model](../science/model.md).

### M11. Norm minimization and a certificate
- **Central question:** How can we prove a correction is best within a defined family?
- **Understanding target:** Distinguish a feasible construction from a lower-bound certificate; interpret primal/dual feasibility and matching bounds.
- **Dependencies and story role:** M08–M10; establishes the proof method.
- **Conceptual connection:** A dual witness certifies unavoidable correction cost.
- **Sources:** W1 Sections 1.2.1, 1.2.3; [optimal-ensemble proof](../science/finite-optimum.md#3-exact-finite-size-solution-by-alternation).

### M12. Synthesize the physical problem and assumptions
- **Central question:** Precisely what optimization remains after the physical setting is specified?
- **Understanding target:** State the known homogeneous single-layer independent depolarizing model, full weight-at-most-k promise, allowable state and correction access, independence of the selected readout from the sampled branch, and minimum signed norm objective.
- **Dependencies and story role:** M01–M11; integrates the background phase.
- **Conceptual connection:** Complete problem specification permits later symmetry reductions without losing the worst-case guarantee.
- **Sources:** [Anchor bridge](ANCHOR_BRIDGE.md); [model](../science/model.md).

## Phase II — Narrative and innovation

### M13. Twirl each physical branch
- **Central question:** Can one simplify a general correction while preserving all required constraints?
- **Understanding target:** Explain averaging under Pauli conjugation and why each twirled CPTP branch is a Pauli mixture with genuine probabilities.
- **Dependencies and story role:** M06–M08, M12; first exact reduction of the full channel optimization.
- **Conceptual connection:** Channel covariance and complete positivity retain feasible physical branches.
- **Sources:** W4 Section 4.1.2, Theorem 4.14 and Corollary 4.15; [optimal-ensemble proof](../science/optimal-ensemble.md#2-reduce-the-optimization-to-pauli-mask-weights).

### M14. Average axes and permute sites
- **Central question:** Why can equivalent Pauli axes and qubits be identified here?
- **Understanding target:** Explain local Clifford and permutation averaging and why it preserves the full constraint family without increasing signed norm.
- **Dependencies and story role:** M05, M12–M13; completes the symmetry reduction.
- **Conceptual connection:** The reduction needs the homogeneous symmetry, whose loss is examined in M28.
- **Sources:** [Optimal-ensemble proof](../science/optimal-ensemble.md#2-reduce-the-optimization-to-pauli-mask-weights).

### M15. Binary correction mask
- **Central question:** What choices determine the symmetrized correction?
- **Understanding target:** Derive the two average eigenvalues, $1$ and $-1/3$, for identity or a uniformly random nonidentity local Pauli.
- **Dependencies and story role:** M07, M14; turns a reduced channel into local operations.
- **Conceptual connection:** Mask values parameterize feasible physical operations even when class coefficients are signed.
- **Sources:** [Optimal-ensemble proof](../science/optimal-ensemble.md#2-reduce-the-optimization-to-pauli-mask-weights).

### M16. Correction weight as the remaining variable
- **Central question:** Why does the number of corrected sites describe a symmetrized branch?
- **Understanding target:** Explain uniform fixed-cardinality subset sampling, local axis sampling, and the reduction to signed weights on the integer grid.
- **Dependencies and story role:** M14–M15; reduces exponentially many masks to a one-dimensional grid.
- **Conceptual connection:** The full observable promise survives this compression of optimization variables.
- **Sources:** W1 Section 1.2.2; [optimal-ensemble proof](../science/optimal-ensemble.md#2-reduce-the-optimization-to-pauli-mask-weights).

### M17. Krawtchouk moments of a weight class
- **Central question:** How does a fixed-weight correction act on a given-size active set?
- **Understanding target:** Relate overlap count and signed parity to the normalized Krawtchouk polynomial.
- **Dependencies and story role:** M03, M15–M16; derives polynomial constraints from random masks.
- **Conceptual connection:** Polynomial degree tracks how many sites of an observable are active.
- **Sources:** [Optimal-ensemble proof](../science/optimal-ensemble.md#2-reduce-the-optimization-to-pauli-mask-weights).

### M18. Transform the required moments
- **Central question:** How do the physical mask eigenvalues yield a simpler target?
- **Understanding target:** Understand the affine transformation from local eigenvalues to binary signs and why each subset moment of degree j must match the j-th power of the transformed inverse attenuation parameter.
- **Dependencies and story role:** M05, M15, M17; identifies the extrapolation target outside the physical interval.
- **Conceptual connection:** The transformed constraints are equivalent to the full restoration conditions.
- **Sources:** [Anchor bridge](ANCHOR_BRIDGE.md); [optimal-ensemble proof](../science/optimal-ensemble.md#2-reduce-the-optimization-to-pauli-mask-weights).

### M19. The signed binomial functional
- **Central question:** How can all constraints become one functional on polynomials?
- **Understanding target:** Interpret the signed binomial weights and falling-factorial moments representing required expectations for every polynomial through degree k.
- **Dependencies and story role:** M17–M18; defines the finite target functional.
- **Conceptual connection:** A negative binomial parameter defines a signed algebraic functional, not a physical probability law.
- **Sources:** [Optimal-ensemble proof](../science/finite-optimum.md#3-exact-finite-size-solution-by-alternation).

### M20. A polynomial lower bound on signed norm
- **Central question:** Which polynomial can certify unavoidable correction cost?
- **Understanding target:** Explain why a polynomial through degree k that is bounded by one in absolute value on the correction-weight grid gives a lower bound via the target functional.
- **Dependencies and story role:** M11, M19; introduces the dual in the reduced space.
- **Conceptual connection:** The earlier reduction extends the bound to the original physical optimization; the sister problem illustrates why the same moment witness mechanism needs a global bound when the admissible domain is continuous.
- **Sources:** W1 Section 1.2.3; [optimal-ensemble proof](../science/finite-optimum.md#3-exact-finite-size-solution-by-alternation); optional [continuous-domain comparison](../science/fixed-sector-phase-bridge.md#2-from-a-finite-grid-to-two-continuous-moments).

### M21. Discrete minimax polynomials and alternating extrema
- **Central question:** Where should one look for a sharp bounded polynomial witness?
- **Understanding target:** Describe the monic minimax problem, sup-norm scaling and k+1 alternately signed extremal grid nodes.
- **Dependencies and story role:** M19–M20; identifies a witness and support.
- **Conceptual connection:** Alternation supplies the contact points for constructing a matching ensemble.
- **Sources:** [Optimal-ensemble proof](../science/finite-optimum.md#3-exact-finite-size-solution-by-alternation).

### M22. Cardinal interpolation creates class coefficients
- **Central question:** How do alternating nodes determine a feasible correction?
- **Understanding target:** Explain cardinal interpolation at those nodes and why applying the target functional gives coefficients reproducing every degree-through-k constraint.
- **Dependencies and story role:** M19, M21; constructs the primal solution.
- **Conceptual connection:** Only k+1 nodes are needed to match the whole polynomial moment family.
- **Sources:** [Optimal-ensemble proof](../science/finite-optimum.md#3-exact-finite-size-solution-by-alternation).

### M23. The sign alignment lemma
- **Central question:** Why do interpolation coefficients match the witness's signs?
- **Understanding target:** Follow the integer-root/falling-factorial sign argument, account for the negative binomial parameter, and connect the denominator sign to node orientation.
- **Dependencies and story role:** M19, M21–M22; supplies the decisive sign proof.
- **Conceptual connection:** Feasibility alone is not optimality; sign alignment is the additional equality condition.
- **Sources:** [Optimal-ensemble proof](../science/finite-optimum.md#3-exact-finite-size-solution-by-alternation).

### M24. Match construction and lower bound
- **Central question:** Why does the common correction attain the optimum?
- **Understanding target:** Explain why the sum of absolute coefficients equals the target functional on the extremal polynomial, ruling out any smaller norm.
- **Dependencies and story role:** M13–M14, M20–M23; combines the physical reduction and polynomial proof.
- **Conceptual connection:** The main finite theorem is an exact resource statement for the original channel model.
- **Sources:** [Optimal-ensemble proof](../science/finite-optimum.md#3-exact-finite-size-solution-by-alternation).

### M25. Realize the optimal ensemble on shots
- **Central question:** What do the hardware and classical controller do?
- **Understanding target:** Describe selecting a correction weight, uniform subset and axes, local control application, promised readout, and signed outcome rescaling; distinguish local controls from additional coherent workspace.
- **Dependencies and story role:** M09–M10, M15–M16, M22–M24; turns the theorem into a protocol.
- **Conceptual connection:** The same correction and scalar serve a bounded readout with different-weight components, while device and calibration costs remain separate.
- **Sources:** [Model](../science/model.md); [optimal-ensemble proof](../science/finite-optimum.md#constructing-a-trial).

### M26. Small weights and unrestricted inversion
- **Central question:** What does the theorem give in interpretable finite cases?
- **Understanding target:** Interpret the weight-one and weight-two formulas (including the parity distinction), no noise, and the full inverse at k=m.
- **Dependencies and story role:** M21–M25; checks finite cases and endpoints.
- **Conceptual connection:** Relaxing the observable restriction to the full space recovers unrestricted inversion.
- **Sources:** [Optimal-ensemble proof](../science/exact-examples.md#5-edge-cases-and-exact-examples); [reproduction notes](../verification/README.md).

### M27. Continuous Chebyshev bound and fixed-weight limit
- **Central question:** What happens as the register grows while maximum promised weight stays fixed?
- **Understanding target:** Explain the continuous Chebyshev interpolation upper bound and matching limiting lower evaluation; distinguish fixed weight and fixed noise from a growing-weight limit.
- **Dependencies and story role:** M18–M24, M26; puts finite optimality into asymptotic context.
- **Conceptual connection:** Register size and observable support play distinct roles in cost without establishing a uniform formula in all regimes.
- **Sources:** [Optimal-ensemble proof](../science/sharp-limit.md#4-dimension-independent-bound-and-sharp-limit).

### M28. Heterogeneous survival parameters
- **Central question:** What survives when local depolarizing factors differ?
- **Understanding target:** Explain the loss of permutation symmetry, heterogeneous mask thinning starting from a homogeneous law at the worst transformed parameter, lower bounds and the exact weight-one case; distinguish a general upper bound from an exact heterogeneous optimum.
- **Dependencies and story role:** M14, M18–M25, M27; tests a realistic change of assumptions.
- **Conceptual connection:** Common correction can persist without symmetric finite optimality.
- **Sources:** [Extensions](../science/heterogeneous-paths.md).

### M29. Spacetime Pauli paths and propagation
- **Central question:** Can the principle work across multiple independent noise locations?
- **Understanding target:** Explain backward Pauli propagation, active noise-location counts, and the bounded-active-path condition; distinguish a constructive full-path-family guarantee from optimization of a restricted family.
- **Dependencies and story role:** M05, M10, M18–M25, M28; extends the mechanism to a specified circuit setting, including the two-noise-visit and branching-module examples.
- **Conceptual connection:** Path weight counts propagation-dependent noise encounters, not simply final observable support or circuit depth.
- **Sources:** [Extensions](../science/heterogeneous-paths.md).

### M30. Synthesize the contribution and its scope
- **Central question:** What is proved, what is implementable, and what remains a different or open problem?
- **Understanding target:** Connect task, symmetry, polynomial reduction, alternation certificate, signed sampling overhead and fixed-weight limit. Distinguish the theorem from measurement-specific estimation, noisy correction hardware, correlated noise, and heterogeneous or strict-path refinements. Compare its discrete dual against the sister affine witness on the continuous phase domain; explain the different restoration promises, why the contact signs certify the optimum in each problem, and why a three-way correction-class separation in a fixed sector does not modify the low-Pauli-weight theorem.
- **Dependencies and story role:** M12–M29; integrates the entire narrative.
- **Conceptual connection:** The contribution is optimal common signed correction for a protected observable subspace, not universal recovery or universal sampling superiority; the signed-moment mechanism also applies to the separate fixed-excitation result without identifying the two spaces.
- **Sources:** [Scientific account](../science/README.md); [model](../science/model.md); [optimal-ensemble proof](../science/optimal-ensemble.md); [extensions](../science/heterogeneous-paths.md); [related work](../science/related-work.md); [sister bridge](../science/fixed-sector-phase-bridge.md); optional W3 Section 3.3 and W4 Section 4.1.3.
