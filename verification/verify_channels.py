#!/usr/bin/env python3
"""Independent physical Pauli feasibility, numerical LP, and matrix checks."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog

from verify_exact import correction, chebyshev, lagrange


def pauli_weight(label):
    return sum(a != 0 for a in label)


def conjugation_sign(correction_label, observable_label):
    """Direct Pauli commutation parity: labels I,X,Y,Z are 0,1,2,3."""
    parity = sum(a != 0 and b != 0 and a != b
                 for a, b in zip(correction_label, observable_label))
    return (-1) ** parity


def pauli_probabilities(q, labels):
    m = len(labels[0])
    return [
        q[pauli_weight(label)] / F(comb(m, pauli_weight(label)) *
                                     3**pauli_weight(label))
        for label in labels
    ]


def inverse_alpha(r):
    return (2*r + 1) / 3


def physical_multiplier(p, rates):
    value = F(1)
    for x, r in zip(p, rates):
        if x != 0:
            value *= inverse_alpha(r)
    return value


def lp_optimum(m, k, rates):
    """No exchangeability or Krawtchouk basis assumed in the optimizer."""
    labels = list(product(range(4), repeat=m))
    obs = [label for label in labels if pauli_weight(label) <= k]
    matrix = np.array(
        [[conjugation_sign(q, p) for q in labels] for p in obs],
        dtype=float,
    )
    target_exact = [physical_multiplier(p, rates) for p in obs]
    target = np.array([float(v) for v in target_exact])
    # Split unrestricted signed variables as c=c_plus-c_minus, both nonnegative.
    opt = linprog(
        np.ones(2 * len(labels)),
        A_eq=np.concatenate([matrix, -matrix], axis=1),
        b_eq=target,
        bounds=(0, None),
        method="highs",
    )
    assert opt.success, opt.message
    values = opt.x[:len(labels)] - opt.x[len(labels):]
    assert np.max(np.abs(matrix @ values - target)) < 1e-7
    assert abs(np.abs(values).sum() - opt.fun) < 1e-7
    return labels, obs, target_exact, opt.fun


def verify_physical_and_lp():
    count = 0
    for m in range(1, 5):
        for k in range(1, m + 1):
            for r in (F(5, 4), F(3, 2)):
                nodes, q, _, _ = correction(m, k, r)
                labels, obs, target, numerical_gamma = lp_optimum(m, k, [r]*m)
                coeff = pauli_probabilities(q, labels)
                # Exact rational channel actions on every actual Pauli label,
                # not just one representative of each weight.
                for p, expected in zip(obs, target):
                    computed = sum(c * conjugation_sign(label, p)
                                   for label, c in zip(labels, coeff))
                    assert computed == expected
                gamma = sum(abs(c) for c in coeff)
                assert abs(float(gamma) - numerical_gamma) < 1e-7
                assert len(nodes) == k + 1
                count += 1
    print(f"Passed {count} full-Pauli LP comparisons and exact physical diagonal-action checks.")


def verify_heterogeneous():
    # Exact extrema of T_1, T_2, T_3 are rational.  Only these three
    # finite degrees are checked here; the paper uses arbitrary k.
    extrema = {
        1: [F(1), F(-1)],
        2: [F(1), F(0), F(-1)],
        3: [F(1), F(1, 2), F(-1, 2), F(-1)],
    }
    count = 0
    cases = [
        [F(1), F(5, 4), F(3, 2)],
        [F(5, 4), F(5, 3), F(3, 2), F(7, 4)],
        [F(1), F(1), F(2), F(2)],
        [F(3, 2)]*3,
    ]
    for rates in cases:
        m = len(rates)
        R = max(rates)
        for k, nodes in extrema.items():
            coeff = [lagrange(nodes, i, R) for i in range(k + 1)]
            assert sum(abs(x) for x in coeff) == chebyshev(k, R)
            labels, obs, target, numerical_gamma = lp_optimum(m, k, rates)
            # At each Chebyshev node x, choose each site's nonidentity
            # probability so that its mask-bit mean is b_i(x).
            means = [
                [1 + (r - 1) * (x - 1) / (R - 1) for r in rates]
                for x in nodes
            ]
            assert all(-1 <= b <= 1 for row in means for b in row)
            for p, expected in zip(obs, target):
                total = F(0)
                for a, row in zip(coeff, means):
                    eigenvalue = F(1)
                    for label, b in zip(p, row):
                        if label != 0:
                            eigenvalue *= (1 + 2*b) / 3
                    total += a * eigenvalue
                assert total == expected
            assert numerical_gamma <= float(chebyshev(k, R)) + 1e-7
            count += 1
    print(f"Passed {count} heterogeneous upper-bound/LP checks.")


PAULI = [
    np.eye(2, dtype=complex),
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.array([[1, 0], [0, -1]], dtype=complex),
]


def tensor_pauli(label):
    mat = np.array([[1]], dtype=complex)
    for i in label:
        mat = np.kron(mat, PAULI[i])
    return mat


def conjugate(rho, U):
    return U @ rho @ U.conj().T


def local_pauli(site, level, n):
    label = [0] * n
    label[site] = level
    return tensor_pauli(label)


def local_depolarization(rho, site, alpha, n):
    weights = [(1+3*alpha)/4] + [(1-alpha)/4]*3
    return sum(w * conjugate(rho, local_pauli(site, a, n))
               for a, w in enumerate(weights))


def expectation(rho, P):
    result = np.trace(rho @ P)
    assert abs(result.imag) < 1e-10
    return result.real


def verify_spacetime():
    # Three independently noisy/corrected positions: qubit 1 and 2 before
    # a non-Clifford Pauli rotation, then qubit 1 after it.  The final
    # observable P has precisely two backward Pauli paths, P and Q,
    # each active at two positions.  R_test is active at all three.
    n, m, k = 3, 3, 2
    alpha = 2/3
    r = F(7, 4)
    _, q, _, _ = correction(m, k, r)
    labels = list(product(range(4), repeat=m))
    coeff = pauli_probabilities(q, labels)

    P = tensor_pauli([3, 1, 0])  # Z X I
    Q = tensor_pauli([1, 0, 1])  # X I X
    R_test = tensor_pauli([0, 1, 1])  # I X X
    G = 1j * P @ Q
    theta = 0.37
    assert np.allclose(G, G.conj().T)
    U = expm(-1j * theta * G / 2)
    backwards = U.conj().T @ P @ U
    cP = np.trace(P @ backwards).real / 2**n
    cQ = np.trace(Q @ backwards).real / 2**n
    assert abs(cP) > 0.1 and abs(cQ) > 0.1
    assert np.allclose(backwards, cP*P + cQ*Q)
    assert np.allclose(U.conj().T @ R_test @ U, R_test)

    # A valid density matrix with all three diagnostic expectations nonzero.
    rho = (np.eye(2**n) + 0.2*(P + Q + R_test)) / 2**n
    assert np.linalg.eigvalsh(rho).min() >= -1e-12

    def corrected_run(label):
        result = rho.copy()
        for index, site in enumerate([1, 2]):
            result = local_depolarization(result, site, alpha, n)
            result = conjugate(result, local_pauli(site, label[index], n))
        result = conjugate(result, U)
        result = local_depolarization(result, 1, alpha, n)
        return conjugate(result, local_pauli(1, label[2], n))

    corrected = sum(float(c) * corrected_run(label)
                    for c, label in zip(coeff, labels) if c != 0)
    ideal = conjugate(rho, U)
    assert abs(np.trace(corrected) - 1) < 1e-10
    assert abs(expectation(ideal, P) - expectation(corrected, P)) < 1e-10
    # This observable has full three-position path weight, beyond the contract.
    assert abs(expectation(ideal, R_test) -
               expectation(corrected, R_test)) > 1e-4
    print(f"Spacetime check: ideal and corrected bounded-path expectations "
          f"{expectation(ideal, P):.8f}, {expectation(corrected, P):.8f}.")
    print(f"Out-of-contract three-position observable: ideal "
          f"{expectation(ideal, R_test):.8f}, corrected "
          f"{expectation(corrected, R_test):.8f}.")


if __name__ == "__main__":
    verify_physical_and_lp()
    verify_heterogeneous()
    verify_spacetime()
