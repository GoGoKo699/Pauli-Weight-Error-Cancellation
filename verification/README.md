# Finite verification

These checks corroborate the analytical results in the scientific account; they
do not replace the proof of optimality over arbitrary completely positive
trace-preserving correction branches or establish experimental performance.

Run from the repository root with Python 3:

```bash
python3 verification/verify_exact.py
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_channels.py
```

No external data or quantum hardware is required.

## Checks and scope

- `verify_exact.py` uses only Python's standard library. For every
  `1 ≤ k ≤ m ≤ 10` and three rational correction parameters, it exhaustively
  searches for alternating interpolation nodes on the integer mask-weight grid.
  It constructs rational signed weights and independently checks every moment,
  the signs, a bounded dual polynomial, and exact equality of the primal norm
  and dual objective. It also checks the degree-one and degree-two (even/odd)
  expressions, the full-degree inverse, and the continuous Chebyshev bound.
  These are 165 finite exact rational tests.
- `verify_channels.py` checks the physical action of uniform Pauli corrections
  on **every** Pauli label of admissible weight for small registers. Its separate
  linear program ranges over all signed Pauli conjugation coefficients, with
  neither exchangeability nor the Krawtchouk moment representation built into
  the optimizer. The linear constraints are Pauli commutation signs.
  It compares the floating-point linear-program optimum with the exact
  rational norm for `1 ≤ k ≤ m ≤ 4` and two rational correction parameters.
- The same script validates the heterogeneous-rate interpolation construction
  for degrees one through three and four finite rate profiles, including ideal
  sites, and independently checks the upper bound against the unrestricted
  Pauli-coefficient linear program. It does not assert general heterogeneous
  optimality.
- A direct three-qubit density-matrix calculation checks the spacetime
  extension. Two depolarizing positions precede a non-Clifford Pauli rotation;
  one follows it. The test observable has two backward Pauli paths, each using
  only two of the three noise positions, and its corrected expectation agrees
  with the ideal value. A separate observable using all three positions is
  generally not restored by this degree-two construction.

The moment and physical Pauli-action tests are rational equalities. The
linear-program and density-matrix tests use floating-point tolerances and are
finite illustrations, not certificates about all channels or all circuit
instances. All correction branches are included with their signed weights;
no negative coefficient is interpreted as a physical probability.

## Sister verification route

The independent tests above concern the low-Pauli-weight depolarizing model. The [fixed-sector phase bridge](../science/fixed-sector-phase-bridge.md) explains a different optimization; its [authoritative proof](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/blob/55cdbfe7cc1a47cb91be679bb275e295f488849c/science/05-local-phase-optimum.md) and [verification route](https://github.com/GoGoKo699/Particle-Number-Error-Cancellation/tree/55cdbfe7cc1a47cb91be679bb275e295f488849c/verification) are maintained by Particle-Number Error Cancellation. They include exact rational and symbolic checks of the two-excitation phase construction and comparator costs. Numerical or symbolic finite checks alone do not prove boundedness on the continuous phase torus: the sister result's analytic stationary-case argument supplies the global dual certificate.
