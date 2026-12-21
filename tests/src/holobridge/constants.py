"""Shared numbers and the round's own tolerances for the suite of this manuscript.

Nothing here asserts or prints.  Every tolerance is a budget the family rule
allows twice over (``docs/style-guide.md`` §13.3, defect D7): the printed
precision of the figure a test parses, and a slack the round's own
verification code DECLARED.  Each constant below carries the delivered
script line that declared it — the scripts themselves are
SUPERSEDED-NOT-CARRIED (VER-001) and exist only in the delivered archive,
so the declaration is cited, never imported.
"""
from __future__ import annotations

import math

# The golden ratio and its logarithm (the step of K).
PHI: float = (1.0 + math.sqrt(5.0)) / 2.0
LOG_PHI: float = math.log(PHI)

# --- slacks declared by the delivered verification code -----------------------
# verificacion_puente.py:44  |d - 2*pi*sqrt5/phi^8| < 1e-6
DEFECT_TOL: float = 1e-6
# verificacion_puente.py:83  max |S(z) - i/(2t)| - 1/(2t) < 1e-14
SEMIPLANE_TOL: float = 1e-14
# verificacion_puente.py:92  Monte Carlo bound: 4*sqrt(ex*(1/phi)^k/n) + 1e-4
MC_TRIALS: int = 400_000
MC_MULTIPLIER: float = 4.0
MC_FLOOR: float = 1e-4
# verificacion_puente.py:98  |V - phi^-k/k!| < 1e-15
BALL_TOL: float = 1e-15
# verificacion_puente.py:107  Hopf torus ratios and areas < 1e-9
HOPF_TOL: float = 1e-9
# verificacion_puente.py:113-115  the 6*sqrt3 identities < 1e-15 / 1e-12
SIX_SQRT3_TOL: float = 1e-15
SIX_SQRT3_LOOSE_TOL: float = 1e-12
# verificacion_puente.py:121-123  corner radii identities < 1e-12 / 1e-15
CORNER_TOL: float = 1e-12
CORNER_TIGHT_TOL: float = 1e-15
# cierre_puente.py:36  |angle*phi^(2s) - 1/phi| < 1e-7
ANGLE_TOL: float = 1e-7
# cierre_puente.py:73  max gap of Z+Z*phi mod 1 < 0.02 and |cov - sqrt5| < 1e-12
DENSITY_GAP_TOL: float = 0.02
COVOLUME_TOL: float = 1e-12
# cierre_puente.py:59-60 / 68: the eigenspace split is decided at 1e-6
EIGENSPACE_TOL: float = 1e-6
# rho_k_e8.py:8,10,16  the state identities at rtol 1e-12 / atol 1e-14
STATE_RTOL: float = 1e-12
STATE_ATOL: float = 1e-14
# anillo_densifica.py:18,20-21  cusp and vertex recognition at 1e-12 / 1e6
CUSP_TOL: float = 1e-12
VERTEX_TOL: float = 1.0e6
# anillo_densifica.py:26: the ring crosses the Ford horodisc of a/c when 1/c^2 > y
# diamante_e8.py:55,101: the integer Gram and the exact norms are rounded at 6 decimals
ROUND_DECIMALS: int = 6

# --- seeds the round declared (determinism, never re-typed) -------------------
# verificacion_puente.py:86  random.seed(1)
MC_SEED: int = 1
# rho_k_e8.py:44  np.random.default_rng(1)
RHO_SEED: int = 1
# diamante_e8.py:57  np.random.default_rng(0)
DIAMANTE_SEED: int = 0
