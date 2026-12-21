r"""The equation is a density matrix — the claims the delivered ``rho_k_e8.py``
verified for Proposition ``p:rho`` and Corollary ``cor:e8K``
(SUPERSEDED-NOT-CARRIED, VER-001).

One owner per figure; this module owns exactly:

* ``p:rho``(1): ``e^{-K}`` with ``K_k = 1/phi + k log phi + log k!`` is the
  Poisson law of mean ``1/phi`` (it sums to 1, is positive, has mean
  ``1/phi``), ``K = -log rho`` with ``kappa_0 = 1/phi``, the consecutive
  difference of ``K`` is ``log phi + log(k+1)``, and the coherent state of
  amplitude ``phi^{-1/2}`` dephases to exactly that diagonal;
* ``p:rho``(2): the level's qubit ``rho_n = (1 + tanh(eta) sigma_3)/2`` with
  ``eta = 2 n log phi`` has the spectrum of ``K_n = log(2 cosh eta) sigma_0 -
  eta sigma_3``, ``det(2 rho) = 1/cosh^2 eta``, and its Stokes vector is the
  projective image of the boost;
* ``cor:e8K``: multiplication by ``phi`` on the 8-toro has spectrum ``phi`` and
  ``-1/phi`` (four times each) with determinant 1, and it is NOT an isometry of
  the E8 form — the one owner of that negative claim (the delivered
  ``leech_y_gargantas.py`` printed the same ``False``).

The Poisson mode list and the two-mode state are owned by
``test_level_state_and_two_modes.py``; the printed ``k*`` list belongs to
``test_rings_steps_and_volumes.py``.
"""
from __future__ import annotations

import math

import numpy as np
import sympy as sp

from holobridge import icos
from holobridge.constants import LOG_PHI, PHI, STATE_ATOL, STATE_RTOL

LEVELS = 80
K_VALUES = np.arange(LEVELS)


def test_the_equation_state_is_poisson_of_mean_inverse_phi() -> None:
    """p:rho(1): rho = exp(-K) is Poisson(1/phi), sums to 1, has mean 1/phi and
    the consecutive difference of K is log phi + log(k+1)."""
    probabilities = (
        np.exp(-1 / PHI)
        * PHI ** (-K_VALUES.astype(float))
        / np.array([math.factorial(int(i)) for i in K_VALUES], float)
    )
    assert abs(probabilities.sum() - 1) < STATE_ATOL and (probabilities > 0).all()
    operator = 1 / PHI + K_VALUES * LOG_PHI + np.array(
        [math.lgamma(i + 1) for i in K_VALUES]
    )
    assert np.allclose(np.exp(-operator), probabilities, rtol=STATE_RTOL)
    assert np.allclose(np.diff(operator)[:30], LOG_PHI + np.log(K_VALUES[1:31]))
    assert abs((K_VALUES * probabilities).sum() - 1 / PHI) < STATE_ATOL


def test_the_coherent_state_dephases_to_that_state() -> None:
    """p:rho(1): the coherent amplitudes of alpha = phi^{-1/2} square to the
    Poisson law and their uniform dephasing is exactly the diagonal state."""
    amplitude_value = PHI**-0.5
    amplitudes = np.exp(-amplitude_value**2 / 2) * amplitude_value ** K_VALUES / np.sqrt(
        np.array([math.factorial(int(i)) for i in K_VALUES], float)
    )
    assert np.allclose(amplitudes**2, np.exp(-1 / PHI) * PHI ** (-K_VALUES.astype(float))
                       / np.array([math.factorial(int(i)) for i in K_VALUES], float),
                       rtol=STATE_RTOL)
    theta = 2 * np.pi * np.arange(400) / 400
    states = amplitudes[None, :30] * np.exp(1j * np.outer(theta, K_VALUES[:30]))
    density = np.einsum("ti,tj->ij", states, states.conj()) / len(theta)
    expected = np.exp(-1 / PHI) * PHI ** (-K_VALUES[:30].astype(float)) / np.array(
        [math.factorial(int(i)) for i in K_VALUES[:30]], float
    )
    assert np.allclose(density, np.diag(expected), atol=STATE_ATOL)


def test_the_levels_qubit_spectrum_and_boost() -> None:
    """p:rho(2): the level's qubit, its operator K_n, det(2 rho) = 1/cosh^2 eta
    and the projective image of the boost."""
    identity, sigma3 = np.eye(2), np.diag([1.0, -1.0])
    for n in range(0, 6):
        eta = 2 * n * LOG_PHI
        density = (identity + math.tanh(eta) * sigma3) / 2
        eigenvalues = np.linalg.eigvalsh(density)
        assert np.allclose(
            sorted(eigenvalues),
            sorted([math.exp(e) / (2 * math.cosh(eta)) for e in (eta, -eta)]),
            rtol=STATE_RTOL,
        )
        operator = math.log(2 * math.cosh(eta)) * identity - eta * sigma3
        assert np.allclose(np.diag(np.exp(-np.diag(operator))), density, rtol=STATE_RTOL)
        stokes = np.array([1, 0, 0, math.tanh(eta)])
        assert abs(np.linalg.det(2 * density) - (stokes[0] ** 2 - stokes[3] ** 2)) < 1e-12
        assert abs(stokes[0] ** 2 - stokes[3] ** 2 - 1 / math.cosh(eta) ** 2) < 1e-12
        boost = np.array([math.cosh(eta), 0, 0, math.sinh(eta)])
        assert np.allclose(boost / boost[0], stokes, rtol=STATE_RTOL)


def test_multiplication_by_phi_is_not_an_isometry_of_e8() -> None:
    """cor:e8K: the 8-toro action of phi has spectrum phi and -1/phi (four each)
    with determinant 1, and it fails to preserve the E8 form."""
    action = np.kron(np.array([[0, 1], [1, 1.0]]), np.eye(4))
    eigenvalues = np.linalg.eigvals(action)
    assert np.allclose(
        sorted(eigenvalues.real), sorted([-1 / PHI] * 4 + [PHI] * 4), rtol=STATE_RTOL
    )
    assert abs(np.linalg.det(action) - 1) < 1e-12
    # the same action in the icosian basis: integer, but not a Q-isometry
    integer_action = sp.Matrix(
        [icos.coords(tuple(icos.kmul(icos.PHI, c) for c in basis)) for basis in icos.BASIS]
    ).T
    assert all(entry.is_integer for entry in integer_action)
    gram = icos.gram_I(icos.C_E8)
    assert integer_action.T * gram * integer_action != gram
