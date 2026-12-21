r"""The state of each level and the single state of the two modes — the claims the
delivered ``rho_k_e8.py`` verified for Propositions ``p:rhon`` and
``p:dosmodos`` (SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly:

* ``p:rhon``: on ``T_n`` the state is ``|z><z|`` with
  ``((1+h, w), (conj w, 1-h))/2``, ``h = tanh eta``; its dephasing is
  ``diag(a^2, b^2)`` with ``a^2 + b^2 = 1`` and ``2 cosh eta = L_{2n}``; the
  operator is ``K_n = log L_{2n} sigma_0 - eta sigma_3``; the area is
  ``4 pi^2 sqrt(det rho) = 4 pi^2 / L_{2n}``; and ``sigma_1`` conjugates it to
  the swapped state;
* ``p:dosmodos``: the two-mode weights of ``K(k, sigma)`` reduce to that same
  state and operator for every ``(sigma, n)``, and the mean and spread of the
  two-mode ``K`` close the identities of the round.

Conciliations (VER-001): the printed ``c_max`` list
(``1,2,2,3,4,6,7,9,12``) is owned by ``test_klein_sphere_densification.py``
(``p:anillo``) and the printed ``k*`` list by
``test_rings_steps_and_volumes.py`` (``p9v``); this module asserts the mode
identity per level, computed on both sides of the comparison.
"""
from __future__ import annotations

import math

import numpy as np

from holobridge.constants import LOG_PHI, PHI, RHO_SEED, STATE_ATOL, STATE_RTOL

SIGMA0, SIGMA1, SIGMA3 = np.eye(2), np.array([[0, 1], [1, 0.0]]), np.diag([1.0, -1.0])


def _lucas(m: int) -> float:
    return PHI**m + (-1 / PHI) ** m


def test_the_level_state_on_the_torus() -> None:
    """p:rhon: |z><z| = ((1+h, w), (conj w, 1-h))/2 with (h,w) = pi_H(z), the
    dephasing is diag(a^2, b^2), K_n = log L_2n sigma_0 - eta sigma_3, the area
    is 4 pi^2 sqrt(det rho) and sigma_1 conjugates to the swapped state."""
    rng = np.random.default_rng(RHO_SEED)
    for n in range(-3, 5):
        eta = 2 * n * LOG_PHI
        lucas = _lucas(2 * n)
        a_sq, b_sq = PHI ** (2 * n) / lucas, PHI ** (-2 * n) / lucas
        assert abs(a_sq + b_sq - 1) < 1e-12
        assert abs(2 * math.cosh(eta) - lucas) < 1e-9
        alpha, beta = rng.uniform(0, 2 * np.pi, 2)
        z = np.array(
            [math.sqrt(a_sq) * np.exp(1j * alpha), math.sqrt(b_sq) * np.exp(1j * beta)]
        )
        h, w = abs(z[0]) ** 2 - abs(z[1]) ** 2, 2 * z[0] * np.conj(z[1])
        assert np.allclose(
            np.outer(z, z.conj()),
            np.array([[1 + h, w], [np.conj(w), 1 - h]]) / 2,
            atol=STATE_ATOL,
        )
        assert abs(h - math.tanh(eta)) < 1e-12
        theta = np.linspace(0, 2 * np.pi, 64, endpoint=False)
        dephased = (
            sum(
                np.outer(z * np.exp(1j * np.array([x, y])), (z * np.exp(1j * np.array([x, y]))).conj())
                for x in theta
                for y in theta
            )
            / len(theta) ** 2
        )
        assert np.allclose(dephased, np.diag([a_sq, b_sq]), atol=STATE_ATOL)
        operator = math.log(lucas) * SIGMA0 - eta * SIGMA3
        assert np.allclose(np.diag(np.exp(-np.diag(operator))), np.diag([a_sq, b_sq]), rtol=STATE_RTOL)
        assert abs(4 * np.pi**2 * math.sqrt(np.linalg.det(np.diag([a_sq, b_sq]))) - 4 * np.pi**2 / lucas) < 1e-9
        assert abs(4 * np.pi**2 * math.exp(-np.trace(operator) / 2) - 4 * np.pi**2 / lucas) < 1e-9
        assert np.allclose(
            SIGMA1 @ np.diag([a_sq, b_sq]) @ SIGMA1,
            np.diag([PHI ** (-2 * n), PHI ** (2 * n)]) / lucas,
            rtol=STATE_RTOL,
        )


def test_the_two_mode_weights_reduce_to_the_level_state() -> None:
    """p:dosmodos: for every (sigma, n) the two-mode weights of K(k, sigma)
    normalise to (phi^{2n}, phi^{-2n})/L_{2n}, the mean of the two-mode K is
    phi^sigma L_2n - sigma log phi and the spread is 2n log phi."""
    for sigma in range(-3, 4):
        for n in range(-2, 4):
            lam1, lam2 = PHI ** (sigma + 2 * n), PHI ** (sigma - 2 * n)
            lucas = _lucas(2 * n)
            weights = np.array([lam1, lam2]) * math.exp(-lam1 - lam2)
            assert np.allclose(
                weights / weights.sum(),
                [PHI ** (2 * n) / lucas, PHI ** (-2 * n) / lucas],
                rtol=STATE_RTOL,
            )
            operator = np.array(
                [
                    lam1 + lam2 - (sigma + 2 * n) * LOG_PHI,
                    lam1 + lam2 - (sigma - 2 * n) * LOG_PHI,
                ]
            )
            assert abs(operator.mean() - (PHI**sigma * lucas - sigma * LOG_PHI)) < 1e-9
            assert abs((operator[0] - operator[1]) / 2 + 2 * n * LOG_PHI) < 1e-12


def test_the_k_operator_is_poisson_with_the_computed_mode() -> None:
    """p:rho(5): K(k, sigma) = lambda - k sigma log phi + log k! is Poisson of
    mean phi^sigma and its mode is floor(phi^sigma) — both sides of the
    comparison are computed (the printed k* list is p9v's owner)."""
    for sigma in range(-4, 12):
        mean = PHI**sigma
        k = np.arange(int(3 * mean) + 80)
        operator = mean - k * sigma * LOG_PHI + np.array(
            [math.lgamma(i + 1) for i in k]
        )
        probabilities = np.exp(-operator)
        assert abs(probabilities.sum() - 1) < 1e-12
        assert abs((k * probabilities).sum() - mean) < 1e-10
        if sigma >= 1:
            assert int(np.argmin(operator)) == math.floor(mean)
        assert np.allclose(np.diff(operator)[:20], -sigma * LOG_PHI + np.log(k[1:21]),
                           rtol=STATE_RTOL)
