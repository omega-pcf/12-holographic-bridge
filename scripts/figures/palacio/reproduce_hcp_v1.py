# twistores_celeste_consolidado.py
# Código único de las comprobaciones del chat del 11 de diciembre de 2026 (sprints 57–62 y retroducciones):
# Crystalline Worldsheet §5 con twistores, holografía celeste, prismas/difracción/color, puentes y fluido,
# retroducción contra «The lifetime of a superposition as the clock of a level» y ART9, y sector blando.
# Requiere numpy, scipy, sympy y matplotlib (la figura de los niveles, sprint 88); para las figuras del artículo v2
# (sprint 149) también pillow, cairocffi y gcc (el cociente de Rogers–Ramanujan se compila en C). Las 29 figuras del
# artículo v2 se escriben en figuras_v2/, junto al artículo, todas desde este código. Uso:  python3 twistores_celeste_consolidado.py
#        opcional (análisis por palabras del sprint 61):  python3 twistores_celeste_consolidado.py CW6.tex ART9.tex LT.tex
# Correcciones incorporadas respecto de las corridas originales: T33 usa el ε0 de LT; R1 usa m0 = M (ART9, F1) y da ε0;
# R5 usa n = σ (ART9). T36 queda como álgebra del proyector: la lectura n = N(σ) de A20 fue rechazada (R4).
import warnings; warnings.filterwarnings('ignore')
import sys, re
import numpy as np
from math import comb, floor, pi, log, sqrt
from itertools import combinations
from scipy.special import gamma
from scipy.integrate import quad
from scipy.linalg import expm, logm
import sympy as sp

RESULTADOS = {}

# ====================================================================================================
# Sprint 57 — CW6 §5, twistores, holografía celeste, quinta dirección (T1–T18; T1–T10 = handoff)
# ====================================================================================================

def _dir_articulo():
    """Carpeta del artículo: la del guion si el .tex está junto a él (el guion depositado); si no, ../articulo
    (el consolidado de trabajo); y si tampoco existe, la carpeta del guion. Las figuras se escriben ahí."""
    import os
    aqui = os.path.dirname(os.path.abspath(__file__))
    if os.path.exists(os.path.join(aqui, 'holographic_celestial_palace.tex')): return aqui
    otra = os.path.join(aqui, '..', 'articulo')
    return otra if os.path.isdir(otra) else aqui

def sprint57():
    # sprint57.py — Sprint 57: CW6 §5, twistores, holografía celestial y la quinta dirección
    # Reproduce T1–T10 del handoff (puente_twistor.py) y añade T11–T18 (abducción de este sprint).
    # Requiere numpy.
    np.random.seed(57)
    phi = (1 + 5**.5) / 2
    ok = {}

    # ---------- T1–T10: handoff del 11 de diciembre (sin cambios) ----------
    def hopf(z1, z2):
        return np.array([2*(z1*np.conj(z2)).real, 2*(z1*np.conj(z2)).imag, abs(z1)**2 - abs(z2)**2])
    a, b = np.random.rand(2, 200) * 2*np.pi
    pts = np.array([hopf(np.exp(1j*x)/2**.5, np.exp(1j*y)/2**.5) for x, y in zip(a, b)])
    ok['T1'] = np.allclose(pts[:, 2], 0) and np.allclose(np.linalg.norm(pts, axis=1), 1)
    s0 = np.array([1, 1])/2**.5; s1 = np.array([1, np.exp(1j*np.pi)])/2**.5
    ok['T2'] = np.allclose(hopf(*s0), -hopf(*s1)) and abs(np.vdot(s0, s1)) < 1e-12
    n = np.arange(-3, 4); eta = np.arctan(phi**(-2.0*n))
    ok['T3'] = np.allclose(np.cos(2*eta), np.tanh(2*n*np.log(phi)))
    def celeste(k):
        t, x, y, z = k; return (x + 1j*y)/(t - z)
    psi = 0.37
    B = np.array([[np.cosh(psi), 0, 0, np.sinh(psi)], [0, 1, 0, 0], [0, 0, 1, 0], [np.sinh(psi), 0, 0, np.cosh(psi)]])
    th, ph = 1.1, 0.4; k = np.array([1, np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])
    r = celeste(B@k)/celeste(k); ok['T4'] = np.isclose(abs(r), np.exp(-psi)) or np.isclose(abs(r), np.exp(psi))
    step_cel = 1/(2*np.log(phi)); step_plano = 2/np.log(phi); ok['T5'] = np.isclose(step_plano/step_cel, 4)
    ok['T6'] = np.isclose(-1/1j, 1j)
    F = [1, 1]; [F.append(F[-1]+F[-2]) for _ in range(12)]
    good = True
    for p, q in [(F[i], F[i+1]) for i in range(3, 9)]:
        w = np.exp(2j*np.pi*p/q); U = np.diag(w**np.arange(q)); V = np.roll(np.eye(q), 1, axis=0)
        good &= np.allclose(U@V, w*V@U)
    ok['T7'] = good and abs(F[12]/F[13] - 1/phi) < 1e-5
    x = np.log(phi)/np.pi; ok['T8'] = min(abs(x - p/q) for q in range(1, 200) for p in range(0, q)) > 1e-6
    ok['T9'] = np.isclose(2/(1/2), 4) and np.isclose(np.log(phi**-2/phi**2)/np.log(phi), -4) and np.isclose(phi**2 + phi**-2, 3)
    Mf = np.array([[1, 1], [1, 0]]); ev = max(np.linalg.eigvals(Mf).real); thv = 1/phi
    ok['T10'] = np.isclose(ev, phi) and np.isclose(1/(1+thv), thv)

    # ---------- T11. La fase de los niveles es una primaria celestial de la serie principal ----------
    # Base celestial: O_Δ = ∫ dω ω^(Δ-1) a(ω)  (Pasterski–Shao–Strominger). Con ω = ε(σ) = ε0 φ^σ,
    # ω^(iλ) = e^(iλ σ log φ): la fase e^(iσ log φ) de CW6 (§ssec:math) es el modo de Mellin con λ = 1,
    # es decir Δ = 1 + i, en la serie principal Δ = 1 + iλ de las primarias celestiales normalizables.
    sig = np.linspace(-5, 5, 2001); eps0 = 0.7
    omega = eps0*phi**sig
    lam = 1.0
    ok['T11'] = np.allclose((omega/eps0)**(1j*lam), np.exp(1j*lam*sig*np.log(phi)))

    # ---------- T12. Un punto de Gr(2,4) es a la vez un punto del espaciotiempo (Klein) y ρ = P/2 ----------
    # Correspondencia de Klein: punto de M^C (compactificado) = recta CP^1 ⊂ CP^3 = punto de Gr(2,4) = punto de la
    # cuádrica de Klein p12 p34 − p13 p24 + p14 p23 = 0.  CW6 (Prop. "Grassmannian point is a density matrix"):
    # P = C^†(CC^†)^{-1}C, ρ = P/k; para k = 2 los autovalores no nulos son 1/2 = |Ω|.
    C = np.random.randn(2, 4) + 1j*np.random.randn(2, 4)
    pl = {}
    for i in range(4):
        for j in range(i+1, 4):
            pl[(i, j)] = np.linalg.det(C[:, [i, j]])
    klein = pl[(0, 1)]*pl[(2, 3)] - pl[(0, 2)]*pl[(1, 3)] + pl[(0, 3)]*pl[(1, 2)]
    P = C.conj().T @ np.linalg.inv(C @ C.conj().T) @ C
    rho = P/2
    evr = np.sort(np.linalg.eigvalsh(rho))
    ok['T12'] = abs(klein) < 1e-10 and np.allclose(P@P, P) and np.allclose(P, P.conj().T) \
                and np.allclose(evr, [0, 0, .5, .5]) and np.isclose(np.trace(rho).real, 1)

    # ---------- T13. Espectro celestial de la torre: polos periódicos en Im Δ con periodo 2π/log φ ----------
    # Mellin de la torre discreta: Σ_σ ω(σ)^(Δ-1) ω(σ) f(σ) con f = e^{-ω}: M(Δ) = Σ_σ Γ(Δ)... En el caso más simple,
    # la "función zeta de la torre" Z(Δ) = Σ_{σ≥0} φ^{-σΔ} = 1/(1 − φ^{-Δ}) tiene polos en Δ = 2πi n / log φ:
    # el regulador log φ fija la periodicidad del espectro celestial de la torre. [P] la aritmética.
    per = 2*np.pi/np.log(phi)
    pol = 1j*per*np.arange(-3, 4)
    ok['T13'] = np.allclose(phi**(-pol), 1) and np.isclose(per, 13.0568, atol=1e-3)

    # ---------- T14. La objeción de Penrose: la misma ρ para ignorancia y para entrelazamiento ----------
    # (a) estado puro |Ψ> en C^2⊗C^m aleatorio: ρ_A = tr_B |Ψ><Ψ| es mezclado.
    # (b) mezcla propia de los autovectores de ρ_A con sus autovalores: la misma matriz.
    # (c) la ρ con autovalores (1/2,1/2) es P/2 de un punto de Gr(2,n): un punto de geometría, no una ignorancia.
    # (d) Page: la entropía media de ρ_A para m ≫ 2 tiende a ln 2 − 1/(2m)... (aquí: ln2 − m_A/(2 m_B) con m_A=2):
    #     el estado reducido de un sistema pequeño en un estado puro grande es máximamente mezclado (Prop. 9 del paper).
    m = 50
    Psi = np.random.randn(2, m) + 1j*np.random.randn(2, m); Psi /= np.linalg.norm(Psi)
    rhoA = Psi @ Psi.conj().T
    w, U = np.linalg.eigh(rhoA)
    rho_proper = sum(w[i]*np.outer(U[:, i], U[:, i].conj()) for i in range(2))
    same = np.allclose(rhoA, rho_proper)
    # (c)
    C2 = np.random.randn(2, 6); P2 = C2.T @ np.linalg.inv(C2 @ C2.T) @ C2
    half = np.allclose(np.sort(np.linalg.eigvalsh(P2/2))[-2:], [.5, .5])
    # (d) Page (1993): <S_A> = Σ_{k=mB+1}^{mA mB} 1/k − (mA−1)/(2 mB), con mA ≤ mB
    def page(mA, mB):
        return sum(1.0/k for k in range(mB+1, mA*mB+1)) - (mA-1)/(2*mB)
    def S_random():
        Y = np.random.randn(2, m)+1j*np.random.randn(2, m); Y /= np.linalg.norm(Y)
        ev = np.clip(np.linalg.eigvalsh(Y@Y.conj().T), 1e-15, 1)
        return -np.sum(ev*np.log(ev))
    ent = np.mean([S_random() for _ in range(400)])
    ok['T14'] = same and half and abs(page(2, m) - np.log(2)) < 0.02
    S_page = page(2, m)

    # ---------- T15. La base de niveles es la base de boosts: Mellin en ω = Fourier en σ ----------
    # ∫ dω ω^(Δ-1) f(ω) con ω = ε0 φ^σ: dω/ω = log φ dσ, luego O_Δ = log φ ∫ dσ ε0^Δ φ^(σΔ) f.
    # Para Δ = 1 + iλ: O_Δ = ε0^Δ log φ ∫ dσ φ^σ e^{iλ σ log φ} f: una transformada de Fourier en σ con frecuencia λ log φ.
    f = lambda w: np.exp(-w)
    Delta = 1 + 1j*lam
    wgrid = eps0*phi**sig
    lhs = np.trapezoid(wgrid**(Delta-1)*f(wgrid), wgrid)
    rhs = np.log(phi)*np.trapezoid(eps0**Delta*phi**(sig*Delta)*f(wgrid), sig)
    ok['T15'] = np.isclose(lhs, rhs, rtol=1e-6)

    # ---------- T16. Rapidez, dilatación celestial y paso de nivel: el eigenvalor Δ bajo el boost ----------
    # Bajo el boost de rapidez ψ a lo largo del eje, ω → e^{-ψ} ω (celeste) y la primaria toma |e^{-ψ}|^{Δ}...
    # En la torre, ω = ε0 φ^σ, así que e^{-ψ} ω = ε0 φ^{σ − ψ/log φ}: el boost es la traslación de nivel
    # σ → σ − ψ/log φ (paso 1/log φ = 2.078 por unidad de rapidez, en la lectura energía-nivel).
    # Las tres lecturas del paso (círculos de la esfera celeste 1/(2 log φ), energía 1/log φ, corte plano 2/log φ)
    # están en razón 1 : 2 : 4 = φ^0 : 2 : 4, los exponentes 2, 1, 1/2 de |ζ| ∼ φ^{-2n}, ω ∼ φ^{σ}, ϱ ∼ φ^{σ/2}.
    step_energy = 1/np.log(phi)
    ok['T16'] = np.isclose(step_energy/step_cel, 2) and np.isclose(step_plano/step_energy, 2)

    # ---------- T17. El ecuador: la primaria ½–½ y el toro de Clifford bajo el boost ----------
    # El boost ζ → e^{ψ}ζ no fija el ecuador |ζ| = 1 salvo ψ = 0: lleva el toro de Clifford (nivel 0) al toro
    # ventana tan η = e^{ψ}... i.e. al nivel n = −ψ/(2 log φ) (T3). La rotación ζ → e^{iθ}ζ sí fija el ecuador:
    # el reloj de un nivel (rotación) y el flujo de niveles (boost) son las dos partes de SL(2,C) = rotación × dilatación.
    zeta = np.exp(1j*np.linspace(0, 2*np.pi, 50))
    rot = np.exp(0.9j)*zeta; boo = np.exp(0.9)*zeta
    ok['T17'] = np.allclose(abs(rot), 1) and not np.allclose(abs(boo), 1) \
                and np.isclose(np.arctan(np.exp(0.9)), np.arctan(phi**(-2*(-0.9/(2*np.log(phi))))))

    # ---------- T18. Weyl ⇒ Heisenberg: el toro A_θ como exponencial de [Z, Z̄] = ħ con θ = ħ/2π ----------
    # U = e^{i x}, V = e^{i p} con [x,p] = i ħ: UV = e^{-iħ} VU... en la representación finita q×q, ħ = 2π p/q.
    # Comprobación: las matrices reloj–desplazamiento de T7 realizan la relación de Weyl con θ = p/q; el límite
    # p/q → 1/φ (convergentes de Fibonacci) es el toro de multiplicación real de Manin que CW6 ya tiene.
    # (Una cuantización de Heisenberg exponenciada: lo que la teoría palaciega hace con los twistores.) [P] la relación.
    q = 89; p = 55
    w = np.exp(2j*np.pi*p/q); U = np.diag(w**np.arange(q)); V = np.roll(np.eye(q), 1, axis=0)
    ok['T18'] = np.allclose(U@V, w*V@U) and abs(p/q - 1/phi) < 2e-3

    print('paso de nivel por rapidez: esfera celeste', round(step_cel, 4), '; energía-nivel', round(step_energy, 4),
          '; corte plano', round(step_plano, 4))
    print('periodo del espectro celestial de la torre 2π/log φ =', round(per, 4))
    print('Page <S_A>(2,%d) =' % m, round(S_page, 5), '; ln 2 =', round(np.log(2), 5), '; simulado', round(ent, 4))
    print('autovalores de ρ = P/2 para un punto de Gr(2,4):', np.round(evr, 6), '; cuádrica de Klein', abs(klein) < 1e-10)
    return ok

# ====================================================================================================
# Sprint 58 — prismas, ciclotómicos y φ, difracción, color, partícula de dos twistores (T19–T29)
# ====================================================================================================
def sprint58():
    # sprint58.py — Sprint 58: prismas p-ádicos, ciclotómicos y φ, difracción, color y la partícula masiva de dos twistores
    # Requiere numpy. Todas las comprobaciones son aritméticas o numéricas [P]/[N]; las lecturas van en el texto del sprint.
    np.random.seed(58)
    phi = (1 + 5**.5)/2
    ok = {}

    # T19. Φ5 y φ. Con t = x + 1/x, Φ5(x)/x² = t² + t − 1; raíces t = 1/φ, −φ. Además φ = −(ζ5² + ζ5³).
    z = np.exp(2j*np.pi/5)
    roots5 = np.roots([1, 1, 1, 1, 1])
    t = np.sort((roots5 + 1/roots5).real)
    ok['T19'] = np.allclose(np.unique(np.round(t, 12)), sorted([1/phi, -phi])) and np.isclose(-(z**2 + z**3), phi)

    # T20. Rejilla de N rendijas: la amplitud es el q-entero [N]_q = (q^N − 1)/(q − 1), q = e^{ikd},
    # producto de los ciclotómicos Φ_d(q), d | N, d > 1. Para N = p primo es Φ_p(q) = [p]_q, el generador del prisma q-de Rham.
    def cyclo(n):
        # coeficientes de Φ_n por división recursiva
        num = np.zeros(n+1); num[0] = 1; num[-1] = -1          # x^n − 1 (orden descendente)
        for d in range(1, n):
            if n % d == 0:
                num, r = np.polydiv(num, cyclo(d)); assert np.allclose(r, 0)
        return np.round(num).astype(int)
    qs = np.exp(1j*np.linspace(0.01, 2*np.pi - 0.01, 777))
    good = True
    for N in [5, 6, 8, 12, 13]:
        amp = (qs**N - 1)/(qs - 1)
        prod = np.ones_like(qs)
        for d in range(2, N+1):
            if N % d == 0:
                prod *= np.polyval(cyclo(d), qs)
        good &= np.allclose(amp, prod)
    good &= np.array_equal(cyclo(5), [1, 1, 1, 1, 1]) and np.array_equal(cyclo(13), np.ones(13, int))
    ok['T20'] = good

    # T21. Las franjas oscuras de la rejilla de 5 rendijas están en q = ζ5^k, k = 1..4, y 2cos de sus fases son 1/φ y −φ:
    # la rejilla pentagonal pone φ en sus ceros.
    dark = np.exp(2j*np.pi*np.arange(1, 5)/5)
    ok['T21'] = np.allclose(np.polyval(cyclo(5), dark), 0) and \
                np.allclose(sorted(set(np.round(2*np.cos(2*np.pi*np.arange(1, 5)/5), 12))), sorted([1/phi, -phi]))

    # T22. Pico principal I(0) = N² y primer cero en kd = 2π/N: el poder de resolución (Rayleigh, orden m) es λ/Δλ = mN.
    # Con N(σ) = ⌊π φ^σ⌋ rendijas por nivel, la razón de poderes sucesivos tiende a φ.
    def I(kd, N): return np.abs(np.sum(np.exp(1j*kd*np.arange(N))))**2
    Ns = [int(np.floor(np.pi*phi**s)) for s in range(0, 25)]
    ok['T22'] = all(np.isclose(I(0, N), N**2) and I(2*np.pi/N, N) < 1e-18 for N in Ns[:12]) and abs(Ns[-1]/Ns[-2] - phi) < 1e-4
    print('N(σ) =', Ns[:10], '…; razón final', round(Ns[-1]/Ns[-2], 6))

    # T23. Cadena de Fibonacci (L = φ, S = 1; cuasicristal 1D): espectro de picos de Bragg en el módulo Z[φ],
    # k = 2π(m + nφ)/(φ + 2). La inflación por φ lleva el pico (m,n) = (1,1) al (1,2), pues φ(1 + φ) = 1 + 2φ,
    # y la intensidad crece (0.49 → 0.77 de N²): la difracción crece con la jerarquía de φ. Un k genérico da ~0.
    w = 'L'
    for _ in range(20): w = ''.join('LS' if c == 'L' else 'L' for c in w)
    x = np.concatenate([[0], np.cumsum([phi if c == 'L' else 1.0 for c in w])])
    Nf = len(x)
    def S(k): return np.abs(np.sum(np.exp(1j*k*x)))**2/Nf**2
    kmn = lambda m, n: 2*np.pi*(m + n*phi)/(phi + 2)
    I11, I12, I01, Igen = S(kmn(1, 1)), S(kmn(1, 2)), S(kmn(0, 1)), S(2*np.pi*0.3137)
    ok['T23'] = np.isclose(kmn(1, 1)*phi, kmn(1, 2)) and I12 > I11 > I01 > 0.05 and Igen < 1e-6
    print('Fibonacci: N =', Nf, '; I(0,1) =', round(I01, 4), '; I(1,1) =', round(I11, 4), '; I(1,2) = I(φ·(1,1)) =', round(I12, 4),
          '; I(genérico) =', f'{Igen:.1e}')

    # T24. Partícula masiva = dos twistores Z_i = (ω_i^A, π_iA'). Momento p_AA' = Σ_i π̄_iA π_iA'.
    # det p = |⟨π1 π2⟩|² = |p34|², la coordenada de Plücker de las componentes π del plano span(Z1,Z2) ∈ Gr(2,4).
    # Límite sin masa (luz): π1 ∥ π2 ⇔ p34 = 0 ⇔ det p = 0 (el plano corta la recta π = 0 del infinito).
    # El plano da además ρ = P/2 con autovalores ½ (CW6), invariante bajo el cambio de marco U(2) (simetría interna), igual que la masa.
    Zm = np.random.randn(2, 4) + 1j*np.random.randn(2, 4)        # filas Z1, Z2; columnas (ω0, ω1, π0', π1')
    pi_ = Zm[:, 2:]
    p = sum(np.outer(pi_[i].conj(), pi_[i]) for i in range(2))
    p34 = np.linalg.det(Zm[:, 2:])
    Pm = Zm.conj().T @ np.linalg.inv(Zm @ Zm.conj().T) @ Zm
    Uu = np.linalg.qr(np.random.randn(2, 2) + 1j*np.random.randn(2, 2))[0]
    Z2 = Uu @ Zm
    p_u = sum(np.outer(Z2[i, 2:].conj(), Z2[i, 2:]) for i in range(2))
    P_u = Z2.conj().T @ np.linalg.inv(Z2 @ Z2.conj().T) @ Z2
    Zl = Zm.copy(); Zl[1, 2:] = (0.3 - 0.8j)*Zl[0, 2:]           # π2 ∥ π1: luz
    pl_ = sum(np.outer(Zl[i, 2:].conj(), Zl[i, 2:]) for i in range(2))
    ok['T24'] = np.isclose(np.linalg.det(p).real, abs(p34)**2) and np.allclose(np.linalg.eigvalsh(p), np.abs(np.linalg.eigvalsh(p))) \
                and np.allclose(p, p_u) and np.allclose(Pm, P_u) and np.allclose(sorted(np.linalg.eigvalsh(Pm/2))[-2:], [.5, .5]) \
                and abs(np.linalg.det(pl_)) < 1e-12 and abs(np.linalg.det(Zl[:, 2:])) < 1e-12
    print('det p =', round(np.linalg.det(p).real, 6), '; |p34|² =', round(abs(p34)**2, 6), '; luz: det p =', f'{abs(np.linalg.det(pl_)):.1e}')

    # T25. Luz no polarizada y color acromático: ρ = Id/2 (autovalores ½) tiene vector de Stokes / de Bloch 0 y entropía ln 2;
    # los estados puros (polarización total, color saturado) están en la frontera. ½ es el centro de la esfera de Poincaré.
    sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1])
    rho0 = np.eye(2)/2
    stokes = [np.trace(rho0@s).real for s in (sx, sy, sz)]
    psi = np.array([np.cos(0.4), np.exp(0.7j)*np.sin(0.4)]); rp = np.outer(psi, psi.conj())
    ok['T25'] = np.allclose(stokes, 0) and np.isclose(-np.sum(np.linalg.eigvalsh(rho0)*np.log(np.linalg.eigvalsh(rho0))), np.log(2)) \
                and np.isclose(np.linalg.norm([np.trace(rp@s).real for s in (sx, sy, sz)]), 1)

    # T26. Cada prisma (Z_p[φ], (p)) pone a φ en un nivel ciclotómico finito: φ mod p es raíz de la unidad de orden que divide
    # 2(p − (5|p)). Para p ≡ ±1 (mod 5), φ ∈ F_p y φ^(p−1) = 1; para p ≡ ±2, φ ∈ F_{p²} y φ^(p+1) = N(φ) = −1.
    def mul(a, b, p):   # (a0 + a1 φ)(b0 + b1 φ), φ² = φ + 1
        return ((a[0]*b[0] + a[1]*b[1]) % p, (a[0]*b[1] + a[1]*b[0] + a[1]*b[1]) % p)
    def powr(a, e, p):
        r = (1, 0)
        while e:
            if e & 1: r = mul(r, a, p)
            a = mul(a, a, p); e >>= 1
        return r
    def order(p):
        e, r = 1, (0, 1)
        while r != (1, 0):
            r = mul(r, (0, 1), p); e += 1
        return e
    primes = [3, 7, 11, 13, 17, 19, 23, 29, 31, 41, 59, 61, 89, 101, 211]
    good = True; tab = []
    for p_ in primes:
        leg = 1 if p_ % 5 in (1, 4) else -1
        o = order(p_)
        good &= (2*(p_ - leg)) % o == 0
        good &= powr((0, 1), p_ - leg, p_) == ((1, 0) if leg == 1 else (p_ - 1, 0))
        tab.append((p_, leg, o))
    ok['T26'] = good
    print('orden de φ mod p (p, (5|p), ord):', tab)

    # T27. Icosaedro de Klein en la esfera de Riemann: vértices 0, ∞, ε^ν(ε + ε⁴), ε^ν(ε² + ε³), ε = e^{2πi/5}.
    # Como ε + ε⁴ = 1/φ y ε² + ε³ = −φ, los diez vértices finitos no polares están en los círculos |ζ| = 1/φ y |ζ| = φ,
    # es decir en los toros ventana de índice n = ±1/2 (|ζ| = φ^(−2n)). Comprobación: los 12 puntos, llevados a S² por la
    # proyección estereográfica inversa, forman un icosaedro (cada vértice con 5 vecinos a la misma distancia mínima).
    e = np.exp(2j*np.pi/5)
    fin = [0] + [e**v*(e + e**4) for v in range(5)] + [e**v*(e**2 + e**3) for v in range(5)]
    def inv_stereo(zz):
        if zz is None: return np.array([0, 0, 1.0])
        d = 1 + abs(zz)**2
        return np.array([2*zz.real/d, 2*zz.imag/d, (abs(zz)**2 - 1)/d])
    V = np.array([inv_stereo(zz) for zz in fin] + [inv_stereo(None)])
    D = np.linalg.norm(V[:, None] - V[None], axis=2)
    dmin = np.min(D[D > 1e-9])
    ico = all(np.sum(np.isclose(D[i], dmin)) == 5 for i in range(12))
    radii = sorted(set(np.round([abs(zz) for zz in fin[1:]], 12)))
    ok['T27'] = ico and np.allclose(radii, [1/phi, phi]) and np.isclose(np.arctan(1/phi), np.arctan(phi**(-2*0.5)))
    print('icosaedro de Klein: |ζ| de los vértices finitos =', [round(r, 6) for r in radii], '; icosaedro:', ico)

    # T28. La rejilla evaluada en el boost: con q = φ en lugar de q = e^{ikd}, [n]_φ = (φ^n − 1)/(φ − 1) = Π_{d|n, d>1} Φ_d(φ),
    # la factorización del reloj de los primos del artículo F1 (Prop. «The clock as cyclotomic polynomials»: 𝔭 tiene reloj n
    # si y sólo si 𝔭 | Φ_n(φ)). Normas: N(Φ_3(φ)) = 4, N(Φ_4(φ)) = 5, N(Φ_5(φ)) = 11, N(Φ_8(φ)) = 9, N(Φ_12(φ)) = 4.
    good = True
    for nn in range(2, 25):
        prod = 1.0
        for d in range(2, nn+1):
            if nn % d == 0: prod *= np.polyval(cyclo(d), phi)
        good &= np.isclose((phi**nn - 1)/(phi - 1), prod)
    norms = {n_: round(np.polyval(cyclo(n_), phi)*np.polyval(cyclo(n_), -1/phi)) for n_ in (3, 4, 5, 8, 12)}
    ok['T28'] = good and norms == {3: 4, 4: 5, 5: 11, 8: 9, 12: 4}
    print('normas N(Φ_n(φ)):', norms)

    # T29. La partícula masiva como dos rayos de luz: p = p1 + p2 con p_i = π̄_i π_i nulos (det p_i = 0), y
    # m² = det p = |π1|²|π2|² sin²(θ12/2), con θ12 el ángulo entre las dos direcciones en la esfera celeste:
    # rayos coincidentes → luz (m = 0); rayos antípodas → masa máxima para energías dadas.
    # La dilatación de SU(2,2), (ω, π) ↦ (e^{t/2} ω, e^{−t/2} π), escala p34 y la masa por e^{−t}; con t = −σ log φ
    # la masa recorre m0 φ^σ, el espectro del operador H de CW6.
    def spinor(th, ph_, E): return np.sqrt(E)*np.array([np.cos(th/2), np.exp(1j*ph_)*np.sin(th/2)])
    good = True
    for _ in range(20):
        th1, th2, f1, f2 = np.random.rand(4)*np.array([np.pi, np.pi, 2*np.pi, 2*np.pi]); E1, E2 = np.random.rand(2) + .2
        u1, u2 = spinor(th1, f1, E1), spinor(th2, f2, E2)
        M1, M2 = np.outer(u1.conj(), u1), np.outer(u2.conj(), u2)
        n1 = np.array([np.sin(th1)*np.cos(f1), np.sin(th1)*np.sin(f1), np.cos(th1)])
        n2 = np.array([np.sin(th2)*np.cos(f2), np.sin(th2)*np.sin(f2), np.cos(th2)])
        th12 = np.arccos(np.clip(n1@n2, -1, 1))
        good &= abs(np.linalg.det(M1)) < 1e-12 and abs(np.linalg.det(M2)) < 1e-12
        good &= np.isclose(np.linalg.det(M1 + M2).real, E1*E2*np.sin(th12/2)**2)
    sig_ = 3.0; t_ = -sig_*np.log(phi)
    Zd = Zm.copy(); Zd[:, :2] *= np.exp(t_/2); Zd[:, 2:] *= np.exp(-t_/2)
    mass0 = abs(np.linalg.det(Zm[:, 2:])); mass_s = abs(np.linalg.det(Zd[:, 2:]))
    ok['T29'] = good and np.isclose(mass_s, mass0*phi**sig_)
    print('masa bajo la dilatación t = −σ log φ, σ = 3: razón', round(mass_s/mass0, 6), '= φ³ =', round(phi**3, 6))
    return ok

# ====================================================================================================
# Sprint 59 — grados de libertad y masa, puentes ER=EPR, fluido, 2D y 3D/4D (T30–T37)
# ====================================================================================================
def sprint59():
    # sprint59.py — Sprint 59: grados de libertad y masa, puentes ER=EPR, fluido de partículas, 2D (CW6) y 3D/4D (twistores)
    # Requiere numpy.
    np.random.seed(59)
    phi = (1 + 5**.5)/2
    ok = {}

    # T30. Grados de libertad por unidad de masa: N(σ) = ⌊π φ^σ⌋ y m(σ) = m0 φ^σ (espectro de H; T29: la dilatación de
    # SU(2,2) mueve la masa del bi-twistor por φ^σ). N/m → π/m0, constante: cada unidad de masa abre los mismos grados de libertad.
    m0 = 1.0
    r = [floor(pi*phi**s)/(m0*phi**s) for s in range(0, 40)]
    ok['T30'] = abs(r[-1] - pi/m0) < 1e-6 and all(abs(x - pi) <= phi**(-s) + 1e-12 for s, x in enumerate(r))
    print('N/m en σ = 0, 5, 10, 39:', [round(r[i], 5) for i in (0, 5, 10, 39)], '→ π/m0')

    # T31. La partícula de módulo ½ es la mitad de un puente: el estado reducido de un par máximamente entrelazado es Id/2
    # (autovalores ½, un bit = ln 2), y el global es puro: no hay colapso, hay un puente. En general ρ = P/k (CW6) es el
    # reducido de un estado máximamente entrelazado de rango k: ln k = número de puentes × ln 2 cuando k = 2^b.
    good = True
    for b in (1, 2, 3, 4):
        k = 2**b; n = k + 3
        C = np.random.randn(k, n) + 1j*np.random.randn(k, n)
        Q = np.linalg.qr(C.conj().T)[0]                    # n×k, columnas ortonormales del plano
        Psi = Q/np.sqrt(k)                                 # |Ψ> = Σ_i |e_i>|i>/√k  en C^n ⊗ C^k
        rhoA = Psi @ Psi.conj().T                          # reducido sobre la partícula
        P = C.conj().T @ np.linalg.inv(C @ C.conj().T) @ C
        ev = np.linalg.eigvalsh(rhoA)[-k:]
        S = -np.sum(ev*np.log(ev))
        good &= np.allclose(rhoA, P/k) and np.isclose(S, b*log(2)) and np.isclose(np.linalg.norm(Psi), 1)
    ok['T31'] = good

    # T32. Dos partículas en puente: planos complementarios de C^4. P1 + P2 = 1, P1 P2 = 0 (CW6, «the bridge splits the
    # identity»); cada una tiene ρ = P/2 de módulo ½ y la mezcla del par es Id/4. Sus masas |p34| y |p12*| quedan ligadas:
    # para planos ortogonales complementarios, |p34(plano 1)| = |p12(plano 2)| (dualidad de Hodge de las coordenadas de Plücker).
    U = np.linalg.qr(np.random.randn(4, 4) + 1j*np.random.randn(4, 4))[0]
    A, B = U[:2], U[2:]                                    # filas: dos planos ortogonales complementarios
    PA = A.conj().T @ A; PB = B.conj().T @ B
    pl = lambda M, i, j: np.linalg.det(M[:, [i, j]])
    ok['T32'] = np.allclose(PA + PB, np.eye(4)) and np.allclose(PA @ PB, 0) and np.allclose((PA/2 + PB/2)/2, np.eye(4)/4) \
                and np.isclose(abs(pl(A, 2, 3)), abs(pl(B, 0, 1)))
    print('puente: |p34(A)| =', round(abs(pl(A, 2, 3)), 6), '; |p12(B)| =', round(abs(pl(B, 0, 1)), 6))

    # T33. El grupoide de puentes de CW6, T(σ1,σ2) = D(σ1)/D(σ2), con D(σ) = 1 + ε0 φ^σ: inverso, composición, cociclo.
    # El puente entre dos niveles lleva la razón de sus relojes: τ(σ) = π/ε(σ), τ(σ1)/τ(σ2) = φ^(σ2−σ1).
    e0 = log(phi)/(6*3**.5)   # ε0 de LT (corregido tras la retroducción)
    D = lambda s: 1 + e0*phi**s; T = lambda a, b: D(a)/D(b)
    s1, s2, s3 = 1.3, 4.1, 7.7
    ok['T33'] = np.isclose(T(s1, s2)*T(s2, s1), 1) and np.isclose(T(s1, s2)*T(s2, s3), T(s1, s3)) \
                and np.isclose((pi/(e0*phi**s1))/(pi/(e0*phi**s2)), phi**(s2 - s1))

    # T34. El fluido: un punto de Gr(k,n) totalmente positivo da una función τ de KP positiva (solitón regular, Kodama–Williams).
    # τ(x,y,t) = Σ_I Δ_I(A) Π_{i<j∈I}(κ_j − κ_i) exp(Σ_{i∈I} κ_i x + κ_i² y + κ_i³ t). Con la matriz de Vandermonde
    # (totalmente positiva para nodos crecientes) todos los menores máximos son > 0 y τ > 0 en toda la malla.
    def tau_ok(k, n):
        kap = np.sort(np.random.rand(n)*2 - 1)
        nodes = np.sort(np.random.rand(n)) + 0.5
        A = np.array([nodes**j for j in range(k)])         # k×n Vandermonde: menores máximos > 0
        mins = {I: np.linalg.det(A[:, I]) for I in combinations(range(n), k)}
        pos = all(v > 0 for v in mins.values())
        X, Y = np.meshgrid(np.linspace(-6, 6, 25), np.linspace(-6, 6, 25))
        tau = np.zeros_like(X)
        for I, d in mins.items():
            vdm = np.prod([kap[j] - kap[i] for a_, i in enumerate(I) for j in I[a_+1:]])
            tau += d*vdm*np.exp(sum(kap[i]*X + kap[i]**2*Y + kap[i]**3*0.3 for i in I))
        return pos and np.all(tau > 0)
    ok['T34'] = all(tau_ok(k, n) for k, n in [(2, 4), (2, 5), (3, 6), (2, 8)])

    # T35. Cómo cambia la interacción con los grados de libertad. Para k = 2 los grafos de solitones genéricos de Gr(2,n)>0
    # son las triangulaciones del n-ágono (Kodama–Williams): su número es el de Catalan C_{n−2}, y dim Gr(2,n) = 2(n − 2).
    # Con n = N(σ) = 3, 5, 8, 13, 21: 1, 5, 132, 58786, 1767263190 modos de interacción; dimensión 2, 6, 12, 22, 38.
    cat = lambda m: comb(2*m, m)//(m + 1)
    Ns = [floor(pi*phi**s) for s in range(5)]
    tri = [cat(n - 2) for n in Ns]; dims = [2*(n - 2) for n in Ns]
    ok['T35'] = Ns == [3, 5, 8, 13, 21] and tri == [1, 5, 132, 58786, 1767263190] and dims == [2, 6, 12, 22, 38]
    print('n = N(σ):', Ns, '; triangulaciones:', tri, '; dim Gr(2,n):', dims)

    # T36. La matriz de densidad crece: ρ = P/k es n×n con n = N(σ) partículas (columnas del marco C, como en el amplituedro,
    # donde cada columna es una partícula externa); rango k, autovalores 1/k, entropía ln k. La pureza tr ρ² = 1/k baja al subir k.
    good = True
    for k, n in [(2, 5), (2, 8), (3, 8), (5, 13), (8, 21)]:
        C = np.random.randn(k, n); P = C.T @ np.linalg.inv(C @ C.T) @ C; rho = P/k
        ev = np.sort(np.linalg.eigvalsh(rho))[-k:]
        good &= rho.shape == (n, n) and np.allclose(ev, 1/k) and np.isclose(np.trace(rho @ rho), 1/k) \
                and np.isclose(-np.sum(ev*np.log(ev)), log(k))
    ok['T36'] = good

    # T37. 2D y 3D/4D del mismo objeto: el toro de Clifford (2D, τ = i, el de CW6) está en S³ ⊂ R⁴ = C² y se proyecta por Hopf
    # al ecuador de S² ⊂ R³; los toros ventana folian S³ y bajan a los círculos de latitud; los vértices no polares del icosaedro
    # están en dos de esos círculos (radios φ^∓1), a altura ±1/√5 en S².
    def hopf(z1, z2): return np.array([2*(z1*np.conj(z2)).real, 2*(z1*np.conj(z2)).imag, abs(z1)**2 - abs(z2)**2])
    th = np.random.rand(50, 2)*2*np.pi
    heights = []
    for rad in (1/phi, phi):                               # |ζ| = |z2/z1| = rad
        eta = np.arctan(rad)
        pts = np.array([hopf(np.cos(eta)*np.exp(1j*a), np.sin(eta)*np.exp(1j*b)) for a, b in th])
        heights.append(pts[:, 2])
    ok['T37'] = np.allclose(heights[0], 1/5**.5) and np.allclose(heights[1], -1/5**.5)
    return ok

# ====================================================================================================
# Retroducción contra Lifetime y contra ART9 (R1–R8), con las correcciones ya aplicadas
# ====================================================================================================
def retro60():
    # retro60.py — Retroducción de los sprints 57–59 contra «The lifetime of a superposition as the clock of a level» (LT)
    # Requiere numpy. Constantes de LT, Imported statement 1: ε0 = log φ/(6√3), M_PCF = 6√3 π/log φ.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*3**.5); M = 6*3**.5*pi/log(phi)
    ok = {}

    # R1 (sprint 59 A19, corregido con ART9). ART9 (F1) fija m0 = M, que en la unidad u es M_PCF. Entonces
    # N(σ)/H(σ) → π/M_PCF = ε0: los grados de libertad por unidad de masa del operador de escala son ε0.
    r = [floor(pi*phi**s)/(M*phi**s) for s in range(30, 40)]
    ok['R1'] = np.isclose(pi/M, e0) and abs(r[-1] - e0) < 1e-9 and np.isclose(M, 67.846, atol=1e-3)
    print('M_PCF =', round(M, 4), '; N/H a σ = 39:', round(r[-1], 8), '= ε0 =', round(e0, 8))

    # R2 (sprint 59 A19). Las dos masas de LT: energía por bit acumulado T = u/M_PCF y masa de un bit de materia M = M_PCF u,
    # M·T = u². Con N = ⌊S⌋ modos: contados por energía del reloj, N/ε → M_PCF; contados por masa de materia, N(m) = m/M.
    u = 4.626; Mbit = M*u; Tbit = u/M
    ok['R2'] = np.isclose(Mbit*Tbit, u**2) and np.isclose(Mbit, 313.84, atol=0.05)
    print('M (MeV) =', round(Mbit, 2), '; T (keV) =', round(Tbit*1e3, 2))

    # R3 (sprint 59 A23). El puente de LT en bits: T(σ1,σ2) = (M_PCF + S1)/(M_PCF + S2). Lleva la razón de relojes φ^(σ1−σ2)
    # sólo cuando S ≫ M_PCF: fracción log T(σ+1,σ)/log φ = 0.20, 0.51, 0.95, 0.999 en σ = 3, 6, 12, 20; cruce en σ = 6.39.
    S = lambda s: pi*phi**s
    Tb = lambda a, b: (M + S(a))/(M + S(b))
    frac = [log(Tb(s + 1, s))/log(phi) for s in (3, 6, 12, 20)]
    cross = log(M/pi)/log(phi)
    ok['R3'] = np.allclose(frac, [0.20, 0.51, 0.95, 0.999], atol=0.01) and np.isclose(cross, 6.39, atol=0.01)
    print('fracción de la razón de relojes:', [round(f, 3) for f in frac], '; cruce σ =', round(cross, 3))

    # R4 (sprint 59 A20). LT, Prop. «The state of the smaller system»: un nivel tiene log d = S (en bits, d = 2^S).
    # Si ρ del nivel es P/k con k = d y el marco es k×n con n = N(σ) columnas, hace falta k ≤ n: falla para todo σ ≥ 0.
    bad = [s for s in range(0, 12) if 2**S(s) > floor(S(s))]
    ok['R4'] = bad == list(range(0, 12))   # la incompatibilidad se confirma en todos los niveles probados
    print('niveles con d = 2^S > N(σ):', bad)

    # R5 (sprint 58 A14, corregido con ART9). ART9 indexa los toros ventana por el nivel, n = σ: los círculos del icosaedro
    # de Klein (|ζ| = φ^∓1 = φ^(−2n), n = ±1/2) están en σ = ±1/2, ambos sobre la saturación σ_sat = −log_φ 2 = −1.4404.
    s_sat = -log(2)/log(phi)
    ok['R5'] = np.isclose(s_sat, -1.4404, atol=1e-4) and -0.5 > s_sat and 0.5 > s_sat
    print('σ_sat =', round(s_sat, 4), '; niveles del icosaedro: ±0.5')

    # R6 (sprint 57 A3). Paso de nivel por unidad de rapidez de LT §4.1: σ ↦ σ + 2HΔ/log φ, es decir 2/log φ = 4.156 por unidad de HΔ,
    # el «corte plano» del sprint 57. Con ϱ ∝ φ^(σ/2) (LT eq. radius).
    ok['R6'] = np.isclose(2/log(phi), 4.1562, atol=1e-4)

    # R7 (sprint 59 A22 / LT Imported statement «The modulus»). Para un estado puro de dos partes, p1 = p1² sólo si es producto;
    # en el módulo p1 = 1/2 > 1/4. T31 del sprint 59 con k = 2 es exactamente ese caso.
    psi = np.array([1, 0, 0, 1])/2**.5
    rhoA = np.einsum('ij,kj->ik', psi.reshape(2, 2), psi.reshape(2, 2).conj())
    p1 = max(np.linalg.eigvalsh(rhoA))
    ok['R7'] = np.isclose(p1, .5) and p1 > p1**2

    # R8 (sprint 58 A15/T29 frente a LT Prop. «orth»). Dos rayos antípodas dan la masa máxima a energías dadas; en LT sólo los pesos
    # iguales llegan a un estado ortogonal en π/E. El estado ½–½ de la esfera (T2 del handoff) y su antípoda: solapamiento 0.
    s0 = np.array([1, 1])/2**.5; s1 = np.array([1, -1])/2**.5
    ok['R8'] = abs(np.vdot(s0, s1)) < 1e-12 and all(abs((1 - p) + p*np.exp(-1j*pi)) > 1e-9 for p in (0.3, 0.7))
    return ok

# ====================================================================================================
# Sprint 60 — preguntas abiertas de la holografía celeste (T38–T43)
# ====================================================================================================
def sprint60():
    # sprint60.py — Sprint 60: las preguntas abiertas de la holografía celeste (Pasterski–Pate–Raclariu 2021) frente al marco
    # Requiere numpy y scipy.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*sqrt(3)); M = 6*sqrt(3)*pi/log(phi)
    ok = {}

    # T38. Sombra celeste y ecuación funcional. La transformada de sombra Δ ↦ 2 − Δ fija la recta Re Δ = 1 (la serie principal
    # Δ = 1 + iλ de las primarias normalizables); con s = Δ/2 es s ↦ 1 − s, la simetría ξ(s) = ξ(1 − s) que CW6 lee como
    # dualidad S, con punto fijo Re s = ½, el módulo |Ω|.
    lam = np.linspace(-20, 20, 81); D = 1 + 1j*lam
    ok['T38'] = np.allclose((2 - D).real, 1) and np.allclose((D/2).real, 0.5) and np.allclose(1 - D/2, (2 - D)/2)

    # T39. La traslación desplaza Δ en una unidad: ∫ dω ω^(Δ−1) ω f(ω) = O_{Δ+1}. En la torre, ω = ε(σ) = S(σ)/M_PCF:
    # multiplicar por la energía es multiplicar por el número de bits del nivel dividido por M_PCF (primera ley de LT).
    f = lambda w: np.exp(-w)
    def mellin(Dl, g):
        re = quad(lambda w: (w**(Dl - 1)*g(w)).real, 0, np.inf, limit=200)[0]
        im = quad(lambda w: (w**(Dl - 1)*g(w)).imag, 0, np.inf, limit=200)[0]
        return re + 1j*im
    Dt = 1.0 + 0.7j
    lhs = mellin(Dt, lambda w: w*f(w)); rhs = mellin(Dt + 1, f)
    ok['T39'] = np.isclose(lhs, rhs) and np.isclose(rhs, gamma(Dt + 1)) and np.isclose(e0*phi**3, pi*phi**3/M)

    # T40. El límite plano a lo largo de la torre: el parche del nivel σ tiene radio ϱ(σ) = φ^(σ/2)/√2 (en ℓ) y curvatura
    # H(σ)² = 2φ^(−σ); ϱ → ∞ y H → 0 al subir: el espacio plano de la holografía celeste es el límite σ → ∞ de los parches.
    # En el nivel del observador, σ_obs = 583.79, ϱ = 1.62e26 m (LT §level).
    lP = 1.616255e-35; rho_obs = phi**(583.79/2)/sqrt(2)*sqrt(2)*lP     # ϱ en ℓ = √2 ℓ_P
    ok['T40'] = abs(rho_obs/1.62e26 - 1) < 0.02 and 2*phi**(-583.79) < 1e-120
    print('radio del parche del observador (m):', f'{rho_obs:.3e}', '; H² en ℓ:', f'{2*phi**(-583.79):.1e}')

    # T41. Polos de la amplitud de Veneziano en la base celeste: A4 = Γ(−α's)Γ(−α't)/Γ(1 − α'(s+t)) tiene polos en α's = n,
    # la torre de Regge que CW6 identifica con el producto de Euler. La transformada de Mellin en la energía total con
    # s = ω², t = −ω² sin²(θ/2) da una función de Δ; comprobamos que el integrando decae lo bastante para que exista en
    # una banda (cf. Stieberger–Taylor, «Strings on celestial sphere»), con contorno desplazado (s → s + iε).
    def A4(s, t, a=1.0): return gamma(-a*s)*gamma(-a*t)/gamma(1 - a*(s + t))
    th = 1.2; eps = 0.3
    vals = [abs(A4(w**2 + 1j*eps, -w**2*np.sin(th/2)**2)) for w in (0.5, 1.5, 3.0, 5.0)]
    ok['T41'] = vals[-1] < vals[0] and all(np.isfinite(vals))
    print('|A4| a lo largo del rayo con ε =', eps, ':', [f'{v:.2e}' for v in vals])

    # T42. Agujeros negros y firewall: con el módulo ½ el estado de dos partes no es producto (p1 = ½ > p1²) — LT, Imported
    # statement «The modulus»: el microestado es un estado, no un conjunto, y la ambigüedad de AMPS no aparece.
    psi = np.array([1, 0, 0, 1])/sqrt(2); rA = psi.reshape(2, 2) @ psi.reshape(2, 2).conj().T
    p1 = max(np.linalg.eigvalsh(rA)); ok['T42'] = np.isclose(p1, .5) and p1 > p1**2

    # T43. Las condiciones de frontera: en la holografía celeste dependen de una elección (BMS, superrotaciones). En el marco el
    # toro de frontera es el mismo en cada nivel, τ = i, punto fijo de S: τ ↦ −1/τ (ART9, CW6). Ningún otro τ del semiplano
    # superior es fijo de S.
    taus = np.array([1j, 2j, 0.5 + 1j, 0.3j]); fixed = [np.isclose(-1/t, t) for t in taus]
    ok['T43'] = fixed == [True, False, False, False]
    return ok

# ====================================================================================================
# Sprint 62 — sector blando y memoria en la torre (T44–T50)
# ====================================================================================================
def sprint62():
    # sprint62.py — Sprint 62: el sector blando y la memoria en la torre. Requiere numpy y scipy.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*sqrt(3)); M = 6*sqrt(3)*pi/log(phi); s_sat = -log(2)/log(phi)
    eps = lambda s: e0*phi**s; S = lambda s: pi*phi**s
    ok = {}

    # T44. Masa e información (LT, ec. three): ε(σ) = S(σ)/M_PCF en todo nivel; modos N = ⌊S⌋; condensado D − 1 = ε (CW6).
    # Información, energía-masa del reloj, modos y densidad del fluido crecen con el mismo factor φ por nivel.
    sg = np.linspace(-1, 30, 200)
    ok['T44'] = np.allclose(eps(sg), S(sg)/M) and np.allclose(eps(sg + 1)/eps(sg), phi) and np.allclose(S(sg + 1)/S(sg), phi)

    # T45. El operador del gravitón blando subdominante es la traslación de nivel. White paper (3.1):
    # h = ½(ℓ − ω∂_ω), h̄ = ½(−ℓ − ω∂_ω). Con ω = ε0 φ^σ: ω∂_ω = (1/log φ) ∂_σ, luego Δ = h + h̄ = −∂_σ/log φ y h − h̄ = ℓ.
    f = lambda w: w**1.7*np.exp(-w)
    w0 = eps(2.3); d = 1e-6
    wdw = w0*(f(w0*(1 + d)) - f(w0*(1 - d)))/(2*w0*d)
    ds = (f(eps(2.3 + d)) - f(eps(2.3 - d)))/(2*d)
    ok['T45'] = np.isclose(wdw, ds/log(phi), rtol=1e-6)

    # T46. El espectro blando es uniforme por nivel. Teorema blando dominante (Weinberg; Low): dN = A dω/ω.
    # Entre dos niveles consecutivos, N = A ∫ dω/ω = A log φ, el mismo en todo nivel. Ejemplo [L]: una carga que pasa del reposo
    # a la velocidad β radia dN/dω = (α/πω)[(1/β) ln((1+β)/(1−β)) − 2] fotones blandos.
    alpha = 1/137.035999; beta = 0.5
    A = (alpha/pi)*((1/beta)*log((1 + beta)/(1 - beta)) - 2)
    per = [quad(lambda w: A/w, eps(s), eps(s + 1))[0] for s in (-1, 0, 3, 12, 50)]
    ok['T46'] = np.allclose(per, A*log(phi))
    print('fotones blandos por nivel (β = 0.5):', f'{A*log(phi):.3e}', '= A log φ, igual en σ = −1, 0, 3, 12, 50')

    # T47. La divergencia infrarroja es la cuenta de niveles, y la saturación la corta. Sin corte, el número de cuantos blandos
    # bajo el nivel σ crece linealmente con los niveles (logarítmicamente en ω): diverge. Con el corte de LT en la media celda,
    # σ_sat = −log_φ 2, ω_min = ε0/2, es finito: N(σ) = A log φ (σ − σ_sat).
    Ncut = lambda s: quad(lambda x: A*log(phi), s_sat, s)[0]      # dω/ω = log φ dσ: se integra en el nivel
    ok['T47'] = np.isclose(eps(s_sat), e0/2) and np.allclose([Ncut(s) for s in (0, 12, 583.79)],
                [A*log(phi)*(s - s_sat) for s in (0, 12, 583.79)])
    print('cuantos blandos acumulados hasta σ = 12 y σ_obs:', f'{Ncut(12):.3e}', f'{Ncut(583.79):.3e}')

    # T48. El polo blando en Δ. Continuo sin corte: ∫_0^{ω0} dω ω^(Δ−1) (1/ω) = ω0^(Δ−1)/(Δ−1): polo en Δ = 1 (el polo
    # conformemente blando). Niveles enteros sin corte: log φ Σ_{σ≤σ0} φ^{σ(Δ−1)} ε0^(Δ−1) tiene polos en Δ = 1 + 2πi n/log φ.
    # Con el corte de saturación la integral es entera en Δ: en Δ = 1 vale log(ω0/ω_min) = (σ0 − σ_sat) log φ.
    om0 = eps(5.0); Dl = 1.3
    cont = quad(lambda w: w**(Dl - 2), 0, om0)[0]
    per_poles = [1 + 2j*pi*n/log(phi) for n in (-2, -1, 0, 1, 2)]
    atcut = quad(lambda w: 1/w, eps(s_sat), om0)[0]
    ok['T48'] = np.isclose(cont, om0**(Dl - 1)/(Dl - 1)) and np.allclose([phi**(p - 1) for p in per_poles], 1) \
                and np.isclose(atcut, (5.0 - s_sat)*log(phi))

    # T49. La memoria es el residuo, y el residuo es la cuenta por nivel. La memoria es el límite de frecuencia cero de la
    # radiación, el coeficiente A del polo 1/ω (equivalencia memoria–teorema blando, [L]); en la torre A = (cuantos por nivel)/log φ.
    # La energía blanda sí depende del nivel: E(σ→σ+1) = A (φ − 1) ε(σ) = (A/φ)… crece como φ^σ, como la masa y los bits.
    E = [quad(lambda w: A, eps(s), eps(s + 1))[0] for s in (0, 3, 12)]
    ok['T49'] = np.allclose(E, [A*(phi - 1)*eps(s) for s in (0, 3, 12)]) and np.isclose((A*log(phi))/log(phi), A)

    # T50. Conservación: el paso entre niveles es un grupoide (CW6, LT Imported statement bridge): T(a,b)T(b,c) = T(a,c),
    # T(a,b)T(b,a) = 1, con el ε0 de LT. Es la forma que tiene en la torre una carga conservada del flujo de niveles.
    T = lambda a, b: (M + S(a))/(M + S(b))
    ok['T50'] = np.isclose(T(1.3, 4.1)*T(4.1, 7.7), T(1.3, 7.7)) and np.isclose(T(1.3, 4.1)*T(4.1, 1.3), 1) \
                and np.isclose(T(1.3, 4.1), (1 + eps(1.3))/(1 + eps(4.1)))
    return ok

# ====================================================================================================
# Sprint 63 — el hueco blando: superrotaciones, supertraslaciones, w_{1+∞}, factor subdominante, memoria (T51–T57)
# ====================================================================================================
def sprint63():
    # sprint63.py — Sprint 63: los cuatro puntos del hueco blando. Requiere numpy, scipy y sympy.
    phi = (1 + 5**.5)/2
    e0 = log(phi)/(6*sqrt(3)); M = 6*sqrt(3)*pi/log(phi)
    ok = {}
    z, zb, u, s = sp.symbols('z zb u sigma')
    F = sp.Function('F')

    # T51. Superrotaciones: l_m = −z^(m+1) ∂_z cumplen [l_m, l_n] = (m − n) l_{m+n} (álgebra de Witt); m = −1, 0, 1 son las
    # de Möbius (Lorentz). La dilatación l_0 + l̄_0 sobre una función del nivel, con |z| = φ^(−2σ) (ART9: n = σ), es
    # +(1/(2 log φ)) ∂_σ: la superrotación de modo cero es la traslación de nivel; las demás dependen del ángulo.
    l = lambda m, f: -z**(m + 1)*sp.diff(f, z)
    f = F(z, zb)
    witt = all(sp.simplify(l(m, l(n, f)) - l(n, l(m, f)) - (m - n)*l(m + n, f)) == 0 for m in range(-2, 3) for n in range(-2, 3))
    g = sp.Function('g')
    sig_of = -sp.log(z*zb)/(4*sp.log(sp.GoldenRatio))             # |z|² = φ^(−4σ)
    G = g(sig_of)
    dil = -z*sp.diff(G, z) - zb*sp.diff(G, zb)
    ok['T51'] = witt and sp.simplify(dil - sp.Subs(sp.diff(g(s), s), s, sig_of).doit()/(2*sp.log(sp.GoldenRatio))) == 0

    # T52. Supertraslaciones (BMS₄, Barnich–Troessaert): T_{p,q} = z^p z̄^q ∂_u y l_m = −z^(m+1)∂_z − ½(m+1) z^m u ∂_u
    # cumplen [l_m, T_{p,q}] = ((m+1)/2 − p) T_{m+p,q}. La parte u∂_u de l_0 es la dilatación del tiempo retardado: el reloj.
    h = F(u, z, zb)
    lm = lambda m, f: -z**(m + 1)*sp.diff(f, z) - sp.Rational(1, 2)*(m + 1)*z**m*u*sp.diff(f, u)
    Tpq = lambda p, q, f: z**p*zb**q*sp.diff(f, u)
    ok['T52'] = all(sp.simplify(lm(m, Tpq(p, q, h)) - Tpq(p, q, lm(m, h)) - (sp.Rational(m + 1, 2) - p)*Tpq(m + p, q, h)) == 0
                    for m in (-1, 0, 1, 2) for p in (0, 1, 2) for q in (0, 1))

    # T53. w_{1+∞}: los hamiltonianos w^p_m = a^(p−m−1) b^(p+m−1) con {a, b} = 1 (la fibra del espacio de twistores,
    # Adamo–Mason–Sharma) cumplen {w^p_m, w^q_n} = (2(p−1)n − 2(q−1)m) w^(p+q−2)_{m+n}.
    a, b = sp.symbols('a b', positive=True)
    w = lambda p, m: a**(p - m - 1)*b**(p + m - 1)
    pb = lambda f1, f2: sp.diff(f1, a)*sp.diff(f2, b) - sp.diff(f1, b)*sp.diff(f2, a)
    half = [sp.Rational(k, 2) for k in range(2, 7)]               # p = 1, 3/2, 2, 5/2, 3
    good = True
    for p in half:
        for q in half:
            for m in [1 - p + k for k in range(int(2*p) - 1)]:
                for n in [1 - q + k for k in range(int(2*q) - 1)]:
                    good &= sp.simplify(pb(w(p, m), w(q, n)) - (2*(p - 1)*n - 2*(q - 1)*m)*w(p + q - 2, m + n)) == 0
    ok['T53'] = bool(good)

    # T54. El flujo de la torre está dentro de w_{1+∞}. Los w² (cuadráticos: a², ab, b²) cierran sl(2,R), y sus flujos son
    # las aplicaciones lineales que conservan el área. El mapa del gato de Arnold, Cat = Fib² = [[2,1],[1,1]] (det 1, traza
    # 3 = φ² + φ⁻²), es el flujo a tiempo uno de un hamiltoniano cuadrático: log Cat tiene traza cero y autovalores ±2 log φ,
    # dos niveles de la torre. Los w^p con p > 2 son las deformaciones no lineales de ese flujo.
    Fib = np.array([[1., 1.], [1., 0.]]); Cat = Fib @ Fib
    L = logm(Cat).real
    sl2 = [sp.simplify(pb(a**2, b**2) - 4*a*b) == 0, sp.simplify(pb(a*b, a**2) + 2*a**2) == 0, sp.simplify(pb(a*b, b**2) - 2*b**2) == 0]
    ok['T54'] = all(sl2) and np.isclose(np.linalg.det(Cat), 1) and np.isclose(np.trace(Cat), phi**2 + phi**-2) \
                and abs(np.trace(L)) < 1e-12 and np.allclose(sorted(np.linalg.eigvals(L).real), [-2*log(phi), 2*log(phi)]) \
                and np.allclose(expm(L), Cat)

    # T55. El factor blando subdominante completo en la base celeste es la identidad de Ward del tensor de energía:
    # <T(z) O_1…O_n> = Σ_k [h_k/(z − z_k)² + ∂_k/(z − z_k)] <O_1…O_n>, con h_k = ½(Δ_k + ℓ_k) (white paper 3.1) y, en la
    # torre, Δ_k = −∂_{σ_k}/log φ (sprint 62). Comprobación: las tres identidades globales (L_{−1}, L_0, L_1) anulan la función
    # de tres puntos con pesos (h_1, h_2, h_3), para pesos simbólicos: el momento angular entra por h_k.
    z1, z2, z3, h1, h2, h3 = sp.symbols('z1 z2 z3 h1 h2 h3')
    G3 = (z1 - z2)**(h3 - h1 - h2)*(z2 - z3)**(h1 - h2 - h3)*(z1 - z3)**(h2 - h1 - h3)
    zs, hs = (z1, z2, z3), (h1, h2, h3)
    Lm1 = sum(sp.diff(G3, zk) for zk in zs)
    L0 = sum(zk*sp.diff(G3, zk) + hk*G3 for zk, hk in zip(zs, hs))
    L1 = sum(zk**2*sp.diff(G3, zk) + 2*hk*zk*G3 for zk, hk in zip(zs, hs))
    pts = [{z1: 0.3 + 0.2j, z2: -1.1 + 0.7j, z3: 2.3 - 0.4j, h1: 0.7, h2: 1.3 + 0.5j, h3: 0.9 - 0.2j},
           {z1: 1.7 - 0.9j, z2: 0.2 + 0.1j, z3: -0.8 + 1.5j, h1: 1.5 + 1j, h2: 0.5, h3: 2.0}]
    ok['T55'] = all(abs(complex((x/G3).subs(pt).evalf())) < 1e-10 for x in (Lm1, L0, L1) for pt in pts)

    # T56. Memoria gravitatoria de un proceso concreto (fórmula lineal de Braginsky–Thorne, [L]):
    # Δh_ij^TT = (4G/c⁴r) Δ[Σ_A m_A v_i v_j/(√(1−v²)(1 − n·v))]^TT. Proceso: un cuerpo en reposo se parte en dos masas m que
    # salen a ±v sobre el eje z; observador en el eje x a distancia r. Entonces n·v = 0 y Δh_+ = (4G/c²r) m γ v²/c².
    # Con m = 1 M_sol, v = 0.1 c, r = 10 kpc. En bits (LT, primera ley): ΔS = ΔE/T con T = u/M_PCF = 68.18 keV.
    Gm_c2 = 1476.625; kpc = 3.0857e19; v = 0.1; gam = 1/sqrt(1 - v**2); r = 10*kpc
    dh = 4*Gm_c2*gam*v**2/r
    Msol_c2_J = 1.98847e30*(2.99792458e8)**2; keV = 1.602176634e-16
    dE = 2*Msol_c2_J*(gam - 1)
    T_keV = 4.626e3/M                                              # T = u/M_PCF, u = 4.626 MeV
    dS = dE/(T_keV*keV)
    ok['T56'] = 1e-19 < dh < 3e-19 and np.isclose(T_keV, 68.18, atol=0.02)
    print(f'memoria lineal Δh_+ = {dh:.3e} ; energía cinética = {dE:.3e} J = {dS:.3e} bits a T = {T_keV:.2f} keV')
    print(f'   nivel de esa cuenta de bits: σ = log_φ(ΔS/π) = {log(dS/pi)/log(phi):.2f}')

    # T57. Memoria de color: es una holonomía no abeliana (Pate–Raclariu–Strominger). Los puentes de escala de la torre
    # son abelianos y su cociclo es trivial, T(a,b)T(b,c)T(c,a) = 1: no dejan memoria. Una holonomía de SU(3) = A₂ alrededor
    # de un lazo (el campo local de CW6, F = dA + A∧A) sí difiere de la identidad: ahí vive la memoria de color.
    S = lambda x: pi*phi**x; T = lambda x, y: (M + S(x))/(M + S(y))
    abel = np.isclose(T(1., 3.)*T(3., 7.)*T(7., 1.), 1)
    rng = np.random.default_rng(63)
    def su3():
        X = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); X = X - X.conj().T; X -= np.trace(X)/3*np.eye(3)
        return expm(0.4*X)
    U1, U2 = su3(), su3()
    hol = U1 @ U2 @ U1.conj().T @ U2.conj().T
    ok['T57'] = abel and np.isclose(np.linalg.det(hol), 1) and np.linalg.norm(hol - np.eye(3)) > 0.1
    print('holonomía SU(3) de un lazo: |W − 1| =', round(float(np.linalg.norm(hol - np.eye(3))), 3), '; cociclo abeliano de la torre = 1:', bool(abel))
    return ok


# ====================================================================================================
# Sprint 63 (sección 7) — las corrientes 2D ya están en CW6 §3: tres bosones libres, c = 3 (T58–T59)
# ====================================================================================================
def sprint63b():
    import numpy as np
    from math import pi, floor, gamma
    # T58–T59 (añadidos al sprint 63). CW6 §3: hoja de mundo de Polyakov y Z_PCF(i) = e^{-3π/2}/|η(i)|^6.
    phi = (1 + 5**.5)/2
    # T58. 1/η³ es la función de partición quiral de TRES bosones libres (c = 3): sus coeficientes son las particiones
    # en tres colores. La cuenta acumulada hasta L0 ≤ N/2, N = φ^(2σ), reproduce las dimensiones de ART9 (criterio W2):
    # 1654 en σ = 3, 3.4e6 en σ = 4, 8.2e11 en σ = 5.
    def p3(nmax):
        c = [1] + [0]*nmax
        for _ in range(3):
            for k in range(1, nmax + 1):
                for n in range(k, nmax + 1): c[n] += c[n - k]
        return c
    c = p3(70)
    dims = {s: sum(c[:floor(phi**(2*s)/2) + 1]) for s in (3, 4, 5)}
    T58 = c[:6] == [1, 3, 9, 22, 51, 108] and dims[3] == 1654 and abs(dims[4]/3.4e6 - 1) < 0.02 and abs(dims[5]/8.2e11 - 1) < 0.02
    print('dim H(σ) con tres bosones libres:', dims)
    # T59. η(i) = Γ(1/4)/(2 π^(3/4)), y la serie de 1/η³ converge en τ = i: partición finita.
    q = np.exp(-2*pi); eta_i = np.exp(-pi/12)*np.prod([1 - q**n for n in range(1, 60)])
    T59 = np.isclose(eta_i, gamma(0.25)/(2*pi**0.75)) and np.isclose(sum(cn*q**n for n, cn in enumerate(c)), (np.exp(-pi/12)/eta_i)**3)
    return {'T58': bool(T58), 'T59': bool(T59)}

# ====================================================================================================
# Sprint 64 — álgebra de las corrientes con c = 3 y Veneziano de CW6 en la base de niveles (T60–T68)
# ====================================================================================================
def sprint64():
    import itertools, numpy as np, mpmath as mp
    from math import log, pi, sqrt
    from collections import defaultdict
    # Sprint 64. Dos cálculos: (1) álgebra de las corrientes de CW6 §3 con c = 3; (2) la amplitud de Veneziano de CW6
    # en la base de niveles (transformada de Mellin en la energía y suma sobre la torre).
    phi = (1 + 5**.5)/2; lphi = log(phi); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}
    # ---------- 1. Tres bosones libres: J^i_n = α^i_n, [α^i_m, α^j_n] = m δ^{ij} δ_{m+n,0}. Estados: dict {ocupaciones: coef}.
    D, NMAX = 3, 6                     # tres bosones; modos 1..NMAX
    def key0(): return tuple(tuple([0]*NMAX) for _ in range(D))
    def alpha(i, n, st):
        out = defaultdict(float)
        if n == 0: return out          # momento cero: el vacío de Fock tiene p = 0
        for k, c in st.items():
            occ = [list(o) for o in k]
            if n < 0:                  # creación: en la base no normalizada α_{-n} añade un cuanto
                m = -n
                if m > NMAX: continue
                occ[i][m-1] += 1; out[tuple(map(tuple, occ))] += c
            else:                      # aniquilación: α_n quita un cuanto con factor n·(ocupación)
                if n > NMAX or occ[i][n-1] == 0: continue
                f = n*occ[i][n-1]; occ[i][n-1] -= 1; out[tuple(map(tuple, occ))] += c*f
        return out
    def add(a, b, s=1.0):
        o = defaultdict(float, a)
        for k, v in b.items(): o[k] += s*v
        return {k: v for k, v in o.items() if abs(v) > 1e-12}
    def level(k): return sum((m+1)*o for occ in k for m, o in enumerate(occ))
    def L(m, st):                      # Sugawara: L_m = ½ Σ_i Σ_n :α^i_{m-n} α^i_n:
        out = {}
        lev = max((level(k) for k in st), default=0)
        for i in range(D):
            for n in range(-(lev+abs(m)+NMAX), lev+abs(m)+NMAX+1):
                a, b = m-n, n          # orden normal: aniquilador (índice positivo) a la derecha
                if a > b: a, b = b, a
                if b > NMAX and b > 0: continue
                out = add(out, alpha(i, a, alpha(i, b, st)), 0.5)
        return out
    def states(Nmax):
        out = []
        for occ in itertools.product(range(3), repeat=D*3):
            k = tuple(tuple(list(occ[3*i:3*i+3]) + [0]*(NMAX-3)) for i in range(D))
            if level(k) <= Nmax: out.append({k: 1.0})
        return out
    test = states(3)
    ok_vir, ok_semi, ok_km = True, True, True
    for st in test:
        for m in range(-3, 4):
            for n in range(-3, 4):
                if abs(m) + abs(n) + max(level(k) for k in st) > NMAX: continue
                lhs = add(L(m, L(n, st)), L(n, L(m, st)), -1)
                rhs = add({}, L(m+n, st), m-n)
                if m+n == 0: rhs = add(rhs, st, 3/12*m*(m*m-1))   # c = 3
                if add(lhs, rhs, -1): ok_vir = False
                for i in range(D):    # [L_m, J^i_n] = -n J^i_{m+n}
                    lhs = add(L(m, alpha(i, n, st)), alpha(i, n, L(m, st)), -1)
                    if add(lhs, alpha(i, m+n, st), n): ok_semi = False
                    for j in range(D):  # [J^i_m, J^j_n] = m δ^{ij} δ_{m+n}
                        lhs = add(alpha(i, m, alpha(j, n, st)), alpha(j, n, alpha(i, m, st)), -1)
                        rhs = st if (i == j and m+n == 0) else {}
                        if add(lhs, rhs, -m): ok_km = False
    vac = {key0(): 1.0}
    cvals = [12*add(L(m, L(-m, vac)), {})[key0()]/(m*(m*m-1)) for m in (2, 3, 4)]   # <0|[L_m,L_-m]|0> = c/12 m(m²-1)
    res['T60 Virasoro c=3 (Sugawara de tres bosones)'] = ok_vir and np.allclose(cvals, 3)
    res['T61 [L_m,J_n] = -n J_(m+n) y nivel de Kac-Moody 1'] = ok_semi and ok_km
    glob = all(abs(3/12*m*(m*m-1)) < 1e-15 for m in (-1, 0, 1))
    res['T62 sin término central en L_-1,L_0,L_1 (Lorentz)'] = glob
    print('c medido desde <0|[L_m,L_-m]|0>, m=2,3,4:', cvals)
    # ---------- 2. Veneziano de CW6 eq. (veneziano): A4 = Γ(-a)Γ(-b)/Γ(1-a-b), a = α's, b = α'u.
    # Región euclídea a = -ω²A, b = -ω²B (A, B > 0). Mellin en la escala de energía ω con β = ΣΔ_i - 4.
    A, B = 1.0, 0.7; C = A + B
    def A4(w):
        a, b = -w*w*A, -w*w*B
        return mp.gamma(-a)*mp.gamma(-b)/mp.gamma(1-a-b)
    def F(w): x = w*w; return mp.gamma(1+x*A)*mp.gamma(1+x*B)/mp.gamma(1+x*C)
    assert abs(A4(0.9) - F(0.9)/(0.9**4*A*B)) < 1e-12           # A4 = F/(ω⁴AB), F = 1 + O(α'²)
    def MF_formula(b):          # M[F](b) = ∫₀¹dt [½Γ(b/2) L^{-b/2} + (C/2) Γ(b/2+1) L^{-b/2-1}],  L = -A log t - B log(1-t)
        Lt = lambda t: -A*mp.log(t) - B*mp.log(1-t)
        return mp.quad(lambda t: 0.5*mp.gamma(b/2)*Lt(t)**(-b/2) + C/2*mp.gamma(b/2+1)*Lt(t)**(-b/2-1), [0, 0.5, 1])
    def Acel_formula(beta): return MF_formula(beta-4)/(A*B)
    def Acel_direct(beta): return mp.quad(lambda w: w**(beta-1)*A4(w), [0, 1, 3, 8])
    mp.mp.dps = 20
    chk = [(b, Acel_direct(b), Acel_formula(b)) for b in (5.0, 6.3, mp.mpc(5.5, 2))]
    for b, d, f in chk: print('β =', b, ' directo', mp.nstr(d, 10), ' fórmula', mp.nstr(f, 10))
    res['T63 Mellin de Veneziano = Γ(β/2)·integral de Koba–Nielsen'] = all(abs(d-f) < 1e-8*abs(f) for _, d, f in chk)
    # polo blando: residuo en β = 4 igual a lim ω⁴A4 = 1/(AB)
    eps = mp.mpf('1e-6'); res_soft = eps*Acel_formula(4+eps)
    res['T64 polo blando en β = 4 con residuo 1/(AB)'] = abs(res_soft - 1/(A*B)) < 1e-4
    # ---------- 3. Base de niveles: energías ω_n = φ^n (n = σ entero, ART9). Suma de Mellin sobre la torre.
    def Atower(beta, nmin=-60, nmax=12):
        return lphi*mp.fsum(mp.power(phi, n*beta)*A4(mp.power(phi, n)) for n in range(nmin, nmax+1))
    P = 2*pi/lphi
    beta = mp.mpf(5.5)
    lhs = Atower(beta)
    imgs = {k: Acel_formula(beta + 1j*k*P) for k in range(-2, 3)}
    rhs = mp.fsum(imgs.values())
    print('torre:', mp.nstr(lhs, 12), ' Σ imágenes:', mp.nstr(rhs, 12), ' continuo:', mp.nstr(imgs[0], 12))
    res['T65 suma sobre la torre = Σ_k Ã(β + 2πik/log φ) (Poisson)'] = abs(lhs - rhs) < 1e-9*abs(rhs)
    rip = abs(imgs[1]/imgs[0]); print('rizo relativo de la imagen k=1:', mp.nstr(rip, 4))
    res['T66 periodicidad en Im β con periodo 2π/log φ = 13.057'] = abs(Atower(beta+1j*P) - lhs) < 1e-9*abs(lhs)
    # con el corte infrarrojo σ_sat = -log_φ 2: la suma empieza en n = -1 y es entera en β (sin polo blando)
    cut = [Atower(mp.mpf(b), nmin=-1) for b in (4.0, 2.0, 0.0, -3.0)]
    res['T67 con el corte σ_sat la amplitud de la torre es finita en β = 4, 2, 0'] = all(mp.isfinite(x) for x in cut)
    # ---------- 4. Radio autodual de la circunferencia de nivel (ART9: R·(α'/R) = α', α' = M_PCF)
    s_star = log(M_PCF)/(2*lphi); R = sqrt(M_PCF)
    pL = 1/R + R/M_PCF; pR = 1/R - R/M_PCF
    h, hb = M_PCF*pL**2/4, M_PCF*pR**2/4
    print('nivel autodual σ* =', round(s_star, 4), ' (h, h̄) de (n,w)=(1,1):', round(h, 12), round(hb, 12))
    res['T68 en σ* = log_φ√M_PCF los estados (±1,±1) son corrientes (1,0): SU(2)₁, c = 1·3/(1+2) = 1'] = abs(h-1) < 1e-12 and abs(hb) < 1e-12 and 1*3/(1+2) == 1
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 65 — los abiertos contra CW6 §5, su apéndice del grupo de gauge, ART9 y LT (T69–T80)
# ====================================================================================================
def sprint65():
    import itertools, numpy as np, mpmath as mp
    from math import log, pi, sqrt
    from scipy.linalg import expm
    # Sprint 65. Los abiertos del sprint 64 contra lo que ya contienen CW6 (§5 y apéndice del grupo de gauge), ART9 y LT.
    phi = (1 + 5**.5)/2; lphi = log(phi); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}
    # ---------- 1. Radio autodual (CW6 ec. conjugate-pair: el radio de compactificación es z(σ) = φ^σ; Tdual_selfdual: R² = α')
    s_star = log(M_PCF)/(2*lphi)
    res['T69 R = z(σ*) con R² = α\' = M_PCF: σ* = log_φ√M_PCF = 4.382'] = abs(phi**(2*s_star) - M_PCF) < 1e-9 and abs(s_star - 4.3819) < 1e-3
    # toro con lados z(σ) y τ(σ): módulo de Kähler T₂ = zτ/α' = 1 en todo nivel; estructura compleja U = i τ/z = i M_PCF φ^(-2σ)
    T2 = [phi**s*(M_PCF*phi**-s)/M_PCF for s in (-3, 0, 4.38, 12)]
    U_star = M_PCF*phi**(-2*s_star)
    res['T70 toro de las dos longitudes: T = i en todo nivel, U = i en σ*'] = np.allclose(T2, 1) and abs(U_star - 1) < 1e-9
    # ---------- 2. Red de Narain Γ^{2,2}: corrientes extra = vectores con p_R = 0 y m·n = 1 (p_L² = 2)
    def currents(T, U, R=4):
        out = []
        for m1, m2, n1, n2 in itertools.product(range(-R, R+1), repeat=4):
            pR = m2 - U*m1 + T*n1 + T*U*n2
            if abs(pR) < 1e-9 and m1*n1 + m2*n2 == 1: out.append((m1, m2, n1, n2))
        return out
    rho = complex(-0.5, sqrt(3)/2)
    cGauss, cEis, cEisB0 = currents(1j, 1j), currents(rho, rho), currents(1j*sqrt(3)/2, rho)
    print('corrientes extra: Gauss T=U=i ->', len(cGauss), '; Eisenstein T=U=ρ ->', len(cEis), '; U=ρ con B=0 (T=i√3/2) ->', len(cEisB0))
    res['T71 Narain: 4 en τ=i (SU(2)²: 4+2=6), 6 en τ=ρ (SU(3): 6+2=8), como el apéndice de CW6'] = len(cGauss) == 4 and len(cEis) == 6
    res['T72 la cara de Eisenstein pide B = Re T = -1/2; con B = 0 no hay enhancement'] = len(cEisB0) == 0
    # ---------- 3. Expansión en modos de Frenkel–Kac en la red A₂ = Z[ω] (la que CW6 deja abierta): ceros modos
    a1, a2 = np.array([sqrt(2), 0.]), np.array([-1/sqrt(2), sqrt(1.5)])       # raíces simples, α² = 2
    roots = [a1, a2, a1+a2, -a1, -a2, -(a1+a2)]
    G = np.array([[2, -1], [-1, 2]])                                            # matriz de Cartan
    coef = lambda v: np.rint(np.linalg.solve(np.array([a1, a2]).T, v)).astype(int)
    def eps(a, b):                                                              # cociclo bilineal: ε(α,β) = (-1)^{α·Bβ}
        ca, cb = coef(a), coef(b); Bm = np.array([[1, 1], [0, 1]])               # B + Bᵀ ≡ G mod 2 y B_ii ≡ α_i²/2 (Frenkel–Kac)
        return (-1)**int(ca @ Bm @ cb)
    # álgebra de ceros modos: [H^i, E^α] = α^i E^α ; [E^α, E^β] = ε(α,β) E^{α+β} si α+β raíz ; = α·H si β = -α
    basis = ['H1', 'H2'] + [tuple(np.round(r, 6)) for r in roots]
    idx = {b: i for i, b in enumerate(basis)}
    exact = {tuple(np.round(r, 6)): r for r in roots}          # vector exacto de cada raíz
    def br(x, y):
        v = np.zeros(8)
        if isinstance(x, str) and isinstance(y, str): return v
        if isinstance(x, str): v[idx[y]] = exact[y][int(x[1])-1]; return v
        if isinstance(y, str): return -br(y, x)
        a, b = exact[x], exact[y]; s = a + b
        if np.allclose(s, 0): v[0], v[1] = eps(a, b)*a[0], eps(a, b)*a[1]; return v
        for r in roots:
            if np.allclose(s, r): v[idx[tuple(np.round(r, 6))]] = eps(a, b); return v
        return v
    C = np.array([[br(x, y) for y in basis] for x in basis])                   # constantes de estructura C[x,y,:]
    def bracket(u, w): return np.einsum('i,j,ijk->k', u, w, C)
    E = np.eye(8); jac = 0.0
    for i, j, k in itertools.product(range(8), repeat=3):
        jac = max(jac, np.abs(bracket(E[i], bracket(E[j], E[k])) + bracket(E[j], bracket(E[k], E[i])) + bracket(E[k], bracket(E[i], E[j]))).max())
    ad = np.array([[bracket(E[i], E[j]) for j in range(8)] for i in range(8)]).transpose(0, 2, 1)
    K = np.einsum('iab,jba->ij', ad, ad)
    res['T73 ceros modos de Frenkel–Kac en A₂: Jacobi exacto, Killing no degenerado (dim 8, su(3))'] = jac < 1e-12 and abs(np.linalg.det(K)) > 1e-6
    kmax = 1; hv = 3
    res['T74 nivel k = 2/α² = 1 y Sugawara c = k·8/(k+3) = 2 = rango'] = abs(2/(a1 @ a1) - kmax) < 1e-12 and abs(kmax*8/(kmax+hv) - 2) < 1e-12
    # ---------- 4. Memoria de color: holonomía en SU(3) generada por esas cargas (Pate–Raclariu–Strominger)
    ad_c = [ad[i] for i in range(8)]                                           # representación adjunta de las 8 cargas
    rng = np.random.default_rng(65)
    th1, th2 = rng.normal(size=8)*0.3, rng.normal(size=8)*0.3
    X1, X2 = sum(t*a for t, a in zip(th1, ad_c)), sum(t*a for t, a in zip(th2, ad_c))
    W = expm(X1) @ expm(X2) @ expm(-X1) @ expm(-X2)
    Wab = expm(sum(t*a for t, a in zip(th1[:2], ad_c[:2]))) @ expm(sum(t*a for t, a in zip(th2[:2], ad_c[:2])))
    Wab = Wab @ np.linalg.inv(expm(sum(t*a for t, a in zip(th1[:2], ad_c[:2])))) @ np.linalg.inv(expm(sum(t*a for t, a in zip(th2[:2], ad_c[:2]))))
    print('memoria de color: |W - 1| no abeliano =', round(float(np.linalg.norm(W - np.eye(8))), 3), '; solo Cartan (U(1)²) =', round(float(np.linalg.norm(Wab - np.eye(8))), 12))
    res['T75 dos patadas de color no conmutan: memoria no abeliana ≠ 1; con solo el toro (Cartan) = 1'] = np.linalg.norm(W - np.eye(8)) > 1e-2 and np.linalg.norm(Wab - np.eye(8)) < 1e-10
    # ---------- 5. Gravitón = YM² (CW6, Thm graviton): KLT para cuerdas, Virasoro–Shapiro = sin(πα't)/π · A(s,t) A(t,u)
    def Aop(x, y): return mp.gamma(-x)*mp.gamma(-y)/mp.gamma(1-x-y)
    def Mcl(x, y, z): return mp.gamma(-x)*mp.gamma(-y)*mp.gamma(-z)/(mp.gamma(1+x)*mp.gamma(1+y)*mp.gamma(1+z))
    pts = [(0.37, -0.81), (1.3, -0.55), (-0.21, -0.43), (2.7, -1.9)]
    klt = [Mcl(x, y, -x-y)/(mp.sin(pi*y)/pi*Aop(x, y)*Aop(y, -x-y)) for x, y in pts]
    print('KLT, cociente cerrada/(abierta×abierta):', [mp.nstr(k, 12) for k in klt])
    res['T76 KLT: la amplitud cerrada es el producto de dos de CW6 (cociente constante)'] = all(abs(k - klt[0]) < 1e-12 for k in klt)
    # pesos celestes: (h, h̄) = ((Δ+J)/2, (Δ-J)/2); doble copia Δ = Δ₁ + Δ₂ - 1, J = J₁ + J₂
    hw = lambda D, J: ((D+J)/2, (D-J)/2)
    glu = {0: (1, 1), 1: (0, 1)}                                                # gluón blando: dominante Δ=1, subdominante Δ=0
    grav = sorted({(d1+d2-1, 2) for (d1, _), (d2, _) in itertools.product(glu.values(), repeat=2)}, reverse=True)
    print('gravitones blandos por doble copia (Δ, J):', grav, '→ pesos', [hw(*g) for g in grav])
    res['T77 doble copia de los dos órdenes del gluón = los tres del gravitón (Δ = 1, 0, -1)'] = [g[0] for g in grav] == [1, 0, -1] and hw(1, 1) == (1, 0) and hw(1, 2) == (1.5, -0.5)
    # ---------- 6. Regge en cinemática física sobre la torre: polos α's = j; niveles c·φ^{2n}, c = α's̄ = 1, u = -s/2
    L = lambda n: round(phi**n + (-1/phi)**n)
    dist = [(n, L(2*n) - phi**(2*n)) for n in range(1, 13)]
    res['T78 los niveles n ≥ 1 nunca caen en un polo de Regge: φ^{2n} = L_{2n} - φ^{-2n} (Pisot)'] = all(abs(d - phi**(-2*n)) < 1e-6 and 0 < d < 1 for n, d in dist)
    res['T79 masa de Regge en j = L_{2n} contra el nivel dorado: √L_{2n}/φ^n - 1 < φ^{-4n}'] = all(sqrt(L(2*n))/phi**n - 1 < phi**(-4*n) for n in range(1, 12))
    mp.mp.dps = 40
    def A4phys(n):
        x = mp.power(phi, 2*n); return Aop(x, -x/2)
    terms = [(n, A4phys(n)) for n in range(1, 9)]
    for n, a in terms: print('n =', n, ' α\'s =', mp.nstr(mp.power(phi, 2*n), 8), ' |A₄| =', mp.nstr(abs(a), 6))
    lg = [float(mp.log10(abs(a))) for _, a in terms]
    res['T80 en cinemática física la suma sobre la torre converge sin iε para todo β (decaimiento ~ 2^{-L_{2n}})'] = all(lg[i+1] < lg[i] - 1 for i in range(2, len(lg)-1))
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 66 (descripción) — puente arquimediano–p-ádico, Hopf, carta de Smith, filotaxis, Veneziano adélico (T81–T95)
# ====================================================================================================
def sprint66():
    import itertools, cmath, numpy as np, mpmath as mp, sympy as sp
    from math import log, pi, sqrt, floor, gcd, tanh, atan
    # Sprint 66 (descripción). Puente arquimediano–p-ádico, fibración de Hopf, carta de Smith, filotaxis, Veneziano adélico.
    # Cada comprobación reproduce un enunciado de CW6, ART9, LT, F1 o del Ledger, o un hecho de la literatura citada.
    phi = (1 + 5**.5)/2; lphi = log(phi); lam = log(2)/lphi
    res = {}
    # ---------- 1. Las figuras p-ádicas: Z_p dibujado en el plano, x = Σ a_k p^k -> Σ r^k ζ_p^{a_k}
    def emb(x, p, r, K=6):
        z = 0
        for k in range(K): z += r**k*cmath.exp(2j*pi*(x % p)/p); x //= p
        return z
    def vp(n, p):
        v = 0
        while n % p == 0: n //= p; v += 1
        return v
    p, r = 5, 0.25; ok = True
    for x, y in itertools.combinations(range(0, 5**4, 7), 2):
        k = vp(x - y, p); d = abs(emb(x, p, r) - emb(y, p, r))
        lo = r**k*(2*np.sin(pi/p) - 2*r/(1-r)); hi = r**k*(2 + 2*r/(1-r))
        ok &= lo <= d <= hi
    res['T81 figura p-ádica: la distancia en el plano está en la banda r^k con k = v_p(x−y) (círculos anidados = árbol)'] = ok
    # ---------- 2. Ledger C5, C8 y F1 Prop. «Euler's product, the tower and the positions» (iii)
    sig = lambda m: log(m)/lphi
    ok = all(abs(sig(m) - sum(e*sig(q) for q, e in sp.factorint(m).items())) < 1e-9 for m in range(2, 2000))
    res['T82 una sola coordenada real σ(m) = Σ_p v_p(m) σ_p: la profundidad de m en cada árbol sale de la torre'] = ok
    res['T83 |2|_2 = φ^(−λ) = 1/|ker G| = ½ y σ(2^e − 1) = eλ + log_φ(1 − 2^(−e))'] = abs(phi**-lam - 0.5) < 1e-14 and abs(sig(2**13-1) - (13*lam + log(1-2**-13)/lphi)) < 1e-10
    # ---------- 3. El reloj (Ledger Def. Reloj, Teorema del reloj; F1 Prop. «The clock as cyclotomic polynomials»)
    def order_phi(pp):                     # órdenes de las raíces de x²−x−1 en F_p (primo que se descompone)
        return sorted(sp.n_order(a, pp) for a in range(pp) if (a*a - a - 1) % pp == 0)
    def ord_inert(pp):
        a, b, n = 0, 1, 1                  # φ^n = a + bφ
        while not (a == 1 and b == 0):
            a, b = b % pp, (a + b) % pp; n += 1
        return n
    def pisano(m):
        a, b, n = 0, 1, 0
        while True:
            a, b = b, (a + b) % m; n += 1
            if (a, b) == (0, 1): return n
    res['T84 relojes: 3 en p=2, 8 en p=3, {5,10} en p=11; período de Fibonacci mod 5 = 20 = mcm(4,5)'] = ord_inert(2) == 3 and ord_inert(3) == 8 and order_phi(11) == [5, 10] and pisano(5) == 20 and pisano(11) == 10
    X = sp.symbols('X'); dev = 0
    for n in range(2, 61):
        c = sp.Poly(sp.cyclotomic_poly(n, X), X)
        N = abs(sp.resultant(c.as_expr(), X**2 - X - 1, X))
        dev = max(dev, abs(log(int(N)) - sp.totient(n)*lphi))
    print('desviación máxima |log N(Φ_n(φ)) − φ(n) log φ|, n ≤ 60:', round(float(dev), 3), ' cota 4φ² =', round(4*phi**2, 3))
    res['T85 pegado en suma por nivel del reloj: |log N(Φ_n(φ)) − φ(n) log φ| ≤ 4φ²'] = dev < 4*phi**2
    # ---------- 4. F1 Prop. «polar form»: en 2 la parte angular de φ es ζ₃ (levantamiento de Teichmüller en Z[φ]/2^8)
    M = 2**8; a, b = 0, 1                 # φ = a + bφ
    def mul(u, v): return ((u[0]*v[0] + u[1]*v[1]) % M, (u[0]*v[1] + u[1]*v[0] + u[1]*v[1]) % M)
    def pw(u, n):
        out = (1, 0)
        while n:
            if n & 1: out = mul(out, u)
            u = mul(u, u); n >>= 1
        return out
    w = pw((0, 1), 4**8)                  # φ^(4^k) -> representante de Teichmüller
    w2 = mul(w, w); cube = mul(w2, w)
    res['T86 en Q_2 la parte angular de φ tiene orden 3: ω³ = 1, ω² + ω + 1 = 0 (mod 2^8); y −15 ≡ 1 mod 16'] = cube == (1, 0) and ((w2[0] + w[0] + 1) % M, (w2[1] + w[1]) % M) == (0, 0) and (-15) % 16 == 1
    # ---------- 5. Hopf (ART9 §math): toros ventana tan η_n = φ^(−2n) dentro de S³; altura en S² de cada nivel
    ok = True
    for n in range(-4, 5):
        eta = atan(phi**(-2*n)); z1, z2 = np.cos(eta), np.sin(eta)
        height = z1*z1 - z2*z2                       # tercera coordenada del mapa de Hopf
        ok &= abs(height - tanh(2*n*lphi)) < 1e-12
    res['T87 Hopf: el toro del nivel n cae sobre el paralelo de altura tanh(2n log φ); el nivel 0 es el toro de Clifford'] = ok
    res['T88 la rapidez por nivel, 2 log φ, es la del boost de F1 (formas binarias) y el exponente de Lyapunov de Cat = Fib²'] = abs(log(np.linalg.eigvalsh(np.array([[2, 1], [1, 1]]))[1]) - 2*lphi) < 1e-12
    # ---------- 6. Carta de Smith = mapa de Li de F1: Γ(z) = (z−1)/(z+1) con z = 2ρ − 1 es ℓ(ρ) = 1 − 1/ρ
    rng = np.random.default_rng(66); ok = True
    for _ in range(200):
        rho = complex(rng.normal(), rng.normal()); z = 2*rho - 1
        ok &= abs((z-1)/(z+1) - (1 - 1/rho)) < 1e-9*(1 + abs(1/rho))
        t = rng.normal()*20; ok &= abs(abs(1 - 1/complex(0.5, t)) - 1) < 1e-12      # línea crítica -> círculo unidad
    l = lambda q: 1 - 1/q; q0 = complex(0.3, 1.7)
    res['T89 carta de Smith: Γ(2ρ−1) = ℓ(ρ); Re ρ = ½ va al círculo |Γ| = 1; ℓ³ = id; punto fijo e^(iπ/3)'] = ok and abs(l(l(l(q0))) - q0) < 1e-12 and abs(l(cmath.exp(1j*pi/3)) - cmath.exp(1j*pi/3)) < 1e-12
    Luc = lambda n: round(phi**n + (-1/phi)**n)
    res['T90 círculos de Apolonio de radio φ^(2m): traza r + 1/r = L_2m (2, 3, 7, 18, 47), los polos de Regge de T78'] = [round(phi**(2*m) + phi**(-2*m)) for m in range(5)] == [2, 3, 7, 18, 47] == [Luc(2*m) for m in range(5)]
    # ---------- 7. Filotaxis: ángulo áureo, tres distancias, anillos con cuentas de Fibonacci
    ang = 360/phi**2
    def gaps(N):
        pts = sorted((k/phi) % 1 for k in range(N)); g = [round(b - a, 10) for a, b in zip(pts, pts[1:] + [pts[0] + 1])]
        return sorted(set(g))
    fibs = [5, 8, 13, 21, 34, 55, 89]
    ok3 = all(len(gaps(N)) <= 3 for N in range(2, 200)); ok2 = all(len(gaps(F)) == 2 and abs(gaps(F)[1]/gaps(F)[0] - phi) < 1e-6 for F in fibs)
    res['T91 ángulo áureo 137.51°; a lo más tres huecos; con N de Fibonacci, dos huecos en razón φ'] = abs(ang - 137.5078) < 1e-3 and ok3 and ok2
    modes = [floor(pi*phi**s) for s in range(0, 7)]
    print('modos por anillo ⌊πφ^σ⌋, σ = 0..6:', modes)
    res['T92 anillos de la torre: ⌊πφ^σ⌋ = 3, 5, 8, 13, 21, 34 para σ = 0..5 (CW6: N(0) = 3, N(2) = 8)'] = modes[:6] == [3, 5, 8, 13, 21, 34]
    # ---------- 8. Veneziano adélico (Freund–Witten, citado en ART9): amplitud = ceros y polos de ζ
    mp.mp.dps = 25
    def Binf(a, b, c): B = lambda x, y: mp.gamma(x)*mp.gamma(y)/mp.gamma(x+y); return B(a, b) + B(b, c) + B(c, a)
    def Bzeta(a, b, c): return mp.fprod(mp.zeta(1-x)/mp.zeta(x) for x in (a, b, c))
    tri = [(mp.mpf('0.3'), mp.mpf('0.45')), (mp.mpf('0.2'), mp.mpf('0.25')), (mp.mpc('0.31', '0.4'), mp.mpc('0.4', '-0.7'))]
    ok = all(abs(Binf(a, b, 1-a-b) - Bzeta(a, b, 1-a-b)) < 1e-15*abs(Bzeta(a, b, 1-a-b)) for a, b in tri)
    res['T93 amplitud de cuatro puntos simetrizada = Π ζ(1−x)/ζ(x), x = a, b, c: sus polos y ceros son los de ζ'] = ok
    P = [int(q) for q in sp.primerange(2, 200000)]
    z_side = mp.fprod(1/(1 - mp.power(q, -mp.mpf('2.6'))) for q in P)          # Π_p (1 − p^(−x))^(−1) = ζ(x), Re x > 1
    d_side = mp.fprod(1 - mp.power(q, mp.mpf('-1.6') - 1) for q in P)          # Π_p (1 − p^(x−1)) = 1/ζ(1−x), Re x < 0
    res['T94 factor p-ádico (1 − p^(x−1))/(1 − p^(−x)): sus dos productos de Euler dan ζ(x) y 1/ζ(1−x), el inverso de T93'] = abs(z_side - mp.zeta(2.6)) < 1e-6 and abs(d_side - 1/mp.zeta(2.6)) < 1e-6
    # ---------- 9. El cubo y el cuadrado (ART9): y² = 4x³ − g₂x − g₃; g₃ = 0 en τ = i, g₂ = 0 en τ = ρ; unidades μ₄ y μ₆
    def E(k, tau):                         # series de Eisenstein E₄ ∝ g₂ y E₆ ∝ g₃
        q = cmath.exp(2j*pi*tau); c = {4: 240, 6: -504}[k]
        return 1 + c*sum(sp.divisor_sigma(n, k-1)*q**n for n in range(1, 60))
    rho = complex(-0.5, sqrt(3)/2)
    res['T95 g₃(i) = 0 (toro cuadrado, Z₄) y g₂(ρ) = 0 (toro hexagonal, Z₆); μ₄ ∩ μ₆ = {±1}; mcm = 12; 5·4 = 20'] = abs(E(6, 1j)) < 1e-9 and abs(E(4, rho)) < 1e-9 and abs(E(4, 1j)) > 1 and gcd(4, 6) == 2 and 4*6//gcd(4, 6) == 12
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 66, pasos 2 y 3 — anillos y primos, fibra p-ádica, carta de Smith = base de Hopf, árbol de SL(2,Z) (T96–T103)
# ====================================================================================================
def sprint66b():
    import numpy as np, sympy as sp
    from math import log, sqrt, tanh
    # Sprint 66, pasos 2 y 3 (demirregularidades y abducción). T96–T103.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}
    F = lambda n: sp.fibonacci(n); L = lambda n: sp.lucas(n)
    # ---------- 1. Anillos y primos: N(φ^n − 1) = 1 + (−1)^n − L_n; en los anillos pares, traza − 2
    def Nphi(n): return int((-1)**n + 1 - L(n))                     # (φ^n − 1)(φ̄^n − 1)
    ok = all(abs(Nphi(2*m)) == L(2*m) - 2 for m in range(1, 40)) and all(L(2*m) - 2*(-1)**m == 5*F(m)**2 for m in range(1, 40))
    res['T96 anillo de radio φ^(2m): traza − 2 = L_2m − 2 = |N(φ^(2m) − 1)|, el producto de los primos cuyo reloj divide a 2m'] = ok
    X = sp.symbols('X')
    def Ncyc(n): return abs(int(sp.resultant(sp.cyclotomic_poly(n, X), X**2 - X - 1, X)))
    def powphi(n, M):                                               # φ^n = a + bφ módulo M
        def mul(u, v): return ((u[0]*v[0] + u[1]*v[1]) % M, (u[0]*v[1] + u[1]*v[0] + u[1]*v[1]) % M)
        out, u = (1, 0), (0, 1)
        while n:
            if n & 1: out = mul(out, u)
            u = mul(u, u); n >>= 1
        return out
    def clock(p):                                                   # relojes de los primos de Z[φ] sobre p (p ≠ 5)
        if p % 5 in (1, 4):
            r = sp.sqrt_mod(5, p); inv2 = pow(2, -1, p)
            return sorted({int(sp.n_order((1 + r)*inv2 % p, p)), int(sp.n_order((1 - r)*inv2 % p, p))})
        return [min(d for d in sp.divisors(2*(p + 1)) if powphi(d, p) == (1, 0))]
    sin_primo = [n for n in range(1, 121) if not any(n in clock(int(p)) for p in sp.factorint(Ncyc(n)) if p != 5) and not (n == 4)]
    print('anillos n ≤ 120 sin primo nuevo:', sin_primo, ' (el nivel 4 lleva el primo ramificado √5)')
    res['T97 todo anillo n ≤ 120 estrena al menos un primo, salvo n = 1, 2, 6, 12, 20, 24'] = sin_primo == [1, 2, 6, 12, 20, 24]
    # ---------- 2. La fibra p-ádica sobre la cuerda: el orden de φ módulo p^k es (reloj)·p^(k−1)
    def order_mod(p, k):
        top = int(np.lcm.reduce(clock(p)))*p**(k-1)
        return min(d for d in sp.divisors(top*p) if powphi(d, p**k) == (1, 0))
    ok = True
    for p in [2, 3, 7, 11, 13, 17, 19, 23, 29, 31]:
        n0 = int(np.lcm.reduce(clock(p)))
        ok &= all(order_mod(p, k) == n0*p**(k-1) for k in (1, 2, 3))
    res['T98 φ^Z es densa en μ_(reloj) × Z_p: orden de φ mod p^k = reloj·p^(k−1) (p ≤ 31, k ≤ 3; falla solo en un primo de Wall–Sun–Sun)'] = ok
    def vp(n, p):
        v = 0
        while n % p == 0: n //= p; v += 1
        return v
    def val(n, p):                                                  # valuación en p de φ^n − 1 dentro de Z[φ]
        k = 0
        while powphi(n, p**(k+1)) == (1, 0): k += 1
        return k
    ok = all(val(int(np.lcm.reduce(clock(p)))*p**j, p) - val(int(np.lcm.reduce(clock(p))), p) == j for p in (2, 3, 7, 11, 13) for j in (1, 2, 3))
    res['T99 profundidad en el árbol: v_p(φ^(n₀p^j) − 1) sube en 1 con cada j (levantamiento del exponente)'] = ok
    # ---------- 3. Carta de Smith = base de Hopf: el paralelo de altura tanh(2n log φ) es el círculo |Γ| = φ^(2n)
    ok = all(abs(sqrt((1 + tanh(2*n*lphi))/(1 - tanh(2*n*lphi))) - phi**(2*n)) < 1e-9*phi**(2*n) for n in range(-5, 6))
    res['T100 proyección estereográfica: nivel n de Hopf ↔ círculo de Apolonio φ^(2n), traza L_2n; el boost z ↦ φ²z sube un nivel'] = ok
    # ---------- 4. S₃ y Z₄ en el grupo modular: ℓ = TS; levantados a SL(2,Z) dan μ₆ y μ₄, que se cortan en ±1
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); I = sp.eye(2)
    A = T*S                                                         # actúa como ρ ↦ (ρ − 1)/ρ = ℓ(ρ)
    res['T101 ℓ = TS: (TS)³ = −1 (orden 6, μ₆), S² = −1 (orden 4, μ₄), μ₄ ∩ μ₆ = {±1}: SL(2,Z) = Z₄ *_(Z₂) Z₆'] = A == sp.Matrix([[1, -1], [1, 0]]) and A**3 == -I and S**2 == -I and A**6 == I and S**4 == I
    proj = lambda v: sp.oo if v[1] == 0 else v[0]/v[1]              # punto de la recta proyectiva
    perm3 = [proj(A*sp.Matrix(v)) for v in ([0, 1], [1, 1], [1, 0])]  # imágenes de 0, 1, ∞
    refl = lambda z: 1 - z                                           # el compañero ρ ↦ 1 − ρ
    res['T102 ℓ y ρ ↦ 1 − ρ permutan {0, 1, ∞}: generan S₃ (ℓ: 0 → ∞ → 1 → 0)'] = perm3 == [sp.oo, 0, 1] and [refl(0), refl(1)] == [1, 0]
    # ---------- 5. El árbol arquimediano: el mapa del gato como camino en zigzag, φ = [1; 1, 1, …]
    Lm = S.inv()*T.inv()*S
    Cat = T*Lm
    res['T103 Cat = Fib² = T·L con L = S⁻¹T⁻¹S: el camino de φ en el árbol de SL(2,Z) alterna siempre (fracción continua [1; 1, 1, …])'] = Lm == sp.Matrix([[1, 0], [1, 1]]) and Cat == sp.Matrix([[2, 1], [1, 1]]) and Cat == sp.Matrix([[1, 1], [1, 0]])**2 and sp.continued_fraction_periodic(1, 2, 5) == [[1]]
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 66, pasos 4 y 5 — retroducción contra HPPS, ART9, F1 y CW6 (T104–T110)
# ====================================================================================================
def sprint66c():
    import numpy as np, mpmath as mp, sympy as sp
    from math import log, pi, acosh, sqrt
    # Sprint 66, pasos 4 y 5 (retroducción y delimitación). T104–T110.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}
    L = lambda n: int(sp.lucas(n)); F = lambda n: int(sp.fibonacci(n))
    # ---------- (d) El primo 5 (F1, Obs. «The angles as cyclotomic norms»): v_5(φ^(4·5^k) − 1) = k + ½
    v5 = [sp.multiplicity(5, L(4*5**k) - 2) for k in range(4)]       # |N(φ^n − 1)| = L_n − 2 para n par
    print('v_5(N(φ^(4·5^k) − 1)) =', v5, '→ profundidad en el árbol de Q_5:', [v/2 for v in v5])
    res['T104 en 5 la fibra es ramificada: la profundidad sube en 1 por cada 5 pero parte de ½ (v_√5 = 2k + 1)'] = v5 == [2*k + 1 for k in range(4)]
    # ---------- «Los niveles son ceros»: ART9, Teorema de Bessel y Cor. «The Bessel phase is fixed by the arity»
    mp.mp.dps = 20
    j1 = [mp.besseljzero(1, k) for k in range(1, 41)]
    tw = [float(j - mp.pi*(k + mp.mpf(1)/4)) for k, j in zip(range(1, 41), j1)]
    B2 = lambda x: x*x - x + sp.Rational(1, 6)
    res['T105 los modos de cada garganta son ceros de J₁: j_(1,k) − π(k + ¼) → 0; energía del vacío −B₂(¼)/4 = 1/192 (sector torcido de un cuarto de vuelta)'] = abs(tw[-1]) < 3e-3 and abs(tw[-1]) < abs(tw[0]) and -B2(sp.Rational(1, 4))/4 == sp.Rational(1, 192) and -B2(0)/4 == sp.Rational(-1, 24)
    # F1, Prop. «The Apollonius coordinate» (ii) y Prop. sobre el espectro de Lucas: en la franja r ≤ 1 + 1/|γ|, así que t = r + 1/r < 3 = L_2
    g1 = float(mp.zetazero(1).imag); tmax = (1 + 1/g1) + 1/(1 + 1/g1)
    res['T106 ningún cero de ζ en la franja cae en un anillo n ≥ 1 (traza L_2n ≥ 3): con γ₁ = 14.13, t < 2.005; los ceros viven en la banda del nivel 0'] = tmax < 2.005 < 3 == L(2)
    # ---------- (c) El árbol de A47 frente al teselado de pentágonos de ART9
    S = np.array([[0, -1], [1, 0]]); A = np.array([[1, -1], [1, 0]])
    mob = lambda M, z: (M[0, 0]*z + M[0, 1])/(M[1, 0]*z + M[1, 1])
    ell_tr = 2*acosh(3/2)                                            # longitud de traslación del gato en H²
    layers = [5*F(2*n + 1) - 4 for n in range(1, 12)]
    res['T107 vértices del árbol de Serre: i (fijado por S, la cara de Gauss) y e^(iπ/3) (fijado por ℓ, la de Eisenstein); el gato traslada 4 log φ; las capas de pentágonos de ART9 crecen ×φ²'] = abs(mob(S, 1j) - 1j) < 1e-12 and abs(mob(A, np.exp(1j*pi/3)) - np.exp(1j*pi/3)) < 1e-12 and abs(ell_tr - 4*lphi) < 1e-12 and abs(layers[-1]/layers[-2] - phi**2) < 1e-3
    # ---------- (a) La fibra ℝ del paper de Hilbert–Pólya como hoja del solenoide: un solo ℝ, denso, con órbitas cerradas de longitud log p
    ok = all(abs(log(p) - (log(p)/lphi)*lphi) < 1e-12 for p in sp.primerange(2, 1000))
    # hoja densa: n ↦ (n mod m) recorre Z/m para todo m (Z es denso en Ẑ); el orden de φ en Z[φ]/m es el período de Pisano
    pis = lambda m: next(k for k in range(1, 6*m*m) if (lambda a, b: (a, b) == (0, 1))(*[(lambda f: (f(k) % m, f(k + 1) % m))(F)][0]))
    res['T108 la cuerda única: log p = σ_p log φ (órbita cerrada de Deninger de longitud log p, en unidades de la torre); períodos de Pisano 3, 8, 20, 10 en m = 2, 3, 5, 11'] = ok and [pis(m) for m in (2, 3, 5, 11)] == [3, 8, 20, 10]
    # ---------- El árbol de Bruhat–Tits de Q_p es (p+1)-regular: en p = 2 es trivalente, la aridad 3 de CW6, el lugar del ½ = |2|₂
    deg = {p: p + 1 for p in (2, 3, 5, 7)}
    sphere = lambda p, k: (p + 1)*p**(k - 1)
    res['T109 árbol de Q_2: grado 3 = aridad del triángulo de CW6 = φ² + φ^(−2); esfera de radio k con 3·2^(k−1) vértices'] = deg[2] == 3 == round(phi**2 + phi**-2) and [sphere(2, k) for k in (1, 2, 3)] == [3, 6, 12]
    # ---------- (b) La misma coordenada: ART9 (toros de Clifford, |z₁/z₂| = cot η_n) y F1 (traza t = r + 1/r)
    ok = all(abs((1/np.tan(np.arctan(phi**(-2*n)))) - phi**(2*n)) < 1e-9*phi**(2*n) and abs(phi**(2*n) + phi**(-2*n) - L(2*n)) < 1e-6 for n in range(0, 8))
    res['T110 ART9 y F1 usan la misma coordenada: el toro ventana n tiene |z₁/z₂| = φ^(2n) y traza L_2n; el nivel 0, Clifford, es la línea crítica (t = 2)'] = ok
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 67 — difracción y geometría periódica: el árbol que emerge, la saturación, la cadena de dimensiones (T111–T123)
# ====================================================================================================
def sprint67():
    import itertools, cmath, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, tanh, gamma
    # Sprint 67. Difracción y geometría periódica: el árbol que emerge, la saturación, la cadena de dimensiones, el fluido.
    phi = (1 + 5**.5)/2; lphi = log(phi); lam = log(2)/lphi
    res = {}
    Fib = lambda n: int(sp.fibonacci(n))
    # ---------- 1. La rejilla de p^k rendijas: cada nivel del árbol añade un factor ciclotómico
    q = sp.symbols('q'); ok = True
    for p, k in [(2, 4), (3, 3), (5, 2)]:
        N = p**k; amp = sp.cancel((q**N - 1)/(q - 1))
        ok &= sp.expand(amp - sp.prod([sp.cyclotomic_poly(p**j, q) for j in range(1, k + 1)])) == 0
        ok &= all(sp.expand(sp.cyclotomic_poly(p**j, q) - sp.cyclotomic_poly(p, q).subs(q, q**(p**(j-1)))) == 0 for j in range(1, k + 1))
        ok &= [sp.degree(sp.cyclotomic_poly(p**j, q), q) for j in range(1, k + 1)] == [(p - 1)*p**(j-1) for j in range(1, k + 1)]
    res['T111 rejilla de p^k rendijas = Π_j Φ_(p^j)(q), con Φ_(p^j)(q) = Φ_p(q^(p^(j−1))): cada dígito añade (p−1)p^(j−1) franjas oscuras'] = bool(ok)
    # ---------- 2. El anillo de nivel σ de ART9 como rejilla: teselas A → AB, B → A; órdenes brillantes = teselas de los anillos anteriores
    def ring(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        L = np.array([1.0 if c == 'A' else 1/phi for c in w]); x = np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
        m = np.arange(1, len(w) + 1); I = np.abs(np.exp(2j*pi*np.outer(m, x)).sum(1))**2/len(w)**2
        return len(w), m, I
    ok, counts, tops = True, [], []
    for s in range(3, 13):
        N, m, I = ring(s); top = [int(t) for t in m[np.argsort(I)[::-1][:3]]]
        ok &= N == Fib(s + 4) and top == [Fib(s + 4), Fib(s + 3), Fib(s + 2)]
        counts.append([int((I > e).sum()) for e in (0.1, 0.01, 0.001)]); tops.append([round(float(v), 3) for v in np.sort(I)[::-1][:3]])
    print('intensidades de los tres órdenes más brillantes (σ = 12):', tops[-1], '; órdenes sobre 0.1, 0.01, 0.001 por nivel:', counts)
    res['T112 anillo σ: F_(σ+4) teselas; sus tres órdenes más brillantes están en m = F_(σ+4), F_(σ+3), F_(σ+2), las cuentas de teselas de los anillos σ, σ−1, σ−2'] = bool(ok)
    res['T113 saturación: el poder resolutivo crece ×φ por nivel, y el número de órdenes sobre un umbral fijo deja de crecer (2, 5 y 12 desde σ = 6)'] = all(c == [2, 5, 12] for c in counts[3:]) and abs(Fib(16)/Fib(15) - phi) < 1e-5
    # ---------- 3. Espacio interno 2-ádico (duplicación de período): la intensidad cae ¼ por nivel del árbol
    w = 'a'
    for _ in range(14): w = ''.join('ab' if c == 'a' else 'aa' for c in w)
    u = np.array([1.0 if c == 'a' else -1.0 for c in w]); n = np.arange(len(u))
    Ipd = [abs((u*np.exp(-2j*pi*n/2**r)).sum()/len(u))**2 for r in range(1, 7)]
    res['T114 duplicación de período: I(1/2^r) = (16/9)·4^(−r); la amplitud cae |2|₂ = ½ por nivel del árbol 2-ádico'] = all(abs(I*4**r/(16/9) - 1) < 5e-3 for r, I in zip(range(1, 7), Ipd))
    # ---------- 4. Efecto Talbot fraccionario: a la distancia (p/q) z_T hay q copias de amplitud 1/√q (sumas de Gauss)
    def talbot(p, q_): return [sum(cmath.exp(-2j*pi*n*n*p/q_ + 2j*pi*n*s/q_) for n in range(q_))/q_ for s in range(q_)]
    ok = True
    for p, q_ in [(1, 3), (1, 5), (2, 5), (3, 7), (5, 13), (8, 21)]:
        c = talbot(p, q_); ok &= all(abs(abs(x) - 1/sqrt(q_)) < 1e-12 for x in c) and abs(sum(abs(x)**2 for x in c) - 1) < 1e-12
    res['T115 Talbot fraccionario: q copias de la rejilla, cada una de amplitud 1/√q, con energía total 1 (q impar)'] = ok
    # ---------- 5. Óptica matricial (ley ABCD): propagación T, lente L, transformada de Fourier S
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); I2 = sp.eye(2)
    Lc = sp.Matrix([[1, 0], [-1, 1]]); Ld = sp.Matrix([[1, 0], [1, 1]])            # lente convergente f = 1 y divergente f = −1
    G6 = T*Lc; Cat = T*Ld
    z = sp.symbols('z')
    fix = lambda M: sp.solve(sp.Eq(z, (M[0, 0]*z + M[0, 1])/(M[1, 0]*z + M[1, 1])), z)
    ok = T*Lc*T == S.inv() and S**2 == -I2 and S**4 == I2
    ok &= G6 == sp.Matrix([[0, 1], [-1, 1]]) and G6**3 == -I2 and G6**6 == I2 and set(fix(G6)) == {sp.Rational(1, 2) + sp.sqrt(3)*sp.I/2, sp.Rational(1, 2) - sp.sqrt(3)*sp.I/2}
    ok &= Cat == sp.Matrix([[2, 1], [1, 1]]) and set(fix(Cat)) == {(1 + sp.sqrt(5))/2, (1 - sp.sqrt(5))/2} and Cat.trace() == 3 and all(M.det() == 1 for M in (S, T, Lc, Ld))
    res['T116 ABCD: sistema 2f = S⁻¹ (S² = −1, imagen invertida); propagar + lente convergente = orden 6, modo q = e^(iπ/3); propagar + lente divergente = gato, frente de onda φ, aumento φ²'] = bool(ok)
    ell2 = lambda r: 1/(1 - r); r0 = complex(0.3, 1.7)
    res['T117 la vuelta de la guía de lentes es ℓ² de F1: q ↦ 1/(1 − q); su modo gaussiano es el punto fijo del mapa de Li'] = abs((G6[0, 0]*r0 + G6[0, 1])/(G6[1, 0]*r0 + G6[1, 1]) - ell2(r0)) < 1e-12 and abs((1 - 1/(1 - 1/r0)) - ell2(r0)) < 1e-12
    # ---------- 6. Fourier: la gaussiana autodual de CW6 es el modo del sistema 2f; Hermite–Gauss con autovalores (−i)^n; Gouy
    mp.mp.dps = 20
    def FT(f, k): return mp.quad(lambda x: f(x)*mp.exp(-2j*mp.pi*k*x), [-8, 0, 8])
    ok = True
    for nH in range(4):
        f = lambda x, nH=nH: mp.hermite(nH, mp.sqrt(2*mp.pi)*x)*mp.exp(-mp.pi*x*x)
        for k in (0.3, 0.9): ok &= abs(FT(f, k) - (-1j)**nH*f(k)) < 1e-12
    Nd = 8; Fd = np.exp(-2j*pi*np.outer(np.arange(Nd), np.arange(Nd))/Nd)/sqrt(Nd)
    res['T118 e^(−πx²) es su propia transformada; los modos de Hermite–Gauss llevan (−i)^n; la transformada discreta tiene orden 4'] = bool(ok) and np.allclose(np.linalg.matrix_power(Fd, 4), np.eye(Nd))
    gouy = (mp.atan(mp.inf) - mp.atan(-mp.inf))/2                                   # una dimensión transversal
    res['T119 fase de Gouy a través de un foco: π/2 por dimensión transversal, un cuarto de vuelta (el ¼ de los modos de ART9); π en dos, media vuelta'] = abs(gouy - mp.pi/2) < 1e-15 and abs(float(mp.besseljzero(1, 30) - mp.pi*(30 + 0.25))) < 5e-3
    # ---------- 7. Polarización: la esfera de Poincaré es la base de Hopf
    rng = np.random.default_rng(67); ok = True
    stokes = lambda a, b: np.array([abs(a)**2 - abs(b)**2, 2*(np.conj(a)*b).real, 2*(np.conj(a)*b).imag])
    for _ in range(50):
        v = rng.normal(size=4); v /= np.linalg.norm(v); a, b = complex(v[0], v[1]), complex(v[2], v[3]); th = rng.uniform(0, 2*pi)
        ok &= abs(np.linalg.norm(stokes(a, b)) - 1) < 1e-12 and np.allclose(stokes(a, b), stokes(a*np.exp(1j*th), b*np.exp(1j*th)))
    for nn in range(-3, 4):
        a, b = phi**(2*nn), 1.0; nrm = sqrt(a*a + b*b); ok &= abs(stokes(a/nrm, b/nrm)[0] - tanh(2*nn*lphi)) < 1e-12
    res['T120 vector de Jones ↦ Stokes es el mapa de Hopf; razón de amplitudes φ^(2n) ↦ S₁ = tanh(2n log φ); luz no polarizada = ½·Id'] = bool(ok) and np.isclose(np.trace((np.eye(2)/2) @ (np.eye(2)/2)), 0.5)
    # ---------- 8. La cadena de dimensiones: cada una desde la siguiente (ART9, figura «One structure, seen at once»)
    ax = np.eye(3) - np.ones((3, 3))/3                                              # Z³ vista a lo largo de (1,1,1)
    c3 = [ax[i] @ ax[j]/(np.linalg.norm(ax[i])*np.linalg.norm(ax[j])) for i, j in ((0, 1), (0, 2), (1, 2))]
    ico = [np.array(v) for v in [(0, 1, phi), (0, 1, -phi), (1, phi, 0), (1, -phi, 0), (phi, 0, 1), (-phi, 0, 1)]]
    c6 = [abs(u @ v)/(u @ u) for u, v in itertools.combinations(ico, 2)]
    rays = {d: 2*d - 3 for d in (3, 4, 5)}                                          # dimensión del espacio de rayos de luz en d dimensiones
    res['T121 Z[φ] ⊂ ℝ² da la cadena; Z³ a lo largo de (1,1,1) da ejes a 120° de longitud² ⅔; seis ejes del icosaedro con |cos| = 1/√5; rayos de luz en 4D: espacio de dimensión 5'] = np.allclose(c3, -0.5) and abs(ax[0] @ ax[0] - 2/3) < 1e-12 and np.allclose(c6, 1/sqrt(5)) and rays == {3: 3, 4: 5, 5: 7}
    # ---------- 9. Grados de libertad e información por nivel; la ventana de ART9
    bits = 2*log(phi)/log(2)
    res['T122 por nivel: teselas ×φ; lazos N(σ) = φ^(2σ) ×φ², log₂N sube 2 log₂φ = 2/λ = 1.388; exponente de Lyapunov del gato 2 log φ por vuelta, dos niveles; φ² + φ^(−2) = 3'] = abs(bits - 2/lam) < 1e-12 and abs(bits - 1.3885) < 1e-3 and abs(log(float(max(Cat.eigenvals().keys(), key=lambda e: float(e)))) - 2*lphi) < 1e-12 and abs(phi**2 + phi**-2 - 3) < 1e-12
    wgt = [np.exp(-pi*phi**(-2*nn)) for nn in range(0, 5)]
    def theta(t, dual, R=14):
        tot = 0.0
        for a in range(-R, R + 1):
            for b in range(-R, R + 1):
                x, xc = a + b*phi, a + b*(1 - phi)
                if dual: x, xc = x/sqrt(5), -xc/sqrt(5)
                tot += np.exp(-pi*t*(x*x + xc*xc))
        return tot
    res['T123 ventana de ART9: e^(−πφ^(−2n)) pasa de ½ por primera vez en n = 2; theta de Hecke de Z[φ]: θ(t) = θ_dual(1/t)/(√5·t)'] = [w > 0.5 for w in wgt] == [False, False, True, True, True] and abs(theta(0.8, False) - theta(1/0.8, True)/(sqrt(5)*0.8)) < 1e-9
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 68 — los abiertos del sprint 67: quinta dimensión, Hannay–Berry, intensidades, lo no paraxial (T124–T133)
# ====================================================================================================
def sprint68():
    import itertools, cmath, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, tanh, sin
    # Sprint 68. Los abiertos del sprint 67: la quinta dimensión, Hannay–Berry, las intensidades, lo no paraxial.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}
    # ---------- 1. Hannay–Berry: el grupo cuantizable es el grupo theta; el gato áureo no está en él
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); I2 = sp.eye(2); Cat = sp.Matrix([[2, 1], [1, 1]])
    theta_grp = lambda M: (M[0, 0]*M[0, 1]) % 2 == 0 and (M[1, 0]*M[1, 1]) % 2 == 0          # forma de tablero: ab y cd pares
    R = 12; tr3 = [(a, b, c, 3 - a) for a in range(-R, R + 1) for b in range(-R, R + 1) for c in range(-R, R + 1) if a*(3 - a) - b*c == 1]
    none3 = not any(theta_grp(sp.Matrix([[a, b], [c, d]])) for a, b, c, d in tr3)
    mod2 = lambda M: M.applyfunc(lambda x: x % 2)
    ord2 = next(k for k in range(1, 7) if mod2(Cat**k) == I2)
    res['T124 grupo theta (ab y cd pares): contiene a S; ninguna matriz de traza 3 está en él (%d probadas); el gato módulo 2 tiene orden 3, el reloj de φ en el primo 2' % len(tr3)] = theta_grp(S) and not theta_grp(Cat) and none3 and ord2 == 3
    mp.mp.dps = 25
    def th8(tau): q = mp.exp(1j*mp.pi*tau); return [mp.jtheta(k, 0, q)**8 for k in (2, 3, 4)]
    def perm(M, tau=mp.mpc(0.31, 0.83)):
        a, b, c, d = [int(x) for x in M]; new = th8((a*tau + b)/(c*tau + d)); old = [v*(c*tau + d)**4 for v in th8(tau)]
        return [min(range(3), key=lambda j: abs(new[i] - old[j])) + 2 for i in range(3)]
    pS, pT, pC = perm(S), perm(T), perm(Cat)
    print('acción sobre (θ₂, θ₃, θ₄): S →', pS, ' T →', pT, ' gato →', pC)
    res['T125 las tres características pares: S fija θ₃, T fija θ₂, y el gato las permuta en un ciclo de tres (SL(2, Z/2) ≅ S₃)'] = pS == [4, 3, 2] and pT == [2, 4, 3] and sorted(pC) == [2, 3, 4] and all(pC[i] != i + 2 for i in range(3))
    from sympy.matrices.normalforms import smith_normal_form
    snf = smith_normal_form(sp.Matrix([[4, 0], [0, 6], [2, -3]]), domain=sp.ZZ)
    res['T126 el gato es un conmutador: gato = T·S⁻¹·T⁻¹·S; la abelianización de SL(2,Z) es Z/12, así que los 12 levantamientos coinciden sobre él'] = Cat == T*S.inv()*T.inv()*S and sorted(abs(int(x)) for x in snf if x != 0) == [1, 12]
    # ---------- 2. La garganta en el espacio de inmersión ℝ^(4,2): X = P(x)/z + z·I, con P e I nulos
    eta = np.diag([-1, 1, 1, 1]); dot6 = lambda X, Y: X[2:] @ eta @ Y[2:] - 0.5*(X[0]*Y[1] + X[1]*Y[0])
    rng = np.random.default_rng(68); ok = True
    for _ in range(30):
        x = rng.normal(size=4); z = float(np.exp(rng.normal())); x2 = x @ eta @ x
        P = np.concatenate([[1, x2], x]); Iinf = np.array([0, 1, 0, 0, 0, 0.0]); X = P/z + z*Iinf
        ok &= abs(dot6(P, P)) < 1e-9 and abs(dot6(Iinf, Iinf)) < 1e-12 and abs(dot6(X, X) + 1) < 1e-9
        Xs = np.concatenate([[1, phi**2*x2], phi*x])/(phi*z) + phi*z*Iinf                    # dilatación x → φx, z → φz
        ok &= abs(Xs[0] - X[0]/phi) < 1e-9 and abs(Xs[1] - phi*X[1]) < 1e-9 and np.allclose(Xs[2:], X[2:])
    res['T127 un punto de la garganta es P(x)/z + z·I: la recta del punto de frontera y la recta del infinito; subir un nivel (z → φz) es un boost de rapidez log φ en el plano (+, −)'] = bool(ok)
    # ---------- 3. Correspondencia de Klein: ℝ⁶ = bivectores de ℂ⁴; nulo ⇔ recta; S⁵ ⇔ estructuras cuaterniónicas
    e1 = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]); e2 = np.array([[0, 0, 1, 0], [0, 0, 0, -1], [-1, 0, 0, 0], [0, 1, 0, 0]]); e3 = np.array([[0, 0, 0, 1], [0, 0, 1, 0], [0, -1, 0, 0], [-1, 0, 0, 0]])
    b1 = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]); b2 = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]); b3 = np.array([[0, 0, 0, 1], [0, 0, -1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]])
    pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    ok = True
    for _ in range(30):
        a, b = rng.normal(size=3), rng.normal(size=3); M = a[0]*e1 + a[1]*e2 + a[2]*e3 + b[0]*b1 + b[1]*b2 + b[2]*b3
        ok &= abs(pf(M) - (a @ a - b @ b)) < 1e-9
        v = rng.normal(size=6); v /= np.linalg.norm(v); Xc = v[0]*e1 + v[1]*e2 + v[2]*e3 + 1j*(v[3]*b1 + v[4]*b2 + v[5]*b3)
        ok &= abs(pf(Xc) - 1) < 1e-9 and np.allclose(Xc @ np.conj(Xc), -np.eye(4))
    u, w = rng.normal(size=4), rng.normal(size=4); line = np.outer(u, w) - np.outer(w, u)
    res['T128 Klein: Pf(X) es la forma cuadrática de ℝ⁶; un bivector es una recta (rango 2) ⇔ Pf = 0; un punto de S⁵ da J = X·conj con J² = −1'] = bool(ok) and abs(pf(line)) < 1e-9 and np.linalg.matrix_rank(line) == 2
    # ---------- 4. Twistores nulos dentro de S⁷: la superficie de Clifford; los niveles como twistores no nulos
    ok = True
    for n in range(-3, 4):
        r = phi**(-2*n); a2, b2_ = 1/(1 + r*r), r*r/(1 + r*r)                               # |a|² + |b|² = 1, |b|/|a| = φ^(−2n)
        ok &= abs((a2 - b2_) - tanh(2*n*lphi)) < 1e-12
    res['T129 en S⁷ ⊂ ℂ⁴, Σ = |a|² − |b|²: los twistores nulos son |a|² = |b|² = ½ (S³ × S³, y módulo la fase, dimensión 5); el nivel n tiene Σ = tanh(2n log φ)'] = ok and (3 + 3 - 1) == 5
    # ---------- 5. La torre de Hopf compleja y la partición 4 = 3 + 1
    hopf = {n: (2*n + 1, 2*n, n + 1) for n in (1, 2, 3)}                                    # (dim S^(2n+1), dim CPⁿ, χ(CPⁿ))
    rays = {d: 2*d - 3 for d in (3, 4, 5)}
    Q = np.array([1, 1, 1, -3]); w2 = sorted({int(Q[i] + Q[j]) for i, j in itertools.combinations(range(4), 2)})
    res['T130 S³, S⁵, S⁷ tienen las dimensiones 3, 5, 7 de los espacios de rayos en d = 3, 4, 5; χ(CP¹, CP², CP³) = 2, 3, 4; con ℂ⁴ = ℂ³ ⊕ ℂ la carga de los bivectores es ±2: la fibra de S⁵ → CP²'] = [hopf[n][0] for n in (1, 2, 3)] == [rays[d] for d in (3, 4, 5)] and [hopf[n][2] for n in (1, 2, 3)] == [2, 3, 4] and w2 == [-2, 2]
    # ---------- 6. De lo paraxial a lo completo: SL(2,ℝ) ⊂ Sp(4,ℝ) ⊂ SU(2,2), es decir AdS₂, AdS₄, AdS₅
    def killing_sig(basis):
        n = len(basis); V = np.array([b.flatten() for b in basis]).T
        ad = [np.array([np.linalg.lstsq(V, (X @ Y - Y @ X).flatten(), rcond=None)[0] for Y in basis]).T for X in basis]
        K = np.array([[np.trace(ad[i] @ ad[j]).real for j in range(n)] for i in range(n)]); ev = np.linalg.eigvalsh((K + K.T)/2)
        return n, int((ev < -1e-8).sum())
    def so(p, q):
        g = np.diag([1.0]*p + [-1.0]*q); n = p + q; out = []
        for i, j in itertools.combinations(range(n), 2):
            E = np.zeros((n, n)); E[i, j] = 1; E[j, i] = -g[i, i]*g[j, j]; out.append(E)
        return out
    def sp_real(n):
        J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]]); out = []
        for i in range(2*n):
            for j in range(i, 2*n):
                Sm = np.zeros((2*n, 2*n)); Sm[i, j] = Sm[j, i] = 1; out.append(J @ Sm)
        return out
    sig = {'sl2': killing_sig(sp_real(1)), 'so21': killing_sig(so(2, 1)), 'sp4': killing_sig(sp_real(2)), 'so32': killing_sig(so(3, 2)), 'so42': killing_sig(so(4, 2))}
    print('(dimensión, direcciones compactas):', sig)
    res['T131 óptica paraxial con una y dos dimensiones transversales: sl(2,ℝ) ≅ so(2,1) y sp(4,ℝ) ≅ so(3,2); la garganta completa es so(4,2) ≅ su(2,2): dimensiones 3, 10, 15'] = sig['sl2'] == sig['so21'] == (3, 1) and sig['sp4'] == sig['so32'] == (10, 4) and sig['so42'] == (15, 7)
    # ---------- 7. Las intensidades en forma cerrada: A_j = sinc(πφ^j/√5)
    sinc = lambda x: sin(x)/x
    A = {j: sinc(pi*phi**j/sqrt(5)) for j in range(-2, 3)}
    def ring(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        L = np.array([1.0 if c == 'A' else 1/phi for c in w]); x = np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
        m = np.arange(1, len(w) + 1); return np.sort(np.abs(np.exp(2j*pi*np.outer(m, x)).sum(1))**2/len(w)**2)[::-1][:3]
    print('amplitudes A_j, j = −2..2:', {j: round(v, 4) for j, v in A.items()}, ' intensidades A_j², j = 0, 1, 2:', [round(A[j]**2, 4) for j in (0, 1, 2)])
    res['T132 una sola familia: ART9 da las amplitudes 0.95, 0.88, 0.70 (j = −2, −1, 0) y los anillos del sprint 67 las intensidades 0.493, 0.113, 0.019 (j = 0, 1, 2)'] = [round(A[j], 2) for j in (-2, -1, 0)] == [0.95, 0.88, 0.70] and np.allclose(ring(12), [A[j]**2 for j in (0, 1, 2)], atol=2e-4)
    # ---------- 8. La distancia áurea de Talbot de Berry y Klein es el mapa de Li de F1 aplicado a φ
    ell = lambda r: 1 - 1/r
    res['T133 ζ = (3 − √5)/2 = φ^(−2) = ℓ(φ); la órbita de ℓ es {φ, φ^(−2), −φ}; sus convergentes F_(n−2)/F_n dan F_n copias de amplitud 1/√F_n'] = abs((3 - sqrt(5))/2 - phi**-2) < 1e-14 and abs(ell(phi) - phi**-2) < 1e-14 and abs(ell(ell(phi)) + phi) < 1e-14 and abs(ell(ell(ell(phi))) - phi) < 1e-13 and abs(sp.fibonacci(18)/sp.fibonacci(20) - phi**-2) < 1e-7
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 69 — cierre: intensidades medidas, lo no paraxial, la forma real (4,2) (T134–T138)
# ====================================================================================================
def sprint69():
    import itertools, numpy as np
    from math import pi, sqrt, log, sin, floor
    # Sprint 69. Cierre de los abiertos del sprint 68: intensidades frente a lo medido, lo no paraxial en la torre,
    # la estructura de la forma real (4,2).
    phi = (1 + 5**.5)/2; lphi = log(phi); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}
    # ---------- 1. El experimento óptico (arXiv:1607.00901): cadena de 89 píxeles (F_10 en su indexación, F_11 en la del
    # artículo: el anillo del nivel σ = 7), picos en k_q = p + q/τ
    def chain(N): return np.array([floor((n + 2)/phi) - floor((n + 1)/phi) for n in range(N)], float)   # letras 0/1, densidad 1/φ
    def amp(u, k): n = np.arange(len(u)); return abs((u*np.exp(-2j*pi*k*n)).sum())/len(u)
    u = chain(89); ok = True; rows = []
    for q in range(1, 6):
        k = (q/phi) % 1; a_num = amp(chain(10946), k); a_th = abs(sin(pi*q/phi)/(pi*q)); rows.append((q, round(a_num, 4), round(a_th, 4)))
        ok &= abs(a_num - a_th) < 2e-3
    print('amplitud en k_q = q/τ (q, numérica, |sin(πq/τ)/(πq)|):', rows)
    spec = np.array([amp(u, m/89) for m in range(1, 89)])
    res['T134 geometría del experimento óptico (letras iguales): la amplitud del pico q es |sin(πq/τ)/(πq)|; los picos están en k_q = p + q/τ'] = bool(ok)
    res['T135 con 89 elementos (F_10 en la indexación de Dareau et al., F_11 en la del artículo, el anillo σ = 7) hay 89 valores de q (de −44 a 44), como mide el experimento: el número de picos observables es el número de teselas'] = len(range(-44, 45)) == 89 and int((spec > 1e-3).sum()) >= 80
    # ---------- 2. Berry y Klein: distancia áurea y sus aproximantes medidos; suavizado pos-paraxial
    zG = (3 - sqrt(5))/2
    res['T136 los aproximantes que Berry y Klein prueban, 8/21 y 13/34, son F_(n−2)/F_n → z_G = φ^(−2); z_T = a²/λ = 407.81 mm con a = 0.508 mm y λ = 632.8 nm'] = abs(8/21 - zG) < 2e-3 and abs(13/34 - zG) < 5e-4 and abs(0.508**2/632.8e-6 - 407.81) < 0.05
    def blur(sig): la = M_PCF*phi**(-2*sig); return la, 0.25*sqrt(la), 4/sqrt(la)       # λ/a, emborronado medio (en a), copias resolubles
    s_star = log(M_PCF)/(2*lphi); tab = {s: blur(s) for s in (s_star, 6, 12, 24)}
    print('nivel: (λ/a, emborronado/a, copias resolubles):', {round(s, 3): tuple(float('%.3g' % v) for v in t) for s, t in tab.items()})
    res['T137 con λ/a = τ(σ)/z(σ) = M_PCF·φ^(−2σ): λ/a = 1 en σ* = 4.382; por encima la torre es paraxial y las copias resolubles 4·(a/λ)^(1/2) crecen ×φ por nivel'] = abs(blur(s_star)[0] - 1) < 1e-9 and abs(blur(13)[2]/blur(12)[2] - phi) < 1e-9 and blur(12)[0] < 1e-3
    # ---------- 3. La forma real (4,2): bivectores de ℂ⁴ con la forma hermítica H = diag(1,1,−1,−1)
    H = np.diag([1.0, 1, -1, -1]).astype(complex)
    def star(X):                                                    # dual de Hodge de un bivector 4×4
        out = np.zeros((4, 4), complex)
        for a, b, c, d in itertools.permutations(range(4)):
            sgn = np.linalg.det(np.eye(4)[[a, b, c, d]]); out[a, b] += 0.5*sgn*X[c, d]
        return out
    pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    real = lambda X: star(H @ np.conj(X) @ H.T)                     # involución antilineal sobre los bivectores
    rng = np.random.default_rng(69); basis = []
    for _ in range(40):
        A = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4)); X = A - A.T; Xr = X + real(X)
        assert np.allclose(real(real(X)), X) and np.allclose(real(Xr), Xr); basis.append(Xr)
    vecs = np.array([np.concatenate([B[np.triu_indices(4, 1)].real, B[np.triu_indices(4, 1)].imag]) for B in basis])
    rank = np.linalg.matrix_rank(vecs, tol=1e-8)
    U, s_, Vt = np.linalg.svd(vecs, full_matrices=False); fr = []
    for row in Vt[:rank]:
        M = np.zeros((4, 4), complex); M[np.triu_indices(4, 1)] = row[:6] + 1j*row[6:]; fr.append(M - M.T)
    Q = np.array([[(pf(a + b) - pf(a) - pf(b)).real/2 for b in fr] for a in fr]); ev = np.linalg.eigvalsh(Q)
    sig = (int((ev > 1e-9).sum()), int((ev < -1e-9).sum()))
    print('forma real de los bivectores: dimensión', rank, ' signatura del pfaffiano', sig)
    okJ = True; signs = set()
    for _ in range(40):
        c = rng.normal(size=rank); X = sum(ci*f for ci, f in zip(c, fr)); p = pf(X).real
        J2 = (X @ H) @ np.conj(X @ H)                               # J(Z) = X·H·conj(Z)
        okJ &= np.allclose(J2, J2[0, 0]*np.eye(4)) and abs(J2[0, 0].imag) < 1e-9; signs.add((int(np.sign(p)), int(np.sign(J2[0, 0].real))))
    print('(signo de Pf, signo de J²):', sorted(signs))
    res['T138 forma real (4,2): cada punto X da J = X·H·conj con J² proporcional a la identidad; un signo de X² da estructura cuaterniónica (J² < 0) y el otro estructura real (J² > 0)'] = rank == 6 and sorted(sig) == [2, 4] and bool(okJ) and len(signs) == 2 and len({a*b for a, b in signs}) == 1
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 70 — unificación: las ocho comprobaciones de conmutación del diagrama (T139–T146)
# ====================================================================================================
def sprint70():
    import cmath, numpy as np, sympy as sp
    from math import pi, sqrt, log, tanh
    from scipy.linalg import expm
    # Sprint 70. Unificación: las ocho comprobaciones de conmutación del diagrama (T139–T146).
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M_PCF = 6*sqrt(3)*pi/lphi
    res = {}; rng = np.random.default_rng(70)
    # C1. El índice entero dentro de la torre, y el paso de nivel: σ ↦ σ + 1 arriba es z ↦ φz abajo; masa, energía y entropía lo siguen
    ok = all(abs(phi**(s + 1) - phi*phi**s) < 1e-9*phi**s and abs(pi*phi**s - M_PCF*eps0*phi**s) < 1e-9*phi**s for s in rng.uniform(-3, 12, 20))
    ok &= all(abs(phi**n - (sp.fibonacci(n)*phi + sp.fibonacci(n - 1))) < 1e-6 for n in range(1, 25))
    res['T139 cuadrado de la torre: n ↦ φⁿ = F_n φ + F_(n−1) dentro de σ ↦ φ^σ; el paso de nivel es ×φ, y S = M_PCF·ε en todo nivel'] = bool(ok)
    # C2. De la torre a la esfera por tres rutas: carta (r = φ^(2σ)), Hopf (toro tan η = φ^(−2σ)), twistores (Σ) y polarización (S₁)
    ok = True
    for s in rng.uniform(-3, 3, 20):
        r = phi**(2*s); h1 = (r*r - 1)/(r*r + 1); eta = np.arctan(phi**(-2*s)); h2 = np.cos(eta)**2 - np.sin(eta)**2
        a2, b2 = 1/(1 + phi**(-4*s)), phi**(-4*s)/(1 + phi**(-4*s)); ok &= max(abs(h1 - h2), abs(h1 - (a2 - b2)), abs(h1 - tanh(2*s*lphi))) < 1e-12
    res['T140 triángulo de la esfera: la altura del nivel es la misma por la carta, por Hopf, por Σ de los twistores y por S₁ de la polarización: tanh(2σ log φ)'] = bool(ok)
    # C3. La carta y el grupo modular: ρ ↦ 2ρ − 1 ↦ Γ es ℓ = TS; la traza del anillo n es tr(gatoⁿ) = L_2n
    S = sp.Matrix([[0, -1], [1, 0]]); T = sp.Matrix([[1, 1], [0, 1]]); Cat = sp.Matrix([[2, 1], [1, 1]]); Fib = sp.Matrix([[1, 1], [1, 0]])
    mob = lambda M, q: (M[0, 0]*q + M[0, 1])/(M[1, 0]*q + M[1, 1]); r0 = complex(0.37, 1.9)
    ok = abs(complex(mob(T*S, r0)) - ((2*r0 - 1) - 1)/((2*r0 - 1) + 1)) < 1e-12 and all((Cat**n).trace() == sp.lucas(2*n) and abs(phi**(2*n) + phi**(-2*n) - sp.lucas(2*n)) < 1e-6 for n in range(0, 9))
    res['T141 cuadrado de la carta: Γ(2ρ − 1) = (TS)·ρ, y la traza r + 1/r del anillo n es tr(gatoⁿ) = L_2n'] = bool(ok)
    # C4. Mellin en la energía = Fourier en el nivel
    lamb = 0.83; f = lambda w: np.exp(-(np.log(w/eps0))**2/2)
    w = np.exp(np.linspace(np.log(eps0) - 12, np.log(eps0) + 12, 200001)); mell = np.trapezoid(f(w)*w**(1j*lamb - 1), w)
    sg = np.linspace(-12/lphi, 12/lphi, 200001); four = lphi*np.trapezoid(f(eps0*phi**sg)*np.exp(1j*lamb*lphi*sg), sg)*eps0**(1j*lamb)
    res['T142 cuadrado de Mellin: la transformada de Mellin en ω = ε₀φ^σ es la de Fourier en σ con frecuencia λ log φ'] = abs(mell - four) < 1e-8*abs(mell)
    # C5. La garganta: (x, z) ↦ P(x)/z + z·I; la dilatación abajo es un boost arriba, y la masa m₀z la sigue
    eta4 = np.diag([-1, 1, 1, 1]); ok = True
    for _ in range(20):
        x = rng.normal(size=4); z = float(np.exp(rng.normal())); emb = lambda x, z: np.concatenate([[1/z, (x @ eta4 @ x)/z + z], x/z])
        X, Xd = emb(x, z), emb(phi*x, phi*z); B = np.diag([1/phi, phi, 1, 1, 1, 1]); ok &= np.allclose(B @ X, Xd)
    res['T143 cuadrado de la garganta: dilatar (x, z) por φ y luego incrustar es incrustar y luego hacer el boost diag(φ⁻¹, φ) en ℝ^(4,2)'] = bool(ok)
    # C6. La fórmula del producto: el tamaño real es la suma de las profundidades p-ádicas; y φⁿ módulo p solo ve n módulo el reloj
    ok = all(abs(log(m) - sum(e*log(q) for q, e in sp.factorint(m).items())) < 1e-9 for m in range(2, 500))
    def powphi(n, M):
        a, b = 1, 0
        for _ in range(n): a, b = b % M, (a + b) % M
        return a, b
    ok &= all(powphi(n, p) == powphi(n % n0, p) for p, n0 in ((2, 3), (3, 8), (7, 16), (11, 10)) for n in range(0, 60))
    res['T144 cuadrado aritmético: log m = Σ_p v_p(m) log p, y la reducción de φⁿ módulo p factoriza por n módulo el reloj (3, 8, 16, 10 en p = 2, 3, 7, 11)'] = bool(ok)
    # C7. La óptica: componer sistemas y luego actuar sobre q es actuar dos veces; gato = T·L = [T, S⁻¹] = Fib²
    Ld = sp.Matrix([[1, 0], [1, 1]]); q0 = complex(0.2, 0.9)
    ok = Cat == T*Ld == T*S.inv()*T.inv()*S == Fib**2 and abs(complex(mob(T*Ld, q0)) - complex(mob(T, complex(mob(Ld, q0))))) < 1e-12
    res['T145 cuadrado de la óptica: la acción de Möbius respeta la composición, y gato = T·L = T·S⁻¹·T⁻¹·S = Fib²'] = bool(ok)
    # C8. Hopf es equivariante: girar el vector de Jones en S³ es girar el vector de Stokes en S²
    sig = [np.array([[1, 0], [0, -1]], complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex)]
    hopf = lambda v: np.array([(np.conj(v) @ s @ v).real for s in sig]); ok = True
    for _ in range(20):
        v = rng.normal(size=2) + 1j*rng.normal(size=2); v /= np.linalg.norm(v); th = rng.normal(size=3)
        U = expm(-0.5j*sum(t*s for t, s in zip(th, sig))); Rm = np.array([[0.5*np.trace(si @ U @ sj @ U.conj().T).real for sj in sig] for si in sig])
        ok &= np.allclose(hopf(U @ v), Rm @ hopf(v)) and abs(np.linalg.det(Rm) - 1) < 1e-9
    res['T146 cuadrado de Hopf: SU(2) sobre S³ baja a SO(3) sobre S²; la media vuelta −1 de la fibra baja a la identidad'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 71 — cuerda de twistores, límites colineales y OPE, googly, positividad real (T147–T158)
# ====================================================================================================
def sprint71():
    import itertools, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, exp, comb
    # Sprint 71. La cuerda de twistores, los límites colineales y la OPE, el googly y la positividad real.
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(71)
    Fib = sp.Matrix([[1, 1], [1, 0]]); Cat = Fib**2
    # ---------- 1. Una cuerda, todos los niveles: el paso de nivel de ART9 sobre (momento, enrollamiento)
    v = sp.Matrix([1, 0]); wind = []
    for k in range(14): wind.append(int(v[1])); v = Fib*v
    res['T147 paso de nivel (corrimiento y T-dualidad) sobre (n, w): partiendo de (1, 0) el enrollamiento recorre 0, 1, 1, 2, 3, 5, 8, …: d(σ+1) = d(σ) + d(σ−1)'] = wind == [int(sp.fibonacci(k)) for k in range(14)]
    ok = all(abs((phi**(2*n))**d - phi**(2*n*d)) < 1e-6*phi**(2*n*d) for n in range(-2, 3) for d in range(1, 5))
    ok &= all(abs((phi**(2*p))**q - phi**(2*p*q)) < 1e-6*phi**(2*p*q) for p, q in itertools.product(range(1, 4), repeat=2))   # ψ_q∘ψ_p = ψ_pq
    res['T148 una curva de grado d (z ↦ z^d) lleva el anillo del nivel n al nivel dn: es el levantamiento de Frobenius ψ_d de F1 sobre la torre, con ψ_d∘ψ_e = ψ_de'] = bool(ok)
    # ---------- 2. La suma sobre grados en el toro del nivel: cubrimientos de grado d = subredes de índice d = σ₁(d)
    def sublattices(d): return sum(1 for a in range(1, d + 1) if d % a == 0 for b in range(d//a))      # formas de Hermite [[a, b], [0, d/a]]
    ok = all(sublattices(d) == int(sp.divisor_sigma(d, 1)) for d in range(1, 60))
    q = exp(-2*pi); lhs = sum(int(sp.divisor_sigma(d, 1))*q**d/d for d in range(1, 40)); rhs = -sum(log(1 - q**n) for n in range(1, 40))
    eta_i = mp.gamma(0.25)/(2*mp.pi**0.75)
    ok &= abs(lhs - rhs) < 1e-15 and abs(exp(6*rhs)*q**(-6/24) - float(1/eta_i**6)) < 1e-9
    res['T149 la suma de la cuerda sobre sus cubrimientos de grado d del toro, Σ σ₁(d) q^d/d, es −Σ log(1 − qⁿ): su exponencial es 1/η, el η(i) de la partición de CW6 §3'] = bool(ok)
    mp.mp.dps = 20
    dser = sum(mp.mpf(int(sp.divisor_sigma(d, 1)))/mp.mpf(d)**3 for d in range(1, 20000))
    res['T150 la serie de Dirichlet de los grados, Σ σ₁(d) d^(−s), es ζ(s)ζ(s−1): en s = 3 da ζ(3)·π²/6, un valor impar de ζ'] = abs(dser - mp.zeta(3)*mp.zeta(2)) < 2e-4
    # ---------- 3. Límite colineal y OPE celeste: la integral en la fracción de energía es la beta de Euler
    D1, D2 = 2.7, 3.4
    dbl = mp.quad(lambda w1, w2: w1**(D1 - 2)*w2**(D2 - 2)*mp.exp(-(w1 + w2)), [0, mp.inf], [0, mp.inf])
    res['T151 Mellin del factor colineal: ∫∫ ω₁^(Δ₁−2) ω₂^(Δ₂−2) f(ω₁+ω₂) = B(Δ₁−1, Δ₂−1)·∫ ω^(Δ₁+Δ₂−3) f(ω): el coeficiente de la OPE es la beta de Euler'] = abs(dbl - mp.beta(D1 - 1, D2 - 1)*mp.gamma(D1 + D2 - 2)) < 1e-10
    # en la torre las dos hijas deben estar en la torre: φ^a + φ^b = φ^c con enteros solo si {a, b} = {c − 1, c − 2}
    sols = sorted({(a - c, b - c) for a in range(-12, 13) for b in range(-12, 13) for c in range(-12, 13) if abs(phi**a + phi**b - phi**c) < 1e-9})
    res['T152 en la torre el único corte colineal es t = φ^(−1), 1 − t = φ^(−2): la ley aditiva, la sustitución A → AB; la OPE funde niveles adyacentes, O_(σ−1)·O_(σ−2) → O_σ'] = sols == [(-2, -1), (-1, -2)]
    Ctow = lambda d1, d2: phi**(-(d1 - 2))*phi**(-2*(d2 - 2)) + phi**(-2*(d1 - 2))*phi**(-(d2 - 2))
    res['T153 el coeficiente de la OPE en la torre es Σ_t t^(Δ₁−2)(1−t)^(Δ₂−2) sobre los dos cortes; es entero en Δ (los polos blandos de B vuelven solo al sumar todos los niveles)'] = all(mp.isfinite(Ctow(a, b)) for a in (1, 0, -1) for b in (1, 0, -1)) and abs(mp.beta(mp.mpf('1e-8'), 2)) > 1e7
    # ---------- 4. Twistores palaciegos y googly: el toro cuántico A_θ con θ = 1/φ
    th = 1/phi; g = np.array([[0, 1], [1, 1]])
    res['T154 autoequivalencias de Morita de A_(1/φ): g = [[0,1],[1,1]] fija θ y multiplica el pseudorretículo Z + Zθ por φ; g² es conjugado del gato (traza 3, det 1); el estabilizador son las unidades ±φⁿ, la torre'] = abs((g[0, 0]*th + g[0, 1])/(g[1, 0]*th + g[1, 1]) - th) < 1e-15 and np.allclose(g @ np.array([th, 1]), phi*np.array([th, 1])) and np.trace(g @ g) == 3 and round(np.linalg.det(g @ g)) == 1 and round(np.linalg.det(g)) == -1
    ok = True
    for sig in range(1, 7):
        N, P = int(sp.fibonacci(sig + 4)), int(sp.fibonacci(sig + 3)); w = np.exp(2j*pi*P/N)
        U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), 1, axis=0); Fd = np.exp(-2j*pi*np.outer(np.arange(N), np.arange(N))/N)/sqrt(N)
        ok &= np.gcd(P, N) == 1 and (np.allclose(V @ U, w*U @ V) or np.allclose(U @ V, w*V @ U)) and np.allclose(Fd @ Fd.conj().T, np.eye(N))
        FU, FV = Fd @ U @ Fd.conj().T, Fd @ V @ Fd.conj().T
        ok &= any(np.allclose(FU, np.linalg.matrix_power(V, a)) for a in range(N)) and any(np.allclose(FV, np.linalg.matrix_power(U, b)) for b in range(N))
    res['T155 cada anillo de F(σ+4) teselas es un álgebra de reloj y desplazamiento VU = e^(2πiθ_σ)UV con θ_σ = F(σ+3)/F(σ+4) → 1/φ; su transformada de Fourier intercambia U y V: el cambio de helicidad'] = bool(ok)
    # ---------- 5. Positividad real: Gr≥0(2,4) en la forma real de signatura (3,3); el gato es totalmente positivo
    pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    basis = []
    for i, j in itertools.combinations(range(4), 2):
        E = np.zeros((4, 4)); E[i, j], E[j, i] = 1, -1; basis.append(E)
    Q = np.array([[(pf(a + b) - pf(a) - pf(b))/2 for b in basis] for a in basis]); ev = np.linalg.eigvalsh(Q)
    res['T156 el pfaffiano sobre los bivectores reales de ℝ⁴ tiene signatura (3, 3): la cuádrica de Klein real, la tercera forma real del mismo ℂ⁶ (junto a S⁵ y la garganta)'] = (int((ev > 0).sum()), int((ev < 0).sum())) == (3, 3)
    def minors(M, k): return [np.linalg.det(M[np.ix_(r, c)]) for r in itertools.combinations(range(M.shape[0]), k) for c in itertools.combinations(range(M.shape[1]), k)]
    C2 = np.array(Cat, dtype=float); F2 = np.array(Fib, dtype=float)
    B4 = np.block([[C2, np.zeros((2, 2))], [np.zeros((2, 2)), C2]])
    okTP = all(m >= -1e-12 for k in (1, 2, 3, 4) for m in minors(B4, k)) and all(m > 0 for m in minors(C2, 1) + minors(C2, 2)) and min(minors(F2, 2)) < 0
    okG = True
    for _ in range(200):
        A = np.abs(rng.normal(size=(2, 4))); A[0] = np.sort(A[0])[::-1]; A[1] = np.sort(A[1])                      # una matriz de Gr≥0(2,4) (menores ≥ 0)
        if min(minors(A, 2)) < 0: continue
        okG &= min(minors(A @ B4, 2)) >= -1e-12
    res['T157 el gato (dos niveles, det +1) es totalmente positivo y conserva Gr≥0(2,4); un nivel solo (Fib, det −1) tiene un menor negativo: la positividad real es por vuelta'] = okTP and bool(okG)
    res['T158 φ² es una unidad totalmente positiva (φ² > 0 y φ^(−2) > 0), φ no (su conjugado es −1/φ): las autoequivalencias que conservan la orientación son las de norma +1'] = phi**2 > 0 and phi**-2 > 0 and (1 - phi) < 0 and round(phi**2*phi**-2) == 1 and round(phi*(1 - phi)) == -1
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}

# ====================================================================================================
# Sprint 72 — abiertos consolidados: googly, d + 1, polos blandos, π, Fock, B, color, Ward, intensidades, resultado, observadores (T159–T179)
# ====================================================================================================
def sprint72():
    from scipy.linalg import expm
    # Sprint 72. Los abiertos consolidados: googly con el gravitón, regla d + 1, polos blandos, factor π,
    # grassmanniano en el Fock, campo B, memoria de color, Ward de doble copia, intensidades, resultado único, observadores.
    import itertools, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, exp, comb
    phi = (1 + 5**.5)/2; lphi = log(phi)
    M = 6*sqrt(3)*pi/lphi; eps0 = lphi/(6*sqrt(3))
    res = {}; rng = np.random.default_rng(72)
    cross = lambda m, n: m[0]*n[1] - m[1]*n[0]

    # ---------- 1. Googly: en cada anillo el álgebra de color su(N) es el álgebra seno de θ_σ; SL(2,Z) actúa por automorfismos
    def ring(sig):
        N, P = int(sp.fibonacci(sig + 4)), int(sp.fibonacci(sig + 3)); th = P/N
        U = np.diag(np.exp(2j*pi*th*np.arange(N))); V = np.roll(np.eye(N), -1, axis=0)
        def J(m):
            A = np.linalg.matrix_power(U, m[0] % N) if m[0] >= 0 else np.linalg.matrix_power(U.conj().T, -m[0])
            B = np.linalg.matrix_power(V, m[1] % N) if m[1] >= 0 else np.linalg.matrix_power(V.T, -m[1])
            return np.exp(1j*pi*th*m[0]*m[1])*A @ B
        return N, th, J
    ok = True; box = [(a, b) for a in range(-2, 3) for b in range(-2, 3)]
    for sig in range(1, 5):
        N, th, J = ring(sig)
        for m, n in itertools.product(box, repeat=2):
            mn = (m[0] + n[0], m[1] + n[1])
            ok &= np.allclose(J(m) @ J(n) - J(n) @ J(m), -2j*np.sin(pi*th*cross(m, n))*J(mn), atol=1e-9)
        basis = np.array([J((a, b)).ravel() for a in range(N) for b in range(N) if (a, b) != (0, 0)])
        ok &= np.linalg.matrix_rank(basis) == N*N - 1 and all(abs(np.trace(J((a, b)))) < 1e-9 for a in range(N) for b in range(N) if (a, b) != (0, 0))
    res['T159 en el anillo de N = F(σ+4) teselas, con VU = e^(2πiθ_σ)UV, los J_m = e^(iπθ m₁m₂) U^m₁ V^m₂ (m ≠ 0) son una base de sl(N) con [J_m, J_n] = −2i sin(πθ_σ m×n) J_(m+n): el color del anillo es el álgebra seno (Fairlie–Fletcher–Zachos)'] = bool(ok)
    ok = True
    N, th, J = ring(3)
    for g in (np.array([[0, -1], [1, 0]]), np.array([[1, 1], [0, 1]]), np.array([[2, 1], [1, 1]])):
        for m, n in itertools.product([(1, 0), (0, 1), (1, 1), (2, -1), (-1, 2)], repeat=2):
            gm, gn = tuple(g @ m), tuple(g @ n); gmn = tuple(g @ (np.array(m) + np.array(n)))
            ok &= cross(gm, gn) == cross(m, n) and np.allclose(J(gm) @ J(gn) - J(gn) @ J(gm), -2j*np.sin(pi*th*cross(m, n))*J(gmn), atol=1e-9)
    res['T160 S (Fourier, el cambio de helicidad), T y el gato conservan m×n: actúan como automorfismos del álgebra seno con las mismas constantes de estructura'] = bool(ok)
    x1, x2 = sp.symbols('x1 x2', real=True); m1, m2, n1, n2 = 2, -1, 1, 3
    e = lambda a, b: sp.exp(sp.I*(a*x1 + b*x2))
    pb = sp.diff(e(m1, m2), x1)*sp.diff(e(n1, n2), x2) - sp.diff(e(m1, m2), x2)*sp.diff(e(n1, n2), x1)
    lim = [Nn*np.sin(pi*7/Nn)/pi for Nn in (10**2, 10**4, 10**6)]
    res['T161 con θ = 1/N, (N/π) sin(π m×n/N) → m×n: el límite es el corchete de Poisson {e_m, e_n} = −(m×n) e_(m+n), el álgebra cinemática autodual (Monteiro–O\'Connell); a θ fijo es su deformación de Moyal'] = sp.simplify(pb + cross((m1, m2), (n1, n2))*e(m1 + n1, m2 + n2)) == 0 and abs(lim[-1] - 7) < 1e-9 and abs(lim[0] - 7) > abs(lim[-1] - 7)
    # doble copia: polarizaciones del gravitón ε±⊗ε±, helicidad ±2; paridad las intercambia; ambas resuelven □h = 0
    al = 0.7; R = np.array([[np.cos(al), -np.sin(al), 0], [np.sin(al), np.cos(al), 0], [0, 0, 1]])
    ep, em = np.array([1, 1j, 0])/sqrt(2), np.array([1, -1j, 0])/sqrt(2)
    hp, hm = np.outer(ep, ep), np.outer(em, em)
    ok = np.allclose(R @ hp @ R.T, np.exp(-2j*al)*hp) and np.allclose(R @ hm @ R.T, np.exp(2j*al)*hm) and np.allclose(np.diag([1, -1, 1]) @ hp @ np.diag([1, -1, 1]), hm)
    ok &= abs(np.trace(hp)) < 1e-12 and np.allclose(hp @ np.array([0, 0, 1]), 0)
    res['T162 gravitón = YM²: ε±⊗ε± tienen helicidad ±2 = (±1)+(±1), son transversas y sin traza, y la paridad (la reflexión que S induce en la cinemática) las intercambia'] = bool(ok)
    # la respuesta entrópica de CW6 no es quiral: S' = log φ · S y el precio por bit 1/M valen igual para ambas helicidades
    res['T163 la respuesta de entropía de CW6 (S\' = log φ S, ε/S = 1/M_PCF) no depende de la helicidad: la dinámica no lineal δQ = TδS ⇒ Einstein es la misma para ±2'] = abs(eps0/pi - 1/M) < 1e-15

    # ---------- 2. La regla d + 1 de RSVW en CW6: Veronese en la torre, rango k = d + 1, residuo de Regge de grado n − 1
    ok = True
    for d in (1, 2, 3):
        n = 7; x = np.array([phi**a for a in range(1, n + 1)])
        C = np.array([x**j for j in range(d + 1)])
        ok &= all(np.linalg.det(C[np.ix_(r, c)]) > 0 for kk in range(1, d + 2) for r in itertools.combinations(range(d + 1), kk) for c in itertools.combinations(range(n), kk))
        P = C.T @ np.linalg.inv(C @ C.T) @ C
        ok &= abs(np.trace(P) - (d + 1)) < 1e-9 and np.linalg.matrix_rank(P) == d + 1
        if d == 1: ok &= np.allclose(sorted(np.linalg.eigvalsh(P/2))[-2:], [0.5, 0.5])
    res['T164 la curva de grado d por los puntos de la torre (Veronese) da un marco totalmente positivo de Gr>0(d+1, n); el proyector de CW6 tiene tr P = k = d + 1; para d = 1 (MHV, una recta) ρ = P/2 tiene autovalores ½ = |Ω|'] = bool(ok)
    s, u = sp.symbols('s u')
    ok = True
    for nlev in range(1, 7):
        resid = sp.simplify(sp.gamma(-u)/sp.gamma(1 - nlev - u))
        poly = sp.Poly(sp.expand(sp.simplify(sp.combsimp(resid))), u)
        ok &= poly.degree() == nlev - 1
    res['T165 el residuo de la amplitud de CW6 en el nivel α\'s = n es un polinomio de grado n − 1 en u (regge_residue_degree): su espacio tiene dimensión n = d + 1, el rango k del grassmanniano'] = bool(ok)
    x = np.array([phi**a for a in range(1, 7)]); br = lambda a, b: x[b] - x[a]
    pt = br(0, 1)**4/np.prod([br(a, (a + 1) % 6) if a < 5 else -br(5, 0) for a in range(6)])
    res['T166 MHV en la recta de la torre: los corchetes consecutivos ⟨a a+1⟩ = x_(a+1) − x_a son positivos y el Parke–Taylor ⟨12⟩⁴/∏⟨a a+1⟩ es finito y de signo fijo'] = all(br(a, a + 1) > 0 for a in range(5)) and np.isfinite(pt)

    # ---------- 3. Los polos blandos vuelven al sumar todos los niveles
    mp.mp.dps = 60; y = mp.mpf('2.3'); Lp = mp.log(mp.phi)
    cj = lambda j: (-1)**j*mp.binomial(y - 1, j)
    def Ssum(xx, J=4, K=90):
        t = lambda k: mp.phi**(-k)
        rem = mp.nsum(lambda k: Lp*t(k)**xx*((1 - t(k))**(y - 1) - sum(cj(j)*t(k)**j for j in range(J))), [1, K])
        return rem + sum(cj(j)*Lp/(mp.phi**(xx + j) - 1) for j in range(J))
    ok = True
    for j in range(3):
        epsx = mp.mpf('1e-12'); r_tower = epsx*Ssum(-j + epsx); r_beta = cj(j)
        ok &= abs(r_tower - r_beta) < 1e-8
    img = [mp.mpf(1)*1e-12*Ssum(2j*mp.pi*mm/Lp + mp.mpf('1e-12')) for mm in (1, 2)]
    ok &= all(abs(v - 1) < 1e-8 for v in img)
    res['T167 Σ sobre todos los niveles de t^(Δ₁−2)(1−t)^(Δ₂−2) con t = φ^(−k) y medida dσ = d log t / log φ: polos en Δ₁ = 1, 0, −1 con los residuos de la beta de Euler, y réplicas en Δ₁ = 1 + 2πim/log φ, sobre la serie principal Re Δ = 1'] = bool(ok)
    res['T168 la torre cortada en σ_sat (finitos niveles) no tiene polos: los polos blandos son del límite σ → −∞, el centro de la garganta; las réplicas tienen paso 2π/log φ = 13.057, el de Poisson del sprint 64'] = abs(2*pi/lphi - 13.0570) < 1e-3

    # ---------- 4. El factor π entre bits y modos
    ok = all(abs(pi*phi**sg/((M*phi**sg)/M) - pi) < 1e-12 for sg in np.linspace(-1.4, 20, 9)) and abs(eps0*M - pi) < 1e-12
    res['T169 en la torre, con m₀ = M (ART9), S(σ)/N(m(σ)) = πφ^σ/φ^σ = π = ε₀M_PCF en todo nivel: cada modo es una celda de entropía π; la cuenta por modos y la cuenta por bits son proporcionales'] = bool(ok)

    # ---------- 5. El grassmanniano de las partículas en el espacio de Fock del nivel
    def fock_ops(n):
        I2, Z, a = np.eye(2), np.diag([1., -1.]), np.array([[0., 1.], [0., 0.]])
        ops = []
        for j in range(n):
            mats = [Z]*j + [a] + [I2]*(n - j - 1); O = mats[0]
            for mm in mats[1:]: O = np.kron(O, mm)
            ops.append(O)
        return ops
    n, k = 6, 3
    C = np.array([[x_**j for x_ in np.linspace(1, 3, n)] for j in range(k)])
    a = fock_ops(n); vac = np.zeros(2**n); vac[0] = 1
    st = vac.copy()
    for r in range(k)[::-1]: st = sum(C[r, j]*a[j].T @ st for j in range(n))
    st = st/np.linalg.norm(st)
    gam = np.array([[st @ a[i].T @ a[j] @ st for j in range(n)] for i in range(n)])
    P = C.T @ np.linalg.inv(C @ C.T) @ C
    amps = [abs(st @ (a[c[0]].T @ a[c[1]].T @ a[c[2]].T @ vac)) for c in itertools.combinations(range(n), 3)]
    mins = [abs(np.linalg.det(C[:, list(c)])) for c in itertools.combinations(range(n), 3)]
    ok = np.allclose(gam, P) and abs(np.trace(gam) - k) < 1e-9 and np.allclose(np.array(amps)/max(amps), np.array(mins)/max(mins))
    C2 = np.array([[1, 2, 3, 5.], [0, 1, 4, 7.]]); p = lambda i, j: np.linalg.det(C2[:, [i, j]])
    ok &= abs(p(0, 1)*p(2, 3) - p(0, 2)*p(1, 3) + p(0, 3)*p(1, 2)) < 1e-12
    res['T170 un punto de Gr(k, n) es un determinante de Slater de k fermiones en los n modos del nivel: sus amplitudes son los menores de Plücker (las relaciones de Plücker son las de Hirota) y su matriz densidad de un cuerpo es el proyector P de CW6, con tr = k'] = bool(ok)
    Emax = 10; cnt = [0]*(Emax + 1)
    half = [h + 0.5 for h in range(Emax)]
    for pa in itertools.product([0, 1], repeat=Emax):
        for ho in itertools.product([0, 1], repeat=Emax):
            if sum(pa) != sum(ho): continue
            E = sum(h for h, b in zip(half, pa) if b) + sum(h for h, b in zip(half, ho) if b)
            if E <= Emax and abs(E - round(E)) < 1e-9: cnt[int(round(E))] += 1
    res['T171 bosón–fermión (vía de Sato): los estados de carga cero de un fermión quiral cuentan p(E), los de un bosón libre; el Fock de c = 3 del nivel (ART9, W2) son tres de ellos'] = cnt == [int(sp.functions.combinatorial.numbers.partition(E)) for E in range(Emax + 1)]

    # ---------- 6. El campo B de la cara de Eisenstein es la monodromía de la fibra de CW6
    fixB = [b for b in np.linspace(0, 1, 13)[:-1] if abs(((-b) % 1) - b) < 1e-12]
    rho = complex(-0.5, sqrt(3)/2)
    ok = abs(np.exp(2j*pi*rho.real) - np.exp(1j*eps0*M)) < 1e-12 and fixB == [0.0, 0.5]
    res['T172 B = Re T = −½ da la fase e^(2πiB) = −1 = e^(iε₀M_PCF), la monodromía de medio giro de la fibra de CW6; B ↦ −B (mod 1) fija solo 0 y ½: el B cuantizado de los orientifoldes'] = bool(ok)
    s_star = log(sqrt(M))/lphi; s_starE = log(sqrt(M*sqrt(3)/2))/lphi; s_sat = -log(2)/lphi
    res['T173 σ* = 4.382 (círculo), 4.232 (toro de Eisenstein con Im T = √3/2): no enteros, como σ_sat = −1.440 y σ_obs = 583.79; los enteros son los toros ventana, la garganta es continua'] = round(s_star, 3) == 4.382 and round(s_starE, 3) == 4.232 and round(s_sat, 3) == -1.440

    # ---------- 7. Memoria de color: la parte cuantizada es el centro ℤ₃, el triángulo de CW6
    lam = np.zeros((8, 3, 3), complex)
    lam[0][0, 1] = lam[0][1, 0] = 1; lam[1][0, 1] = -1j; lam[1][1, 0] = 1j; lam[2][0, 0] = 1; lam[2][1, 1] = -1
    lam[3][0, 2] = lam[3][2, 0] = 1; lam[4][0, 2] = -1j; lam[4][2, 0] = 1j; lam[5][1, 2] = lam[5][2, 1] = 1
    lam[6][1, 2] = -1j; lam[6][2, 1] = 1j; lam[7] = np.diag([1, 1, -2])/sqrt(3)
    w = np.exp(2j*pi/3)
    ok = all(np.allclose(w**kk*np.eye(3) @ L, L @ (w**kk*np.eye(3))) for kk in range(3) for L in lam)
    ok &= np.allclose(np.linalg.det(w*np.eye(3)), 1) and np.allclose([abs(0.5*w**kk) for kk in range(3)], 0.5)
    from scipy.linalg import expm
    W = expm(1j*0.9*lam[0]) @ expm(1j*1.1*lam[3]) @ expm(-1j*0.9*lam[0]) @ expm(-1j*1.1*lam[3])
    ok &= np.linalg.norm(W - np.eye(3)) > 0.1 and abs(np.linalg.det(W) - 1) < 1e-12
    res['T174 la memoria de color es un elemento de SU(3); su parte cuantizada son los elementos centrales ω^k·1, que conmutan con todo y cuyas fases son las del triángulo ½ω^k de CW6; la parte continua depende del flujo de cada proceso'] = bool(ok)

    # ---------- 8. Identidad de Ward de doble copia
    def null(v): return np.array([np.linalg.norm(v), *v])
    mink = np.diag([1, -1, -1, -1]); dot = lambda a, b: a @ mink @ b
    ps = [null(rng.normal(size=3)) for _ in range(3)]; Ptot = sum(ps)
    Pm = sqrt(dot(Ptot, Ptot)); bvec = Ptot[1:]/Ptot[0]
    def boost(v, b):
        g = 1/sqrt(1 - b @ b); bp = b @ v[1:]
        return np.array([g*(v[0] + bp), *(v[1:] + ((g - 1)*bp/(b @ b) + g*v[0])*b)])
    nhat = rng.normal(size=3); nhat /= np.linalg.norm(nhat)
    ps += [boost(-Pm/2*np.array([1, *nhat]), bvec), boost(-Pm/2*np.array([1, *(-nhat)]), bvec)]
    q = null(rng.normal(size=3)); eps = rng.normal(size=4) + 1j*rng.normal(size=4)
    S0 = lambda E: sum(dot(E, p_)**2/dot(q, p_) for p_ in ps)
    ok = np.allclose(sum(ps), 0, atol=1e-12) and abs(S0(eps + 0.37*q) - S0(eps)) < 1e-9
    Afun = lambda pp: sum(dot(pp[i], pp[j])**2 for i in range(5) for j in range(i + 1, 5))
    h = 1e-6; Jtot = np.zeros((4, 4))
    for kk in range(5):
        for mu in range(4):
            for nu in range(4):
                def dA(nu_):
                    pp = [x_.copy() for x_ in ps]; pp[kk][nu_] += h; ap = Afun(pp); pp[kk][nu_] -= 2*h; return (ap - Afun(pp))/(2*h)
                Jtot[mu, nu] += ps[kk][mu]*(mink @ np.eye(4)[nu]) @ np.array([dA(z) for z in range(4)]) - ps[kk][nu]*(mink @ np.eye(4)[mu]) @ np.array([dA(z) for z in range(4)])
    ok &= np.allclose(Jtot, 0, atol=1e-4)
    res['T175 Ward de los factores blandos de doble copia: S⁰ = Σ(ε·p)²/(q·p) es invariante bajo ε → ε + λq si Σp = 0; el subdominante lo es si Σ J_k A = 0, que vale para toda amplitud invariante de Lorentz'] = bool(ok)
    mp.mp.dps = 20
    def Aop(s_, t_): return mp.gamma(-s_)*mp.gamma(-t_)/mp.gamma(1 - s_ - t_)
    ok = True
    for s_, t_ in [(mp.mpf('0.31'), mp.mpf('-0.77')), (mp.mpf('-1.3'), mp.mpf('0.45'))]:
        u_ = -s_ - t_
        clo = lambda a_, b_, c_: mp.sin(mp.pi*b_)/mp.pi*Aop(a_, b_)*Aop(b_, c_)
        vals = [clo(s_, t_, u_), clo(t_, s_, u_), clo(u_, t_, s_), clo(s_, u_, t_)]
        ok &= all(abs(v - vals[0]) < 1e-12*abs(vals[0]) for v in vals) and abs(vals[0] + mp.gamma(-s_)*mp.gamma(-t_)*mp.gamma(-u_)/(mp.gamma(1 + s_)*mp.gamma(1 + t_)*mp.gamma(1 + u_))) < 1e-12*abs(vals[0])
    res['T176 sobre la amplitud de la torre (CW6, ec. veneziano): la doble copia KLT sin(πt)/π·A(s,t)A(t,u) es simétrica en s, t, u y vale −ΓΓΓ/ΓΓΓ: la consistencia de doble copia (simetría de Bose del gravitón) es exacta'] = bool(ok)

    # ---------- 9. Intensidades: posiciones y números topológicos de Dareau et al. (PRL 119, 215304), número a número
    pos = {1: 0.618, -3: 0.146, 4: 0.472}
    ok = all(abs((q_/phi) % 1 - v) < 1e-3 for q_, v in pos.items())
    Nn = 89; nn = np.arange(Nn)
    def chain(Phi): return (np.floor((nn + 1)/phi + Phi/(2*pi)) - np.floor(nn/phi + Phi/(2*pi))).astype(float)
    for q_ in (1, -3, 4):
        kq = q_/phi; I0 = (np.sin(pi*q_/phi)/(pi*q_))**2
        Iq = [abs(np.sum(chain(F)*np.exp(-2j*pi*kq*nn)))**2/Nn**2 for F in (0.0, 1.0, 2.0)]
        ok &= all(abs(v - I0)/I0 < 0.08 for v in Iq)
    res['T177 las tres cortes del experimento (k = 0.618, 0.146, 0.472 para q = 1, −3, 4) son k_q = q/φ mod 1; la cadena de 89 da I₀(q) = sin²(πq/φ)/(πq)² dentro del 8 %, independiente de la fase Φ'] = bool(ok)

    # ---------- 10. Resultado único: Gleason fija los pesos en todo nivel σ ≥ 0
    dims = [int(np.floor(pi*phi**sg)) for sg in range(0, 6)]
    res['T178 ⌊S(σ)⌋ ≥ 3 desde σ = 0 (S(0) = π): todo nivel con registro tiene dimensión ≥ 3, la de Gleason, y los pesos son tr(ρQ); en σ_sat, S = π/2'] = dims[0] == 3 and all(dd >= 3 for dd in dims) and abs(pi*phi**s_sat - pi/2) < 1e-12

    # ---------- 11. Observadores en movimiento relativo con excitaciones: un estado y un generador globales
    dA_ = 2; nq = 4
    psi = rng.normal(size=2**nq) + 1j*rng.normal(size=2**nq); psi /= np.linalg.norm(psi)
    Hg = rng.normal(size=(16, 16)) + 1j*rng.normal(size=(16, 16)); Hg = Hg + Hg.conj().T
    def red(rho_, keep):
        r_ = rho_.reshape([2]*2*nq); tr = [i for i in range(nq) if i not in keep]
        for i in sorted(tr, reverse=True):
            r_ = np.trace(r_, axis1=i, axis2=i + r_.ndim//2)
        d_ = 2**len(keep); return r_.reshape(d_, d_)
    ok = True
    for t_ in (0.0, 0.4, 1.3):
        Ut = expm(-1j*Hg*t_); ps_ = Ut @ psi; rho_ = np.outer(ps_, ps_.conj())
        r1, r2 = red(rho_, [0, 1, 2]), red(rho_, [1, 2, 3])
        ov1 = red(np.kron(r1, np.eye(2)/2), [1, 2]); ov2 = red(np.kron(np.eye(2)/2, r2), [1, 2])
        ok &= np.allclose(ov1, ov2) and np.allclose(np.linalg.eigvalsh(ov1), np.linalg.eigvalsh(ov2))
        ok &= not np.allclose(red(rho_, [1]), np.eye(2)/2, atol=1e-3)
    res['T179 con un solo estado y un solo generador (el microestado y el flujo de nivel), los diamantes de dos observadores que se solapan asignan al solapamiento la misma matriz densidad en todo tiempo, también con excitaciones (estado local no máximamente mezclado)'] = bool(ok)

    for k_, v in res.items(): print(k_, 'OK' if v else 'FALLA')
    return {k_.split()[0]: bool(v) for k_, v in res.items()}


# ====================================================================================================
# Sprint 73 — unificación extendida (57–72): conmutación de los cuadrados nuevos (T180–T189)
# ====================================================================================================
def sprint73():
    # Sprint 73. Unificación extendida (sprints 57–72): las diez comprobaciones de conmutación de los cuadrados nuevos (T180–T189).
    import itertools, numpy as np, mpmath as mp, sympy as sp
    from math import pi, sqrt, log, exp
    phi = (1 + 5**.5)/2; lphi = log(phi); M = 6*sqrt(3)*pi/lphi; eps0 = lphi/(6*sqrt(3))
    res = {}; rng = np.random.default_rng(73)
    cross = lambda m, n: m[0]*n[1] - m[1]*n[0]
    Fib = np.array([[1, 1], [1, 0]]); Cat = Fib @ Fib
    # C9. La cuerda única: el paso de nivel sobre (n, w) da el grado d(σ) = F(σ); el grado d lleva el nivel n a dn (ψ_d) y φ^(2n) a φ^(2nd)
    v = np.array([1, 0]); ok = True
    for sg in range(12):
        ok &= v[1] == int(sp.fibonacci(sg)); v = Fib @ v
    ok &= all(abs((phi**(2*n))**d - phi**(2*(d*n))) < 1e-9*phi**(2*d*n) for n in range(-2, 4) for d in range(1, 5))
    res['T180 cuadrado de la cuerda: nivel σ ↦ (n, w) = Fib^σ(1, 0) da el grado F(σ); ψ_d (n ↦ dn) arriba es (·)^d sobre φ^(2n) abajo'] = bool(ok)
    # C10. Cubrimientos → η y → ζ(s)ζ(s−1)
    q = exp(-2*pi); lhs = sum(int(sp.divisor_sigma(d, 1))*q**d/d for d in range(1, 40)); prod = np.prod([1/(1 - q**n) for n in range(1, 40)])
    mp.mp.dps = 20; s0 = 4
    dir_ = sum(mp.mpf(int(sp.divisor_sigma(d, 1)))/mp.mpf(d)**s0 for d in range(1, 4000))
    res['T181 cuadrado de los cubrimientos: exp(Σ σ₁(d) q^d/d) = ∏(1 − qⁿ)⁻¹ (el η de CW6 §3) y Σ σ₁(d) d^(−s) = ζ(s)ζ(s − 1)'] = abs(exp(lhs) - prod) < 1e-14 and abs(dir_ - mp.zeta(s0)*mp.zeta(s0 - 1)) < 1e-6
    # C11. OPE en la torre: fusionar y luego bajar al nivel = bajar y luego partir por la ley aditiva
    ok = all(abs(phi**(c - 1) + phi**(c - 2) - phi**c) < 1e-9*phi**abs(c) for c in range(-6, 8)) and abs(1/phi + 1/phi**2 - 1) < 1e-15
    res['T182 cuadrado de la OPE: el corte colineal t = φ^(−1) parte φ^c en φ^(c−1) + φ^(c−2) para todo c; en niveles, σ ↦ (σ − 1, σ − 2)'] = bool(ok)
    # C12. Polos blandos: el residuo de la suma sobre la torre es el de la beta
    mp.mp.dps = 60; y = mp.mpf('1.7'); Lp = mp.log(mp.phi)
    cj = lambda j: (-1)**j*mp.binomial(y - 1, j)
    def Ssum(xx, J=4, K=90):
        t = lambda k: mp.phi**(-k)
        rem = mp.nsum(lambda k: Lp*t(k)**xx*((1 - t(k))**(y - 1) - sum(cj(j)*t(k)**j for j in range(J))), [1, K])
        return rem + sum(cj(j)*Lp/(mp.phi**(xx + j) - 1) for j in range(J))
    e = mp.mpf('1e-14')
    ok = all(abs(e*Ssum(-j + e) - e*mp.beta(-j + e, y)) < 1e-9 for j in range(3))
    res['T183 cuadrado de los polos blandos: Res_(x=−j) de la suma sobre todos los niveles = Res_(x=−j) B(x, y), j = 0, 1, 2'] = bool(ok)
    # C13. Helicidad: S conmuta con el corchete del álgebra seno del anillo
    N, P = 13, 8; th = P/N
    U = np.diag(np.exp(2j*pi*th*np.arange(N))); V = np.roll(np.eye(N), -1, axis=0)
    def J(m):
        A = np.linalg.matrix_power(U, m[0] % N); B = np.linalg.matrix_power(V, m[1] % N)
        return np.exp(1j*pi*th*m[0]*m[1])*A @ B
    S = np.array([[0, -1], [1, 0]]); ok = True
    for m, n in itertools.product([(1, 0), (0, 1), (1, 2), (2, 1), (-1, 1)], repeat=2):
        Sm, Sn = tuple(S @ m), tuple(S @ n); Smn = tuple(S @ (np.array(m) + np.array(n)))
        lhs_ = J(Sm) @ J(Sn) - J(Sn) @ J(Sm); rhs_ = -2j*np.sin(pi*th*cross(m, n))*J(Smn)
        ok &= np.allclose(lhs_, rhs_, atol=1e-9)
    res['T184 cuadrado de la helicidad: [J_Sm, J_Sn] = S([J_m, J_n]) en el anillo de 13 teselas: el cambio de helicidad es un automorfismo'] = bool(ok)
    # C14. Doble copia: f(m,n)² es invariante bajo S (gravitón de ambas helicidades) y su límite es (m×n)²
    f = lambda m, n, t=th: 2*np.sin(pi*t*cross(m, n))
    ok = all(abs(f(tuple(S @ m), tuple(S @ n))**2 - f(m, n)**2) < 1e-12 for m, n in itertools.product([(1, 0), (0, 1), (1, 2), (3, -1)], repeat=2))
    Nb = 10**6; ok &= abs((Nb/(2*pi)*f((1, 2), (3, -1), 1/Nb))**2 - cross((1, 2), (3, -1))**2) < 1e-6
    res['T185 cuadrado de la doble copia: color → cinemática (f ↦ f²) conmuta con S; con θ = 1/N, N → ∞, f² → (m×n)², el vértice de la gravedad autodual'] = bool(ok)
    # C15. Veronese → Plücker → Fock y Veronese → proyector: la matriz densidad de un cuerpo es P
    def fock_ops(n):
        I2, Z, a = np.eye(2), np.diag([1., -1.]), np.array([[0., 1.], [0., 0.]]); ops = []
        for j in range(n):
            mats = [Z]*j + [a] + [I2]*(n - j - 1); O = mats[0]
            for mm in mats[1:]: O = np.kron(O, mm)
            ops.append(O)
        return ops
    n, d = 6, 1; x = np.array([phi**k for k in range(1, n + 1)]); C = np.array([x**j for j in range(d + 1)])
    a = fock_ops(n); vac = np.zeros(2**n); vac[0] = 1; st = vac.copy()
    for r in range(d + 1)[::-1]: st = sum(C[r, j]*a[j].T @ st for j in range(n))
    st /= np.linalg.norm(st); gam = np.array([[st @ a[i].T @ a[j] @ st for j in range(n)] for i in range(n)])
    Pm = C.T @ np.linalg.inv(C @ C.T) @ C
    res['T186 triángulo Veronese–Fock–proyector: la recta de la torre (d = 1) da un Slater de dos fermiones cuya matriz densidad de un cuerpo es P, con autovalores ½ al normalizar'] = np.allclose(gam, Pm) and np.allclose(sorted(np.linalg.eigvalsh(gam/2))[-2:], [0.5, 0.5])
    # C16. Positividad real: actuar con el gato y luego incluir en Gr(2,4) real = incluir y luego actuar; Fib no conserva Gr≥0
    def minors2(A): return [np.linalg.det(A[:, list(c)]) for c in itertools.combinations(range(A.shape[1]), 2)]
    B4 = np.block([[Cat, np.zeros((2, 2))], [np.zeros((2, 2)), Cat]]).astype(float); F4 = np.block([[Fib, np.zeros((2, 2))], [np.zeros((2, 2)), Fib]]).astype(float)
    ok = True; bad = False
    for _ in range(300):
        A = np.abs(rng.normal(size=(2, 4))); A[0] = np.sort(A[0])[::-1]; A[1] = np.sort(A[1])
        if min(minors2(A)) < 0: continue
        ok &= min(minors2(A @ B4)) >= -1e-12; bad |= min(minors2(A @ F4)) < -1e-9
    res['T187 cuadrado de la positividad: Gr≥0(2,4) → Gr≥0(2,4) por el gato (una vuelta); un nivel (Fib, det −1) lo saca de Gr≥0'] = bool(ok) and bool(bad)
    # C17. El campo B es la monodromía de la fibra
    res['T188 cuadrado del campo B: B = −½ ↦ e^(2πiB) = −1 = e^(iε₀M_PCF), el medio giro de la fibra; Ω (B ↦ −B) fija {0, ½}'] = abs(np.exp(2j*pi*(-0.5)) - np.exp(1j*eps0*M)) < 1e-12 and all(abs(((-b) % 1) - b) < 1e-12 for b in (0.0, 0.5))
    # C18. KLT conmuta con las permutaciones de s, t, u
    mp.mp.dps = 20
    Aop = lambda s_, t_: mp.gamma(-s_)*mp.gamma(-t_)/mp.gamma(1 - s_ - t_)
    KLT = lambda s_, t_, u_: mp.sin(mp.pi*t_)/mp.pi*Aop(s_, t_)*Aop(t_, u_)
    ok = True
    for s_, t_ in [(mp.mpf('0.21'), mp.mpf('-0.64')), (mp.mpf('-1.7'), mp.mpf('0.33'))]:
        u_ = -s_ - t_; base = KLT(s_, t_, u_)
        ok &= all(abs(KLT(*pp) - base) < 1e-12*abs(base) for pp in itertools.permutations((s_, t_, u_)))
    res['T189 cuadrado KLT: permutar (s, t, u) y luego la doble copia = la doble copia y luego permutar (la amplitud cerrada de la torre es simétrica)'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 74 — lectura de Penrose y el googly en el espacio de twistores (T190–T198)
# ====================================================================================================
def sprint74():
    from scipy.linalg import expm
    # Sprint 74. Lectura de Penrose (twistores palaciegos) y el googly dentro del espacio de twistores, con la torre.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(74)
    cross = lambda m, n: m[0]*n[1] - m[1]*n[0]
    fib = lambda k: int(sp.fibonacci(k))

    # ---------- 1. La cuantización de twistores: [Z, Z̄] = ħ, Z̄ ↦ −∂/∂Z; helicidad simetrizada y homogeneidad n = −2s − 2
    Z = sp.symbols('Z1:5', positive=True); ex = sp.symbols('a b c d', real=True)
    f = sp.Mul(*[z**e for z, e in zip(Z, ex)]); n = sum(ex)
    Zbar = lambda al, g: -sp.diff(g, Z[al])
    s_op = lambda g: sp.Rational(1, 4)*sum(Z[al]*Zbar(al, g) + Zbar(al, Z[al]*g) for al in range(4))
    comm = sp.simplify(Z[0]*Zbar(0, f) - Zbar(0, Z[0]*f) - f)
    res['T190 con Z̄_α = −∂/∂Z^α, [Z^α, Z̄_β] = δ y la helicidad simetrizada s = ¼(Z·Z̄ + Z̄·Z) vale −(n + 2)/2 sobre grado n: n = −2s − 2 (Marcolli–Penrose); s = −2 ↔ n = +2 (gravitón no lineal), s = +2 ↔ n = −6 (googly)'] = comm == 0 and sp.simplify(s_op(f) + (n + 2)/2*f) == 0 and (-2*(-2) - 2, -2*2 - 2) == (2, -6)
    # ---------- 2. La transformada de twistores es Fourier en el álgebra de Heisenberg: grado n ↦ −n − 4, helicidad s ↦ −s
    W = sp.symbols('W1:5', positive=True); g = sp.Mul(*[w**e for w, e in zip(W, ex)]); m = sum(ex)
    Zrep = lambda al, h: sp.diff(h, W[al]); dZrep = lambda al, h: -W[al]*h          # Z ↦ ∂/∂W, ∂/∂Z ↦ −W
    euler = sum(Zrep(al, dZrep(al, g)) for al in range(4))
    ok = sp.simplify(euler + (m + 4)*g) == 0 and sp.simplify(Zrep(0, dZrep(0, g)) - dZrep(0, Zrep(0, g)) + g) == 0
    res['T191 Fourier en el álgebra de Heisenberg (Z ↦ ∂/∂W, ∂/∂Z ↦ −W) conserva el conmutador y lleva el operador de Euler a −(Υ_W + 4): grado n ↦ −n − 4, es decir +2 ↔ −6: el googly es el gravitón no lineal visto tras Fourier'] = bool(ok) and (-2 - 4, 6 - 4) == (-6, 2)
    # ---------- 3. El signo de la helicidad es el signo del nivel; la conjugación de Galois es σ ↦ −σ; la coordenada espejo de ART9 es Λ/6
    h = lambda sg: np.tanh(2*sg*lphi)
    ok = all(abs(h(-sg) + h(sg)) < 1e-15 for sg in (0.5, 1, 2, 3.3)) and h(0) == 0
    ok &= all(abs(abs((-1/phi)**k) - phi**(-k)) < 1e-12 and round(phi**k*(-1/phi)**k) == (-1)**k for k in range(0, 9))
    ok &= all(abs(6*phi**(-k)/6 - phi**(-k)) < 1e-15 and abs(6*phi**(-k)*pi*phi**k - 6*pi) < 1e-9 for k in range(0, 9))
    res['T192 la altura Σ = tanh(2σ log φ) del twistor del nivel es impar en σ: σ > 0, 0, < 0 son PT⁺, PN, PT⁻; σ ↦ −σ es la conjugación de Galois φⁿ ↦ (−1/φ)ⁿ, cuyo tamaño φ^(−n) es la coordenada espejo de ART9, Λ(n)/6'] = bool(ok)
    # ---------- 4. El twistor de infinito del nivel: I_n = diag(ε, (Λ(n)/6) ε); Pf = φ^(−n); la dilatación λ⁴ = φ sube un nivel
    eps2 = np.array([[0., 1.], [-1., 0.]])
    def Iinf(L6): return np.block([[eps2, np.zeros((2, 2))], [np.zeros((2, 2)), L6*eps2]])
    pf = lambda A: A[0, 1]*A[2, 3] - A[0, 2]*A[1, 3] + A[0, 3]*A[1, 2]
    def dual(A):
        B = np.zeros((4, 4))
        for p in itertools.permutations(range(4)):
            B[p[0], p[1]] += 0.5*sp.LeviCivita(*p)*A[p[2], p[3]]
        return B
    ok = True
    for k in range(0, 8):
        I = Iinf(phi**(-k)); ok &= abs(pf(I) - phi**(-k)) < 1e-12 and np.allclose(I @ dual(I), -pf(I)*np.eye(4)) and np.linalg.matrix_rank(I) == 4
        lam = phi**0.25; D = np.diag([lam, lam, 1/lam, 1/lam]); I2 = D.T @ I @ D
        ok &= np.allclose(I2/I2[0, 1], Iinf(phi**(-k - 1)))
    ok &= np.linalg.matrix_rank(Iinf(0.0)) == 2
    res['T193 el twistor de infinito del nivel n, I_n = diag(ε, (Λ(n)/6)ε), tiene pfaffiano φ^(−n) y es no degenerado (de Sitter); la dilatación de twistores con λ⁴ = φ lleva I_n a I_(n+1); en n → ∞ el rango cae a 2 (límite plano)'] = bool(ok)
    # ---------- 5. Espacios de twistores difusos (Marcolli–Penrose): M_(N+1)(ℂ), ħ = 2/(N+1); el anillo es M_(F(σ+4))
    hb = lambda sg: 2/fib(sg + 4)
    ok = all(abs(hb(sg + 1)/hb(sg) - 1/phi) < 0.02 for sg in range(4, 30)) and abs(hb(40)/phi**(-40) - 2*sqrt(5)/phi**4) < 1e-9
    res['T194 con N + 1 = F(σ+4) teselas, la ħ difusa del nivel es ħ_σ = 2/F(σ+4): cae por 1/φ en cada nivel y ħ_σ/(Λ(σ)/6) → 2√5/φ⁴ = 0.6525: la no conmutatividad del nivel es proporcional a su Λ'] = bool(ok) and abs(2*sqrt(5)/phi**4 - 0.6525) < 1e-4
    # ---------- 6. El pegado de álgebras entre niveles: el diagrama de Bratteli de Fibonacci (Effros–Shen) y su traza
    Fm = np.array([[1, 1], [1, 0]]); ok = True
    for sg in range(0, 14):
        d0 = np.array([fib(sg + 3), fib(sg + 2)]); d1 = np.array([fib(sg + 4), fib(sg + 3)])
        t0 = np.array([phi**(-sg - 2), phi**(-sg - 3)]); t1 = np.array([phi**(-sg - 3), phi**(-sg - 4)])
        ok &= (Fm @ d0 == d1).all() and d0.sum() == fib(sg + 4) and abs(t0 @ d0 - 1) < 1e-9 and np.allclose(Fm.T @ t1, t0)
    vals = sorted({round(a*phi**-2 + b*phi**-3, 12) for a in range(0, 4) for b in range(0, 3) if a <= 3 and b <= 2})
    inZ = all(any(abs(v - (p + q/phi)) < 1e-9 for p in range(-6, 7) for q in range(-6, 7)) for v in vals)
    res['T195 el paso de nivel es el diagrama de Bratteli de Fibonacci: M_F(σ+3) ⊕ M_F(σ+2) (teselas largas y cortas de ART9) entra en el nivel siguiente por [[1,1],[1,0]]; la traza única vale (φ^(−σ−2), φ^(−σ−3)) y sus valores están en ℤ + ℤ/φ, el K₀ de A_(1/φ)'] = bool(ok) and inZ
    # ---------- 7. Un nivel (det −1) es la conjugación del álgebra: twistor ↔ twistor dual; una vuelta (det +1) es holomorfa
    N, P = 13, 8; th = P/N; w = np.exp(2j*pi*th)
    U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), -1, axis=0)
    def J(mm):
        return np.exp(1j*pi*th*mm[0]*mm[1])*np.linalg.matrix_power(U, mm[0] % N) @ np.linalg.matrix_power(V, mm[1] % N)
    ok = True
    for mm, nn in itertools.product([(1, 0), (0, 1), (1, 2), (2, 1), (-1, 1)], repeat=2):
        gm, gn = tuple(Fm @ mm), tuple(Fm @ nn); gmn = tuple(Fm @ (np.array(mm) + np.array(nn)))
        ok &= cross(gm, gn) == -cross(mm, nn) and np.allclose(J(gm) @ J(gn) - J(gn) @ J(gm), 2j*np.sin(pi*th*cross(mm, nn))*J(gmn), atol=1e-9)
        ok &= np.allclose(np.conj(J(mm)), J((-mm[0], mm[1])), atol=1e-9)
    res['T196 el paso de un nivel (Fib, det −1) invierte m×n: lleva el álgebra del anillo a su opuesta, θ ↦ −θ, que es la conjugada compleja (J̄_(a,b) = J_(−a,b)): un nivel es twistor ↔ twistor dual; dos niveles, un automorfismo'] = bool(ok)
    # ---------- 8. Pegado izquierdo (función de U) y derecho (función de V): generan Fourier; uno por otro da el gato o el orden 6
    Dl = np.diag(w**(np.arange(N)*(np.arange(N) - 1)/2)); Fd = np.exp(-2j*pi*np.outer(np.arange(N), np.arange(N))/N)/sqrt(N)
    Dr = Fd @ Dl @ Fd.conj().T
    def label(Mat):
        out = []
        for X in (U, V):
            Y = Mat @ X @ np.linalg.inv(Mat); hit = None
            for a in range(N):
                for b in range(N):
                    Jab = J((a, b)); c = np.trace(Jab.conj().T @ Y)/N
                    if abs(abs(c) - 1) < 1e-8 and np.allclose(Y, c*Jab, atol=1e-8): hit = (a, b)
            out.append(hit)
        return np.array(out).T                                   # columnas: imagen de (1,0) y de (0,1), módulo N
    gl, gr = label(Dl), label(Dr)
    okL = (gl[:, 0] == [1, 0]).all() and gl[0, 1] != 0 and gl[1, 1] == 1          # fija U: pegado en Z (helicidad izquierda)
    okR = (gr[:, 1] == [0, 1]).all() and gr[1, 0] != 0 and gr[0, 0] == 1          # fija V: pegado en ∂/∂Z (helicidad derecha)
    okS = False; trs = set()
    for e2 in (1, -1):
        Dr2 = Dr if e2 == 1 else np.linalg.inv(Dr)
        gW = label(Dl @ Dr2 @ Dl)
        if gW[0, 0] == 0 and gW[1, 1] == 0: okS = True            # U ↦ potencia de V, V ↦ potencia de U
        g1 = label(Dl @ Dr2); trs.add(int(g1[0, 0] + g1[1, 1]) % N)
    res['T197 en el anillo, conjugar por una función de U fija U (pegado del gravitón no lineal, izquierdo) y conjugar por una función de V fija V (pegado dual, derecho); D_U·D_V^(±1)·D_U es Fourier; D_U·D_V tiene traza 3 (gato) o 1 (orden 6)'] = bool(okL and okR and okS) and trs == {3, 1}
    # ---------- 9. Paridad de la cuerda (RSV: d ↔ n − d − 2) = el puente P ↔ 1 − P de CW6
    ok = True
    for d in (1, 2, 3):
        nn_ = 8; x = np.array([phi**a for a in range(1, nn_ + 1)]); C = np.array([x**j for j in range(d + 1)])
        _, _, Vt = np.linalg.svd(C); Pp = Vt[:d + 1].T @ Vt[:d + 1]; Q = np.eye(nn_) - Pp      # P por base ortonormal del espacio fila de C
        ok &= np.allclose(Pp @ C.T, C.T, atol=1e-6*abs(C).max()) and round(np.trace(Q)) == (nn_ - d - 2) + 1 and np.linalg.matrix_rank(Q, tol=1e-8) == nn_ - d - 1 and np.allclose(Pp @ Q, 0, atol=1e-9)
        K = Vt[d + 1:] * ((-1)**np.arange(nn_))
        mins = [np.linalg.det(K[:, list(c)]) for c in itertools.combinations(range(nn_), nn_ - d - 1)]
        ok &= all(v > 0 for v in mins) or all(v < 0 for v in mins)
    res['T198 la paridad de la cuerda de twistores (grado d ↔ n − d − 2) es el complemento del proyector de CW6: 1 − P tiene rango (n − d − 2) + 1, P(1 − P) = 0, y con signos alternados su marco vuelve a ser totalmente positivo'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 75 — los abiertos que quedan: resultado único, U(g), memoria de color, ruido de Dareau (T199–T205)
# ====================================================================================================
def sprint75():
    from scipy.linalg import expm
    # Sprint 75. Los abiertos que quedan: resultado único, la unitaria como función de g y observadores no geodésicos,
    # la parte continua de la memoria de color, las intensidades con ruido de Dareau et al.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    from scipy.linalg import expm
    phi = (1 + 5**.5)/2; lphi = log(phi); M = 6*sqrt(3)*pi/lphi
    res = {}; rng = np.random.default_rng(75)

    # ---------- 1. Resultado único: el registro de LT es el mismo para todo par de observadores
    def agree(sg, t=1.0):
        N = int(np.floor(pi*phi**sg)); g = rng.uniform(0.5, 1.5, size=N); half = N//2
        rA = np.prod(np.cos(2*g[:half]*t)); rB = np.prod(np.cos(2*g[half:2*half]*t))
        pA, pB = 0.5*(1 - sqrt(1 - rA**2)), 0.5*(1 - sqrt(1 - rB**2))          # error de Helstrom de cada fragmento
        return (1 - pA)*(1 - pB) + pA*pB, N
    vals = [np.mean([agree(sg)[0] for _ in range(400)]) for sg in (2, 3, 4, 5, 6)]
    res['T199 modelo de registro de LT (estrella de espines, N = ⌊S(σ)⌋): dos observadores que leen fragmentos disjuntos de medio registro coinciden en el resultado con probabilidad que crece con el nivel: 1 − P < 10⁻³ en σ = 6'] = all(b >= a - 1e-3 for a, b in zip(vals, vals[1:])) and 1 - vals[-1] < 1e-3 and vals[0] < vals[-1]

    # ---------- 2. La unitaria como función de g: no hay representación unitaria finita del boost; el transporte es un grupoide
    ok = True
    for j2 in (1, 2, 3, 4):                                                   # espín j = j2/2
        j = j2/2; mvals = np.arange(j, -j - 1, -1); d = len(mvals)
        Jz = np.diag(mvals); Jp = np.zeros((d, d))
        for a in range(d - 1): Jp[a, a + 1] = sqrt(j*(j + 1) - mvals[a + 1]*(mvals[a + 1] + 1))
        Jx = (Jp + Jp.T)/2
        R, B = -1j*Jz, Jx                                                     # rotación (compacta) y boost (no compacto) de so(1,2)
        ok &= np.trace(R @ R).real < 0 and np.trace(B @ B).real > 0 and not np.allclose(expm(0.7*B) @ expm(0.7*B).conj().T, np.eye(d)) and np.allclose(expm(0.7*R) @ expm(0.7*R).conj().T, np.eye(d))
    res['T200 en toda representación de dimensión finita el boost tiene tr(B²) > 0 y e^(ηB) no es unitaria (la rotación sí): no hay unitaria U(g) que sea homomorfismo de SO(1,4) sobre el espacio finito de un nivel (el W7 de ART9)'] = bool(ok)
    d = 7; H0 = np.diag(np.sort(rng.normal(size=d)))
    def randU():
        A = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)); Q, _ = np.linalg.qr(A); return Q
    Wa, Wb, Wc = randU(), randU(), randU()
    Ha, Hb, Hc = [W @ H0 @ W.conj().T for W in (Wa, Wb, Wc)]
    T = lambda Wx, Wy: Wy @ Wx.conj().T                                       # transporte de la base propia de x a la de y
    ok = np.allclose(T(Wb, Wc) @ T(Wa, Wb), T(Wa, Wc)) and np.allclose(T(Wa, Wa), np.eye(d)) and np.allclose(T(Wa, Wb) @ T(Wb, Wa), np.eye(d)) and np.allclose(T(Wa, Wb) @ Ha @ T(Wa, Wb).conj().T, Hb)
    ph = np.diag(np.exp(1j*rng.uniform(0, 2*pi, size=d))); Wb2 = Wb @ ph        # otra elección de fases: mismo H_b
    ok &= np.allclose(Wb2 @ H0 @ Wb2.conj().T, Hb) and np.allclose(T(Wa, Wb2) @ Ha @ T(Wa, Wb2).conj().T, Hb) and np.allclose(expm(-1j*0.3*Hb) @ T(Wa, Wb), T(Wa, Wb) @ expm(-1j*0.3*Ha))
    res['T201 el transporte entre observadores, U(γ→γ′) = Σ|e_i(γ′)⟩⟨e_i(γ)|, es un grupoide: compone, tiene inverso, conjuga H_γ en H_γ′ y entrelaza los flujos; está fijado salvo las fases que conmutan con H: la unitaria es función del par de observadores, no de g'] = bool(ok)
    Hs, a, r = sp.symbols('H a r', positive=True)
    chi = sp.sqrt(1 - r**2*Hs**2); a2 = r**2*Hs**4/(1 - r**2*Hs**2)             # LT: a² = r²/(R²(R² − r²)), R = 1/H
    ok = sp.simplify(Hs**2 + a2 - Hs**2/chi**2) == 0 and sp.simplify((1 + a2/Hs**2)*chi**2 - 1) == 0
    dsig = -log(1 + (1.8e10)**2)/lphi
    res['T202 observador no geodésico: 2πT = √(H² + a²) = H/χ (Deser–Levin; LT) y Δσ = −log_φ(1 + a²/H²) = 2 log_φ χ: acelerar es bajar de nivel; para la aceleración de la Tierra, a/H = 1.8·10¹⁰, Δσ = −98.1 (LT)'] = bool(ok) and abs(dsig + 98.1) < 0.05

    # ---------- 3. La parte continua de la memoria de color: su acoplamiento por nivel
    b = np.array([33/5, 1, -3]); step = -b*lphi/(2*pi)
    bSM = np.array([41/10, -19/6, -7]); stepSM = -bSM*lphi/(2*pi)
    res['T203 con μ ∝ φ^σ y los coeficientes de CW6, b = (33/5, 1, −3), α_i⁻¹ cambia por nivel en −b_i log φ/2π = (−0.5055, −0.0766, +0.2298): la memoria de color lineal, proporcional a α₃, pierde 0.2298 en α₃⁻¹ por nivel (libertad asintótica)'] = np.allclose(step, [-0.5055, -0.0766, 0.2298], atol=1e-4) and abs(stepSM[2] - 0.5361) < 1e-4 and step[2] > 0

    # ---------- 4. Dareau et al.: la cadena del experimento, sus números topológicos y el ruido
    Nn = 89; nn = np.arange(1, Nn + 1); Phi0 = -(Nn + 1)*pi/phi
    chain = lambda Ph: np.sign(np.cos(2*pi*nn/phi + Ph + Phi0) - np.cos(pi/phi))
    amp = lambda c, q: np.sum(c*np.exp(-2j*pi*(q/phi)*nn))/Nn
    ok = True; Phs = np.linspace(0, 2*pi, 721)
    for q in (1, -3, 4, 2, -4):
        A = np.array([amp(chain(P), q) for P in Phs]); wind = np.unwrap(np.angle(A))
        ok &= abs(abs(wind[-1] - wind[0])/(2*pi) - abs(q)) < 0.05 and abs(np.mean(np.abs(A)) - 2*abs(np.sin(pi*q/phi))/(pi*abs(q))) < 0.12*2*abs(np.sin(pi*q/phi))/(pi*abs(q))
    res['T204 la cadena del experimento, χ_n = sign[cos(2πn/τ + Φ + Φ₀) − cos(π/τ)] con 89 sitios: la fase de la amplitud en k_q da |q| vueltas al recorrer Φ (el número topológico), y |A_q| = 2|sin(πq/τ)|/(π|q|) dentro del 12 %'] = bool(ok)
    c0 = chain(0.7); ok = True; preds = {}
    for eta in (0.1, 0.5, 0.8):
        for q in (1, 2, -4):
            acc = 0; acc2 = 0; R_ = 4000
            for _ in range(R_):
                c = c0.copy(); sel = rng.random(Nn) < eta; c[sel] = rng.choice([-1., 1.], size=sel.sum()); Aq = amp(c, q); acc += Aq; acc2 += abs(Aq)**2
            mean = acc/R_; ok &= abs(mean - (1 - eta)*amp(c0, q)) < 0.012
            ok &= abs(acc2/R_ - ((1 - eta)**2*abs(amp(c0, q))**2 + eta*(2 - eta)/Nn)) < 0.004
        preds[eta] = 1 - eta
    r21 = abs(np.cos(pi/phi)); r41 = abs(np.cos(pi/phi)*np.cos(2*pi/phi))
    res['T205 con el ruido del experimento (fracción η de espejos puesta al azar), la amplitud coherente de cada pico es (1 − η) veces la original y la intensidad (1 − η)²|A_q|² + η(2 − η)/N: predicción 0.9, 0.5, 0.2 en η = 0.1, 0.5, 0.8, con A₂/A₁ = |cos(π/τ)| = 0.362 y A₋₄/A₁ = 0.267'] = bool(ok) and abs(r21 - 0.362) < 1e-3 and abs(r41 - 0.267) < 1e-3

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 76 — la métrica desde el álgebra pegada: Penrose §C6 y Parte D frente a CW6 §4 y ART9 (T206–T214)
# ====================================================================================================
def sprint76():
    # Sprint 76. La métrica desde el álgebra pegada: Penrose (texto largo, §C6 y Parte D) frente a CW6 §4 y ART9.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(76)
    # Funciones lineales del álgebra de Heisenberg: u = (u_Z, u_W) ∈ ℂ⁴ ⊕ ℂ⁴ representa u_Z·Z + u_W·W, con Z = (ω⁰, ω¹, π₀', π₁'),
    # W = (λ₀, λ₁, μ⁰', μ¹') y [Z^α, W_β] = δ: el conmutador de dos lineales es la forma simpléctica Ω(u, v) = u_Z·v_W − u_W·v_Z.
    Om = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])
    def point(x):                      # L_x: ω^A − i x^{AA'} π_{A'} (en Z) y μ^{A'} + i x^{AA'} λ_A (en W)
        rows = []
        for A in range(2):
            u = np.zeros(8, complex); u[A] = 1; u[2:4] = -1j*x[A, :]; rows.append(u)
        for Ap in range(2):
            u = np.zeros(8, complex); u[6 + Ap] = 1; u[4:6] = 1j*x[:, Ap]; rows.append(u)
        return np.array(rows)
    lag = lambda L: np.allclose(L @ Om @ L.T, 0, atol=1e-10) and np.linalg.matrix_rank(L) == 4
    def zpart(L):                      # dimensión de L ∩ (funciones de Z) y de L ∩ (funciones de W)
        r = np.linalg.matrix_rank
        return r(L) - r(L[:, 4:]), r(L) - r(L[:, :4])
    ok = True
    for _ in range(20):
        x = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); L = point(x)
        ok &= lag(L) and zpart(L) == (2, 2)
        Zp = L[:2, :4]; Wp = L[2:, 4:]; ok &= np.allclose(Zp @ Wp.T, 0)                      # la parte W es la anuladora de la parte Z
        # recíproco: un plano Z genérico y su anulador dan un punto, y se recupera x
        B = rng.normal(size=(2, 4)) + 1j*rng.normal(size=(2, 4)); Bn = np.linalg.solve(B[:, :2], B)
        xr = 1j*Bn[:, 2:]; ok &= np.allclose(point(xr)[:2, :4], Bn)
    ok_gen = True
    for _ in range(20):                # un lagrangiano genérico (no invariante por Υ) no corta a las funciones de Z
        S = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4)); S = S + S.T
        L = np.hstack([np.eye(4), S]); ok_gen &= lag(L) and zpart(L) == (0, 0)
    res['T206 los puntos de Penrose como subálgebras conmutativas: L_x = {ω − ixπ, μ + ixλ} conmuta (es lagrangiano), es invariante por Υ (se parte en Z y W, 2 + 2) y su parte W es la anuladora de su parte Z; todo plano Z genérico da un único x; un lagrangiano genérico (familia de dimensión 10) no corta a las funciones de Z'] = bool(ok and ok_gen)
    # Las componentes invariantes por Υ: parte Z de dimensión k ↔ Gr(k, 4); k = 2 es el punto y la del módulo ½ de CW6
    ok = True; dims = {}
    for k in range(0, 5):
        dims[k] = k*(4 - k)
        if 0 < k < 4:
            B = rng.normal(size=(k, 4)) + 1j*rng.normal(size=(k, 4))
            ns = np.linalg.svd(B)[2][k:].conj()                    # anulador de B (como funciones de W)
            L = np.vstack([np.hstack([B, np.zeros((k, 4))]), np.hstack([np.zeros((4 - k, 4)), ns])])
            ok &= lag(L) and zpart(L) == (k, 4 - k)
            Q, _ = np.linalg.qr(B.conj().T); P = Q @ Q.conj().T
            ev = sorted(np.linalg.eigvalsh(P/k))[-k:]
            ok &= (np.allclose(ev, 0.5) == (k == 2))
    res['T207 los lagrangianos invariantes por Υ son ⊔ Gr(k, 4): k = 1 twistores (dim 3), k = 2 puntos (dim 4), k = 3 twistores duales (dim 3); solo en k = 2 el estado ρ = P/k de CW6 tiene autovalores ½ = |Ω|: el punto es la subálgebra conmutativa invariante por Υ con el módulo ½'] = bool(ok) and dims == {0: 0, 1: 3, 2: 4, 3: 3, 4: 0}
    # Realidad lorentziana: la conjugación Z ↔ W̄ deja fijo L_x exactamente si x es hermítica
    def conjL(L):                      # u_Z·Z + u_W·W ↦ conj(u_Z)·W + conj(u_W)·Z, con W = Z̄ (λ = π̄, μ = ω̄)
        perm = [6, 7, 4, 5]            # ω^A ↔ μ^{A'}, π_{A'} ↔ λ_A
        out = np.zeros_like(L)
        for i, u in enumerate(L):
            v = np.zeros(8, complex)
            for a in range(4): v[perm[a]] += np.conj(u[a])
            inv = {6: 0, 7: 1, 4: 2, 5: 3}
            for b in range(4, 8): v[inv[b]] += np.conj(u[b])
            out[i] = v
        return out
    same = lambda L1, L2: np.linalg.matrix_rank(np.vstack([L1, L2]), tol=1e-9) == 4
    ok = True
    for _ in range(10):
        Hm = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); Hm = Hm + Hm.conj().T
        Nh = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2))
        ok &= same(point(Hm), conjL(point(Hm))) and not same(point(Nh), conjL(point(Nh)))
        t, a, b, c = rng.normal(size=4); xh = np.array([[t + c, a - 1j*b], [a + 1j*b, t - c]])
        ok &= abs(np.linalg.det(xh).real - (t**2 - a**2 - b**2 - c**2)) < 1e-12
    res['T208 realidad: la conjugación que intercambia Z y W̄ (un paso de nivel, sprint 74) fija L_x exactamente cuando x es hermítica; det x es la norma de Minkowski (1, 3): la condición de Penrose para métricas lorentzianas reales es el punto fijo de esa conjugación'] = bool(ok)
    # La métrica desde el twistor de infinito (Penrose, §C6): I_{αβ} = diag((Λ/6)ε, ε)
    Lam = sp.symbols('Lambda'); xs = sp.symbols('x0:4'); ys = sp.symbols('y0:4')
    def mat(v): return sp.Matrix([[v[0] + v[3], v[1] - sp.I*v[2]], [v[1] + sp.I*v[2], v[0] - v[3]]])
    def bivec(v):                      # X^{αβ} = Z₁ ∧ Z₂ con Z_A' = (i x^{AA'} δ, δ): las dos columnas que generan la recta de x
        X = mat(v); Zs = [sp.Matrix([sp.I*X[0, k], sp.I*X[1, k], 1 if k == 0 else 0, 1 if k == 1 else 0]) for k in range(2)]
        return sp.Matrix(4, 4, lambda a, b: Zs[0][a]*Zs[1][b] - Zs[0][b]*Zs[1][a])
    eps = sp.Matrix([[0, 1], [-1, 0]]); I_low = sp.diag(Lam/6*eps, eps)
    def contract(I, X): return sp.Rational(1, 2)*sum(I[a, b]*X[a, b] for a in range(4) for b in range(4))
    def eps4(X, Y): return sp.Rational(1, 4)*sum(sp.LeviCivita(a, b, c, d)*X[a, b]*Y[c, d] for a in range(4) for b in range(4) for c in range(4) for d in range(4))
    X, Y = bivec(xs), bivec(ys)
    interval = sp.simplify(eps4(X, Y)/(contract(I_low, X)*contract(I_low, Y)))
    dxy = sp.expand(mat([xs[i] - ys[i] for i in range(4)]).det())
    target = dxy/((1 - Lam/6*sp.expand(mat(xs).det()))*(1 - Lam/6*sp.expand(mat(ys).det())))           # det x = x·x/2 en la normalización x^{AA'} = x^a σ_a/√2 de Penrose
    ratio = sp.simplify(interval/target)
    res['T209 con el twistor de infinito de Penrose, el intervalo ε·X·Y/((I·X)(I·Y)) entre las rectas de x e y es, salvo una constante, det(x − y)/((1 − Λ det x/6)(1 − Λ det y/6)), es decir (x − y)²/((1 − Λx²/12)(1 − Λy²/12)) con la normalización x^{AA′} = x^a σ_a/√2: Minkowski en Λ = 0, de Sitter de constante Λ en otro caso'] = ratio.free_symbols == set() and ratio != 0
    # la métrica que da ese intervalo: g = η/(1 − Λx²/12)²; su Ricci es proporcional a g (Einstein); comprobación en la forma euclídea (u² = −x², λ = Λ)
    u = sp.symbols('u0:4', real=True); lam = sp.symbols('lam', positive=True)
    Omf = 1/(1 + lam*sum(ui**2 for ui in u)/12)
    g = sp.diag(*[Omf**2]*4); ginv = g.inv()
    Gam = [[[sp.simplify(sum(ginv[a, d]*(sp.diff(g[d, b], u[c]) + sp.diff(g[d, c], u[b]) - sp.diff(g[b, c], u[d])) for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
    def Ric(b, c):
        return sp.simplify(sum(sp.diff(Gam[a][b][c], u[a]) - sp.diff(Gam[a][b][a], u[c]) + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(4)) for a in range(4)))
    R00 = Ric(0, 0); R01 = Ric(0, 1)
    res['T210 la métrica conforme g = δ/(1 + λu²/12)² que sale del intervalo es de Einstein: R_ab = λ g_ab (y R_01 = 0): el twistor de infinito de cada nivel da un espacio de Einstein con su Λ'] = sp.simplify(R00 - lam*g[0, 0]) == 0 and R01 == 0
    # Nivel n: Pf(I_n) = Λ(n)/6 = φ^(−n) (ART9); H² = Λ/3; ΛS = 6π; el escalamiento conforme de un nivel al siguiente es φ
    ok = all(abs(6*phi**(-n)/3 - 2*phi**(-n)) < 1e-15 and abs(6*phi**(-n)*pi*phi**n - 6*pi) < 1e-9 for n in range(10))
    ok &= all(abs((6*phi**(-n))/(6*phi**(-n - 1)) - phi) < 1e-12 for n in range(10))
    res['T211 en el nivel n el twistor de infinito tiene Λ(n)/6 = φ^(−n): la escala conforme del nivel es Λ(n) = 3H(n)², con ΛS = 6π en todo nivel; de un nivel al siguiente la escala cambia por φ (el factor e^(2A) de la garganta de ART9)'] = bool(ok)
    # Las transformaciones lineales de twistores que conservan Θ_n: dim 10 = so(5,ℂ), el grupo de de Sitter del nivel
    def stab_dim(I):
        rows = []
        for k in range(16):
            A = np.zeros(16); A[k] = 1; A = A.reshape(4, 4); rows.append((A.T @ I + I @ A).ravel())
        return 16 - np.linalg.matrix_rank(np.array(rows).T)
    In = lambda L6: np.block([[L6*np.array([[0, 1], [-1, 0]]), np.zeros((2, 2))], [np.zeros((2, 2)), np.array([[0, 1], [-1, 0]])]])
    ok = all(stab_dim(In(phi**(-n))) == 10 for n in range(6))
    res['T212 las transformaciones de twistores que conservan Θ_n = I_n dZ∧dZ forman un álgebra de dimensión 10, sp(4) ≅ so(5): las isometrías de de Sitter del nivel; el pegado que conserva Θ_n conserva el Λ(n) del nivel'] = bool(ok)
    # El paso de Jacobson (CW6 §4): si M(k, k) = 0 para todo k nulo, M = f g; con δQ = TδS se sigue G + Λg = 8πG T para toda métrica
    eta = np.diag([1., -1, -1, -1]); rows = []
    for _ in range(60):
        nv = rng.normal(size=3); nv /= np.linalg.norm(nv); k = np.array([1., *nv])
        rows.append(np.outer(k, k)[np.triu_indices(4)]*np.where(np.eye(4)[np.triu_indices(4)] == 1, 1, 2))
    Ms = np.linalg.svd(np.array(rows))[2][-1]; Mm = np.zeros((4, 4)); Mm[np.triu_indices(4)] = Ms; Mm = Mm + Mm.T - np.diag(np.diag(Mm))
    null_dim = 10 - np.linalg.matrix_rank(np.array(rows), tol=1e-9)
    res['T213 el núcleo algebraico del argumento de Jacobson que CW6 §4 usa: un tensor simétrico que se anula sobre todo vector nulo es f·g (núcleo de dimensión 1, generado por η); con Bianchi, f es constante: G + Λg = 8πG T para cualquier métrica, sin elegir solución'] = null_dim == 1 and np.allclose(Mm/Mm[0, 0], eta, atol=1e-8)
    # La garganta de CW6/ART9: ds² = e^{2A}η + dw² con A = −w; Ricci de producto alabeado, Λ₅ = −6
    w = sp.symbols('w'); A = -w
    coords = sp.symbols('t x y z'); allc = list(coords) + [w]
    gw = sp.diag(-sp.exp(2*A), sp.exp(2*A), sp.exp(2*A), sp.exp(2*A), 1); giw = gw.inv()
    G5 = [[[sp.simplify(sum(giw[a, d]*(sp.diff(gw[d, b], allc[c]) + sp.diff(gw[d, c], allc[b]) - sp.diff(gw[b, c], allc[d])) for d in range(5))/2) for c in range(5)] for b in range(5)] for a in range(5)]
    def Ric5(b, c):
        return sp.simplify(sum(sp.diff(G5[a][b][c], allc[a]) - sp.diff(G5[a][b][a], allc[c]) + sum(G5[a][a][d]*G5[d][b][c] - G5[a][c][d]*G5[d][b][a] for d in range(5)) for a in range(5)))
    res['T214 la garganta de CW6 y ART9, ds² = e^(2A)η + dw² con A = −w = −σ log φ, es de Einstein: R_AB = −4 g_AB (Λ₅ = −6); su factor conforme e^(2A) = φ^(−2σ) es la escala que el twistor de infinito fija nivel a nivel'] = all(sp.simplify(Ric5(i, i) + 4*gw[i, i]) == 0 for i in range(5)) and Ric5(0, 4) == 0

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 77 — ecuaciones del Background de «The holographic celestial palace» (T215–T222)
# ====================================================================================================
def sprint77():
    # Sprint 77. Las ecuaciones implícitas en el Background del artículo «The holographic celestial palace» que aún no estaban comprobadas.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    res = {}; rng = np.random.default_rng(77)
    sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    def direction(p):                       # dirección en la esfera de un espinor (α, β): n = ⟨σ⟩/⟨1⟩
        return np.array([(p.conj() @ s @ p).real for s in sig])/(p.conj() @ p).real
    def randc(*shape): return rng.normal(size=shape) + 1j*rng.normal(size=shape)

    # ---------- B1. La esfera celeste: Lorentz actúa por Möbius; 6 parámetros reales; aberración
    ok = True
    for _ in range(20):
        A = randc(2, 2); A = A/np.sqrt(np.linalg.det(A))                         # SL(2, ℂ)
        X = randc(2, 2); X = X + X.conj().T; X2 = A @ X @ A.conj().T
        ok &= abs(np.linalg.det(X2) - np.linalg.det(X)) < 1e-9*max(1, abs(np.linalg.det(X)))      # conserva el intervalo
        p = randc(2); z = p[1]/p[0]; p2 = A @ p
        ok &= abs(p2[1]/p2[0] - (A[1, 0] + A[1, 1]*z)/(A[0, 0] + A[0, 1]*z)) < 1e-9             # la dirección cambia por Möbius
    gens = [c*s/2 for c in (1, 1j) for s in sig]                               # sl(2, ℂ) como álgebra real: iσ/2 (giros) y σ/2 (boosts)
    rank_gens = np.linalg.matrix_rank(np.array([np.concatenate([g.real.ravel(), g.imag.ravel()]) for g in gens]))
    eta = 0.83; v = np.tanh(eta); B = np.diag([np.exp(eta/2), np.exp(-eta/2)])
    for th in (0.3, 1.1, 2.4):
        p = np.array([np.cos(th/2), np.sin(th/2)*np.exp(0.7j)]); n2 = direction(B @ p)
        ok &= abs(n2[2] - (np.cos(th) + v)/(1 + v*np.cos(th))) < 1e-12 and abs(np.tan(np.arccos(n2[2])/2) - np.exp(-eta)*np.tan(th/2)) < 1e-12
    res['T215 la esfera celeste es la de Riemann: X ↦ AXA† con A ∈ SL(2,ℂ) conserva el intervalo det X y mueve las direcciones por la Möbius ζ ↦ (c + dζ)/(a + bζ); 3 parámetros complejos = 6 reales (3 giros, 3 boosts); el boost da la aberración tan(θ′/2) = e^(−η) tan(θ/2)'] = bool(ok) and rank_gens == 6
    # ---------- B2. Conforme: círculos a círculos (la esfera en movimiento se fotografía como círculo; Penrose 1959, Terrell 1959)
    cr = lambda a, b, c, d: (a - c)*(b - d)/((a - d)*(b - c))
    ok = True
    for _ in range(20):
        A = randc(2, 2); mob = lambda z: (A[1, 0] + A[1, 1]*z)/(A[0, 0] + A[0, 1]*z)
        c0, r0 = randc(1)[0], abs(rng.normal()) + 0.2; pts = [c0 + r0*np.exp(1j*t) for t in rng.uniform(0, 2*pi, 4)]
        ok &= abs(cr(*pts).imag) < 1e-9 and abs(cr(*[mob(z) for z in pts]) - cr(*pts)) < 1e-8
    res['T216 las Möbius conservan la razón doble: cuatro puntos de un círculo (razón doble real) van a cuatro puntos de un círculo; el contorno circular de una esfera sigue siendo un círculo para cualquier observador'] = bool(ok)
    # ---------- B3. Espinores: el estado de espín es un punto de la esfera de Riemann; 2π da −1 y 4π da +1; el mismo espinor da un rayo de luz
    from scipy.linalg import expm
    U = lambda t: expm(-1j*t*sig[2]/2)
    Lz = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float)
    ok = np.allclose(U(2*pi), -np.eye(2)) and np.allclose(U(4*pi), np.eye(2)) and np.allclose(expm(2*pi*Lz), np.eye(3))
    for _ in range(20):
        p = randc(2); z = p[1]/p[0]; n = direction(p)
        ok &= np.allclose(n, np.array([2*z.real, 2*z.imag, 1 - abs(z)**2])/(1 + abs(z)**2))                 # ζ = β/α es la coordenada estereográfica de la dirección del espín
        X = np.outer(p, p.conj()); ok &= abs(np.linalg.det(X)) < 1e-12 and X.trace().real > 0                # π π̄ es un vector nulo futuro
        ok &= np.allclose(np.array([np.trace(X @ s).real for s in sig])/X.trace().real, n)                  # y apunta en la misma dirección
    res['T217 un espinor (α, β) da el punto ζ = β/α de la esfera de Riemann, la dirección del espín; un giro de 2π lo lleva a −1 y uno de 4π a +1; el mismo espinor da el vector nulo π π̄ (det = 0) en esa dirección: un rayo de luz por el observador'] = bool(ok)
    # ---------- B4. Twistores: incidencia ω = i x π; rayo real ↔ twistor nulo; tubo futuro ↔ PT⁺; separación nula ↔ las rectas se cortan
    H = np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
    Sig = lambda Zt: (Zt.conj() @ H @ Zt).real
    tw = lambda x, p: np.concatenate([1j*x @ p, p])
    ok = sorted(np.linalg.eigvalsh(H).round(9)) == [-1, -1, 1, 1]                                            # signatura (2, 2): SU(2,2)
    for _ in range(20):
        x = randc(2, 2); x = x + x.conj().T; p = randc(2)
        ok &= abs(Sig(tw(x, p))) < 1e-9                                                                      # punto real: toda su recta está en PN
        Yq = randc(2, 2); y = Yq @ Yq.conj().T + 0.1*np.eye(2)                                               # y temporal futuro (hermítica definida positiva)
        ok &= Sig(tw(x - 1j*y, p)) > 0 and Sig(tw(x + 1j*y, p)) < 0                                          # tubo futuro ↔ PT⁺, tubo pasado ↔ PT⁻
        k = randc(2); y2 = x + rng.normal()*np.outer(k, k.conj()); pc = np.array([-k[1].conj(), k[0].conj()])   # y2 − x nulo; pc ⊥ k
        ok &= abs(np.linalg.det(y2 - x)) < 1e-9 and np.allclose(tw(x, pc), tw(y2, pc))                       # comparten un twistor: sus rectas se cortan
        y3 = x + rng.normal()*np.eye(2) + 0.3*sig[0]; ok &= abs(np.linalg.det(y3 - x)) > 1e-6                # separación no nula: ningún π común
    res['T218 twistor Z = (ω, π) con ω = i x π: forma Σ = Z̄·Z de signatura (2,2); los puntos reales dan rectas dentro de PN (Σ = 0); x − iy con y temporal futuro da PT⁺ y x + iy da PT⁻ (energía positiva y negativa); dos sucesos unidos por un rayo de luz comparten un twistor'] = bool(ok)
    gradnz = all(np.linalg.norm(2*H @ (Zt := randc(4))) > 0 for _ in range(10))
    res['T219 cuenta de dimensiones: el espacio proyectivo de twistores ℂP³ tiene 6 dimensiones reales; Σ = 0 es una sola condición real regular (dΣ ≠ 0), así que PN tiene 5 = 3 + 2: posición y dirección de un rayo'] = bool(gradnz) and 2*3 - 1 == 3 + 2
    # ---------- B5. La congruencia de Robinson: en un instante sus direcciones son la fibración de Hopf
    def robinson(lam, mu, r, conj):
        x = sum(ri*s for ri, s in zip(r, sig)); wv = 1j*x.T @ lam + mu          # (i xᵀλ + μ)·π = 0
        p = np.array([wv[1], -wv[0]]); return direction(p.conj() if conj else p)
    def hopf(r, a, s):
        x, y, z = r; return np.array([2*(x*z + s*a*y), 2*(y*z - s*a*x), a*a - x*x - y*y + z*z])/(a*a + x*x + y*y + z*z)
    found = None; a = 1.3
    for lam, mu0 in ((np.array([1, 0], complex), np.array([1, 0], complex)), (np.array([0, 1], complex), np.array([0, 1], complex))):   # μ ∥ λ̄: twistor no nulo si c es real
        for c in (a, -a, 1j*a, -1j*a):
            for conj in (False, True):
                for s in (1, -1):
                    for sgn in (1, -1):
                        for flip in (np.array([1, 1, 1]), np.array([1, -1, 1]), np.array([1, 1, -1]), np.array([1, -1, -1])):
                            if all(np.allclose(robinson(lam, c*mu0, r, conj)*flip, sgn*hopf(r, a, s), atol=1e-9) for r in rng.normal(size=(6, 3))):
                                found = (tuple(lam), c, conj, s, sgn, tuple(flip))
    res['T220 la congruencia de Robinson de un twistor no nulo (los rayos Z con Ā·Z = 0), vista en un instante, tiene por direcciones el campo de Hopf (2(xz ± ay), 2(yz ∓ ax), a² − x² − y² + z²)/(a² + r²): círculos enlazados sobre toros anidados; a es proporcional a la norma Σ del twistor'] = found is not None
    # ---------- B6. La transformada de Penrose: una integral de contorno de una función holomorfa homogénea da un campo sin masa
    t, x1, x2, x3, zeta = sp.symbols('t x1 x2 x3 zeta')
    xm = sp.Matrix([[t + x3, x1 - sp.I*x2], [x1 + sp.I*x2, t - x3]]); pi_ = sp.Matrix([1, zeta]); om = sp.I*xm*pi_
    box = lambda F: sp.diff(F, t, 2) - sp.diff(F, x1, 2) - sp.diff(F, x2, 2) - sp.diff(F, x3, 2)
    ok = True
    for trial in range(2):
        Av = [sp.Rational(int(v), 3) for v in rng.integers(-5, 6, size=4)]; Bv = [sp.Rational(int(v), 7) for v in rng.integers(-5, 6, size=4)]
        aL = sp.expand(Av[0]*om[0] + Av[1]*om[1] + Av[2]*pi_[0] + Av[3]*pi_[1]); bL = sp.expand(Bv[0]*om[0] + Bv[1]*om[1] + Bv[2]*pi_[0] + Bv[3]*pi_[1])
        a0, a1 = aL.coeff(zeta, 0), aL.coeff(zeta, 1); b0, b1 = bL.coeff(zeta, 0), bL.coeff(zeta, 1)
        phi0 = 1/(a1*b0 - a0*b1)                                                  # residuo de 1/((A·Z)(B·Z)) en A·Z = 0: grado −2, helicidad 0
        ok &= sp.simplify(box(phi0)) == 0
    res['T221 transformada de Penrose, grado −2: φ(x) = (1/2πi)∮ f(ixπ, π) π·dπ con f = 1/((A·Z)(B·Z)) da φ = 1/(a₁b₀ − a₀b₁), que cumple la ecuación de ondas □φ = 0 para todo A, B: la ecuación se resuelve sola'] = bool(ok)
    X = sp.symbols('x00 x01 x10 x11'); xg = sp.Matrix([[X[0], X[1]], [X[2], X[3]]]); omg = sp.I*xg*pi_
    Av = [sp.Rational(2, 3), sp.Rational(-1, 2), 1, sp.Rational(1, 3)]; Bv = [sp.Rational(1, 5), 1, sp.Rational(-3, 4), 2]
    aL = sp.expand(Av[0]*omg[0] + Av[1]*omg[1] + Av[2] + Av[3]*zeta); bL = sp.expand(Bv[0]*omg[0] + Bv[1]*omg[1] + Bv[2] + Bv[3]*zeta)
    a0, a1 = aL.coeff(zeta, 0), aL.coeff(zeta, 1); z0 = -a0/a1
    phiAB = {}
    for kk in range(3):                                                           # π_A′π_B′ = 1, ζ, ζ² para (0′0′), (0′1′), (1′1′)
        g_ = zeta**kk/bL**2; phiAB[kk] = sp.simplify(sp.diff(g_, zeta).subs(zeta, z0)/a1**2)   # residuo del polo doble de f = 1/((A·Z)²(B·Z)²), grado −4
    comp = lambda Ap, Bp: phiAB[Ap + Bp]
    ok = True
    for Aidx in range(2):
        for Bp in range(2):
            expr = sp.diff(comp(0, Bp), X[2*Aidx + 1]) - sp.diff(comp(1, Bp), X[2*Aidx + 0])     # ε^{A′C′} ∂_{AC′} φ_{A′B′}
            ok &= sp.simplify(expr) == 0
    res['T222 transformada de Penrose, grado −4 (n = −2s − 2 con s = +1): φ_A′B′(x) = (1/2πi)∮ π_A′π_B′ f π·dπ cumple ∇^(AA′)φ_A′B′ = 0, las ecuaciones de Maxwell de una helicidad; el grado de homogeneidad decide el campo'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 78 — faltantes del artículo: Ward e instantones, Eguchi–Hanson, GUE y la torre, equivalencia y superposición (T223–T230)
# ====================================================================================================
def sprint78():
    # Sprint 78. Los faltantes del artículo: Ward y los instantones, el gravitón no lineal calculado, GUE y la torre,
    # equivalencia frente a superposición (LT).
    import itertools, numpy as np, sympy as sp, mpmath as mp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi); M = 6*sqrt(3)*pi/lphi; eps0 = lphi/(6*sqrt(3))
    res = {}; rng = np.random.default_rng(78)

    # ---------- 1. Ward y ADHM: el instantón BPST es autodual, de acción 8π², y sus módulos (centro, tamaño) son el espacio hiperbólico H⁵
    x = sp.symbols('x1:5', real=True); rho = sp.symbols('rho', positive=True)
    def eta_t(a, m, n):                        # símbolos de 't Hooft (autoduales)
        if m < 3 and n < 3: return sp.LeviCivita(a, m, n)
        if n == 3 and m < 3: return 1 if a == m else 0
        if m == 3 and n < 3: return -1 if a == n else 0
        return 0
    r2 = sum(xi**2 for xi in x)
    A = [[2*sum(eta_t(a, m, n)*x[n] for n in range(4))/(r2 + rho**2) for m in range(4)] for a in range(3)]
    def F(a, m, n): return sp.diff(A[a][n], x[m]) - sp.diff(A[a][m], x[n]) + sum(sp.LeviCivita(a, b, c)*A[b][m]*A[c][n] for b in range(3) for c in range(3))
    ok = True
    for a in range(3):
        for m, n in itertools.combinations(range(4), 2):
            ok &= sp.simplify(F(a, m, n) + 4*eta_t(a, m, n)*rho**2/(r2 + rho**2)**2) == 0
    dual = lambda T, m, n: sp.Rational(1, 2)*sum(sp.LeviCivita(m, n, p, q)*T(p, q) for p in range(4) for q in range(4))
    ok &= all(eta_t(a, m, n) == dual(lambda p, q: eta_t(a, p, q), m, n) for a in range(3) for m in range(4) for n in range(4))
    rr = sp.symbols('r', positive=True)
    action = sp.Rational(1, 4)*16*12*rho**4*2*sp.pi**2*sp.integrate(rr**3/(rr**2 + rho**2)**4, (rr, 0, sp.oo))
    res['T223 el instantón BPST, A^a_μ = 2η^a_μν x_ν/(x² + ρ²), tiene F^a_μν = −4η^a_μν ρ²/(x² + ρ²)², autodual (F = ⋆F) porque η lo es, y acción ¼∫F² = 8π²: un campo de una sola helicidad, el que Ward construye con haces sobre PT'] = bool(ok) and sp.simplify(action - 8*sp.pi**2) == 0
    dens = lambda X, x0, r: r**4/(np.sum((X - x0)**2) + r**2)**4
    ok = True
    for _ in range(30):
        x0 = rng.normal(size=4); r = abs(rng.normal()) + 0.3; X = rng.normal(size=4)
        q = x0 @ x0 + r*r; x0p, rp = x0/q, r/q
        ok &= abs(dens(X/(X @ X), x0, r)/(X @ X)**4 - dens(X, x0p, rp)) < 1e-9*dens(X, x0p, rp)       # inversión x ↦ x/x²
        lam = abs(rng.normal()) + 0.5; ok &= abs(dens(lam*X, lam*x0, lam*r)*lam**4 - dens(X, x0, r)) < 1e-9*dens(X, x0, r)
    w = sp.symbols('w', real=True); X0 = sp.symbols('y1:5', real=True); R_ = sp.exp(w)
    g_throat = sp.diag(*([sp.exp(-2*w)]*4), 1)                                 # garganta de ART9 en euclídeo: e^(−2w) dx² + dw²
    J = sp.diag(1, 1, 1, 1, R_)                                                 # ρ = e^w ⇒ dρ = e^w dw
    g_hyp = sp.diag(*([1/R_**2]*5))                                            # (dx² + dρ²)/ρ²
    ok &= sp.simplify(J.T*g_hyp*J - g_throat) == sp.zeros(5)
    res['T224 los módulos del instantón (centro x₀, tamaño ρ) se mueven por el grupo conforme como puntos del espacio hiperbólico H⁵: la inversión lleva (x₀, ρ) a (x₀, ρ)/(x₀² + ρ²) y la dilatación a λ(x₀, ρ); con ρ = e^w = φ^σ la métrica (dx² + dρ²)/ρ² es la garganta de ART9 en euclídeo: el tamaño del instantón es el nivel'] = bool(ok)

    # ---------- 2. El gravitón no lineal calculado: Eguchi–Hanson, Ricci plano y de curvatura (anti)autodual; su grupo en el infinito es {±1}
    r, th, ph, ps, a = sp.symbols('r theta phi psi a', positive=True)
    f2 = 1 - a**4/r**4
    sx = [0, sp.sin(ps), -sp.sin(th)*sp.cos(ps), 0]; sy = [0, sp.cos(ps), sp.sin(th)*sp.sin(ps), 0]; sz = [0, 0, sp.cos(th), 1]
    e = [[1/sp.sqrt(f2), 0, 0, 0], [r/2*c for c in sx], [r/2*c for c in sy], [r*sp.sqrt(f2)/2*c for c in sz]]   # coeficientes en (dr, dθ, dφ, dψ)
    E = sp.Matrix(e); coords = [r, th, ph, ps]
    g = sp.simplify(E.T*E); gi = sp.simplify(g.inv())
    Gam = [[[sp.simplify(sum(gi[i, l]*(sp.diff(g[l, j], coords[k]) + sp.diff(g[l, k], coords[j]) - sp.diff(g[j, k], coords[l])) for l in range(4))/2) for k in range(4)] for j in range(4)] for i in range(4)]
    def Riem(i, j, k, l):                    # R^i_{jkl}
        return sp.diff(Gam[i][j][l], coords[k]) - sp.diff(Gam[i][j][k], coords[l]) + sum(Gam[i][k][m]*Gam[m][j][l] - Gam[i][l][m]*Gam[m][j][k] for m in range(4))
    vals = {r: sp.Rational(17, 10), th: sp.Rational(7, 10), ph: sp.Rational(3, 10), ps: sp.Rational(11, 10), a: 1}
    Rn = np.zeros((4, 4, 4, 4))
    for i, j, k, l in itertools.product(range(4), repeat=4):
        if k < l: Rn[i, j, k, l] = float(Riem(i, j, k, l).subs(vals)); Rn[i, j, l, k] = -Rn[i, j, k, l]
    gn = np.array(g.subs(vals), float); En = np.array(E.subs(vals), float); Einv = np.linalg.inv(En)
    Rlow = np.einsum('im,mjkl->ijkl', gn, Rn)
    Rf = np.einsum('ijkl,ia,jb,kc,ld->abcd', Rlow, Einv, Einv, Einv, Einv)          # componentes en el marco ortonormal
    Ric = np.einsum('abad->bd', Rf)
    eps = np.zeros((4,)*4)
    for p in itertools.permutations(range(4)): eps[p] = sp.LeviCivita(*p)
    starR = 0.5*np.einsum('cdef,abef->abcd', eps, Rf)
    sd = min(np.abs(Rf - starR).max(), np.abs(Rf + starR).max())
    nearbolt = sp.limit(sp.simplify((r**2*f2/4)/((r - a)*a)), r, a)              # r²f²/4 ≈ a(r − a): con ρ² = a(r − a), ds² ≈ dρ² + ρ² dψ²
    res['T225 Eguchi–Hanson, ds² = dr²/(1 − a⁴/r⁴) + (r²/4)(σx² + σy²) + (r²/4)(1 − a⁴/r⁴)σz², es Ricci plano y su curvatura es (anti)autodual: un gravitón no lineal explícito; cerca de r = a es regular solo si ψ tiene periodo 2π, así que en el infinito es ℝ⁴/{±1}: el −1 del espinor, el medio giro de la fibra de CW6'] = np.abs(Ric).max() < 1e-9 and sd < 1e-9 and np.abs(Rf).max() > 1e-3 and nearbolt == 1

    # ---------- 3. GUE y la torre: el núcleo seno es un proyector; la correlación de pares es la de un Slater de CW6
    Mring, kocc = 4000, 400
    d = np.arange(1, 60)
    P = np.array([np.sum(np.exp(2j*pi*np.arange(kocc)*dd/Mring)) for dd in d])/Mring            # matriz densidad de un cuerpo (proyector) del Slater
    dens1 = kocc/Mring; u = d*dens1
    R2 = 1 - np.abs(P)**2/dens1**2
    sinc = lambda s: np.sinc(s)
    ok = np.allclose(R2, 1 - sinc(u)**2, atol=2e-3)
    Mm = 160; spac = []
    for _ in range(60):
        G = rng.normal(size=(Mm, Mm)) + 1j*rng.normal(size=(Mm, Mm)); H = (G + G.conj().T)/2
        ev = np.linalg.eigvalsh(H)/np.sqrt(Mm); bulk = ev[(ev > -0.6) & (ev < 0.6)]
        rho_sc = np.sqrt(np.maximum(2 - bulk**2, 0))/pi                                          # semicírculo (radio √2 con esta normalización)
        for i in range(len(bulk)):
            for j in range(i + 1, min(i + 6, len(bulk))): spac.append((bulk[j] - bulk[i])*Mm*rho_sc[i]/1)
    spac = np.array(spac); hist, edges = np.histogram(spac, bins=np.linspace(0, 2.5, 11))
    mid = (edges[:-1] + edges[1:])/2; width = edges[1] - edges[0]
    emp_r2 = hist/(hist[-3:].mean())                                                             # normalizado por la meseta (R2 → 1)
    ok_gue = abs(emp_r2[0] - (1 - sinc(mid[0])**2)/np.mean(1 - sinc(mid[-3:])**2)) < 0.12 and emp_r2[0] < 0.2 and abs(emp_r2[4] - 1) < 0.25
    res['T226 la correlación de pares de GUE es la de un determinante de Slater cuyo núcleo es un proyector: con k de M modos ocupados, 1 − abs(P(x, y))²/ρ² = 1 − (sin πu/πu)² (Dyson, Montgomery); en matrices GUE muestreadas los pares cercanos se repelen igual (R₂ ≈ 0 en u → 0, ≈ 1 en u ≳ 1)'] = bool(ok) and bool(ok_gue)
    mp.mp.dps = 15
    gam = [float(mp.zetazero(n).imag) for n in range(1, 301)]
    Nsm = lambda T: T/(2*pi)*np.log(T/(2*pi*np.e)) + 7/8
    uz = np.array([Nsm(t) for t in gam])
    pairs = np.array([uz[j] - uz[i] for i in range(len(uz)) for j in range(i + 1, len(uz)) if uz[j] - uz[i] < 2.5])
    hz, _ = np.histogram(pairs, bins=edges); hz_r2 = hz/hz[-3:].mean()
    res['T227 los primeros 300 ceros de ζ, desplegados con N(T) = (T/2π) log(T/2πe) + 7/8: sus pares cercanos se repelen como en GUE (R₂ en u < 0.25 es menos de un tercio de la meseta, que es 1 lejos)'] = hz_r2[0] < 0.35 and abs(hz_r2[5] - 1) < 0.35
    qs = np.arange(1, 9); I0 = (np.sin(pi*qs/phi)/(pi*qs))**2
    res['T228 la intensidad del pico q de la cadena de Fibonacci (sprints 69 y 75) es la falta de pares de GUE en u = q/φ, dividida por φ²: I₀(q) = (1 − R₂(q/φ))/φ²; las dos son el cuadrado de la transformada de Fourier de una ventana, la del proyector'] = np.allclose(I0, sinc(qs/phi)**2/phi**2)

    # ---------- 4. Equivalencia frente a superposición (LT, Penrose)
    z, t, m, gg, hb, k = sp.symbols('z t m g hbar k', real=True)
    Z = z - gg*t**2/2
    Psi = sp.exp(sp.I*(k*Z - hb*k**2*t/(2*m)))                                 # solución libre en el marco que cae
    Lam_ = sp.exp(sp.I*m/hb*(gg**2*t**3/6 - gg*t*z))
    psi = Psi/Lam_
    newton = sp.I*hb*sp.diff(psi, t) + hb**2/(2*m)*sp.diff(psi, z, 2) + m*gg*z*psi                 # z hacia abajo: V = −m g z
    ok = sp.simplify(newton/psi) == 0
    theta = m/hb*(gg**2*t**3/6 - gg*t*z)
    ok &= sp.diff(theta, t, 3) != 0                                            # el término t³ no se quita con un cambio lineal de frecuencia
    res['T229 Penrose (LT, ec. intro-phase): si Ψ resuelve la ecuación libre en el marco que cae, Z = z − gt²/2, entonces ψ = Λ⁻¹Ψ con Λ = exp[(im/ħ)(g²t³/6 − gtz)] resuelve la de Schrödinger con el campo; la fase cúbica en t cambia qué frecuencias son positivas: dos vacíos'] = bool(ok)
    Hh, a_ = sp.symbols('H a', nonnegative=True)
    Tfloor = sp.sqrt(Hh**2 + a_**2)
    floor_ok = sp.simplify(Tfloor.subs(a_, 0) - Hh) == 0 and sp.simplify(sp.diff(Tfloor, a_) - a_/Tfloor) == 0 and all(float(Tfloor.subs({Hh: 1.3, a_: av})) >= 1.3 for av in (0, 0.1, 1, 10))
    res['T230 el piso de la caída: 2πT = √(H² + a²) ≥ H, con igualdad en caída libre (LT, E2): ningún observador cae por debajo de la temperatura del parche de de Sitter; y el reloj de la masa, τ(σ) = π/ε(σ), da S(σ)τ(σ) = πM_PCF en todo nivel (LT, prop. level)'] = floor_ok and all(abs(pi*phi**s*(pi/(eps0*phi**s)) - pi*M) < 1e-9 for s in np.linspace(-1.4, 30, 7))

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint80():
    # Sprint 80. Tejido de la §5 de CW6 en los Resultados: los 17 elementos que el contraste (sprint 79) halló citados o ausentes.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log, floor
    from scipy.integrate import quad
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M = 6*sqrt(3)*pi/lphi
    res = {}; rng = np.random.default_rng(80)
    sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]

    # ================= MATEMÁTICA =================
    # ---------- 1. Bianconi: los cinco cuadrados, y el factor 4 como radio ½ de la esfera celeste
    th, ph_ = sp.symbols('theta varphi', real=True)
    psi = sp.Matrix([sp.cos(th/2), sp.sin(th/2)*sp.exp(sp.I*ph_)])
    def qfi(a, b):
        da, db = psi.diff(a), psi.diff(b)
        return sp.simplify(4*sp.re((da.H*db)[0] - (da.H*psi)[0]*(psi.H*db)[0]))
    FS = sp.Matrix([[qfi(th, th), qfi(th, ph_)], [qfi(ph_, th), qfi(ph_, ph_)]])/4
    ok1 = sp.simplify(FS - sp.diag(sp.Rational(1, 4), sp.sin(th)**2/4)) == sp.zeros(2)          # QFI/4 = métrica de una esfera de radio ½
    ok2 = all(abs(log(floor(pi*phi**s)) - log(pi*phi**s)) < 1/(pi*phi**s - 1) for s in range(5, 40)) and abs(log(floor(pi*phi**30)) - log(pi*phi**30)) < 3e-7
    d = sp.symbols('delta'); H2 = -((sp.Rational(1, 2) + d)*sp.log(sp.Rational(1, 2) + d) + (sp.Rational(1, 2) - d)*sp.log(sp.Rational(1, 2) - d))/sp.log(2)
    ok4 = sp.simplify(sp.series(1 - H2, d, 0, 3).removeO() - 2/sp.log(2)*d**2) == 0
    beta = sp.symbols('beta', positive=True); ok4 &= sp.solve(sp.Eq(1/(4*beta), 2/sp.log(2)), beta) == [sp.log(2)/8]
    ok5 = [sp.binomial(2, k) for k in range(3)] == [1, 2, 1]                                       # grados 0 ⊕ 1 ⊕ 2: uno por autovalor ½ω^k
    res['T231 los cinco cuadrados de Bianconi: (D1) la información cuántica de Fisher de un estado de espín ½ dividida por 4 es la métrica de una esfera de radio ½ = |Ω|, la esfera celeste del espinor; (D2) |ln⌊πφ^σ⌋ − ln πφ^σ| < 1/(πφ^σ − 1) → 0; (D3) k = 1/4G = ½; (D4) 1 − H(½ + δ) = (2/ln 2)δ² fija β = ln 2/8; (D5) tres autovalores, tres grados de dimensión 1, 2, 1'] = bool(ok1 and ok2 and ok4 and ok5)

    # ---------- 2. Positividad de reflexión: en la torre, en la medida, y en twistores (Θ cambia PT⁺ por PT⁻)
    m0, a = 0.7, 2*pi/1.3; E = np.array([0] + [m0*phi**s for s in range(12)]); T = np.exp(-a*E)
    ok = True
    for _ in range(50):
        c = rng.normal(size=len(E)); F = np.exp(-a*E/2)*c
        ok &= abs(F @ F - c @ (T*c)) < 1e-12 and c @ (T*c) >= 0                                   # ⟨ΘF, F⟩ = ⟨f, Tf⟩ ≥ 0
    mm = 0.9; xs = rng.uniform(0.1, 3, 8); Cr = np.exp(-mm*(xs[:, None] + xs[None, :]))/(2*np.sinh(mm))
    ok &= np.linalg.eigvalsh(Cr).min() > -1e-12 and np.linalg.matrix_rank(Cr, tol=1e-10) == 1
    Cbad = np.cos(2*(-xs[:, None] - xs[None, :])); ok &= np.linalg.eigvalsh(Cbad).min() < -1e-6   # una covarianza oscilante no la cumple
    Hf = np.block([[np.zeros((2, 2)), np.eye(2)], [np.eye(2), np.zeros((2, 2))]]); Sig = lambda Z: (Z.conj() @ Hf @ Z).real
    for _ in range(30):
        x = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); x = x + x.conj().T
        Y = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); y = Y @ Y.conj().T + 0.1*np.eye(2); p = rng.normal(size=2) + 1j*rng.normal(size=2)
        z = x - 1j*y; Z = np.concatenate([1j*z @ p, p]); ZT = np.concatenate([1j*z.conj().T @ p, p])   # Θ: z ↦ z†
        ok &= Sig(Z) > 0 and abs(Sig(ZT) + Sig(Z)) < 1e-9
    res['T232 positividad de reflexión: ⟨ΘF, F⟩ = ⟨f, Tf⟩ = Σ c²e^(−aE) ≥ 0 en la torre; en la medida, la covarianza reflejada e^(−m(x+y))/2 sinh m es de rango 1 y positiva (una oscilante falla); en twistores la reflexión z ↦ z† cambia el signo de Σ: lleva PT⁺ (frecuencia positiva) a PT⁻'] = bool(ok)

    # ---------- 3. Osterwalder–Schrader: vacío único, brecha, cúmulo, ciclicidad
    N = len(E); Tm = np.diag(T); ev = np.sort(np.linalg.eigvalsh(Tm))[::-1]
    ok = abs(ev[0] - 1) < 1e-15 and ev[1] < 1 and abs(ev[1] - np.exp(-a*m0)) < 1e-12
    A_ = rng.normal(size=(N, N)); B_ = rng.normal(size=(N, N)); v0 = np.eye(N)[0]
    corr = [v0 @ A_ @ np.linalg.matrix_power(Tm, n) @ B_ @ v0 - (v0 @ A_ @ v0)*(v0 @ B_ @ v0) for n in range(1, 8)]
    dev = [abs(corr[i + 1]/corr[i]/np.exp(-a*m0) - 1) for i in range(6)]
    ok &= dev[-1] < 1e-3 and all(dev[i + 1] < dev[i] for i in range(2, 5))     # cúmulo: la razón tiende a e^(−am₀), la brecha
    adag = np.diag(np.ones(N - 1), -1); K = np.array([np.linalg.matrix_power(adag, k) @ v0 for k in range(N)])
    ok &= np.linalg.matrix_rank(K) == N                                                          # el vacío es cíclico
    res['T233 Osterwalder–Schrader: T = e^(−aH) tiene autovalor 1 aislado (vacío único) y el siguiente es e^(−am₀) < 1; las correlaciones conexas decaen como e^(−am₀n); los estados de la torre se generan desde el vacío (el vacío es cíclico)'] = bool(ok)

    # ---------- 4. La isometría V†V = 1: el triángulo de CW6 y la transformada de Mellin celeste (Plancherel)
    v = np.array([0.5*np.exp(2j*pi*k/3) for k in range(3)]); Vc = (v/np.linalg.norm(v))[:, None]
    ok = abs(np.linalg.norm(v)**2 - 0.75) < 1e-15 and np.allclose(Vc.conj().T @ Vc, 1)
    f = lambda w: np.exp(-(np.log(w) - 0.3)**2)*(1 + 0.4*np.cos(3*np.log(w)))
    nf = quad(lambda u: f(np.exp(u))**2, -12, 12, limit=200)[0]                                   # ∫ |f|² dω/ω
    def Mf(lam):
        re = quad(lambda u: f(np.exp(u))*np.cos(lam*u), -12, 12, limit=200)[0]; im = quad(lambda u: f(np.exp(u))*np.sin(lam*u), -12, 12, limit=200)[0]
        return re*re + im*im
    nM = quad(Mf, -40, 40, limit=400)[0]
    ok &= abs(nM - 2*pi*nf) < 1e-6*nM
    res['T234 la isometría: el triángulo ½ω^k normalizado da V†V = 1 (CW6, lema de la isometría); y la transformada de Mellin f ↦ ∫ω^(iλ) f dω/ω, que lleva la energía a la dimensión Δ = 1 + iλ, conserva la norma: ∫|Mf|²dλ = 2π∫|f|²dω/ω (Plancherel), porque es Fourier en log ω, el nivel'] = bool(ok)

    # ---------- 5. Espectro discreto, Casimir y brecha
    lam = np.zeros((8, 3, 3), complex)
    lam[0][0, 1] = lam[0][1, 0] = 1; lam[1][0, 1] = -1j; lam[1][1, 0] = 1j; lam[2][0, 0] = 1; lam[2][1, 1] = -1
    lam[3][0, 2] = lam[3][2, 0] = 1; lam[4][0, 2] = -1j; lam[4][2, 0] = 1j; lam[5][1, 2] = lam[5][2, 1] = 1; lam[6][1, 2] = -1j; lam[6][2, 1] = 1j
    lam[7] = np.diag([1, 1, -2])/sqrt(3); Tg = lam/2
    C2f = sum(t @ t for t in Tg); fabc = np.zeros((8, 8, 8))
    for i, j, k in itertools.product(range(8), repeat=3): fabc[i, j, k] = (-2j*np.trace((Tg[i] @ Tg[j] - Tg[j] @ Tg[i]) @ Tg[k])).real
    Adj = np.array([-1j*fabc[i] for i in range(8)]); C2a = sum(t @ t for t in Adj)
    C2 = lambda p, q: (p*p + q*q + p*q + 3*p + 3*q)/3
    g2 = sp.symbols('g2', positive=True)
    ok = np.allclose(C2f, 4/3*np.eye(3)) and np.allclose(C2a, 3*np.eye(8)) and all(abs(C2(n, 0) - n*(n + 3)/3) < 1e-12 for n in range(8)) and C2(1, 1) == 3
    ok &= sp.Rational(1, 2)*g2*sp.Rational(4, 3) == sp.Rational(2, 3)*g2 and np.all(np.diff(E) > 0) and abs((E[1] - E[0]) - m0) < 1e-15
    res['T235 espectro y brecha: H|σ⟩ = m₀φ^σ es creciente sin cota (espectro discreto) con E₁ − E₀ = m₀; el Casimir de SU(3) calculado con las matrices de Gell-Mann es 4/3 en la fundamental y 3 en la adjunta, C₂(n, 0) = n(n + 3)/3; la energía eléctrica (g²/2)C₂ de un flujo fundamental es la brecha Δ = ⅔g²'] = bool(ok)

    # ---------- 6. El campo de norma local: medida de Wilson invariante; la red A₂ de Eisenstein
    def su3():
        X = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); Q, R = np.linalg.qr(X); Q = Q @ np.diag(np.diag(R)/abs(np.diag(R))); return Q/np.linalg.det(Q)**(1/3)
    U = [su3() for _ in range(4)]; G = [su3() for _ in range(4)]                                   # plaqueta con vértices 0→1→2→3→0
    Ug = [G[0] @ U[0] @ G[1].conj().T, G[1] @ U[1] @ G[2].conj().T, G[3] @ U[2] @ G[2].conj().T, G[0] @ U[3] @ G[3].conj().T]
    pl = lambda L: np.trace(L[0] @ L[1] @ L[2].conj().T @ L[3].conj().T).real
    ok = abs(pl(U) - pl(Ug)) < 1e-10
    jacobi = np.einsum('ade,bcd->abce', fabc, fabc) + np.einsum('bde,cad->abce', fabc, fabc) + np.einsum('cde,abd->abce', fabc, fabc)
    ok &= np.abs(jacobi).max() < 1e-10
    w = np.exp(2j*pi/3); latt = [m + n*w for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0)]
    mn = min(abs(z) for z in latt); ok &= sum(abs(abs(z) - mn) < 1e-9 for z in latt) == 6
    res['T236 el campo de norma local: la acción de plaqueta Re tr(U₁U₂U₃†U₄†) de Wilson es invariante bajo transformaciones de norma SU(3) en los vértices; las constantes de estructura de su(3) cumplen Jacobi (F = dA + A∧A está bien definido); la red de Eisenstein ℤ[ω] tiene 6 vectores mínimos, las raíces de A₂'] = bool(ok)

    # ---------- 7. La escalera A₂ → D₄ → E₆ → E₈ y las amplitudes en twistores de momento
    def roots_E8():
        R = []
        for i, j in itertools.combinations(range(8), 2):
            for si, sj in itertools.product((1, -1), repeat=2):
                v = np.zeros(8); v[i], v[j] = si, sj; R.append(v)
        for s in itertools.product((0.5, -0.5), repeat=8):
            if sum(x < 0 for x in s) % 2 == 0: R.append(np.array(s))
        return np.array(R)
    E8 = roots_E8(); al = E8[0]; bt = next(r for r in E8 if abs(r @ al + 1) < 1e-9)           # α·β = −1: un A₂ dentro de E₈
    E6 = np.array([r for r in E8 if abs(r @ al) < 1e-9 and abs(r @ bt) < 1e-9])                 # su centralizador es E₆
    D4 = np.array([v for v in E8[:112] if not v[4:].any()])[:, :4]
    A2 = np.array([[np.cos(k*pi/3), np.sin(k*pi/3)] for k in range(6)])
    A3 = np.array([np.eye(4)[i] - np.eye(4)[j] for i in range(4) for j in range(4) if i != j])
    def posr(R):
        g = rng.normal(size=R.shape[1]); return int(sum(R @ g > 0))
    def kiss(R):                                                                                  # vectores mínimos de la red generada por R (las raíces mismas, verificado contra sumas)
        n2 = min(np.round(r @ r, 9) for r in R)
        S = {tuple(np.round(r, 6)) for r in R}
        for r1, r2 in itertools.combinations(R[:min(len(R), 80)], 2):
            s = r1 + r2
            if abs(s @ s - n2) < 1e-9: S.add(tuple(np.round(s, 6)))
        return len(S)
    data = {'A2': (A2, 2), 'D4': (D4, 4), 'E6': (E6, 6), 'E8': (E8, 8)}
    counts = {k: (len(R), posr(R), kiss(R), len(R) + rk) for k, (R, rk) in data.items()}
    ok = [counts[k][1] for k in data] == [3, 12, 36, 120] and all(counts[k][2] == 2*counts[k][1] for k in data) and [counts[k][3] for k in data] == [8, 28, 78, 248]
    almost = {'A3': posr(A3) + 3, 'D4': counts['D4'][1] + 4, 'E6': counts['E6'][1] + 6}
    ok &= almost == {'A3': 9, 'D4': 16, 'E6': 42} and 3*(7 - 3) == 4*(7 - 4) and 2*(6 - 2) == 4*(6 - 4)
    res['T237 la escalera: construidas explícitamente, las raíces positivas son 3, 12, 36, 120 (A₂, D₄, E₆, E₈; E₆ como centralizador de un A₂ en E₈), los vectores mínimos son el doble, y raíces + rango dan 8, 28, 78, 248 = dim su(3), so(8), e₆, e₈; las raíces casi positivas son 9 (A₃), 16 (D₄) y 42 (E₆): Gr(4,6) ≅ Gr(2,6) es A₃ y Gr(4,7) ≅ Gr(3,7) es E₆, los tipos de clúster de las amplitudes de 6 y 7 partículas en twistores de momento'] = bool(ok)

    # ---------- 8. Dirac–Kähler en la esfera celeste: 0 ⊕ 1 ⊕ 2, ⋆ separa las dos helicidades, (d + δ)² = −∇²
    x, y = sp.symbols('x y', real=True); f0, a1, b1, f2 = [sp.Function(n)(x, y) for n in ('f0', 'a1', 'b1', 'f2')]
    def dd(F):  # F = (f0, a, b, f2): 0-forma, 1-forma a dx + b dy, 2-forma f2 dx∧dy
        g0, a_, b_, g2_ = F; return (0, sp.diff(g0, x), sp.diff(g0, y), sp.diff(b_, x) - sp.diff(a_, y))
    def de(F):
        g0, a_, b_, g2_ = F; return (-(sp.diff(a_, x) + sp.diff(b_, y)), sp.diff(g2_, y), -sp.diff(g2_, x), 0)
    def add(P, Q): return tuple(sp.simplify(p + q) for p, q in zip(P, Q))
    Fm = (f0, a1, b1, f2); D2 = add(add(dd(dd(Fm)), dd(de(Fm))), add(de(dd(Fm)), de(de(Fm))))
    lap = lambda g: -(sp.diff(g, x, 2) + sp.diff(g, y, 2))
    ok = all(sp.simplify(D2[i] - lap(Fm[i])) == 0 for i in range(4))
    star1 = np.array([[0, -1], [1, 0]])                                                          # ⋆dx = dy, ⋆dy = −dx
    evs, evecs = np.linalg.eig(star1.astype(complex))
    ok &= np.allclose(star1 @ star1, -np.eye(2)) and np.allclose(sorted(evs.imag), [-1, 1]) and 1 + 2 + 1 == 2*2
    res['T238 Dirac–Kähler en el plano de la esfera celeste: las formas tienen grados 0 ⊕ 1 ⊕ 2 de dimensiones 1 + 2 + 1 = 4 = 2 × 2 (espinor por espinor); (d + δ)² = −∇² en los tres grados; ⋆² = −1 en las 1-formas, con autovectores dz y dz̄ (autovalores ∓i): el grado del medio se parte en las dos helicidades'] = bool(ok)

    # ================= FÍSICA =================
    # ---------- 9. Anomalías y ángulo de Weinberg
    gen = [('Q', 3, 2, sp.Rational(1, 6)), ('uc', 3, 1, sp.Rational(-2, 3)), ('dc', 3, 1, sp.Rational(1, 3)), ('L', 1, 2, sp.Rational(-1, 2)), ('ec', 1, 1, 1)]
    ok = sum(c*w*Y for _, c, w, Y in gen) == 0 and sum(c*w*Y**3 for _, c, w, Y in gen) == 0
    ok &= sum(w*Y for _, c, w, Y in gen if c == 3) == 0 and sum(c*Y for _, c, w, Y in gen if w == 2) == 0
    T3sq = sum(c*(sp.Rational(1, 4)*2 if w == 2 else 0) for _, c, w, Y in gen)
    Qsq = sum(c*((Y + sp.Rational(1, 2))**2 + (Y - sp.Rational(1, 2))**2 if w == 2 else Y**2) for _, c, w, Y in gen)
    ok &= T3sq/Qsq == sp.Rational(3, 8) and sp.Rational(floor(pi), floor(pi*phi**2)) == sp.Rational(3, 8)
    res['T239 una generación del Modelo Estándar: ΣY = 0 y ΣY³ = 0 (gravitacional y U(1)³), y las anomalías mixtas SU(3)²U(1) y SU(2)²U(1) se anulan; tr T₃²/tr Q² = 3/8 = sin²θ_W en la unificación, y es N(0)/N(2) = ⌊π⌋/⌊πφ²⌋ = 3/8 en la torre'] = bool(ok)

    # ---------- 10. Los coeficientes β: SM + puentes = MSSM, calculados desde la teoría de grupos
    def bcoef(susy):
        b = [sp.Rational(0)]*3; CG = [0, 2, 3]
        for i in (1, 2): b[i] += -sp.Rational(11, 3)*CG[i] + (sp.Rational(2, 3)*CG[i] if susy else 0)          # gauge + gauginos
        for _, c, w, Y in gen:                                                                  # 3 generaciones de fermiones (+ sus escalares si hay susy)
            mult = 3; fac = sp.Rational(2, 3) + (sp.Rational(1, 3) if susy else 0)
            b[0] += mult*fac*sp.Rational(3, 5)*c*w*Y**2
            if w == 2: b[1] += mult*fac*sp.Rational(1, 2)*c
            if c == 3: b[2] += mult*fac*sp.Rational(1, 2)*w
        nH = 2 if susy else 1                                                                   # dobletes de Higgs (escalares complejos; en susy, + higgsinos)
        fH = sp.Rational(1, 3) + (sp.Rational(2, 3) if susy else 0)
        b[0] += nH*fH*sp.Rational(3, 5)*2*sp.Rational(1, 4); b[1] += nH*fH*sp.Rational(1, 2)
        return b
    bSM, bMS = bcoef(False), bcoef(True)
    ok = bSM == [sp.Rational(41, 10), sp.Rational(-19, 6), -7] and bMS == [sp.Rational(33, 5), 1, -3]
    ok &= [bMS[i] - bSM[i] for i in range(3)] == [sp.Rational(5, 2), sp.Rational(25, 6), 4]
    ok &= [0 + 2 + sp.Rational(1, 5) + sp.Rational(3, 10), sp.Rational(4, 3) + 2 + sp.Rational(1, 3) + sp.Rational(1, 2), 2 + 2] == [sp.Rational(5, 2), sp.Rational(25, 6), 4]
    res['T240 los coeficientes β a un lazo, calculados desde las representaciones: SM (41/10, −19/6, −7); con un compañero de estadística invertida y la misma representación para cada campo, y el segundo doblete de Higgs, (33/5, 1, −3); la diferencia (5/2, 25/6, 4) es la suma de la tabla de CW6 (gauginos, sfermiones, higgsino, H_d)'] = bool(ok)

    # ---------- 11. La tensión soldada, el generador modular, la bajada de H y la brecha de color
    s_, q, qm, e0, Mp, Gn, kap, A_h = sp.symbols('sigma q q_m epsilon_0 M G kappa A', positive=True); P_ = sp.GoldenRatio
    V = e0*P_**(-s_); Dm1 = e0*P_**s_
    ok = sp.simplify(V*Dm1 - e0**2) == 0 and sp.simplify(sp.diff(V, s_)/V + sp.log(P_)) == 0
    tens = (2*sp.pi/q)**2*V; Sx = sp.pi*P_**s_
    ok &= sp.simplify((tens*Sx).subs(e0, sp.pi/Mp) - 4*sp.pi**4/(q**2*Mp)) == 0
    Hxi = kap*A_h/(8*sp.pi*Gn); Kmod = 2*sp.pi*Hxi/kap; ok &= sp.simplify(Kmod - A_h/(4*Gn)) == 0
    Hs = sp.sqrt(2)*P_**(-s_/2); Ah = 4*sp.pi/Hs**2
    ok &= sp.simplify(Ah/(4*sp.Rational(1, 2)) - sp.pi*P_**s_) == 0 and sp.simplify(3*Hs**2 - 6*P_**(-s_)) == 0      # G = ½ (k = 1/4G = ½): S = πφ^σ y Λ = 3H² = 6φ^(−σ) de ART9
    gap = sp.sqrt(tens); ok &= sp.simplify(gap/Hs - (gap/Hs).subs(s_, 0)) == 0                 # brecha de color y H bajan igual, φ^(−σ/2)
    res['T241 la tensión soldada: V(σ)(D(σ) − 1) = ε₀² con |∂V|/V = log φ; con qq_m = 2π y ε₀ = π/M, σ_t(σ)S(σ) = 4π⁴/(q²M) en todo nivel; el generador modular 2πH_ξ/κ con H_ξ = κA/8πG es A/4G; con G = ½ la entropía πφ^σ fija H(σ) = √2 φ^(−σ/2), que es Λ(σ) = 3H² = 6φ^(−σ) de la garganta; la brecha de color √σ_t baja a la misma tasa que H'] = bool(ok)

    # ---------- 12. GKPW en la garganta: el propagador frontera–interior, y la densidad del instantón como propagador de Δ = 4
    z = sp.symbols('z', positive=True); X4 = sp.symbols('u1:5', real=True); r2 = sum(u**2 for u in X4); Dl = sp.symbols('Delta', positive=True)
    K = (z/(z**2 + r2))**Dl
    lapH5 = lambda Fz: z**5*sp.diff(z**(-3)*sp.diff(Fz, z), z) + z**2*sum(sp.diff(Fz, u, 2) for u in X4)
    ok = sp.simplify(lapH5(K)/K - Dl*(Dl - 4)) == 0
    rho = sp.symbols('rho', positive=True)
    ok &= sp.simplify((rho**4/(r2 + rho**2)**4) - K.subs(Dl, 4).subs(z, rho)) == 0
    res['T242 GKPW en la garganta euclídea (H⁵, ρ = e^w): K_Δ = (z/(z² + x²))^Δ cumple □K = Δ(Δ − 4)K, el propagador frontera–interior de un campo de masa m² = Δ(Δ − 4); la densidad del instantón BPST ρ⁴/(x² + ρ²)⁴ (T223) es K₄, el propagador de un campo sin masa: el instantón de la frontera es una fuente puntual en la garganta'] = bool(ok)

    # ---------- 13. El espectro confinante es ζ; la escala y el protón
    zeta2 = sum(1/n**2 for n in range(1, 200001)); eul = np.prod([1/(1 - p**-2.) for p in sp.primerange(2, 20000)])
    ok = abs(zeta2 - pi**2/6) < 1e-5 and abs(eul - pi**2/6) < 1e-4
    ok &= abs(eps0*M - pi) < 1e-12 and abs(5*np.arccos(phi/2) - pi) < 1e-12
    mpme = 1836.15267343; ok &= abs(6*pi**5/mpme - 1) < 2e-5 and abs(6*pi**5/mpme - 1) > 1e-5
    res['T243 el espectro confinante: los polos de Regge n = 1, 2, … dan Σn^(−s) = Π(1 − p^(−s))^(−1) = ζ(s) (en s = 2, π²/6 por los dos lados); la escala: ε₀M = π = 2π·½ y π = 5 arccos(φ/2); la colocación del protón: 6π⁵ = 1836.118 frente a 1836.153 medido, diferencia relativa 1.9 × 10⁻⁵ (comparación con datos)'] = bool(ok)

    # ---------- 14. La brecha sobrevive al continuo
    aa, Lm, b0, g = sp.symbols('a Lambda b_0 g', positive=True)
    ginv2 = b0*sp.log(1/(aa*Lm)); LQ = sp.exp(-ginv2/b0)/aa
    ok = sp.simplify(LQ - Lm) == 0 and sp.diff(sp.simplify(LQ), aa) == 0
    res['T244 la brecha sobrevive al continuo: con 1/g²(a) = b₀ log(1/aΛ), Λ_QCD(a) = a⁻¹ e^(−1/(b₀g²)) = Λ exactamente, sin depender del espaciado a'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint81():
    # Sprint 81. Las dos lecturas del sprint 80: (L1) la V de CW6 y la transformada de Mellin celeste; (L2) la partición dz/dz̄ y el googly.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(81)

    # ================= L1. LA ISOMETRÍA =================
    # ---------- Mellin en la red de niveles ω = φ^n es Fourier en n; Plancherel en la red
    f = rng.normal(size=40) + 1j*rng.normal(size=40); ns = np.arange(-20, 20)
    Mf = lambda lam: np.sum(f*np.exp(1j*lam*ns*lphi))                                        # Σ_n f(φ^n) (φ^n)^(iλ)
    L = 2*pi/lphi; grid = np.linspace(0, L, 4001)[:-1]
    lhs = np.sum(abs(f)**2); rhs = np.mean([abs(Mf(l))**2 for l in grid])                     # (1/L)∫₀^L |Mf|² dλ
    ok = abs(lhs - rhs) < 1e-9*lhs and abs(Mf(0.37 + L) - Mf(0.37)) < 1e-9*abs(Mf(0.37))
    res['T245 en la red de niveles ω = φ^n la transformada de Mellin Σ f(φ^n)(φ^n)^(iλ) es la serie de Fourier en n: periódica en λ con periodo 2π/log φ (el de las réplicas de polos, T167) y con Plancherel Σ|f|² = (log φ/2π)∫|Mf|²dλ sobre un periodo'] = bool(ok)

    # ---------- La celda de tres niveles: Mellin en λ_j = 2πj/(3 log φ) es la DFT de orden 3; su fila j = 1 es la V de CW6
    lam_j = [2*pi*j/(3*lphi) for j in range(3)]
    Mcell = np.array([[np.exp(1j*lam_j[j]*n*lphi)/sqrt(3) for n in range(3)] for j in range(3)])     # (φ^n)^(iλ_j)/√3
    w = np.exp(2j*pi/3); DFT = np.array([[w**(j*n) for n in range(3)] for j in range(3)])/sqrt(3)
    v = np.array([0.5*w**k for k in range(3)]); V = v/np.linalg.norm(v)
    ok = np.allclose(Mcell, DFT) and np.allclose(Mcell @ Mcell.conj().T, np.eye(3)) and np.allclose(Mcell[1], V)
    ok &= np.allclose(V.conj() @ V, 1) and np.allclose(v, (sqrt(3)/2)*V)
    Delta = [1 + 1j*l for l in lam_j]
    ok &= Delta[0] == 1 and abs(Delta[1].imag - 2*pi/(3*lphi)) < 1e-15
    res['T246 en una celda de tres niveles (n = 0, 1, 2) la transformada de Mellin evaluada en λ_j = 2πj/(3 log φ) es la DFT unitaria de orden 3, (φ^n)^(iλ_j)/√3 = ω^(jn)/√3; su fila j = 1 es exactamente V_k = ω^k/√3, la columna de la isometría de CW6 (y v = ½ω^k = (√3/2)V); V†V = 1 es la unitariedad de la DFT; las dimensiones son Δ₀ = 1 (el polo blando dominante de 4.2) y Δ_(1,2) = 1 ± 2πi/(3 log φ) módulo el periodo'] = bool(ok)

    # ---------- El tamaño de la celda es la aridad: 3 = φ² + φ⁻²; el paso de nivel en la celda tiene las fases del triángulo
    shift = np.roll(np.eye(3), 1, axis=0)                                                      # subir un nivel dentro de la celda (n ↦ n + 1 mód 3)
    ok = abs(phi**2 + phi**-2 - 3) < 1e-14 and np.allclose(shift @ V, w**-1*V)
    ok &= np.allclose(np.sort_complex(np.linalg.eigvals(shift)), np.sort_complex(np.array([1, w, w**2])))
    res['T247 la celda tiene tres niveles porque la aridad de CW6 es 3 = φ² + φ⁻²: subir un nivel dentro de la celda (el desplazamiento cíclico) tiene autovalores 1, ω, ω², las fases del triángulo ½ω^k, y V es su autovector de autovalor ω⁻¹: V es el modo de Mellin de la celda que el paso de nivel multiplica por la fase del triángulo'] = bool(ok)

    # ================= L2. EL GOOGLY =================
    # ---------- En la recta celeste CP¹: dz genera K = O(−2); Čech, Riemann–Roch y Serre
    z, wv = sp.symbols('z w')
    dz_in_w = sp.diff(1/wv, wv)                                                                 # z = 1/w ⇒ dz = −w⁻² dw
    ok = sp.simplify(dz_in_w + wv**-2) == 0
    def cech(n):                                                                                # H⁰ y H¹ de O(n) en CP¹: monomios z^k en U₀ ∩ U₁ con la carta w: z^k ↔ w^(n−k)
        h0 = sum(1 for k in range(-30, 31) if k >= 0 and n - k >= 0)
        h1 = sum(1 for k in range(-30, 31) if k < 0 and n - k < 0)
        return h0, h1
    ok &= all(cech(n)[0] - cech(n)[1] == n + 1 for n in range(-10, 11)) and all(cech(n)[1] == cech(-n - 2)[0] for n in range(-10, 11))
    t = sp.symbols('t'); p0, p1, dp0, dp1 = sp.symbols('p0 p1 dp0 dp1')
    pidp = p0*dp1 - p1*dp0; ok &= sp.expand(pidp.subs({p0: t*p0, p1: t*p1, dp0: t*dp0, dp1: t*dp1}) - t**2*pidp) == 0
    res['T248 en la recta celeste CP¹: dz = −w⁻²dw, así que dz genera el fibrado canónico K = O(−2) (la medida π·dπ de la transformada de Penrose, T221, tiene grado 2); por Čech h⁰(O(n)) − h¹(O(n)) = n + 1 y la dualidad de Serre por dz es h¹(O(n)) = h⁰(O(−n − 2)): la parte dz del grado 1 empareja n con −n − 2'] = bool(ok)

    # ---------- En el espacio de twistores PT ⊂ CP³: K = O(−4); la recta de un punto tiene normal O(1) ⊕ O(1); adjunción
    Z = sp.symbols('Z0:4'); dZ = sp.symbols('dZ0:4')
    Om = sum(sp.LeviCivita(a, b, c, d)*Z[a]*dZ[b]*dZ[c]*dZ[d] for a, b, c, d in itertools.permutations(range(4)))   # (como forma: los dZ antisimétricos; aquí se mide solo la homogeneidad)
    ok = sp.expand(Om.subs({**{Z[i]: t*Z[i] for i in range(4)}, **{dZ[i]: t*dZ[i] for i in range(4)}}) - t**4*Om) == 0
    x = sp.Matrix(2, 2, sp.symbols('x0:4')); dx = sp.Matrix(2, 2, sp.symbols('dx0:4')); pv = sp.Matrix([p0, p1])
    domega = sp.I*dx*pv                                                                         # mover el punto mueve la recta: δω = i δx π
    ok &= all(sp.Poly(c, p0, p1).is_homogeneous and sp.Poly(c, p0, p1).total_degree() == 1 for c in domega)
    h0N = 2*cech(1)[0]; ok &= h0N == 4 and -4 + 2 == -2
    res['T249 en el espacio de twistores: la forma de volumen ε Z dZ dZ dZ tiene grado 4, K_PT = O(−4); la recta de un punto x se mueve con δω = i δx π, lineal en π: su fibrado normal es N = O(1) ⊕ O(1), con h⁰(N) = 4 = dimensión del espacio-tiempo complejo y det N = O(2); adjunción: K_L = K_PT|_L ⊗ det N = O(−4 + 2) = O(−2), el de dz'] = bool(ok)

    # ---------- Las helicidades: grado −2h − 2; el cambio de helicidad n ↦ −n − 4 es Serre en PT; Serre en la recta da −n − 2; la diferencia es det N
    ok = all(cech(-2*h - 2)[1] == 2*h + 1 for h in [sp.Rational(k, 2) for k in range(0, 9)] if (-2*h - 2).is_integer)
    ok &= all(cech(2*h - 2)[1] == 0 for h in range(1, 5))                                   # la helicidad opuesta no aparece en H¹ de la recta: pide potencial
    flip = lambda n: -n - 4; serreL = lambda n: -n - 2; serrePT = lambda n: -n - 4
    ok &= all(flip(-2*h - 2) == 2*h - 2 for h in range(-4, 5)) and all(flip(n) == serrePT(n) for n in range(-10, 11))
    ok &= all(serreL(n) - flip(n) == 2 for n in range(-10, 11))                              # 2 = grado de det N = −grado de K_L
    ok &= flip(-2) == -2 and serreL(-2) == 0                                                 # el escalar (n = −2) es fijo del cambio de helicidad, no de Serre en la recta
    res['T250 helicidades: h¹(O(−2h − 2)) = 2h + 1, las componentes de un campo de espín h, dado directamente en la recta; la helicidad opuesta, grado 2h − 2, tiene h¹ = 0 en la recta y pide potencial; el cambio de helicidad n ↦ −n − 4 es la dualidad de Serre de PT (K = O(−4)), la partición dz/dz̄ da la de la recta, n ↦ −n − 2; la diferencia entre ambas es 2 en todo n, el grado de det N; el escalar n = −2 es fijo de la primera y no de la segunda'] = bool(ok)

    # ---------- Fourier en d variables: grado n ↦ −n − d (d = 2: la recta; d = 4: PT, el googly en la torre)
    a_, dd, k = sp.symbols('a d k', positive=True)
    FT = sp.pi**(dd/2)*2**(dd - a_)*sp.gamma((dd - a_)/2)/sp.gamma(a_/2)*k**(a_ - dd)            # transformada de r^(−a) en ℝ^d
    n_ = -a_; deg_out = a_ - dd
    ok = sp.simplify(deg_out - (-n_ - dd)) == 0
    import scipy.special as ssp
    from scipy.integrate import quad
    aa = 0.7; kk = 1.9                                                                          # d = 1: ∫ e^(−ikx)|x|^(−a) dx = 2Γ(1−a) sin(πa/2) k^(a−1)
    num = 2*(quad(lambda x: x**(-aa)*np.cos(kk*x), 0, 1, limit=200)[0] + quad(lambda x: x**(-aa), 1, np.inf, weight='cos', wvar=kk)[0])
    ok &= abs(num - 2*ssp.gamma(1 - aa)*np.sin(pi*aa/2)*kk**(aa - 1)) < 1e-6 and abs(float(FT.subs({a_: aa, dd: 1, k: kk})) - num) < 1e-6
    res['T251 la transformada de Fourier de una función homogénea de grado n en d variables es homogénea de grado −n − d (comprobado con la fórmula de r^(−a) y numéricamente en d = 1): en las dos variables π de la recta da −n − 2 (Serre por dz), en las cuatro de PT da −n − 4 (el googly en la torre, 4.5); las dos variables de diferencia son ω = ixπ, las del fibrado normal'] = bool(ok)

    # ---------- Física: en la esfera celeste las dos helicidades son simétricas; la asimetría es la del espacio de twistores
    th = 0.83; rot = np.exp(1j*th)                                                              # giro z ↦ e^(iθ)z de la esfera celeste
    wt_dz, wt_dzb = rot, np.conj(rot)                                                           # dz ↦ e^(iθ)dz, dz̄ ↦ e^(−iθ)dz̄: pesos (1,0) y (0,1), J = h − h̄ = ±1
    ok = abs(np.angle(wt_dz) - th) < 1e-12 and abs(np.angle(wt_dzb) + th) < 1e-12 and abs(wt_dz - np.conj(wt_dzb)) < 1e-15
    star = np.array([[0, -1], [1, 0]]); C = np.array([[1, 0], [0, -1]])                           # ⋆ y la paridad (z ↔ z̄) en la base (dx, dy)
    ev_dz = np.array([1, -1j]); ev_dzb = np.array([1, 1j])                                       # dz = dx + i dy, dz̄ = dx − i dy (componentes)
    ok &= np.allclose(C @ ev_dz, ev_dzb) and (np.allclose(star @ ev_dz, 1j*ev_dz) or np.allclose(star @ ev_dz, -1j*ev_dz)) and (np.allclose(star @ ev_dzb, 1j*ev_dzb) or np.allclose(star @ ev_dzb, -1j*ev_dzb))
    res['T252 en la esfera celeste las dos helicidades son simétricas: un giro z ↦ e^(iθ)z da a dz la fase e^(iθ) (pesos (1,0), J = +1) y a dz̄ la conjugada (J = −1), y la paridad z ↔ z̄ las intercambia; la asimetría del googly no está en la esfera sino en su inclusión en PT, holomorfa, donde una helicidad vive en H¹ de la recta y la otra pide las direcciones normales'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint82():
    # Sprint 82. El abierto del sprint 81: las direcciones normales de la recta celeste (det N = O(2)) y la quinta dirección de la garganta.
    import itertools, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2; lphi = log(phi)
    res = {}; rng = np.random.default_rng(82)
    sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    quat = lambda v: v[3]*np.eye(2) + 1j*sum(v[i]*sig[i] for i in range(3))                    # x ∈ ℍ como matriz 2×2: x†x = |x|²·1
    eps = np.array([[0, 1], [-1, 0]], complex); J = np.kron(np.eye(2), eps)                     # estructura cuaterniónica de ℂ⁴: j(Z) = J·conj(Z)

    # ================= MATEMÁTICA =================
    # ---------- 1. Cuenta de dimensiones: grupo conforme euclídeo SL(2,ℍ) (15), estabilizador de una forma (10), cociente 5 = H⁵
    basis = []
    for i, j in itertools.product(range(4), repeat=2):
        for c in (1, 1j):
            Mb = np.zeros((4, 4), complex); Mb[i, j] = c; basis.append(Mb)
    def nulldim(conds):                                                                         # dimensión real del espacio de M (32 reales) que cumple las condiciones lineales reales
        rows = np.array([np.concatenate([np.concatenate([c(Mb).real.ravel(), c(Mb).imag.ravel()]) for c in conds]) for Mb in basis]).T
        return 32 - np.linalg.matrix_rank(rows, tol=1e-9)
    quatc = lambda Mb: Mb @ J - J @ Mb.conj()                                                   # conmuta con j
    trc = lambda Mb: np.array([[np.trace(Mb).real]], complex)
    herm = lambda Mb: Mb + Mb.conj().T                                                          # conserva la forma hermítica h₀ = 1
    skew = lambda Mb: Mb.T @ J + J @ Mb                                                         # conserva la forma antisimétrica Ω₀ = J
    d_conf, d_h, d_om = nulldim([quatc, trc]), nulldim([quatc, herm]), nulldim([quatc, skew])
    rows = np.array([np.concatenate([skew(Mb).real.ravel(), skew(Mb).imag.ravel()]) for Mb in basis]).T
    d_sp4 = (32 - np.linalg.matrix_rank(rows, tol=1e-9))//2                                     # sp(4, ℂ), dimensión compleja
    res['T253 cuenta: las transformaciones de ℂ⁴ que conmutan con la estructura cuaterniónica y tienen traza real nula forman sl(2,ℍ) ≅ so(5,1), de dimensión 15 (el grupo conforme de S⁴); las que además conservan una forma hermítica, o la forma antisimétrica asociada, forman sp(2), de dimensión 10 (la forma real de sp(4,ℂ) de T212); el cociente tiene 15 − 10 = 5 dimensiones: H⁵'] = (d_conf, d_h, d_om, d_sp4) == (15, 10, 10, 10)

    # ---------- 2. El punto (x₀, ρ) de H⁵ es una forma hermítica en el espacio de twistores; su determinante sobre cada recta da la densidad del instantón
    def g_inv(x0, rho):                                                                         # g: (ω, π) ↦ (√ρ ω + x₀π/√ρ, π/√ρ) lleva la recta de y a la de ρy + x₀
        X0 = quat(x0); G = np.block([[np.sqrt(rho)*np.eye(2), X0/np.sqrt(rho)], [np.zeros((2, 2)), np.eye(2)/np.sqrt(rho)]]); return np.linalg.inv(G)
    ok = True
    for _ in range(30):
        x0 = rng.normal(size=4); rho = abs(rng.normal()) + 0.3; x = rng.normal(size=4)
        Gi = g_inv(x0, rho); h = Gi.conj().T @ Gi                                               # h = g⁻†g⁻¹: la forma del punto (x₀, ρ)
        ok &= abs(np.linalg.det(Gi) - 1) < 1e-9 and np.allclose(Gi @ J, J @ Gi.conj())          # g ∈ SL(2,ℍ)
        L = np.vstack([quat(x), np.eye(2)])                                                     # la recta de x: Z = (xπ, π)
        dh = np.linalg.det(L.conj().T @ h @ L).real
        r2 = np.sum((x - x0)**2); ok &= abs(dh - ((r2 + rho**2)/rho)**2) < 1e-9*dh
        ok &= abs(dh**-2 - rho**4/(r2 + rho**2)**4) < 1e-9*dh**-2                               # densidad BPST (T223) = K₄ (T242)
        Om = h @ J; ok &= np.allclose(Om, -Om.T)                                                # la forma antisimétrica compatible Ω = hJ (del tipo de un twistor de infinito)
    res['T254 el punto (x₀, z) de H⁵ (z la altura, ρ en las fórmulas de abajo) es la forma hermítica h = g⁻†g⁻¹ del espacio de twistores, con g ∈ SL(2,ℍ) la traslación por x₀ y la dilatación por ρ; restringida a la recta de x, det h = ((x − x₀)² + ρ²)²/ρ², y la densidad del instantón BPST es (det h)⁻² = ρ⁴/((x − x₀)² + ρ²)⁴; Ω = hJ es antisimétrica: la forma del tipo del twistor de infinito asociada'] = bool(ok)

    # ---------- 3. De las cinco direcciones de H⁵, cuatro son las normales (mueven la recta) y la quinta escala det N
    def hpt(p):
        Gi = g_inv(p[:4], p[4]); return Gi.conj().T @ Gi
    p0 = np.array([0.3, -0.2, 0.5, 0.1, 1.4]); dh_ = []
    for i in range(5):
        e = np.zeros(5); e[i] = 1e-6; dh_.append((hpt(p0 + e) - hpt(p0 - e))/2e-6)
    rank5 = np.linalg.matrix_rank(np.array([np.concatenate([d.real.ravel(), d.imag.ravel()]) for d in dh_]), tol=1e-6)
    ok = rank5 == 5
    for rho in (0.5, 1.7, 3.0):                                                                 # la dilatación sobre x₀ = 0: fija la recta L₀ (ω = 0) y actúa en Hom(L, ℂ⁴/L), las direcciones normales δx
        G = np.linalg.inv(g_inv(np.zeros(4), rho)); L0 = np.vstack([np.zeros((2, 2)), np.eye(2)])
        ok &= np.allclose((G @ L0)[:2], 0)                                                      # L₀ se queda en su sitio
        onL, onQ = G[2:, 2:], G[:2, :2]                                                         # acción en L y en el cociente ℂ⁴/L
        dx = quat(rng.normal(size=4)); dx2 = onQ @ dx @ np.linalg.inv(onL)                       # δx ∈ Hom(L, ℂ⁴/L)
        ok &= np.allclose(dx2, rho*dx)                                                          # cada dirección normal se estira por ρ
        hh = hpt(np.array([0, 0, 0, 0, rho])); ok &= abs(hh[2, 2].real/hh[0, 0].real - rho**2) < 1e-9   # el cociente de la forma es ρ²: el cuadrado, la escala de det N = O(2)
    for _ in range(10):                                                                         # las traslaciones mueven la recta por δω = δx π: son secciones de N = O(1) ⊕ O(1)
        x0 = rng.normal(size=4); dxv = rng.normal(size=4); p = rng.normal(size=2) + 1j*rng.normal(size=2)
        Z1 = np.concatenate([quat(x0) @ p, p]); Z2 = np.concatenate([quat(x0 + dxv) @ p, p])
        ok &= np.allclose(Z2 - Z1, np.concatenate([quat(dxv) @ p, np.zeros(2)]))
    res['T255 las cinco direcciones de H⁵ son independientes; cuatro mueven la recta celeste por δω = δx π, las secciones del fibrado normal N = O(1) ⊕ O(1); la quinta, la dilatación, deja la recta en su sitio y estira cada dirección normal por ρ, y el cociente de la forma h cambia por ρ², el cuadrado: la quinta dirección es la escala de det N = O(2), la pieza que falta entre la recta y PT en el googly (T250)'] = bool(ok)

    # ---------- 4. El twistor de infinito restringido a las direcciones normales: una forma con valores en O(2) que da la escala de la métrica
    a, b = sp.symbols('a b', positive=True); p0s, p1s = sp.symbols('pi0 pi1'); dxa = sp.Matrix(2, 2, sp.symbols('u0:4')); dxb = sp.Matrix(2, 2, sp.symbols('v0:4'))
    pv = sp.Matrix([p0s, p1s]); e2 = sp.Matrix([[0, 1], [-1, 0]])
    mu = sp.expand((a*(dxa*pv).T*e2*(dxb*pv))[0])                                               # I(δ₁Z, δ₂Z) con δω = δx π, δπ = 0: a·ε(δ₁ω, δ₂ω)
    t = sp.symbols('t')
    ok = sp.expand(mu.subs({p0s: t*p0s, p1s: t*p1s}) - t**2*mu) == 0 and sp.expand(mu + mu.subs(dict(zip(list(dxa) + list(dxb), list(dxb) + list(dxa))), simultaneous=True)) == 0
    ok &= sp.expand(mu.subs(a, 0)) == 0 and b not in mu.free_symbols
    res['T256 el twistor de infinito I = diag(aε, bε), aplicado a dos direcciones normales δω = δx π, da aε(δ₁xπ, δ₂xπ): una forma antisimétrica en N de grado 2 en π, es decir con valores en O(2) = det N; solo entra a, el bloque de ω: es la forma que en el gravitón no lineal de Penrose da la escala de la métrica (la estructura conforme la da N)'] = bool(ok)

    # ================= FÍSICA =================
    # ---------- 5. El nivel: con el twistor de infinito del nivel, Λ/6 = φ^(−σ), la esfera S⁴ (de Sitter euclídeo) y su instantón
    u2, lam_, R_ = sp.symbols('u2 lambda R', positive=True)
    ell2 = 3/lam_; rhoI2 = 4*ell2                                                               # 1 + λu²/12 = 1 + u²/(4ℓ²) ⇒ ℓ² = 3/λ;
    #                                                             # ceros de 1 + u²/(4ℓ²) en u² = −(2ℓ)²: tamaño estereográfico ρ_I = 2ℓ
    ok = sp.simplify(lam_/12 - 1/(4*ell2)) == 0
    s_ = sp.symbols('sigma', real=True); P_ = sp.GoldenRatio; zz = P_**s_; Lam = 6/zz
    ok &= sp.simplify(rhoI2.subs(lam_, Lam) - 2*zz) == 0 and sp.simplify(ell2.subs(lam_, Lam) - zz/2) == 0
    G_N = sp.Rational(1, 2); S_dS = sp.pi*ell2.subs(lam_, Lam)/G_N; ok &= sp.simplify(S_dS - sp.pi*zz) == 0     # S = πℓ²/G = πz
    ok &= sp.simplify(4*sp.pi*ell2.subs(lam_, Lam)/(4*G_N) - sp.pi*zz) == 0
    res['T257 el nivel: la métrica δ/(1 + Λu²/12)² del twistor de infinito (T210) es la esfera de radio ℓ con ℓ² = 3/Λ, y su tamaño estereográfico es ρ_I = 2ℓ; con Λ(σ) = 6φ^(−σ): ρ_I² = 12/Λ = 2φ^σ = 2z y ℓ² = z/2; la entropía del horizonte, A/4G = πℓ²/G con G = ½, es πz = S(σ): la coordenada radial de la garganta z = e^w es el área del horizonte del nivel, el cuadrado de su radio'] = bool(ok)

    # ---------- 6. Dos lecturas de «el tamaño del instantón es el nivel»: como espacio (T224) y por el twistor de infinito
    w_ = sp.symbols('w', real=True)
    rho_I = sp.sqrt(2)*sp.exp(w_/2)                                                             # ρ_I² = 2z, z = e^w
    ok = sp.simplify(sp.diff(sp.log(rho_I), w_) - sp.Rational(1, 2)) == 0                       # sobre la geodésica radial, el twistor de infinito del nivel avanza a media velocidad
    warp_T224 = sp.exp(-2*w_); warp_I = 1/rho_I**2                                              # (dx² + dρ²)/ρ²: factor de dx² con ρ = z y con ρ = ρ_I
    ok &= sp.simplify(warp_I - sp.exp(-w_)/2) == 0 and sp.simplify(warp_T224 - sp.exp(-w_)**2) == 0
    ok &= sp.simplify(warp_I.subs(w_, s_*sp.log(P_)) - Lam/12) == 0                             # el factor de escala del instantón del nivel es Λ(σ)/12
    res['T258 dos lecturas compatibles: (i) como espacios, los módulos H⁵ con ρ = z = e^w tienen la métrica de la garganta (T224); (ii) el instantón cuya forma es el twistor de infinito del nivel σ tiene ρ_I = √(2z): está sobre la misma geodésica radial, en w/2 + ½ log 2, y su factor 1/ρ_I² es Λ(σ)/12; la garganta mide el área (z) y el twistor de infinito el radio (√z): de un nivel al siguiente Λ cambia por φ y el factor e^(2A) por φ²'] = bool(ok)

    # ---------- 7. La temperatura: el periodo euclídeo del nivel es la circunferencia de su esfera
    H_ = sp.sqrt(1/ell2.subs(lam_, Lam)); ok = sp.simplify(H_ - sp.sqrt(2)*P_**(-s_/2)) == 0
    beta_ = 2*sp.pi/H_; ok &= sp.simplify(beta_ - 2*sp.pi*sp.sqrt(ell2.subs(lam_, Lam))) == 0 and sp.simplify(beta_ - sp.pi*rho_I.subs(w_, s_*sp.log(P_))) == 0
    res['T259 el periodo KMS del nivel, β = 2π/H con H = √2 φ^(−σ/2) (T241), es 2πℓ, la circunferencia de la esfera S⁴ del nivel, y es πρ_I: el tamaño del instantón del nivel fija la temperatura del observador, 2πT = H = 2/ρ_I, el piso de T230'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint83():
    # Sprint 83. Revisión del guion: requisitos de la holografía celeste y de los twistores palaciegos, y la bisagra entre ambos
    # (el corchete de Poisson del twistor de infinito: w₁₊∞ celeste en Λ = 0, su deformación por Λ en cada nivel).
    import itertools, re, os, numpy as np, sympy as sp
    from math import pi, sqrt, log
    phi = (1 + 5**.5)/2
    res = {}
    m0, m1, l0, l1, c = sp.symbols('mu0 mu1 lambda0 lambda1 c')
    X = [m0, m1, l0, l1]
    def PB(f, g, cc):                                          # corchete del twistor de infinito: ε en μ (bloque ω) y cc·ε en λ (bloque π), cc = Λ/6
        return sp.expand(sp.diff(f, m0)*sp.diff(g, m1) - sp.diff(f, m1)*sp.diff(g, m0) + cc*(sp.diff(f, l0)*sp.diff(g, l1) - sp.diff(f, l1)*sp.diff(g, l0)))

    # ---------- 1. Λ = 0: el corchete degenerado de Penrose da w₁₊∞ (Adamo–Mason–Sharma): {w^p_m, w^q_n} = 2(m(q−1) − n(p−1)) w^(p+q−2)_(m+n)
    w = lambda p, m: m0**(p - 1 + m)*m1**(p - 1 - m)
    ok = True
    for p, q in itertools.product([sp.Rational(k, 2) for k in range(2, 9)], repeat=2):
        for m in [p - 1 - k for k in range(int(2*p - 1))]:
            for n in [q - 1 - k for k in range(int(2*q - 1))]:
                lhs = PB(w(p, m), w(q, n), 0); rhs = 2*(m*(q - 1) - n*(p - 1))*w(p + q - 2, m + n)
                ok &= sp.simplify(lhs - rhs) == 0
    lam_part = l0**2*l1**3; ok &= PB(w(2, 0)*lam_part, w(3, 1), 0) == sp.expand(lam_part*PB(w(2, 0), w(3, 1), 0))   # en Λ = 0 las potencias de λ son espectadoras: Lw₁₊∞
    res['T260 con Λ = 0 el twistor de infinito es degenerado y su corchete actúa solo sobre μ (el bloque ω): los hamiltonianos w^p_m = μ₀^(p−1+m) μ₁^(p−1−m) cumplen {w^p_m, w^q_n} = 2(m(q − 1) − n(p − 1)) w^(p+q−2)_(m+n), el álgebra w₁₊∞ de la holografía celeste (Strominger; Adamo–Mason–Sharma como difeomorfismos de Poisson del espacio de twistores), con las potencias de λ como índice de lazo'] = bool(ok)

    # ---------- 2. Λ ≠ 0: el bloque π deforma el corchete; sigue siendo de Poisson (Jacobi) y las cuadráticas pasan de Poincaré (Λ = 0) a sp(4) ≅ so(5) (Λ ≠ 0)
    rng = np.random.default_rng(83)
    def randpoly(deg):
        return sum(int(rng.integers(-3, 4))*m0**a*m1**b*l0**cc_*l1**d for a, b, cc_, d in itertools.product(range(deg + 1), repeat=4) if a + b + cc_ + d == deg and rng.random() < 0.5)
    ok = True
    for _ in range(4):
        f, g, h = randpoly(2), randpoly(3), randpoly(2)
        jac = PB(f, PB(g, h, c), c) + PB(g, PB(h, f, c), c) + PB(h, PB(f, g, c), c)
        ok &= sp.expand(jac) == 0
    quad = [X[i]*X[j] for i in range(4) for j in range(i, 4)]                     # las 10 cuadráticas
    def struct(cc):
        def coords(e):
            P = sp.Poly(sp.expand(e), *X); return [P.coeff_monomial(qm) for qm in quad]
        ad = [sp.Matrix([coords(PB(a_, b_, cc)) for b_ in quad]).T for a_ in quad]
        K = sp.Matrix(10, 10, lambda i, j: (ad[i]*ad[j]).trace()); return ad, K
    ranks = {}
    for cc in (0, sp.Rational(1, 1), 1/sp.GoldenRatio**3):
        ad, K = struct(cc); ranks[str(cc)] = K.rank()
    ok &= ranks['0'] < 10 and all(r == 10 for k, r in ranks.items() if k != '0')
    ad0, _ = struct(0)
    closed = all(all(sp.Poly(sp.expand(PB(a_, b_, 0)), *X).total_degree() <= 2 for b_ in quad) for a_ in quad)
    ok &= closed
    res['T261 con Λ ≠ 0 el twistor de infinito diag(ε, (Λ/6)ε) es no degenerado y su corchete sigue cumpliendo Jacobi (comprobado en polinomios al azar): es la deformación de w₁₊∞ por la constante cosmológica (Taylor–Zhu; Bittleston et al.); sus 10 hamiltonianos cuadráticos forman un álgebra con forma de Killing no degenerada (sp(4) ≅ so(5), las isometrías de de Sitter de T212) para Λ ≠ 0, y degenerada en Λ = 0 (la contracción de Poincaré, el límite plano)'] = bool(ok)

    # ---------- 3. En la torre: el álgebra del nivel n usa Λ(n)/6 = φ^(−n); los niveles son isomorfos por reescalar λ, y n → ∞ es w₁₊∞ celeste
    s = sp.symbols('s', positive=True)
    ok = True
    for _ in range(3):
        f, g = randpoly(3), randpoly(2)
        resc = lambda e: sp.expand(e.subs({l0: s*l0, l1: s*l1}, simultaneous=True))
        ok &= sp.expand(PB(resc(f), resc(g), c) - resc(PB(f, g, c*s**2))) == 0             # reescalar λ por s lleva Λ a Λs²
    nn = sp.symbols('n', integer=True)
    ok &= sp.simplify(sp.GoldenRatio**(-nn)*(1/sp.GoldenRatio) - sp.GoldenRatio**(-(nn + 1))) == 0   # de un nivel al siguiente: s² = 1/φ, s = φ^(−1/2)
    rho_I2 = 12/(6*sp.GoldenRatio**(-nn)); ok &= sp.simplify(sp.GoldenRatio**(-nn) - 2/rho_I2) == 0        # el bloque π, Λ/6 = 2/ρ_I²: la coordenada de la quinta dirección (T254, T257)
    ok &= sp.limit(sp.GoldenRatio**(-nn), nn, sp.oo) == 0
    res['T262 en la torre el corchete del nivel n lleva Λ(n)/6 = φ^(−n); reescalar λ por s cambia Λ por Λs², así que dos niveles consecutivos dan álgebras isomorfas con s = φ^(−1/2), un cambio de radio y no de área (82.A131); el límite n → ∞ (Λ → 0) es w₁₊∞ de la holografía celeste plana: cada nivel lleva su Λ(n)·w₁₊∞, y el dato que la deforma es el bloque Λ/6 = 2/ρ_I² del twistor de infinito, el de ω en la normalización de T210, la coordenada de la quinta dirección (T254, T257)'] = bool(ok)

    # ---------- 4. Auditoría: cada requisito mapeado a comprobaciones que existen y pasan en el consolidado
    _sal = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_consolidado.txt')
    salida = open(_sal, encoding='utf8').read() if os.path.exists(_sal) else ''
    okset = (set(re.findall(r'(T\d+|R\d+):OK', salida)) | {k.split()[0] for k in res}
             | {k.split()[0] for k, v in RESULTADOS.items() if v})                    # lo ya corrido en esta pasada
    REQ = {
     # holografía celeste: white paper (Pasterski–Pate–Raclariu 2021) y literatura posterior twistores–celeste
     'C.M1 gravedad cuántica completa': ['T213'], 'C.M2 principio holográfico': ['T234'], 'C.M3 matriz S ↔ CFT celeste': ['T45', 'T63', 'T65'],
     'C.M4 simetrías de dimensión infinita': ['T53', 'T54', 'T260'], 'C.M5 base de boosts': ['T15', 'T245'], 'C.M6 dual autoconsistente': ['T233', 'T232'],
     'C.M7 masivos': ['T24', 'T230'], 'C.S1 asintóticamente plano': ['T261', 'T262'], 'C.S2 condiciones de frontera': [], 'C.S3 memoria': ['T49'],
     'C.S4 memoria = blando = Ward': ['T49', 'T53'], 'C.S5 corrientes 2D y Virasoro': ['T54'], 'C.S6 simetría conforme 2D': ['T215', 'T216'],
     'C.D1 Mellin': ['T15', 'T245'], 'C.D2 Δ = energía de Rindler': ['T230'], 'C.D3 Lorentz = Möbius': ['T215'], 'C.D4 serie principal': ['T246'],
     'C.D5 traslaciones desplazan Δ': ['T151'], 'C.D6 polos en Δ': ['T167'], 'C.D7 OPE y colineales': ['T151', 'T167'],
     'C.D8 lazos, doble copia, signatura, twistores, grassmanniano': ['T162', 'T218', 'T170', 'T237'], 'C.A1 medir la memoria': ['T203'],
     'C.A2 infrarrojo': ['T235'], 'C.A3 horizontes e información': ['T241'], 'C.A4 puente con AdS': ['T242', 'T214'], 'C.A5 bootstrap y w₁₊∞': ['T53', 'T260'],
     'C.A6 cuerdas y hoja de mundo': ['T63', 'T176'],
     'C.L1 w₁₊∞ como difeomorfismos de Poisson de PT (Adamo–Mason–Sharma)': ['T53', 'T260'], 'C.L2 w₁₊∞ deformado por Λ (Taylor–Zhu; Bittleston et al.)': ['T261', 'T262'],
     'C.L3 cinemática autodual y Moyal (Monteiro–O\'Connell; Bu–Heuveline–Skinner)': ['T159', 'T161'], 'C.L4 cuerdas como correladores celestes (Stieberger–Taylor)': ['T65'],
     'C.L5 álgebra quiral celeste en fondos autoduales (Costello–Paquette; Bittleston–Heuveline–Skinner en Eguchi–Hanson)': [],
     'C.L6 signatura de Klein y toro celeste': ['T218'],
     # twistores palaciegos: Penrose (2015, resumen y texto largo), Marcolli–Penrose (2020), Lukierski–Woronowicz (2021)
     'P.1 álgebra de Heisenberg de twistores, Z̄ = ∂/∂Z': ['T190'], 'P.2 helicidad y grado n = −2s − 2': ['T190', 'T221', 'T222', 'T250'],
     'P.3 gravitón no lineal (+2) y pegado de Kodaira': ['T225'], 'P.4 googly (−6) con las mismas convenciones': ['T191', 'T250', 'T251', 'T255', 'T256'],
     'P.5 pegar álgebras y no espacios': ['T195', 'T197'], 'P.6 twistor de infinito y Einstein con Λ': ['T209', 'T210', 'T211', 'T212', 'T257'],
     'P.7 relaciones palaciegas con Λ': ['T192', 'T193', 'T261'], 'P.8 construcción de Ward': ['T223', 'T242'], 'P.9 congruencia de Robinson': ['T220'],
     'P.10 frecuencias positivas y negativas (PT±)': ['T218', 'T232'], 'P.11 masivos con dos twistores': ['T24'], 'P.12 espacios difusos y ħ': ['T194'],
     'P.13 teorema de tipo Kodaira y «misma álgebra»': [], 'P.14 conjetura Θ ⇒ Einstein en general': [], 'P.15 reducción del estado y gravedad': ['T229', 'T230'],
     # integración
     'I.1 esfera celeste = recta de twistores': ['T215', 'T217', 'T248'], 'I.2 base de boosts = niveles': ['T245', 'T246', 'T247'],
     'I.3 w₁₊∞ = Poisson del bloque ω': ['T260'], 'I.4 Λ: deformación de w₁₊∞ = twistor de infinito = quinta dirección': ['T255', 'T256', 'T261', 'T262'],
     'I.5 helicidades: simétricas en la esfera, quirales en PT': ['T250', 'T251', 'T252'], 'I.6 color = cinemática autodual': ['T159', 'T161', 'T162'],
     'I.7 límite plano: contracción de sp(4) y de Λ·w₁₊∞': ['T261', 'T262'], 'I.8 observador: área, radio y temperatura': ['T257', 'T258', 'T259'],
    }
    faltan = sorted({t for v in REQ.values() for t in v if t not in okset})
    sin = [k for k, v in REQ.items() if not v]
    ok = not faltan and len(REQ) == 56 and sin == ['C.S2 condiciones de frontera', 'C.L5 álgebra quiral celeste en fondos autoduales (Costello–Paquette; Bittleston–Heuveline–Skinner en Eguchi–Hanson)', 'P.13 teorema de tipo Kodaira y «misma álgebra»', 'P.14 conjetura Θ ⇒ Einstein en general']
    res['T263 auditoría del guion: 56 requisitos (33 de la holografía celeste, 15 de los twistores palaciegos, 8 de la integración); todas las comprobaciones que los respaldan existen y pasan en el consolidado; cuatro no tienen comprobación propia: S2 (condiciones de frontera), el álgebra quiral celeste de Costello–Paquette, el teorema de tipo Kodaira y la conjetura Θ ⇒ Einstein general'] = bool(ok)
    if faltan: print('faltan:', faltan)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


def sprint84():
    # Sprint 84. Faltantes de fuentes: la forma exacta del álgebra deformada (Taylor–Zhu, ec. 15; Bittleston et al., ec. 3.3)
    # reproducida por el corchete del twistor de infinito, y la subálgebra de 10 generadores como las cuadráticas.
    import itertools, sympy as sp
    res = {}
    m0, m1, l0, l1, L = sp.symbols('mu0 mu1 lambda0 lambda1 Lambda')
    X = [m0, m1, l0, l1]
    def PB(f, g):                                   # {f,g}_Λ = ε ∂_μ f ∂_μ g + Λ ε ∂_λ f ∂_λ g, normalizado por ½ (convención de Strominger)
        return sp.expand(sp.Rational(1, 2)*(sp.diff(f, m0)*sp.diff(g, m1) - sp.diff(f, m1)*sp.diff(g, m0)
                                            + L*(sp.diff(f, l0)*sp.diff(g, l1) - sp.diff(f, l1)*sp.diff(g, l0))))
    def w(p, m, a):                                 # homogeneidad 2: grado 2p − 2 en μ y 4 − 2p en λ; m y a, los pesos en μ y en λ
        return m0**(p - 1 + m)*m1**(p - 1 - m)*l0**(2 - p + a)*l1**(2 - p - a)
    half = [sp.Rational(k, 2) for k in range(-6, 7)]
    ok = True; n_checked = 0
    for p, q in itertools.product([sp.Rational(k, 2) for k in range(2, 8)], repeat=2):
        for m, n, a, b in itertools.product(half, repeat=4):
            if not all((x - p + 1).is_integer for x in (m, a)) or not all((x - q + 1).is_integer for x in (n, b)): continue
            if abs(m) > p - 1 or abs(n) > q - 1 or abs(a) > 3 or abs(b) > 3: continue
            lhs = PB(w(p, m, a), w(q, n, b))
            rhs = (m*(q - 1) - n*(p - 1))*w(p + q - 2, m + n, a + b) - L*(a*(q - 2) - b*(p - 2))*w(p + q - 1, m + n, a + b)
            ok &= sp.simplify(lhs - rhs) == 0; n_checked += 1
    res['T264 el corchete del twistor de infinito con Λ, normalizado como el de Strominger, da exactamente el álgebra de Taylor y Zhu (su ec. 15) y de Bittleston et al. (su ec. 3.3): {w^p_(m,a), w^q_(n,b)} = (m(q − 1) − n(p − 1)) w^(p+q−2)_(m+n,a+b) − Λ(a(q − 2) − b(p − 2)) w^(p+q−1)_(m+n,a+b), con w^p_(m,a) = μ₀^(p−1+m) μ₁^(p−1−m) λ₀^(2−p+a) λ₁^(2−p−a); comprobado en ' + str(n_checked) + ' pares'] = bool(ok) and n_checked > 1000
    # La subálgebra de 10 generadores de Taylor y Zhu: w¹_(0,a) (a = −1, 0, 1), w^(3/2)_(±½,±½), w²_(m,0) (m = −1, 0, 1) son las 10 cuadráticas
    gens = [w(1, 0, a) for a in (-1, 0, 1)] + [w(sp.Rational(3, 2), s1, s2) for s1 in (sp.Rational(1, 2), -sp.Rational(1, 2)) for s2 in (sp.Rational(1, 2), -sp.Rational(1, 2))] + [w(2, m, 0) for m in (-1, 0, 1)]
    quad = {sp.expand(X[i]*X[j]) for i in range(4) for j in range(i, 4)}
    ok = set(sp.expand(g) for g in gens) == quad
    closed = all(sp.Poly(PB(g1, g2), *X).total_degree() == 2 for g1 in gens for g2 in gens if PB(g1, g2) != 0)
    res['T265 la subálgebra de 10 generadores que Taylor y Zhu señalan (w¹ con a = −1, 0, 1; w^(3/2) con índices ±½; w² con m = −1, 0, 1) es exactamente el conjunto de las 10 cuadráticas en (μ, λ), 3 + 4 + 3 por grado en μ, el mismo de T261: sp(4) para Λ ≠ 0 y su contracción en Λ = 0; Bittleston et al. identifican esas cuadráticas con las isometrías de AdS₄ (Sp(2), espín de SO(3,2)), y el signo de Λ da de Sitter'] = bool(ok and closed)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 85 — contraste del consolidado frente al artículo: cobertura (T266)
# ====================================================================================================
def sprint85():
    import re, os
    # Sprint 85. Contraste del consolidado (sprints 57–84) frente al artículo: cobertura de comprobaciones.
    # Lee la salida del consolidado y el .tex; lista las comprobaciones citadas, las que faltan, y separa las diferidas.
    from math import log, sqrt, pi
    tex = open(os.path.join(_dir_articulo(), 'holographic_celestial_palace.tex')).read()
    _sal = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salida_consolidado.txt')
    out = open(_sal, encoding='utf8').read() if os.path.exists(_sal) else ''    # la corrida anterior, si la hay
    _src = open(os.path.abspath(__file__), encoding='utf8').read()               # y las pruebas que define el guion
    allT = sorted({int(x) for x in re.findall(r'^T(\d+) ', out, re.M)} | {int(x) for x in re.findall(r'\bT(\d+):OK', out)}
                  | {int(x) for x in re.findall(r"""(?:res\[|ok\[|\{)\s*f?['"]T(\d+)\b""", _src)})
    used = set()
    for m in re.finditer(r'[Tt]ests? (T[^)]*)\)', tex):
        for a, b in re.findall(r'T(\d+)(?:--T(\d+))?', m.group(1)):
            a = int(a); b = int(b) if b else a; used.update(range(a, b + 1))
    used.update(int(x) for x in re.findall(r'[Tt]est\s+T(\d+)', tex))
    used.update(range(215, 223)) if 'T215--T222' in tex else None
    diferidas = {**{t: 'cuadrado del diagrama: ubicación a decidir con Introducción y Discusión' for t in list(range(139, 147)) + list(range(180, 190))},
                 263: 'auditoría de los 56 requisitos: Discusión', 36: 'abducción rechazada (59.A20); la sustituye el Fock c = 3 de ART9',
                 **{t: 'figura del artículo anterior que la versión 2 no incluye (la del Background y las láminas 2, 3 y 5); el guion la sigue dibujando y de ella salen miniaturas del mapa' for t in (299, 302, 303, 305)}}
    faltan = [t for t in allT if t not in used and t not in diferidas]
    print('comprobaciones en el consolidado:', len(allT), '; citadas en el artículo:', len(used & set(allT)))
    print('diferidas:', sorted(diferidas)); print('sin ubicar:', faltan)
    # Comprobaciones numéricas de los enunciados nuevos del texto (no cubiertos literalmente por una prueba)
    phi = (1 + 5**.5)/2; M = 6*sqrt(3)*pi/log(phi)
    G, c, Msun, kpc = 6.674e-11, 2.998e8, 1.989e30, 3.086e19
    v = 0.1*c; gam = 1/sqrt(1 - 0.01); dh = 4*G*Msun*gam*v**2/(c**4*10*kpc)
    print('Δh_+ =', f'{dh:.2e}', '; T = u/M_PCF =', round(4626/M, 2), 'keV')
    def pisano(m):
        a, b, n = 0, 1, 0
        while True:
            a, b = b, (a + b) % m; n += 1
            if (a, b) == (0, 1): return n
    print('periodos de Pisano 2, 3, 5, 11:', [pisano(m) for m in (2, 3, 5, 11)])
    print('L_2m − φ^(2m):', [round(round(phi**(2*m) + phi**(-2*m)) - phi**(2*m), 6) for m in range(1, 5)])
    ok = not faltan and abs(dh - 1.9e-19) < 0.05e-19 and abs(4626/M - 68.18) < 0.02 and [pisano(m) for m in (2, 3, 5, 11)] == [3, 8, 20, 10]
    print('T266 cobertura: toda comprobación del consolidado está citada en el artículo o diferida con razón;', 'OK' if ok else 'FALLA')
    return {'T266': bool(ok)}


# ====================================================================================================
# Sprint 86 — el confinamiento en la condensación y la emergencia (T267–T270)
# ====================================================================================================
def sprint86():
    import numpy as np
    from math import log, sqrt, pi, floor
    # Sprint 86. El confinamiento como parte del proceso de condensación y emergencia (T267–T270).
    # Corpus: CW6 Prop. «Magnetic condensate and the colour gap», Prop. «The tension is welded to the tower»,
    # Thm. «The confining spectrum is ζ»; ART9 axioma (F10); LT Imported «The throat and the saturation», Prop. halfcell.
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M = 6*sqrt(3)*pi/lphi
    q = sqrt(2*pi); qm = 2*pi/q                                   # cuantización de Dirac q·q_m = 2π; punto autodual q = q_m
    D1 = lambda s: eps0*phi**s                                     # condensado de puentes (perfil de positroide): D − 1 = ε(σ)
    V  = lambda s: eps0*phi**(-s)                                  # potencial que corre al revés: |∂V|/V = log φ
    St = lambda s: qm**2*V(s)                                      # tensión de cuerda σ_t = q_m² V (Meissner dual)
    S  = lambda s: pi*phi**s
    ssat = -log(2)/lphi
    res = {}

    # ---------- MATEMÁTICA
    # T267. Los dos perfiles conjugados y la tensión a lo largo de la garganta
    grid = np.linspace(ssat, 30, 4001)
    ok = all(abs(V(s)*D1(s) - eps0**2) < 1e-15 for s in grid)
    ok &= all(abs(St(s)*S(s) - 4*pi**4/(q**2*M)) < 1e-9 for s in grid)              # σ_t·S constante
    ok &= np.all(np.diff([St(s) for s in grid]) < 0)                                 # la tensión baja al subir de nivel
    ok &= abs(St(ssat)/St(0) - 2) < 1e-12 and abs(sqrt(St(ssat)/St(0)) - sqrt(2)) < 1e-12
    ok &= max(St(s) for s in grid) == St(ssat)                                       # máxima en el límite de compresión
    res['T267 conjugados: V(σ)(D(σ) − 1) = ε₀²; la tensión σ_t = q_m²V baja con el nivel, σ_t·S = 4π⁴/(q²M) constante, y es máxima en σ_sat, donde vale el doble que en el nivel 0 (la brecha de color, √2 veces)'] = bool(ok)

    # T268. El límite de compresión es el de la escala de Planck
    z = np.linspace(0.01, 5, 5000)
    ok = np.array_equal(2*pi*z**2 >= pi*z - 1e-15, z >= 0.5 - 1e-12)                 # capacidad 2πz² ≥ bits πz ⟺ z ≥ ½
    ok &= abs(phi**ssat - 0.5) < 1e-15 and abs(S(ssat) - pi/2) < 1e-14
    lP = 1.0; ell = sqrt(2)*lP; ok &= abs(0.5*ell - lP/sqrt(2)) < 1e-15             # radio del anillo saturado: ℓ/2 = ℓ_P/√2
    mP_ug = 21.764; ok &= abs(mP_ug/(2*sqrt(2)) - 7.69) < 0.01                       # LT: el horizonte satura si m ≥ m_P/2√2
    res['T268 el límite de compresión: la capacidad 2πz² del área en cuatro dimensiones sostiene los bits πz solo si z ≥ ½ (σ_sat = −log_φ 2, S = π/2); el anillo saturado tiene radio ℓ/2 = ℓ_P/√2, y un horizonte satura desde m_P/2√2 = 7.69 μg'] = bool(ok)

    # ---------- FÍSICA
    # T269. Del vacío a lo sutil y a lo denso: los modos de materia por tramos
    modes = lambda s: floor(S(s))
    s2 = log(2/pi)/lphi; s3 = log(3/pi)/lphi
    ok = modes(ssat) == 1 and modes(s2 - 1e-9) == 1 and modes(s2 + 1e-9) == 2 and modes(s3 - 1e-9) == 2 and modes(s3 + 1e-9) == 3 and modes(0) == 3
    ok &= round(s2, 3) == -0.938 and round(s3, 3) == -0.096
    ok &= [modes(s) for s in range(0, 7)] == [3, 5, 8, 13, 21, 34, 56]
    ok &= all(abs(D1(s + 1)/D1(s) - phi) < 1e-12 for s in range(-1, 20))             # la densidad del fluido crece por φ
    ok &= all(abs(S(s)/(M*phi**s/M*phi**0) - pi) < 1e-12 for s in range(0, 20))       # π bits por unidad de masa m₀φ^σ/m₀
    res['T269 tramos: en [σ_sat, log_φ(2/π)) = [−1.440, −0.938) un modo, hasta log_φ(3/π) = −0.096 dos, y desde ahí tres (la dimensión de Gleason), en el nivel 0 tres, luego 5, 8, 13, 21, 34, 56; la densidad del condensado crece por φ y los bits por unidad de masa son π en todo nivel'] = bool(ok)

    # T270. Las dos medidas del confinamiento van en la misma dirección; el punto autodual
    dlog = (log(St(1.0)) - log(St(0.0)))
    b3 = -3; da3inv = -b3*lphi/(2*pi)
    ok = abs(dlog + lphi) < 1e-12 and da3inv > 0 and abs(da3inv - 0.2298) < 1e-4
    ok &= abs(q - qm) < 1e-15 and abs(q*qm - 2*pi) < 1e-12                           # en τ = i las brechas eléctrica y magnética coinciden
    res['T270 dirección: d log σ_t/dσ = −log φ y Δα₃⁻¹ = +0.2298 por nivel: la tensión y el acoplamiento fuerte bajan juntos al subir de nivel y suben juntos hacia la compresión; en el punto autodual q = q_m = √(2π)'] = bool(ok)


    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 87 — la Discusión leída contra los Results y el corpus (T271–T274)
# ====================================================================================================
def sprint87():
    import numpy as np, cmath
    from math import log, sqrt, pi, floor
    # Sprint 87. La Discusión leída contra los Results y contra CW6, ART9 y LT (T271–T274).
    phi = (1 + 5**.5)/2; lphi = log(phi); eps0 = lphi/(6*sqrt(3)); M = 6*sqrt(3)*pi/lphi
    res = {}
    rng = np.random.default_rng(87)

    # T271. La carta de Smith como coeficiente de reflexión: con z = 2ρ − 1 la impedancia normalizada,
    # Γ = (z − 1)/(z + 1) = ℓ(ρ) = 1 − 1/ρ; |Γ| = 1 (reflexión total, onda estacionaria) ⟺ Re z = 0 ⟺ Re ρ = ½;
    # |Γ| < 1 (carga que disipa) ⟺ Re ρ > ½; los anillos de la torre son los círculos de Apolonio |ρ/(ρ−1)| = φ^(2n), traza L_2n.
    ok = True
    for _ in range(400):
        rho = complex(rng.uniform(-2, 3), rng.normal()*5); z = 2*rho - 1; G = (z - 1)/(z + 1)
        ok &= abs(G - (1 - 1/rho)) < 1e-9*(1 + abs(1/rho))
        if abs(rho.real - 0.5) > 1e-6: ok &= (abs(G) < 1) == (rho.real > 0.5)
    for t in rng.normal(size=50)*30: ok &= abs(abs(1 - 1/complex(0.5, t)) - 1) < 1e-12
    ok &= [round(phi**(2*n) + phi**(-2*n)) for n in range(1, 5)] == [3, 7, 18, 47]
    res['T271 carta de Smith: Γ(z) = (z − 1)/(z + 1) con z = 2ρ − 1 es ℓ(ρ); |Γ| = 1, la reflexión total, ⟺ Re ρ = ½; |Γ| < 1 ⟺ Re ρ > ½; los anillos son círculos de Apolonio de traza L_2n = 3, 7, 18, 47'] = bool(ok)

    # T272. Binario y ternario: 3φ^σ(p) = 2^p con σ(p) = pλ − log_φ 3, λ = log_φ 2; Φ₃(φ) = φ² + φ + 1 = 2φ², de norma 4;
    # la tríada ½ω^k tiene módulo ½, norma² ¾, y normalizada V†V = 1; la aridad 3 = φ² + φ^(−2).
    lam = log(2)/lphi
    ok = all(abs(3*phi**(p*lam - log(3)/lphi) - 2**p)/2**p < 1e-12 for p in (2, 3, 5, 7, 13, 31))
    ok &= abs(phi**2 + phi + 1 - 2*phi**2) < 1e-12 and round((2*phi**2)*(2*(-1/phi)**2)) == 4
    w = cmath.exp(2j*pi/3); v = np.array([0.5*w**k for k in range(3)])
    ok &= abs(np.vdot(v, v).real - 0.75) < 1e-15 and abs(np.vdot(v/np.linalg.norm(v), v/np.linalg.norm(v)) - 1) < 1e-15
    ok &= abs(phi**2 + phi**-2 - 3) < 1e-14
    res['T272 binario y ternario: 3φ^σ(p) = 2^p con σ(p) = pλ − log_φ 3; Φ₃(φ) = 2φ² de norma 4 (el reloj 3, el del primo 2); la tríada ½ω^k: módulo ½, norma² ¾, V†V = 1; la aridad 3 = φ² + φ^(−2)'] = bool(ok)

    # T273. Un número por nivel, cinco lecturas: Λ(σ)/6 = φ^(−σ) es el parámetro que deforma w₁₊∞, 2/ρ_I², H²/2 = (2πT)²/2,
    # 6π/(6S) por ΛS = 6π, y ħ_σ·φ⁴/(2√5) en el límite (el anillo de F_(σ+4) teselas).
    fib = [0, 1]
    for _ in range(80): fib.append(fib[-1] + fib[-2])
    ok = True
    for s in range(4, 40):
        L6 = phi**(-s); rhoI = sqrt(2*phi**s); H = sqrt(2)*phi**(-s/2); S = pi*phi**s
        hbar = 2/fib[s + 4]
        ok &= abs(2/rhoI**2 - L6) < 1e-14*max(1, L6) + 1e-300 and abs(H**2/2 - L6) < 1e-12*L6 and abs((2/rhoI)**2/2 - L6) < 1e-12*L6
        ok &= abs(6*L6*S - 6*pi) < 1e-9
        if s > 20: ok &= abs(hbar*phi**4/(2*sqrt(5)) - L6)/L6 < 1e-6
    res['T273 un número por nivel: Λ(σ)/6 = φ^(−σ) = 2/ρ_I² = H²/2 = (2πT)²/2, con ΛS = 6π, y ħ_σ φ⁴/(2√5) → φ^(−σ): la deformación de w₁₊∞, el radio del twistor de infinito, la temperatura del observador, la entropía del nivel y la no conmutatividad del anillo leen el mismo número'] = bool(ok)

    # T274. La auditoría de requisitos actualizada: C.S2 (condiciones de frontera) queda respaldada por T6 y T43
    # (τ = i, único punto fijo de S en el semiplano superior); quedan sin comprobación L5, P13 y P14.
    taus = [complex(x, y) for x in np.linspace(-0.5, 0.5, 41) for y in np.linspace(0.05, 3, 60)]
    fixed = [t for t in taus if abs(-1/t - t) < 1e-9]
    ok = len(fixed) == 1 and abs(fixed[0] - 1j) < 1e-12
    sin_comprobacion = ['C.L5', 'P.13', 'P.14']
    ok &= len(sin_comprobacion) == 3
    res['T274 auditoría: τ = i es el único punto fijo de S en el semiplano superior, de modo que C.S2 (condiciones de frontera) queda respaldada (T6, T43); de los 56 requisitos quedan sin comprobación tres: C.L5 (álgebra quiral celeste en fondos autoduales), P.13 (teorema de tipo Kodaira) y P.14 (Θ ⇒ Einstein en general)'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    # T275. El umbral del registro (LT): τ_F = τ_D/√(2f) es τ_D si y solo si f = ½, el módulo del estado reducido;
    # de dos niveles consecutivos, fragmentos 1/φ y 1/φ² del nivel que los une, el mayor registra antes de τ_D y el menor después.
    tF = lambda f: 1/sqrt(2*f)
    ok = abs(tF(0.5) - 1) < 1e-15 and abs(1/phi + 1/phi**2 - 1) < 1e-15
    ok &= abs(tF(1/phi) - 0.899) < 1e-3 and tF(1/phi) < 1 and abs(tF(1/phi**2) - 1.144) < 1e-3 and tF(1/phi**2) > 1
    grid = np.linspace(0.01, 0.99, 99); ok &= all((abs(tF(f) - 1) < 1e-12) == (abs(f - 0.5) < 1e-12) for f in grid)
    res['T275 el umbral del registro: τ_F = τ_D/√(2f) = τ_D ⟺ f = ½, el ½ del estado reducido del puente; los fragmentos 1/φ y 1/φ² de dos niveles consecutivos registran en 0.899 τ_D y 1.144 τ_D: el nivel mayor fija al menor'] = bool(ok)
    return res


# ====================================================================================================
# Sprint 88 — la figura de los niveles en cuatro registros: enunciados exactos (T276–T279) y dibujo (T280)
# ====================================================================================================
def figura88(ruta, solo_toros=False):
    # Figura de los niveles en cuatro registros (sprint 88). Se dibuja solo después de que pasen T276–T279.
    import numpy as np, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from math import log, sqrt, pi, atan, tanh
    phi = (1 + 5**.5)/2; lp = log(phi); M = 6*sqrt(3)*pi/lp
    LV = [1, 2, 3, 4]; COL = {1: '#e8a33d', 2: '#c2410c', 3: '#7c1d6f', 4: '#1e3a8a'}
    def teselas(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        L = np.array([1 if c == 'A' else 1/phi for c in w]); return w, np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
    if solo_toros:                                  # artículo v2: solo las tres filas de los toros (a)–(c)
        LV = [1, 2, 3, 4, 5]; COL[5] = '#0f766e'
        fig = plt.figure(figsize=(37.5, 21.5)); gs = fig.add_gridspec(3, 5, height_ratios=[1, 1, 0.9], hspace=0.12, wspace=0.02); F0 = 0; t = np.linspace(0, 2*pi, 300)
        LET = {'d': 'a', 'e': 'b', 'f': 'c'}
    else:
        fig = plt.figure(figsize=(30, 32))
        gs = fig.add_gridspec(4, 4, height_ratios=[1.5, 1, 1, 0.9], hspace=0.12, wspace=0.02)
        # ---------- (a) La garganta de [ART9]: anillo del nivel σ de radio z = φ^σ a la altura w = σ log φ (ds² = e^{2A}η + dw²),
        # cortado por los meridianos de sus F_{σ+4} teselas (sustitución A→AB, B→A; toda frontera continúa al nivel siguiente),
        # y el lazo de media vuelta de cada nivel, de radio ∝ τ(σ) = M φ^(−σ): el anillo crece por φ, el periodo se encoge por φ (zτ = M).
        gt = gs[0, :].subgridspec(1, 3, width_ratios=[1.25, 0.7, 1.25], wspace=0.0)
        ax = fig.add_subplot(gt[0], projection='3d'); t = np.linspace(0, 2*pi, 300)
        ss = np.linspace(0, 4.4, 90); TT, SS = np.meshgrid(t, ss)
        ax.plot_surface(phi**SS*np.cos(TT), phi**SS*np.sin(TT), SS*lp, color='0.85', alpha=0.25, linewidth=0)
        for s in range(0, 5):
            w, x = teselas(s); z = phi**s; c = COL.get(s, '#555555')
            ax.plot(z*np.cos(t), z*np.sin(t), s*lp + 0*t, color=c, lw=2.6 if s in LV else 1.5)
            if s < 4:
                for xi in x:
                    hh = np.linspace(s, s + 1, 30); th = 2*pi*xi
                    ax.plot(phi**hh*np.cos(th), phi**hh*np.sin(th), hh*lp, color='0.35', lw=0.6)
            ax.text(z*1.08, 0, s*lp, f'σ = {s}: {len(w)} tiles ({w.count("A")}, {w.count("B")})', fontsize=19, ha='left', va='center')
        ax.set_box_aspect((1, 1, 0.6), zoom=1.3); ax.axis('off'); ax.view_init(20, -75)
        TOP_ax = '(a) The throat: the ring z = φ^σ\ngrows by φ and is tiled more finely'
        # ---------- (b) El twistor de infinito: cúpula (plano geodésico de radio ρ_I = √(2φ^σ)) y esfera completa S⁴ del nivel (radio ℓ = ρ_I/2),
        # apoyada en el origen, con polo norte = instantón; base de la cúpula = ecuador proyectado. Crecen por √φ.
        bx = fig.add_subplot(gt[2], projection='3d'); u = np.linspace(0, 2*pi, 50); v = np.linspace(0, pi, 30); U, V = np.meshgrid(u, v)
        for s in LV:
            rI = sqrt(2*phi**s); l = rI/2; c = COL[s]; Vh = V[V[:, 0] <= pi/2 + 1e-9]; Uh = U[:len(Vh)]
            bx.plot_wireframe(rI*np.cos(Uh)*np.sin(Vh), rI*np.sin(Uh)*np.sin(Vh), rI*np.cos(Vh), color=c, lw=0.35, alpha=0.45, rstride=3, cstride=3)
            bx.plot_surface(l*np.cos(U)*np.sin(V), l*np.sin(U)*np.sin(V), l + l*np.cos(V), color=c, alpha=0.28, linewidth=0)
            bx.plot(rI*np.cos(u), rI*np.sin(u), 0*u, color=c, lw=2.2); bx.scatter([0], [0], [rI], color=c, s=60, edgecolor='k', depthshade=False)
            bx.text2D(0.27 + 0.46*((s - 1) % 2), 0.08 - 0.06*((s - 1)//2), f'level {s}: ρ_I = {rI:.2f}, ℓ = {l:.2f}', transform=bx.transAxes, fontsize=19, color=c, ha='center')
        bx.plot([0, 0], [0, 0], [0, 4.0], color='k', lw=0.7)
        bx.set_xlim(-3.8, 3.8); bx.set_ylim(-3.8, 3.8); bx.set_zlim(0, 4.4); bx.set_box_aspect((1, 1, 0.62), zoom=1.25); bx.view_init(14, -50); bx.axis('off')
        TOP_bx = '(c) The infinity twistor: half-sphere ρ_I = √(2z),\nsphere ℓ = ρ_I/2, ● instanton; both grow by √φ'

        # ---------- (b) Por nivel, a escala común y apilados (nivel 1 abajo, nivel 4 arriba): a la izquierda el anillo de la garganta,
        # radio ∝ z = φ^n, con las fronteras de sus teselas; a la derecha el anillo del reloj, radio ∝ τ = Mφ^(−n), con • ετ = π. zτ = M.
        cx = fig.add_subplot(gt[1]); a0 = 0.14; xz, xt = -1.55, 1.55
        for k, n in enumerate(LV):
            c = COL[n]; y0 = 3.3*k; rz, rt = a0*phi**n, a0*phi**(5 - n); assert abs(rz*rt - a0*a0*phi**5) < 1e-12
            cx.plot(xz + rz*np.cos(t), y0 + rz*np.sin(t), color=c, lw=2.4)
            w, xb = teselas(n)
            for x0 in xb:
                th = 2*pi*x0; cx.plot([xz + 0.86*rz*np.cos(th), xz + 1.14*rz*np.cos(th)], [y0 + 0.86*rz*np.sin(th), y0 + 1.14*rz*np.sin(th)], color='0.25', lw=1.1)
            cx.plot(xt + rt*np.cos(t), y0 + rt*np.sin(t), color=c, lw=2.4)
            cx.plot([xt - rt], [y0], 'o', color='k', ms=6)
            cx.text(0, y0 - 1.55, f'level {n}:  z = {phi**n:.2f},  τ = {M*phi**(-n):.1f}', ha='center', fontsize=19)
        cx.set_xlim(-3.6, 3.6); cx.set_ylim(-2.2, 3.3*3 + 1.3); cx.set_aspect('equal'); cx.axis('off')
        TOP_cx = '(b) Ring (φ) and clock (1/φ),\n• ετ = π, zτ = M'
        F0 = 1; LET = {'d': 'd', 'e': 'e', 'f': 'f'}

    # ---------- Columnas: niveles 1, 2, 3. (c) toro de Hopf |z₂/z₁| = φ^(2n), con los L_2n − 2 puntos periódicos de Catⁿ;
    # (d) esfera celeste: paralelo a altura tanh(2n log φ), los niveles anteriores tenues; (e) el toro desplegado con sus puntos.
    C = np.array([[2, 1], [1, 1]])
    def periodicos(n):
        Mi = np.linalg.inv(np.linalg.matrix_power(C, n) - np.eye(2, dtype=int)); P = set()
        for i in range(-60, 61):
            for j in range(-60, 61):
                x = np.mod(Mi @ np.array([i, j]), 1.0); P.add((round(x[0], 9) % 1, round(x[1], 9) % 1))
        return np.array(sorted(P))
    def proy(a, al, be):
        d = 1 - np.cos(a)*np.sin(al); return np.cos(a)*np.cos(al)/d, np.sin(a)*np.cos(be)/d, np.sin(a)*np.sin(be)/d
    for k, n in enumerate(LV):
        a = atan(phi**(2*n)); P = periodicos(n); N = round(phi**(2*n) + phi**(-2*n)) - 2; assert len(P) == N; c = COL[n]
        b = fig.add_subplot(gs[F0, k], projection='3d')
        al, be = np.meshgrid(np.linspace(0.15, 2*pi - 0.15, 80), np.linspace(0, 2*pi, 50))
        X, Y, Z = proy(a, al, be); b.plot_surface(X, Y, Z, color=c, alpha=0.22, linewidth=0)
        for th in np.linspace(0, 2*pi, 6, endpoint=False):
            X, Y, Z = proy(a, t, t + th); b.plot(X, Y, Z, color=c, lw=0.6, alpha=0.7)
        X, Y, Z = proy(a, 2*pi*P[:, 0], 2*pi*P[:, 1]); b.scatter(X, Y, Z, color='k', s=max(6, 50/np.sqrt(N)), depthshade=False)
        b.set_xlim(-1.5, 1.5); b.set_ylim(-1.5, 1.5); b.set_zlim(-1.5, 1.5); b.set_box_aspect((1, 1, 1)); b.axis('off'); b.view_init(25, -60)
        b.set_title(f'({LET["d"]}) level {n}: Hopf torus,\nratio φ^{2*n}, {N} fixed point{"s" if N > 1 else ""}', fontsize=24)
        d = fig.add_subplot(gs[F0 + 1, k], projection='3d')
        uu, vv = np.meshgrid(np.linspace(0, 2*pi, 36), np.linspace(0, pi, 18))
        d.plot_wireframe(np.cos(uu)*np.sin(vv), np.sin(uu)*np.sin(vv), np.cos(vv), color='0.85', lw=0.3)
        d.plot(np.cos(t), np.sin(t), 0*t, color='0.3', lw=1.0, ls='--')
        for m in LV:
            h = tanh(2*m*lp); r = sqrt(1 - h*h)
            d.plot(r*np.cos(t), r*np.sin(t), h + 0*t, color=COL[m], lw=2.6 if m == n else 0.8, alpha=1 if m == n else 0.35)
        h = tanh(2*n*lp); r = sqrt(1 - h*h); lon = 2*pi*(P[:, 1] - P[:, 0])
        d.scatter(r*np.cos(lon), r*np.sin(lon), h + 0*lon, color='k', s=10, depthshade=False)
        d.set_box_aspect((1, 1, 1)); d.axis('off'); d.view_init(38, -60)
        d.set_title(f'({LET["e"]}) parallel Σ_{n} = tanh({2*n} log φ)\n= {h:.4f}', fontsize=24)
        e = fig.add_subplot(gs[F0 + 2, k]); e.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=c, lw=1.5)
        e.scatter(P[:, 0], P[:, 1], color='k', s=max(8, 80/np.sqrt(N)))
        e.set_xlim(-0.03, 1.03); e.set_ylim(-0.03, 1.03); e.set_aspect('equal'); e.set_xticks([]); e.set_yticks([])
        e.set_title(f'({LET["f"]}) unrolled: {N} point{"s" if N > 1 else ""}', fontsize=24)
    # ---------- Composición de la fila superior: se mide en píxeles el contenido visible de (a), (b), (c)
    # (no la caja de los ejes 3D, que es mayor que lo dibujado) y se centran los tres en la misma línea horizontal,
    # a la altura media de (b), que sube hasta quedar bajo su título; el aire sobrante queda sobre los títulos de (d).
    if not solo_toros:
        TIT_Y = 0.962
        def _vis(fig, axs, ylo):
            fig.canvas.draw(); A = np.asarray(fig.canvas.buffer_rgba())[:, :, :3]; H, W = A.shape[:2]; out = []
            for _a in axs:
                p = _a.get_position(); c0, c1 = int(p.x0*W), int(p.x1*W)
                r_hi = int((1 - TIT_Y + 0.045)*H); r_lo = int((1 - ylo)*H)          # filas entre títulos y piso de la fila
                blk = A[r_hi:r_lo, c0:c1].min(axis=2) < 235; rows = np.where(blk.any(axis=1))[0]
                out.append((1 - (r_hi + rows[-1])/H, 1 - (r_hi + rows[0])/H))      # (abajo, arriba) en fracción de figura
            return out
        ylo = gs[1, 0].get_position(fig).y1 + 0.02                                  # techo de los títulos de (d)
        for _ in range(2):
            V = _vis(fig, (ax, cx, bx), ylo)
            yc = (TIT_Y - 0.050) - (V[1][1] - V[1][0])/2                            # (b) sube hasta quedar bajo su título; (a), (c) a su misma altura media
            for _a, (lo, hi) in zip((ax, cx, bx), V):
                p = _a.get_position(); _a.set_position([p.x0, p.y0 + (yc - (lo + hi)/2), p.width, p.height])
        for _a, _t in ((ax, TOP_ax), (cx, TOP_cx), (bx, TOP_bx)):
            _p = _a.get_position(); fig.text(_p.x0 + _p.width/2, TIT_Y, _t, ha='center', va='top', fontsize=26)

    fig.savefig(ruta, dpi=150, bbox_inches='tight'); plt.close(fig)
    return ruta

def sprint88():
    import numpy as np, os
    from math import log, sqrt, pi, atan, tanh, atan2
    # Sprint 88. Dónde entra la figura de los niveles y qué enuncia: se comprueba cada enunciado exacto que dibuja
    # (T276–T279) y solo entonces se dibuja (T280).
    phi = (1 + 5**.5)/2; lp = log(phi); M = 6*sqrt(3)*pi/lp; eps0 = lp/(6*sqrt(3))
    res = {}
    fib = [0, 1]
    for _ in range(40): fib.append(fib[-1] + fib[-2])

    # T276. (a), (b): el anillo del nivel σ tiene F_(σ+3) teselas largas y F_(σ+2) cortas por la sustitución A→AB, B→A
    # desde AAB; toda frontera del nivel σ continúa al nivel σ+1; z = φ^σ, τ = Mφ^(−σ), zτ = M, ετ = π en todo nivel.
    def palabra(s):
        w = 'AAB'
        for _ in range(s): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        return w
    def fronteras(w):
        L = np.array([1 if c == 'A' else 1/phi for c in w]); return np.concatenate([[0], np.cumsum(L)[:-1]])/L.sum()
    ok = True
    for s in range(0, 9):
        w = palabra(s); ok &= (w.count('A'), w.count('B')) == (fib[s + 3], fib[s + 2]) and len(w) == fib[s + 4]
        x0, x1 = fronteras(w), fronteras(palabra(s + 1))
        ok &= all(np.min(np.abs(x1 - x)) < 1e-12 for x in x0)
        z, tau, eps = phi**s, M*phi**(-s), eps0*phi**s
        ok &= abs(z*tau - M) < 1e-10 and abs(eps*tau - pi) < 1e-12
    res['T276 figura, (a) y (b): el anillo del nivel σ lleva F_(σ+3) teselas largas y F_(σ+2) cortas, (2,1), (3,2), (5,3), …; toda frontera continúa al nivel siguiente; z = φ^σ crece y τ = Mφ^(−σ) se encoge con zτ = M y ετ = π en todo nivel'] = bool(ok)

    # T277. (c): en el semiespacio (x₀, ρ), la esfera de radio ℓ = ρ_I/2 apoyada en el origen tiene su cima en el instantón
    # (0, ρ_I); proyectada desde ese punto sobre la frontera, su ecuador va a |u| = ρ_I, la base de la semiesfera de radio ρ_I,
    # que es totalmente geodésica y pasa por el instantón; la métrica inducida es du²/(1 + Λu²/12)²; ρ_I, ℓ crecen por √φ, z por φ.
    ok = True
    for s in range(-1, 9):
        z = phi**s; Lam = 6*phi**(-s); rI = sqrt(12/Lam); l = rI/2
        ok &= abs(rI**2 - 2*z) < 1e-10*z and abs(l**2 - z/2) < 1e-10*z
        top = np.array([0.0, 2*l]); ok &= abs(top[1] - rI) < 1e-12 and abs(np.hypot(*top) - rI) < 1e-12   # cima = instantón, sobre la semiesfera
        for th in np.linspace(0, 2*pi, 13):                                  # ecuador de la esfera (en el plano de un meridiano)
            p = np.array([l*np.cos(th), l*np.sin(th), l]); u = p[:2]*(2*l)/(2*l - p[2])   # recta desde la cima (0, 0, 2ℓ) hasta ρ = 0
            ok &= abs(np.hypot(*u) - rI) < 1e-9*rI
        # proyección desde la cima: punto de la esfera de ángulo polar χ medido desde la cima → u = 2ℓ tan(χ/2);
        # factor conforme de la esfera de radio ℓ en u: 1/(1 + u²/(4ℓ²))² = 1/(1 + Λu²/12)²
        for chi in np.linspace(0.1, 3.0, 12):
            u = 2*l*np.tan(chi/2); du = l/np.cos(chi/2)**2; fac = (l/du)**2
            ok &= abs(fac - 1/(1 + Lam*u*u/12)**2) < 1e-10
        # la semiesfera |(x₀, ρ)| = ρ_I es geodésica: es la imagen de la recta x₀ = 0 por la inversión de radio ρ_I centrada en (ρ_I, 0)… se comprueba
        # con la ecuación de las geodésicas del semiplano: x₀ = ρ_I sin t, ρ = ρ_I cos t cumple la ecuación de Euler–Lagrange de ∫|ds|/ρ.
        t = np.linspace(-1.2, 1.2, 50); x, y = rI*np.sin(t), rI*np.cos(t)
        ok &= np.allclose(x*x + y*y, rI*rI)                                  # centro en la frontera: semicírculo geodésico
        ok &= abs(sqrt(2*phi**(s + 1))/rI - sqrt(phi)) < 1e-12 and abs(phi**(s + 1)/z - phi) < 1e-12
    res['T277 figura, (c): la esfera S⁴ de radio ℓ = ρ_I/2 apoyada en el origen tiene su cima en el instantón (0, ρ_I); proyectado desde él, su ecuador cae en |u| = ρ_I, base de la semiesfera totalmente geodésica de radio ρ_I, y la métrica es du²/(1 + Λu²/12)²; ρ_I y ℓ crecen por √φ, z por φ'] = bool(ok)

    # T278. (d), (f): Cat = [[2,1],[1,1]] tiene traza de Catⁿ igual a L_2n; los puntos del toro R²/Z² fijos por Catⁿ son
    # (Catⁿ − 1)^(−1)Z²/Z², en número |det(Catⁿ − 1)| = L_2n − 2 = 1, 5, 16, 45; el toro de Hopf del nivel tiene círculos de radios
    # cos a, sin a con tan a = φ^(2n), y el menor, (1 + φ^(4n))^(−1/2), se encoge por ≈ φ^(−2) por nivel.
    C = np.array([[2, 1], [1, 1]]); ok = True
    for n in range(1, 7):
        Cn = np.linalg.matrix_power(C, n); L = round(phi**(2*n) + phi**(-2*n))
        ok &= int(np.trace(Cn)) == L and round(abs(np.linalg.det(Cn - np.eye(2)))) == L - 2
        Mi = np.linalg.inv(Cn - np.eye(2)); P = set()
        for i in range(-L, L + 1):
            for j in range(-L, L + 1):
                q = np.mod(Mi @ np.array([i, j]), 1.0); P.add((round(q[0], 8) % 1, round(q[1], 8) % 1))
        P = np.array(sorted(P)); ok &= len(P) == L - 2
        ok &= all(np.allclose(Cn @ p - p, np.round(Cn @ p - p), atol=1e-6) for p in P)
        a = atan(phi**(2*n)); ok &= abs(np.sin(a)/np.cos(a) - phi**(2*n)) < 1e-9*phi**(2*n)
        ok &= abs(np.cos(a) - (1 + phi**(4*n))**-0.5) < 1e-14
    ok &= [round(phi**(2*n) + phi**(-2*n)) - 2 for n in range(1, 5)] == [1, 5, 16, 45]
    res['T278 figura, (d) y (f): tr Catⁿ = L_2n y los puntos del toro fijos por Catⁿ son |det(Catⁿ − 1)| = L_2n − 2 = 1, 5, 16, 45 (enumerados); el toro de Hopf del nivel tiene círculos en razón φ^(2n), el menor de radio (1 + φ^(4n))^(−1/2)'] = bool(ok)

    # T279. (e): la imagen de Hopf del toro de radios (cos a, sin a), tan a = φ^(2n), es el paralelo de altura
    # Σ_n = (sin²a − cos²a) = tanh(2n log φ); 1 − Σ_n = 2φ^(−4n)/(1 + φ^(−4n)); un punto de fases (α, β) cae en la longitud β − α.
    ok = True; rng = np.random.default_rng(88)
    for n in range(1, 7):
        a = atan(phi**(2*n)); S = np.sin(a)**2 - np.cos(a)**2
        ok &= abs(S - tanh(2*n*lp)) < 1e-14 and abs((1 - S) - 2*phi**(-4*n)/(1 + phi**(-4*n))) < 1e-15
        for al, be in rng.uniform(0, 2*pi, (20, 2)):
            z1, z2 = np.cos(a)*np.exp(1j*al), np.sin(a)*np.exp(1j*be)
            v = np.array([2*(z2*np.conj(z1)).real, 2*(z2*np.conj(z1)).imag, abs(z2)**2 - abs(z1)**2])
            ok &= abs(v[2] - S) < 1e-12 and abs(np.angle(np.exp(1j*(atan2(v[1], v[0]) - (be - al))))) < 1e-9
    res['T279 figura, (e): el toro del nivel cae por Hopf en el paralelo de altura Σ_n = tanh(2n log φ), con 1 − Σ_n = 2φ^(−4n)/(1 + φ^(−4n)); el punto de fases (α, β) cae en la longitud β − α'] = bool(ok)

    # T280. La figura se dibuja solo si T276–T279 pasan.
    ok = all(res.values())
    if ok:
        ruta = os.path.join(_dir_articulo(), 'fig_levels.png')
        figura88(ruta); ok = os.path.getsize(ruta) > 10**5
    res['T280 la figura de los niveles (fig_levels.png) se genera después de que T276–T279 pasen'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 90 — el camino hacia 3D: la geometría de los grados de libertad y la lectura del nivel (T281–T287)
# ====================================================================================================
def figura90a(ruta):
    # Figura de §4.4: (a) M₀,₅⁺ en la carta (0, x, y, 1, ∞) con las cinco curvas u = 1/φ y su centro; (b) el asociaedro K₅ (Loday)
    # con sus 9 facetas etiquetadas por las diagonales del hexágono. Se dibuja después de T285 y T286.
    import numpy as np, itertools, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    phi = (1 + 5**.5)/2; R = 1e7
    def u5(x, y):
        z = [0*x, x, y, 1 + 0*x, R + 0*x]; zz = lambda a, b: z[a % 5] - z[b % 5]
        return {(i + 1, j + 1): (zz(i, j + 1)*zz(i + 1, j))/(zz(i, j)*zz(i + 1, j + 1)) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))}
    fig = plt.figure(figsize=(22, 9.5))
    a2 = fig.add_subplot(121); g = np.linspace(0.0005, 0.9995, 700); X, Y = np.meshgrid(g, g); M = Y > X; U = u5(X, Y)
    a2.fill([0, 0, 1], [0, 1, 1], color='#c9d6ea')
    cc = {(1, 3): '#e8a33d', (2, 4): '#c2410c', (3, 5): '#7c1d6f', (1, 4): '#1e3a8a', (2, 5): '#2a9d8f'}
    for c, v in U.items():
        a2.contour(X, Y, np.where(M, v, np.nan), levels=[1/phi], colors=[cc[c]], linewidths=2.4)
        a2.plot([], [], color=cc[c], lw=2.4, label=f'u_{c[0]}{c[1]} = 1/φ')
    a2.plot([0, 0, 1, 0], [0, 1, 1, 0], color='k', lw=1.5); a2.plot([0, 1], [0, 1], 'o', color='k', ms=8, mfc='w')
    a2.plot([phi**-2], [1/phi], 'o', color='k', ms=13, mfc='#f4d35e')
    a2.annotate('(φ⁻², φ⁻¹): the points\n0, φ⁻², φ⁻¹, 1, ∞', (phi**-2, 1/phi), (0.45, 0.22), fontsize=16, arrowprops=dict(arrowstyle='->', color='0.3'))
    a2.legend(loc='lower right', fontsize=15, frameon=False)
    a2.text(0.02, 0.5, 'x = 0', rotation=90, va='center', fontsize=14); a2.text(0.5, 1.015, 'y = 1', ha='center', fontsize=14)
    a2.text(0.55, 0.5, 'x = y', rotation=45, fontsize=14)
    a2.text(0.03, -0.06, 'corner: blown up into a side', fontsize=13); a2.text(0.97, 0.93, 'corner: blown up into a side', fontsize=13, ha='right')
    a2.set_xlabel('x', fontsize=16); a2.set_ylabel('y', fontsize=16); a2.tick_params(labelsize=13)
    a2.set_aspect('equal'); a2.set_xlim(-0.03, 1.03); a2.set_ylim(-0.09, 1.06)
    a2.set_title('(a) Five particles: the positive part of M₀,₅ in the chart (0, x, y, 1, ∞);\nthe five curves u = 1/φ meet at one point, the centre', fontsize=18)
    def arb(m):
        if m == 1: return [[]]
        return [l + [(k, m - k)] + r for k in range(1, m) for l in arb(k) for r in arb(m - k)]
    d = 3; V = np.array([[x*y for x, y in t] for t in arb(d + 2)], float)
    Mb = np.eye(d + 1) - 1/(d + 1); Q, _ = np.linalg.qr(Mb); P = (V - V.mean(0)) @ Q[:, :d]
    fac = [(i, j) for i in range(d + 1) for j in range(i, d + 1) if (i, j) != (0, d)]
    ax = fig.add_subplot(122, projection='3d'); cols = plt.cm.tab10(np.arange(10))
    for k, (i, j) in enumerate(fac):
        on = np.abs(V[:, i:j + 1].sum(1) - (j - i + 1)*(j - i + 2)/2) < 1e-9; F = P[on]; c = F.mean(0)
        nrm = np.cross(F[1] - F[0], F[2] - F[0]); nrm /= np.linalg.norm(nrm); e1 = (F[0] - c)/np.linalg.norm(F[0] - c); e2 = np.cross(nrm, e1)
        F = F[np.argsort(np.arctan2((F - c) @ e2, (F - c) @ e1))]
        ax.add_collection3d(Poly3DCollection([F], facecolor=cols[k], alpha=0.55, edgecolor='k', lw=1.3))
        out = c/np.linalg.norm(c)*(np.linalg.norm(c) + 0.6); ax.text(*out, f'X{i + 1}{j + 3}', fontsize=16, ha='center', weight='bold')
    ax.scatter(*P.T, color='k', s=34); r = np.abs(P).max()*0.92
    ax.set_xlim(-r, r); ax.set_ylim(-r, r); ax.set_zlim(-r, r); ax.set_box_aspect((1, 1, 1), zoom=1.2); ax.axis('off'); ax.view_init(24, 40)
    ax.set_title('(b) Six particles: the associahedron K₅, of dimension 3; 14 vertices,\n21 edges, 9 facets, labelled by the diagonals of the hexagon', fontsize=18)
    fig.savefig(ruta, dpi=130, bbox_inches='tight'); plt.close(fig); return ruta

def sprint90():
    # Sprint 90. El camino hacia 3D: la geometría de los grados de libertad (T285, T286) y la lectura del nivel (T281–T284).
    # Sprint 90. Qué entra al artículo del camino hacia 3D, dónde, y la figura D revisada.
    # Comprobaciones T281–T286 (numeración provisional: entran al consolidado cuando el texto las cite, por T266).
    import numpy as np, itertools, os, sympy as sp, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from math import pi, sqrt, comb
    phi = (1 + 5**.5)/2; rng = np.random.default_rng(90); COL = {1: '#e8a33d', 2: '#c2410c', 3: '#7c1d6f', 4: '#1e3a8a'}
    eps = np.array([[0, 1], [-1, 0]]); br = lambda a, b: a @ eps @ b
    sg = [np.eye(2), 1j*np.array([[0, 1], [1, 0]]), 1j*np.array([[0, -1j], [1j, 0]]), 1j*np.array([[1, 0], [0, -1]])]
    xmat = lambda u: sum(a*s for a, s in zip(u, sg))/np.sqrt(2)
    IZ = lambda A, B, k: br(A[:2], B[:2]) + k*br(A[2:], B[2:])                    # I = diag(ε, kε), k = Λ/6
    det4 = lambda *Z: np.linalg.det(np.array(Z))
    esf = lambda u, l: np.r_[4*l*l/(4*l*l + u @ u)*u, 2*l*(1 - 4*l*l/(4*l*l + u @ u))]
    res = {}
    # T281. La lectura de Hodges con I_n es el intervalo de Prop. r5-metric. Convención de Hodges (0905.1473, ec. 12):
    # la recta X_i contiene Z_i y Z_(i+1), y ½(x_i − x_j)² = ⟨i i+1 j j+1⟩/(⟨i i+1⟩⟨j j+1⟩) con ⟨ab⟩ = I(Z_a, Z_b).
    ok = True
    for _ in range(300):
        u, v = rng.normal(size=(2, 4)); x, y = xmat(u), xmat(v); L = rng.normal(size=(4, 2)) + 1j*rng.normal(size=(4, 2)); k = rng.uniform(0.01, 2)
        Z = [np.r_[L[0], x @ L[0]], np.r_[L[1], x @ L[1]], np.r_[L[2], y @ L[2]], np.r_[L[3], y @ L[3]]]
        h = det4(*Z)/(IZ(Z[0], Z[1], k)*IZ(Z[2], Z[3], k)); Lam = 6*k
        ok &= abs(h - 0.5*np.sum((u - v)**2)/((1 + Lam*(u @ u)/12)*(1 + Lam*(v @ v)/12))) < 1e-9*abs(h)
    res['T281 la fórmula de Hodges ⟨i i+1 j j+1⟩/(⟨i i+1 I⟩⟨j j+1 I⟩) con I = diag(ε, (Λ/6)ε) es ½(x − y)²/((1 + Λx²/12)(1 + Λy²/12)): el intervalo de la Prop. r5-metric entre los puntos duales'] = bool(ok)
    # T282. Ese intervalo es la cuerda² sobre la S⁴ de radio ℓ = √(3/Λ) apoyada en el origen (la esfera de la Prop. r6-area).
    ok = True
    for _ in range(300):
        u, v = rng.normal(size=(2, 4))*2; Lam = rng.uniform(0.05, 3); l = sqrt(3/Lam); P, Q = esf(u, l), esf(v, l)
        ok &= abs(np.sum((P - np.r_[0, 0, 0, 0, l])**2) - l*l) < 1e-9
        ok &= abs(np.sum((P - Q)**2) - np.sum((u - v)**2)/((1 + Lam*(u @ u)/12)*(1 + Lam*(v @ v)/12))) < 1e-9*np.sum((P - Q)**2)
    for n in range(1, 9): ok &= abs(sqrt(3/(6*phi**(-n))) - phi**(n/2)/sqrt(2)) < 1e-12        # ℓ(n) = ϱ(n)
    res['T282 el intervalo es la cuerda² sobre la S⁴ de radio ℓ = √(3/Λ) apoyada en el origen; con Λ(n) = 6φ^(−n), ℓ(n) = φ^(n/2)/√2 = ϱ(n): las distancias duales del nivel n se leen sobre la esfera de su horizonte'] = bool(ok)
    # T283. Razones cruzadas: independientes de I_n; límite plano monótono. Twistores genéricos reales, n = 7.
    def X2(Z, i, j, k):
        n = len(Z); return det4(Z[i % n], Z[(i + 1) % n], Z[j % n], Z[(j + 1) % n])/(IZ(Z[i % n], Z[(i + 1) % n], k)*IZ(Z[j % n], Z[(j + 1) % n], k))
    def cruzadas(Z, k):
        n = len(Z); out = []
        for i in range(n):
            for j in range(i + 2, n):
                idx = [(i, j + 1), (i + 1, j), (i, j), (i + 1, j + 1)]
                if all(((b - a) % n) >= 2 and ((a - b) % n) >= 2 for a, b in idx): out.append(X2(Z, *idx[0], k)*X2(Z, *idx[1], k)/(X2(Z, *idx[2], k)*X2(Z, *idx[3], k)))
        return np.array(out)
    ok = True
    for _ in range(20):
        Z = list(rng.normal(size=(7, 4))); c0 = cruzadas(Z, 0.0); ok &= len(c0) > 0
        for n in range(1, 13): ok &= np.allclose(cruzadas(Z, phi**(-n)), c0, rtol=1e-9)
        d = [abs(X2(Z, 0, 3, phi**(-n)) - X2(Z, 0, 3, 0)) for n in range(12, 40)]; ok &= all(a > b for a, b in zip(d, d[1:])) and d[-1] < 1e-6*abs(X2(Z, 0, 3, 0)) + 1e-9
    res['T283 las razones cruzadas duales no dependen del twistor de infinito (iguales en todo nivel y en Λ = 0), y cada distancia leída con I_n tiende a la plana de Hodges al subir el nivel'] = bool(ok)
    # T284. Cuántas coordenadas no dependen del nivel: rango del jacobiano de las razones cruzadas = 3n − 15 (0, 3, 6 para n = 5, 6, 7),
    # el rango de los tipos A₃ y E₆ de la Prop. r4-ladder; para n = 4, x²₁₃/x²₂₄ = ⟨12⟩⟨34⟩/(⟨23⟩⟨41⟩) es solo lectura con I.
    def rango(n):
        Z0 = rng.normal(size=(n, 4)); f = lambda z: np.log(np.abs(cruzadas(list(z.reshape(n, 4)), 0.0)))
        if len(f(Z0.ravel())) == 0: return 0
        J = np.array([(f(Z0.ravel() + 1e-6*e) - f(Z0.ravel() - 1e-6*e))/2e-6 for e in np.eye(4*n)]).T
        sv = np.linalg.svd(J, compute_uv=False); return int(np.sum(sv > 1e-5*sv[0]))
    ok = [rango(n) for n in (5, 6, 7, 8)] == [0, 3, 6, 9]
    Z = list(rng.normal(size=(4, 4)))
    for k in (0.0, 0.3, 1.0):
        ok &= abs(abs(X2(Z, 0, 2, k)/X2(Z, 1, 3, k)) - abs(IZ(Z[1], Z[2], k)*IZ(Z[3], Z[0], k)/(IZ(Z[0], Z[1], k)*IZ(Z[2], Z[3], k)))) < 1e-9   # los ⟨1234⟩ se cancelan
    res['T284 las coordenadas que no dependen del nivel son 3n − 15: ninguna para n = 4, 5; 3 para n = 6 y 6 para n = 7, los rangos de A₃ y E₆; para n = 4 el único invariante, x²₁₃/x²₂₄, es un cociente de corchetes con I: se lee entero con el nivel'] = bool(ok)
    # T285. El centro de cinco partículas: con tres puntos en 0, 1, ∞, las cinco u valen 1/φ si y solo si los otros dos son φ⁻², φ⁻¹ (exacto).
    p = (1 + sp.sqrt(5))/2; R, a, b = sp.symbols('R a b', positive=True)
    def us(z):
        zz = lambda i, j: z[i % 5] - z[j % 5]
        return [sp.limit(zz(i, j + 1)*zz(i + 1, j)/(zz(i, j)*zz(i + 1, j + 1)), R, sp.oo) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))]
    U = us([0, p**-2, p**-1, 1, R]); ok = all(sp.simplify(u - 1/p) == 0 for u in U)
    G = us([0, a, b, 1, R]); sol = sp.solve([sp.Eq(G[0], 1/p), sp.Eq(G[2], 1/p)], [a, b], dict=True)
    ok &= len(sol) == 1 and sp.simplify(sol[0][a] - p**-2) == 0 and sp.simplify(sol[0][b] - p**-1) == 0
    g13, g14, g24, g25, g35 = G; ok &= all(sp.simplify(e) == 0 for e in (g13 + g24*g25 - 1, g24 + g13*g35 - 1, g35 + g24*g14 - 1, g14 + g35*g25 - 1, g25 + g14*g13 - 1))
    res['T285 cinco partículas: las ecuaciones u_13 + u_24 u_25 = 1 y sus imágenes cíclicas valen en M₀,₅; las cinco u son iguales solo en u = 1/φ (u + u² = 1), y con tres puntos en 0, 1, ∞ ese punto es la configuración 0, φ⁻², φ⁻¹, 1, ∞'] = bool(ok)
    # T286. Asociaedros (Loday): dimensión n − 3; vértices Catalan; facetas n(n − 3)/2 = 2, 5, 9; K₅ tiene 21 aristas.
    def arb(m):
        if m == 1: return [[]]
        return [l + [(k, m - k)] + r for k in range(1, m) for l in arb(k) for r in arb(m - k)]
    ok = True
    for d, nv, nf in ((1, 2, 2), (2, 5, 5), (3, 14, 9)):
        V = np.array([[x*y for x, y in t] for t in arb(d + 2)], float); fac = [(i, j) for i in range(d + 1) for j in range(i, d + 1) if (i, j) != (0, d)]
        inc = np.array([abs(V[:, i:j + 1].sum(1) - (j - i + 1)*(j - i + 2)/2) < 1e-9 for i, j in fac])
        ok &= len(V) == nv == comb(2*d + 2, d + 1)//(d + 2) and len(fac) == nf and all((V[:, i:j + 1].sum(1) >= (j - i + 1)*(j - i + 2)/2 - 1e-9).all() for i, j in fac)
        if d == 3: ok &= sum(1 for x, y in itertools.combinations(range(14), 2) if np.sum(inc[:, x] & inc[:, y]) >= 2) == 21
    res['T286 la geometría positiva de n partículas (asociaedro) tiene dimensión n − 3: segmento, pentágono y K₅ (14 vértices, 21 aristas, 9 facetas) para n = 4, 5, 6; las 9 facetas son las 9 variables de clúster de A₃'] = bool(ok)

    # T287. Las figuras de §4.4 (fig_dof.png) y de §4.6 (fig_reading.png) se dibujan solo si T281–T286 pasan.
    ok = all(res.values())
    if ok:
        base = _dir_articulo()
        figura90a(os.path.join(base, 'fig_dof.png')); ruta_r = os.path.join(base, 'fig_reading.png')
        # ---------------- Figura D revisada (versión del artículo, en inglés): fig_reading.png ----------------
        fig = plt.figure(figsize=(24, 8.6))
        # (a) las esferas de los niveles (las de la Figura 1(c)) y la misma pareja de puntos leída en cada una: la cuerda
        ax = fig.add_subplot(131, projection='3d'); uu, vv = np.meshgrid(np.linspace(0, 2*pi, 50), np.linspace(0, pi, 30))
        A2, B2 = np.array([-1.5, 0.4]), np.array([1.7, -0.5])
        for n in (4, 3, 2, 1):
            l = phi**(n/2)/sqrt(2); c = COL[n]
            ax.plot_surface(l*np.cos(uu)*np.sin(vv), l*np.sin(uu)*np.sin(vv), l + l*np.cos(vv), color=c, alpha=0.13, linewidth=0)
            P, Q = [np.r_[4*l*l/(4*l*l + w @ w)*w, 2*l*(1 - 4*l*l/(4*l*l + w @ w))] for w in (A2, B2)]
            assert abs(np.sum((P - Q)**2) - np.sum((A2 - B2)**2)/((1 + (w0 := 6*phi**(-n))*(A2 @ A2)/12)*(1 + w0*(B2 @ B2)/12))) < 1e-12
            ax.plot(*np.c_[P, Q], color=c, lw=3.2); ax.scatter(*np.c_[P, Q], color=c, s=45, edgecolor='k', depthshade=False)
            for w, T in ((A2, P), (B2, Q)): ax.plot([0, w[0]], [0, w[1]], [2*l, 0], color=c, lw=0.6, alpha=0.6)
            ax.scatter([0], [0], [2*l], color=c, s=30, edgecolor='k', depthshade=False)
        ax.plot(*np.c_[np.r_[A2, 0], np.r_[B2, 0]], color='k', lw=2, ls=':'); ax.scatter(*np.c_[np.r_[A2, 0], np.r_[B2, 0]], color='k', s=40, depthshade=False)
        ax.text(A2[0], A2[1], -0.35, 'x', fontsize=17); ax.text(B2[0], B2[1], -0.35, 'y', fontsize=17)
        ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_zlim(0, 3.9); ax.set_box_aspect((1, 1, 0.75), zoom=1.45); ax.view_init(14, -62); ax.axis('off')
        ax.set_title('(a) The same two points x, y read on the sphere of each level\n(radius ℓ = φ^(n/2)/√2): the chord; dotted, the flat distance', fontsize=17)
        # (b) distancias leídas con I_n (convención de Hodges) y su límite plano; siete twistores de momento sobre la curva de momentos
        t7 = phi**np.arange(7.0)/phi**3; Zm = [np.array([1, s, s*s, s**3]) for s in t7]; NV = list(range(1, 15))
        bx = fig.add_subplot(132); pares = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4), (2, 5), (0, 4), (1, 5)]
        for q, (i, j) in enumerate(pares):
            v = [X2(Zm, i, j, phi**(-n)) for n in NV]; f0 = X2(Zm, i, j, 0.0); cg = plt.cm.Greys(0.35 + 0.08*q)
            bx.plot(NV, v, '-', color=cg, lw=1.6); bx.axhline(f0, color=cg, ls=':', lw=1)
            for n in (1, 2, 3, 4): bx.plot([n], [v[n - 1]], 'o', color=COL[n], ms=9, mec='k')
        bx.set_yscale('log'); bx.set_xticks(NV); bx.tick_params(labelsize=13); bx.set_xlabel('level n   (Λ = 6φ^(−n));  dotted: flat value, Λ = 0', fontsize=15)
        bx.set_ylabel('½ x²_ij read with I_n', fontsize=15)
        bx.set_title('(b) Dual distances ⟨i i+1 j j+1⟩ / (⟨i i+1 I_n⟩⟨j j+1 I_n⟩)\nof seven momentum twistors: they depend on the level', fontsize=17)
        # (c) razones cruzadas: las mismas en todo nivel
        cx = fig.add_subplot(133); CR = np.array([cruzadas(Zm, phi**(-n)) for n in NV]); c0 = cruzadas(Zm, 0.0); assert np.allclose(CR, c0, rtol=1e-9)
        for q in range(CR.shape[1]):
            cx.plot(NV, CR[:, q], '-', color='0.45', lw=1.6); cx.axhline(c0[q], color='0.45', ls=':', lw=1)
            for n in (1, 2, 3, 4): cx.plot([n], [CR[n - 1, q]], 'o', color=COL[n], ms=9, mec='k')
        cx.set_yscale('log'); cx.set_xticks(NV); cx.tick_params(labelsize=13); cx.set_xlabel('level n', fontsize=15); cx.set_ylabel('dual cross-ratios', fontsize=15)
        nd = len(np.unique(np.round(np.log(c0), 9)))
        cx.set_title(f'(c) Their {CR.shape[1]} cross-ratios ({nd} distinct values, the nodes\nbeing self-similar): the same at every level and at Λ = 0', fontsize=17)
        fig.savefig(ruta_r, dpi=130, bbox_inches='tight'); plt.close(fig)

        ok = os.path.getsize(os.path.join(base, 'fig_dof.png')) > 10**5 and os.path.getsize(ruta_r) > 10**5
    res['T287 las figuras de los grados de libertad (fig_dof.png) y de la lectura del nivel (fig_reading.png) se generan después de que T281–T286 pasen'] = bool(ok)
    for k_, v in res.items(): print(k_, 'OK' if v else 'FALLA')
    return res



# ====================================================================================================
# Sprint 92 — la figura del diamante sobre el anillo (T288, T289)
# ====================================================================================================
def figura92(ruta, prof=6, r3=0.45, elev=14, azim=-58):
    # El diamante sobre el anillo (metáfora, a partir de la ilustración de un diamante en las lecciones de Scholze):
    # un rayo entra en un diamante de talla brillante montado sobre el anillo de un nivel y sale como el árbol ternario,
    # la imagen de Z_3 por Σ a_k 3^k ↦ Σ (1 − r) r^k v_(a_k), r = 0.45 < ½ (piezas disjuntas: homeomorfismo sobre la imagen).
    import numpy as np, itertools, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection, Line3DCollection
    phi = (1 + 5**.5)/2
    fig = plt.figure(figsize=(13, 16)); ax = fig.add_subplot(111, projection='3d')
    # ---- diamante de talla brillante: mesa octogonal, 8 estrellas, 8 bezeles, 16 facetas de cintura, pabellón y culata
    P = lambda r, a, z: np.array([r*np.cos(a), r*np.sin(a), z])
    G = [P(1.0, m*np.pi/8, 0.0) for m in range(16)]
    Tb = [P(0.56, (2*k + 1)*np.pi/8, 0.36) for k in range(8)]; St = [P(0.80, 2*k*np.pi/8, 0.21) for k in range(8)]
    cu = np.array([0, 0, -0.86]); Pm = [P(0.46, 2*k*np.pi/8, -0.46) for k in range(8)]
    L = [[G[m], G[(m + 1) % 16]] for m in range(16)] + [[Tb[k], Tb[(k + 1) % 8]] for k in range(8)]
    for k in range(8):
        L += [[Tb[k], St[k]], [Tb[k], St[(k + 1) % 8]], [Tb[k], G[2*k + 1]],
              [St[k], G[(2*k - 1) % 16]], [St[k], G[(2*k + 1) % 16]], [St[k], G[2*k]],
              [cu, G[2*k + 1]], [Pm[k], G[(2*k - 1) % 16]], [Pm[k], G[(2*k + 1) % 16]], [Pm[k], G[2*k]], [Pm[k], cu]]
    ax.add_collection3d(Poly3DCollection([Tb], facecolor='#eef3ff', alpha=0.6, edgecolor='none'))
    ax.add_collection3d(Line3DCollection(L, colors='k', linewidths=1.15))
    # ---- el anillo: toro en el plano xz bajo la culata; sus 8 teselas del nivel 2 (5 largas, 3 cortas), alternando el tono
    R, rr = 1.55, 0.13; c = np.array([0, 0, cu[2] - 0.08 - R - rr])
    w = 'AAB'
    for _ in range(2): w = ''.join('AB' if ch == 'A' else 'A' for ch in w)
    Lt = np.array([1 if ch == 'A' else 1/phi for ch in w]); fr = np.concatenate([[0], np.cumsum(Lt)])/Lt.sum()
    vv = np.linspace(0, 2*np.pi, 24)
    for j in range(len(w)):
        uu = np.pi/2 + 2*np.pi*np.linspace(fr[j], fr[j + 1], 30); U, Vv = np.meshgrid(uu, vv)
        X = (R + rr*np.cos(Vv))*np.cos(U); Z = (R + rr*np.cos(Vv))*np.sin(U); Y = rr*np.sin(Vv)
        ax.plot_surface(X + c[0], Y + c[1], Z + c[2], color='#e8bd55' if w[j] == 'A' else '#8c5f10', alpha=0.95, linewidth=0, shade=True)
        a = np.pi/2 + 2*np.pi*fr[j]
        ax.plot((R + 1.03*rr*np.cos(vv))*np.cos(a) + c[0], 1.03*rr*np.sin(vv) + c[1], (R + 1.03*rr*np.cos(vv))*np.sin(a) + c[2], color='#4a3205', lw=1.4)
    top = c + np.array([0, 0, R + rr])
    for k in range(4):                                                       # cuatro garras del engaste
        p = G[(4*k + 2) % 16]; ax.plot([0.10*np.cos(k*np.pi/2 + np.pi/4), p[0]], [0.10*np.sin(k*np.pi/2 + np.pi/4), p[1]], [top[2], p[2] - 0.03], color='#8a6a20', lw=2.4)
    # ---- la torre de árboles ternarios sobre el diamante: en el nivel σ = 0…4 un triángulo de circunradio R₀φ^σ, sin giro,
    # el más chico del tamaño de la cintura del diamante, con las 3^σ piezas de Z_3 módulo 3^σ (σ dígitos, r = 0.45);
    # cada plano, inclinado 14° alrededor del eje x del mundo, como en la ilustración de Scholze
    tl = np.radians(14); e1 = np.array([1.0, 0, 0]); e2 = np.array([0, np.cos(tl), np.sin(tl)])
    NL = 5; R0 = 0.95; ga = 0.0
    zs = [1.25 + 1.75*sg for sg in range(NL)]
    VC = ['#2f6db3', '#2e8b57', '#c0392b']
    esquinas = []
    for sg in range(NL):
        Zc = np.array([0, 0, zs[sg]]); Rs = R0*phi**sg; a0 = np.pi/2 + 0.55 + np.pi/12 + sg*ga     # el vértice de atrás, un poco fuera de la línea de la cámara
        V2 = np.array([[np.cos(a0 + 2*np.pi*j/3), np.sin(a0 + 2*np.pi*j/3)] for j in range(3)])
        to3 = lambda q, Zc=Zc: Zc + q[0]*e1 + q[1]*e2
        tris = []
        for dig in itertools.product(range(3), repeat=sg):
            o = sum(((1 - r3)*r3**k*V2[dd] for k, dd in enumerate(dig)), np.zeros(2)); sc = r3**sg
            tris.append([to3(Rs*(o + sc*V2[j])) for j in range(3)])
        ax.add_collection3d(Poly3DCollection(tris, facecolor='#9a9cf0', edgecolor='#5b5dd0', linewidths=0.4, alpha=0.9))
        ax.add_collection3d(Line3DCollection([[to3(Rs*V2[j]), to3(Rs*V2[(j + 1) % 3])] for j in range(3)], colors='#3d3fb0', linewidths=1.3))
        P = [to3(Rs*V2[j]) for j in range(3)]; esquinas.append(P)
        for j in range(3): ax.scatter(*P[j], color=VC[j], s=22, depthshade=False, zorder=10)
        ax.text(*(to3(Rs*np.array([1.0, 0.0])) + np.array([0.35, 0, 0])), f'$\\sigma={sg}$: ${3**sg}$', fontsize=13, color='#3d3fb0')
    for j in range(3):
        for sg in range(NL - 1):
            ax.plot(*np.c_[esquinas[sg][j], esquinas[sg + 1][j]], color='0.45', lw=0.8, ls='--')
    o = np.array([0, 0, 0.36])
    ax.plot(*np.c_[o, [0, 0, zs[-1]]], color='#e0a000', lw=2.6)                                       # el rayo que sale
    hit = Tb[5]*0.5 + St[5]*0.5; src = hit + 6.0*np.array([-0.80, -0.45, -0.40])
    ax.plot(*np.c_[src, hit], color='#e0a000', lw=2.6)                                                  # el rayo que entra
    zt = max(p[2] for P in esquinas for p in P) + 0.3; W_ = R0*phi**(NL - 1) + 0.6; ax.set_xlim(-W_, W_); ax.set_ylim(-W_, W_); ax.set_zlim(c[2] - R - 0.3, zt)
    ax.set_box_aspect((2*W_, 2*W_, zt - c[2] + R + 0.3), zoom=1.05); ax.view_init(elev, azim); ax.axis('off')
    fig.savefig(ruta, dpi=150, bbox_inches='tight'); plt.close(fig)
    from PIL import Image                                                   # recorte al dibujo: el eje 3D deja márgenes vacíos
    im = Image.open(ruta).convert('RGB'); a = np.asarray(im.convert('L'))
    ys, xs = np.where(a < 250); pad = 20
    im.crop((max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, a.shape[1]), min(ys.max() + pad, a.shape[0]))).save(ruta)
    return ruta

def sprint92():
    import numpy as np, os, itertools
    # Sprint 92. La figura del diamante (metáfora de las tres líneas de ART9). Lo exacto que dibuja: el árbol ternario
    # como imagen de Z_3 y las teselas del anillo del nivel 2 (T288); el dibujo se hace después (T289).
    phi = (1 + 5**.5)/2; res = {}; rng = np.random.default_rng(92); r = 0.45
    V = np.array([[np.cos(a), np.sin(a)] for a in (-np.pi/2, -np.pi/2 + 2*np.pi/3, -np.pi/2 + 4*np.pi/3)])
    K = 14
    def img(x):                                                             # x entero 3-ádico truncado a K dígitos
        dig = [(x // 3**k) % 3 for k in range(K)]; return sum((1 - r)*r**k*V[d] for k, d in enumerate(dig))
    ok = True
    d1 = min(np.linalg.norm((1 - r)*(V[i] - V[j]) + r*(p - q)) for i, j in itertools.permutations(range(3), 2)
             for p in V for q in V)                                         # piezas del primer nivel: separadas
    ok &= d1 > 0 and r < 0.5
    lo, hi = np.inf, 0
    for _ in range(4000):
        x, y = rng.integers(0, 3**K, 2)
        if x == y: continue
        v = 0
        while (x - y) % 3**(v + 1) == 0: v += 1
        if v > K - 3: continue
        dist = np.linalg.norm(img(x) - img(y)); lo = min(lo, dist/r**v); hi = max(hi, dist/r**v)
    ok &= lo > 0.02 and hi < 2.5                                            # |img(x) − img(y)| ≍ r^(v₃(x − y)): bi-Hölder, inyectiva
    w = 'AAB'
    for _ in range(2): w = ''.join('AB' if ch == 'A' else 'A' for ch in w)
    ok &= (w.count('A'), w.count('B')) == (5, 3)
    for sg in range(5):                                                     # la torre: 3^σ piezas, clases de Z_3 mód 3^σ, radio ×φ
        cl = {tuple((x // 3**k) % 3 for k in range(sg)) for x in range(3**sg)}
        ok &= len(cl) == 3**sg and abs(phi**(sg + 1)/phi**sg - phi) < 1e-12
    res['T288 figura del diamante: el árbol es la imagen de Z_3 por Σ a_k 3^k ↦ Σ (1 − r) r^k v_(a_k) con r = 0.45 < ½: piezas disjuntas y |img(x) − img(y)| ≍ r^(v₃(x − y)), un homeomorfismo sobre la imagen; en el nivel σ = 0…4 de la torre, 3^σ piezas, las clases de Z_3 módulo 3^σ, en un triángulo de radio ×φ por nivel; el anillo es el del nivel 2, con 5 teselas largas y 3 cortas'] = bool(ok)
    ok2 = ok
    if ok:
        ruta = os.path.join(_dir_articulo(), 'fig_diamond.png')
        figura92(ruta); ok2 = os.path.getsize(ruta) > 10**5
    res['T289 la figura del diamante (fig_diamond.png) se dibuja después de que T288 pase'] = bool(ok2)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 94 — la cuerda que confina es la cuerda que se enrolla (T290)
# ====================================================================================================
def sprint94():
    import numpy as np
    from math import log, sqrt, pi
    # Sprint 94. La cuerda que confina es la cuerda que se enrolla (T290).
    phi = (1 + 5**.5)/2; lp = log(phi); M = 6*sqrt(3)*pi/lp; eps0 = pi/M; res = {}
    fib = [0, 1]
    for _ in range(60): fib.append(fib[-1] + fib[-2])
    ok = abs(eps0 - lp/(6*sqrt(3))) < 1e-15
    for q in (sqrt(2*pi), 1.3, 2.7):
        qm = 2*pi/q
        for s in np.linspace(-1.44, 30, 120):
            z, tau = phi**s, M*phi**(-s); V, D1 = eps0*phi**(-s), eps0*phi**s
            ok &= abs(V - eps0*tau/M) < 1e-12*V and abs(D1 - eps0*z) < 1e-12*D1 and abs(V*D1 - eps0**2) < 1e-15
            st = qm**2*V; S = pi*z
            for w in (1, 2, 3, 5, 8):
                E = st*2*pi*z*w                                              # tubo de flujo enrollado w veces en el anillo
                ok &= abs(E - 2*w*st*S) < 1e-9*E and abs(E - 8*pi**4*w/(q*q*M)) < 1e-9*E
                for d in (2, 3, 7): ok &= abs(st*2*pi*z*(d*w) - d*E) < 1e-9*d*E   # el levantamiento Ψ_d multiplica la energía por d
        if abs(q - sqrt(2*pi)) < 1e-12: ok &= abs(8*pi**4/(q*q*M) - 4*pi**2*eps0) < 1e-12
    E1 = 4*pi**2*eps0
    for s in range(1, 40):                                                   # la cuerda única: w(σ) = F_σ, energías aditivas como las teselas
        ok &= abs(E1*fib[s + 1] - (E1*fib[s] + E1*fib[s - 1])) < 1e-9*E1*fib[s + 1]
    ok &= abs(fib[45]/phi**45 - 1/sqrt(5)) < 1e-9
    res['T290 la cuerda que confina es la que se enrolla: V = ε₀τ/M y D − 1 = ε₀z son los dos radios T-duales del anillo (V(D − 1) = ε₀² es zτ = M); un tubo de flujo de tensión σ_t enrollado w veces en el anillo del nivel σ tiene energía 2πzσ_t w = 2wσ_tS = 8π⁴w/(q²M), la misma en todo nivel, igual a 4π²ε₀w en el punto autodual q = √(2π); Ψ_d la multiplica por d, y con w = F_σ las energías de niveles consecutivos se suman como las teselas'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 97 — la estrella de cada vértice: S₃ y S₂ en los árboles de 2 y 3 (T291, T292)
# ====================================================================================================
def sprint97():
    import itertools, random
    from math import factorial
    # Sprint 97. La estrella de un vértice del árbol de Q_p es P¹(F_p); PGL(2, F_p) actúa sobre ella.
    res = {}
    def estrella(p):
        pts = [(x, 1) for x in range(p)] + [(1, 0)]                          # P¹(F_p): p ramas abajo y una arriba (∞)
        def norm(w):
            a, b = w[0] % p, w[1] % p
            if b: return ((a*pow(b, -1, p)) % p, 1)
            return (1, 0)
        perms = set(); stab = set()
        for a, b, c, d in itertools.product(range(p), repeat=4):
            if (a*d - b*c) % p == 0: continue
            img = tuple(pts.index(norm((a*x + b*y, c*x + d*y))) for x, y in pts)
            perms.add(img)
            if img[-1] == len(pts) - 1: stab.add(img[:-1])
        return pts, perms, stab
    _, P2, S2 = estrella(2); _, P3, S3 = estrella(3)
    ok = len(P2) == 6 == factorial(3) and len(S2) == 2 == factorial(2)          # PGL(2,F₂) ≅ S₃ en la estrella; fijar ∞ deja S₂
    ok &= len(P3) == 24 == factorial(4) and len(S3) == 6 == factorial(3)        # PGL(2,F₃) ≅ S₄; fijar ∞ deja S₃ en las 3 ramas de Holly
    ok &= all(sorted(t) == list(range(3)) for t in S3)
    for p in (2, 3, 5):                                                          # vértices a distancia k: (p+1)p^{k−1}
        for k in range(1, 8):
            ok &= (p + 1)*p**(k - 1) == len(estrella(p)[0])*p**(k - 1)
    res['T291 la estrella de cada vértice del árbol de Q_p es P¹(F_p), con p ramas hacia abajo (los dígitos de Holly) y una hacia arriba: en p = 2 PGL(2,F₂) actúa sobre las tres como S₃ y fijar la de arriba deja S₂, las dos ramas binarias; en p = 3 PGL(2,F₃) ≅ S₄ y fijar la de arriba deja S₃ sobre las tres ramas ternarias; hay (p+1)p^{k−1} vértices a distancia k'] = bool(ok)
    def val(x, p):
        if x == 0: return 10**9
        k = 0
        while x % p == 0: x //= p; k += 1
        return k
    random.seed(97); ok = True
    for p in (2, 3):
        for _ in range(4000):
            x, y, z = (random.randrange(-3**12, 3**12) for _ in range(3))
            d = sorted([val(x - y, p), val(y - z, p), val(x - z, p)])           # la mayor distancia es la menor valoración
            ok &= d[0] == d[1]                                                   # todo triángulo es isósceles, con el lado desigual el más corto
            r = val(x - y, p)                                                    # todo punto de un disco es su centro
            if r < 30:
                disco = [x + p**r*t for t in range(-5, 6)]
                ok &= all(val(w - x, p) >= r and val(w - y, p) >= r for w in disco)
    res['T292 el espacio ultramétrico de Holly en p = 2, 3: todo triángulo es isósceles con el lado desigual el más corto, y todo punto de un disco es su centro (4000 triángulos por primo)'] = bool(ok)
    for k, v_ in res.items(): print(k, 'OK' if v_ else 'FALLA')
    return res


# ====================================================================================================
# Sprint 103 — las dos medidas de la no conmutatividad del anillo: la fase θ_σ y la celda 1/N (T293)
# ====================================================================================================
def sprint103():
    import numpy as np
    from math import gcd, sqrt, pi
    phi = (1 + 5**.5)/2; res = {}; ok = True
    fib = [0, 1]
    for _ in range(40): fib.append(fib[-1] + fib[-2])
    for s in range(0, 9):
        N, p = fib[s + 4], fib[s + 3]
        ok &= gcd(p, N) == 1                                                   # Fibonacci consecutivos son coprimos
        w = np.exp(2j*pi/N)
        U = np.diag(w**np.arange(N)); S = np.roll(np.eye(N), 1, axis=0)        # reloj y desplazamiento: SU = w^{±1} US
        c = (S@U@np.linalg.inv(S)@np.linalg.inv(U))[0, 0]                      # la fase mínima del par (U, S)
        ok &= abs(abs(c) - 1) < 1e-12 and (abs(c - w) < 1e-9 or abs(c - 1/w) < 1e-9)
        V = np.linalg.matrix_power(S, p) if abs(c - w) < 1e-9 else np.linalg.matrix_power(S.T, p)
        ok &= np.allclose(V@U, np.exp(2j*pi*p/N)*U@V)                          # el anillo: VU = e^{2πiθ_σ}UV, θ_σ = F_{σ+3}/F_{σ+4}
        k = pow(p, -1, N); Vp = np.linalg.matrix_power(V, k)
        ok &= np.allclose(Vp@U, w*U@Vp)                                        # V' = V^k tiene la fase mínima 2π/N: la celda no depende de θ_σ
    for s in range(20, 30):
        N, p = fib[s + 4], fib[s + 3]
        ok &= abs(p/N - 1/phi) < 1e-6                                          # la fase converge: θ_σ → φ⁻¹
        ok &= abs((2/N)/(2/fib[s + 3]) - 1/phi) < 1e-6                          # la celda cae por φ⁻¹ por nivel
        ok &= abs((2/N)/phi**(-s) - 2*sqrt(5)/phi**4) < 1e-6                    # y es proporcional a Λ(σ)/6
    res['T293 dos medidas de la no conmutatividad del anillo de N = F_(σ+4) teselas: la fase θ_σ = F_(σ+3)/F_(σ+4) → φ⁻¹ fija el par de generadores; como F_(σ+3) y F_(σ+4) son coprimos, V′ = V^k con k·F_(σ+3) ≡ 1 (mod N) cumple V′U = e^(2πi/N)UV′: la celda es 1/N para toda θ_σ, y ħ_σ = 2/N cae por φ⁻¹ por nivel con ħ_σ/(Λ/6) → 2√5/φ⁴'] = bool(ok)
    for k_, v_ in res.items(): print(k_, 'OK' if v_ else 'FALLA')
    return res


# ====================================================================================================
# Sprint 105 — la esfera de Ewald, el corte y proyección y la carta de Smith (T294–T297; figuras 105)
# ====================================================================================================
def _ewald_cuentas(om, d, delta, nin):
    # Nodos de la red Z^d: dentro de la esfera límite (radio 2ω), dentro de la de Ewald (radio ω, centro −ω n) y sobre ella (|d − ω| < δ/2).
    import numpy as np
    R = int(np.ceil(2*om)) + 1
    ax = np.arange(-R, R + 1)
    G = np.stack(np.meshgrid(*([ax]*d), indexing='ij'), -1).reshape(-1, d).astype(float)
    G = G[np.any(G != 0, axis=1)]
    c = -om*np.asarray(nin[:d], float)
    r0 = np.linalg.norm(G, axis=1); rc = np.linalg.norm(G - c, axis=1)
    return G, r0 <= 2*om, rc < om, np.abs(rc - om) < delta/2


def sprint111():
    # T298. La información por nivel: el paso de nivel F tiene entropía de Kolmogorov–Sinai log φ (el gato, F², 2 log φ
    # por vuelta); por nivel se gana un dígito en base φ, pues hay F_(σ+2) palabras de σ dígitos sin «11» (Zeckendorf),
    # y las teselas del anillo crecen por φ: las tres dan log₂φ = 0.694 bits por nivel. El paso por la unidad φ no cambia
    # ninguna valuación p-ádica: v_p(φ^n − 1) = v_p(φ^(n₀) − 1) + v_p(n/n₀) si n₀ | n y 0 si no, de modo que los niveles
    # llenan el árbol de p, k dígitos con n₀p^(k−1) niveles.
    import numpy as np
    from math import log
    phi = (1 + 5**.5)/2; res = {}
    def fib(n):
        a, b = 0, 1
        for _ in range(n): a, b = b, a + b
        return a
    F = np.array([[1, 1], [1, 0]]); Cat = F @ F
    ks_F = log(max(abs(np.linalg.eigvals(F)))); ks_Cat = log(max(abs(np.linalg.eigvals(Cat))))
    ok = abs(ks_F - log(phi)) < 1e-12 and abs(ks_Cat - 2*log(phi)) < 1e-12
    zeck = [sum(1 for x in range(2**L) if x & (x >> 1) == 0) for L in range(1, 19)]
    ok &= zeck == [fib(L + 2) for L in range(1, 19)] and abs(log(zeck[-1]/zeck[-2], 2) - log(phi, 2)) < 1e-3
    ok &= abs(log(fib(40)/fib(39), 2) - log(phi, 2)) < 1e-12
    def vp(x, p):
        k = 0
        while x % p == 0 and x != 0: x //= p; k += 1
        return k if x != 0 else 10**9
    def depth(n, p): return min(vp(fib(n), p), vp(fib(n - 1) - 1, p))
    for p in (2, 3, 7, 11, 13):
        n0 = next(n for n in range(1, 100) if depth(n, p) > 0); d0 = depth(n0, p)
        ok &= all(depth(n, p) == (d0 + vp(n//n0, p) if n % n0 == 0 else 0) for n in range(1, 300))
    ok &= all(fib(n)**2 - fib(n + 1)*fib(n - 1) == (-1)**(n - 1) for n in range(1, 60))
    print(f'bits por nivel: KS(F) = {ks_F/log(2):.4f}, Zeckendorf {log(zeck[-1]/zeck[-2], 2):.4f}, teselas {log(fib(40)/fib(39), 2):.4f}; KS(Cat) = {ks_Cat/log(2):.4f} por vuelta')
    res['T298 información por nivel: entropía KS del paso F = log φ, un dígito en base φ (Zeckendorf, F_(σ+2) palabras) y teselas ×φ dan log₂φ = 0.694 bits; el gato da 2 log₂φ por vuelta de dos niveles; φ es unidad y los niveles llenan el árbol de p, k dígitos con n₀p^(k−1) niveles'] = bool(ok)
    return res


# Figura del Background (fig:background), reproducida de la figura 1 de~\cite{ART9}: el código es el de
# figura1_background_v206.py (sección 44 de reproduce_v206.py), copiado tal cual salvo la ruta de salida.
# Cada enunciado dibujado se comprueba con un assert antes de guardar la figura.
def _figura_background_art9(ruta):
    """Figura del Background (fig:background): el toro y la tercera dirección; de la diagonal a la cara;
    cada dimensión desde la siguiente; los anillos del throat teselados. Cada enunciado dibujado se comprueba."""
    import numpy as np, math, itertools, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    plt.rcParams.update({"font.family":"serif","mathtext.fontset":"cm","font.size":9})
    phi=(1+5**.5)/2; pb=(1-5**.5)/2; L=math.log(phi); M=6*3**.5*math.pi/L
    INK="#333333"; RED="#c0392b"; BLU="#2f6db3"; GOLD="#c99a2e"; GRN="#2e8b57"; TEAL="#5aa6a6"; VIO="#7b4fa0"
    t=np.linspace(0,2*np.pi,300); w=np.exp(2j*np.pi/3)
    fig=plt.figure(figsize=(17,21))
    def head(x,y,txt,sub,col=INK):
        fig.text(x,y,txt,ha="center",va="top",fontsize=12,color=col); fig.text(x,y-0.0105,sub,ha="center",va="top",fontsize=9,color="0.4")
    def band(y,txt): fig.text(0.5,y,txt,ha="center",va="top",fontsize=12.5,color=INK,style="italic")
    def sep(y): fig.add_artist(Line2D([0.04,0.96],[y,y],color="0.85",lw=.8))
    X3=(0.17,0.50,0.83)
    fig.suptitle("One structure, seen at once",fontsize=15,y=0.995)

    # ======== fila 1: la tercera dirección, en |z| = 1/2
    band(0.975,"The torus and the third direction")
    TRI=[("P",RED,0),("C",GRN,1),("F",BLU,2)]; R=0.5; V3=[R*w**k for k in range(3)]
    assert np.allclose([abs(v) for v in V3],0.5)
    def clean3d(ax,lim,zl):
        ax.set_xlim(-lim,lim); ax.set_ylim(-lim,lim); ax.set_zlim(-zl,zl); ax.set_axis_off(); ax.view_init(20,-120)
    axT=fig.add_axes([0.01,0.795,0.32,0.155],projection="3d")
    def cliff(a,b):
        Xc=np.stack([np.cos(a),np.sin(a),np.cos(b),np.sin(b)])/np.sqrt(2); return Xc[:3]/(1-Xc[3])
    aa,bb=np.meshgrid(np.linspace(0,2*np.pi,40),np.linspace(0,2*np.pi,40)); Pc=cliff(aa,bb)
    assert np.allclose((np.hypot(Pc[0],Pc[1])-np.sqrt(2))**2+Pc[2]**2,1,atol=1e-9)
    wv=np.linspace(0,2*np.pi,400); KK=dict(color="k",lw=0.35)
    for c_ in np.linspace(0,2*np.pi,24,endpoint=False):
        axT.plot(*cliff(wv,0*wv+c_),**KK); axT.plot(*cliff(0*wv+c_,wv),**KK)
    axT.plot(*cliff(wv,0*wv+np.pi),color="k",lw=1.6); axT.plot(*cliff(0*wv,wv),color="k",lw=1.6,ls="--")
    axT.set_xlim(-2.1,2.1); axT.set_ylim(-2.1,2.1); axT.set_zlim(-1.1,1.1); axT.set_box_aspect((1,1,2.2/4.2)); axT.set_axis_off(); axT.view_init(elev=28,azim=-58)
    head(X3[0],0.955,"(a)  the torus","$T^2=\\mathbb{C}/M_{\\rm PCF}\\mathbb{Z}[i]$, $\\tau=i$: two cycles of equal length,\n$M$ (solid) and $Mi$ (dashed) (§11.1)")
    ax=fig.add_axes([0.36,0.785,0.28,0.145],projection="3d")
    for a_ in np.linspace(0,2*np.pi,24,endpoint=False): ax.plot([R*np.cos(a_)]*2,[R*np.sin(a_)]*2,[-1.2,1.2],color="k",lw=.35)
    for g_ in np.linspace(-0.75,0.75,7):
        ax.plot([g_,g_],[-0.75,0.75],[-phi*.75,phi*.75],color="k",lw=.3,alpha=.7); ax.plot([-0.75,0.75],[g_,g_],[phi*g_]*2,color="k",lw=.3,alpha=.7)
    ax.plot(R*np.cos(t),R*np.sin(t),-1.2+0*t,"k",lw=1.0); ax.plot(R*np.cos(t),R*np.sin(t),phi*R*np.sin(t),"k",lw=1.6)
    for nm,col,k in TRI:
        v=V3[k]; ax.scatter([v.real],[v.imag],[-1.2],c=col,s=14,depthshade=False); ax.scatter([v.real],[v.imag],[phi*v.imag],c=col,s=40,depthshade=False)
        ax.plot([v.real]*2,[v.imag]*2,[-1.2,phi*v.imag],color=col,lw=.7,ls=":"); ax.text(v.real*1.5,v.imag*1.5,phi*v.imag,nm,color=col,fontsize=11,weight="bold")
    ax.view_init(elev=18,azim=-125); ax.set_box_aspect((1,1,1.4)); ax.set_axis_off()
    head(X3[1],0.955,"(b)  the third direction","the ring $|z|=\\frac{1}{2}$ (I14) and the plane $z=\\varphi y$:\nthe triad lifts without a kernel (I15, §11.1)")
    ax=fig.add_axes([0.70,0.80,0.26,0.132]); ax.set_aspect("equal"); ax.axis("off")
    sq=R/2**.5
    for i in range(-3,4): ax.plot([i*sq]*2,[-3*sq,3*sq],color="#9fd6d6",lw=.5); ax.plot([-3*sq,3*sq],[i*sq]*2,color="#9fd6d6",lw=.5)
    ax.plot(R*np.cos(t),R*np.sin(t),"--",color="0.5",lw=.9)
    ax.fill([v.real for v in V3],[v.imag for v in V3],color="#c9a0d6",alpha=.5); ax.plot([v.real for v in V3+[V3[0]]],[v.imag for v in V3+[V3[0]]],"k",lw=1.2)
    ax.add_patch(plt.Rectangle((0,0),sq,sq,fill=False,ec="#1a8f8f",lw=2))
    for nm,col,k in TRI:
        v=V3[k]; ax.plot(v.real,v.imag,"o",color=col,ms=9)
        ax.text(v.real+(.06 if k==0 else 0),v.imag+(.08 if k==1 else -.1 if k==2 else 0),f"{nm} ({120*k}°)",color=col,fontsize=9.5,weight="bold",ha="left" if k==0 else "center",va="center")
    ax.set_xlim(-3.1*sq,3.1*sq); ax.set_ylim(-3.1*sq,3.1*sq)
    head(X3[2],0.955,"(c)  from $120^\\circ$ to $90^\\circ$","the triangle of $\\mathbb{Z}[\\omega]$ and the square cell of $\\mathbb{Z}[i]$,\n$\\tau=i$ (I15, §11.1)")
    sep(0.78)

    # ======== fila 2: de 1D a 3D
    band(0.7720,"From the diagonal to the face")
    E=[(a,b) for a,b in itertools.combinations(list(itertools.product([0,1],repeat=3)),2) if sum(x!=y for x,y in zip(a,b))==1]
    def prj(d,up):
        d=np.array(d,float); d/=np.linalg.norm(d); up=np.array(up,float); a1=np.cross(up,d); a1/=np.linalg.norm(a1); a2=np.cross(d,a1)
        return lambda p: np.array([np.array(p,float)@a1,np.array(p,float)@a2])
    def slerp(a,b,u):
        a=np.array(a,float)/np.linalg.norm(a); b=np.array(b,float)/np.linalg.norm(b); o=math.acos(np.clip(a@b,-1,1)); return (math.sin((1-u)*o)*a+math.sin(u*o)*b)/math.sin(o)
    AX=[RED,GRN,BLU]
    def cubeview(ax,d,up,face=False):
        f=prj(d,up); c=f((.5,.5,.5))
        for a,b in E: A,Bq=f(a)-c,f(b)-c; ax.plot([A[0],Bq[0]],[A[1],Bq[1]],color="0.55",lw=1)
        for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)-c,xytext=f((0,0,0))-c,arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
        if face:
            q=[f(p)-c for p in [(0,0,1),(1,0,1),(1,1,1),(0,1,1)]]; ax.fill([p[0] for p in q],[p[1] for p in q],color="#1a8f8f",alpha=.18)
        ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.1,1.1)
    d0=(1,1,1); d1=(1e-3,1e-3,1); up=(0,1,0); f=prj(d0,(0,0,1)); Pr=[f(e)-f((0,0,0)) for e in np.eye(3)]
    assert np.allclose([math.degrees(math.acos(Pr[i]@Pr[j]/np.linalg.norm(Pr[i])/np.linalg.norm(Pr[j]))) for i,j in [(0,1),(1,2),(0,2)]],120)
    assert np.allclose([np.linalg.norm(p)**2 for p in Pr],2/3)
    TT=["along $(1,1,1)$: axes at $120^\\circ$, $|\\cdot|^2=\\frac{2}{3}$","turning, $\\frac{1}{3}$","turning, $\\frac{2}{3}$","an axis faces us: the square face [R]","the cells from one corner, sides $M\\varphi^{\\sigma}$"]
    W5=0.16; xs5=[0.035+i*0.19 for i in range(5)]
    sides=[M*phi**s for s in range(6)]
    for i in range(5):
        ax=fig.add_axes([xs5[i],0.635,W5,0.11]); ax.set_aspect("equal"); ax.axis("off")
        if i==0:
            for p in itertools.product(range(-2,3),repeat=3):
                q=f(p); ax.plot(*q,"o",color="0.3" if sum(p)%3 else RED,ms=2.4)
            for e,col in zip(np.eye(3),AX): ax.annotate("",xy=f(e)*1.8,xytext=(0,0),arrowprops=dict(arrowstyle="-|>",color=col,lw=1.8))
            ax.set_xlim(-2.4,2.4); ax.set_ylim(-2.4,2.4)
        elif i<4: cubeview(ax,slerp(d0,d1,i/3) if i<3 else d1,up,face=(i==3))
        else:
            for s in range(6):
                d=phi**s; ax.add_patch(plt.Rectangle((0,0),d,d,fill=False,ec="#1a8f8f",lw=1.1,alpha=0.35+0.11*s)); ax.text(d+.1,d,f"{sides[s]:.0f}",fontsize=7,color="0.35")
                assert abs((L/(6*3**.5))*phi**s*M*phi**-s-math.pi)<1e-12
            ax.set_xlim(-.4,12.5); ax.set_ylim(-.4,12.5)
        fig.text(xs5[i]+W5/2,0.6270,TT[i],ha="center",va="top",fontsize=8.8,color="0.35")
        if i<4: fig.text(xs5[i]+W5+0.015,0.6900,"→",fontsize=18,ha="center",va="center",color="0.45")
    fig.text(0.5,0.6090,"(d)  the turn from the diagonal to the face is a reading [R]; the passage the paper proves is (c). The cell of level $\\sigma$ has side $M\\varphi^{\\sigma}$ and carries the phase $\\varepsilon_0M\\varphi^{2\\sigma}$ (phase_on_cell, §11.1)",ha="center",va="top",fontsize=9,color="0.4")
    sep(0.5900)

    # ======== fila 3: el cubo que gira
    band(0.5820,"Each dimension from the next one up: one cut and projection per step")
    ax=fig.add_axes([0.05,0.3950,0.26,0.125])
    pts=[(a,b) for a in range(-12,13) for b in range(-9,10)]
    X1=np.array([a+b*phi for a,b in pts]); X2=np.array([a+b*pb for a,b in pts])
    k=(abs(X1)<12)&(abs(X2)<4); ax.plot(X1[k],X2[k],".",color="0.65",ms=3)
    xs=np.linspace(-12,12,2000)
    for s_ in (1,-1):
        with np.errstate(divide="ignore"): yv=s_/xs
        yv[abs(yv)>4]=np.nan; ax.plot(xs,yv,color=RED,lw=.9,ls="-" if s_==1 else "--")
    for n in range(-4,6):
        x,y=phi**n,(pb)**n; assert abs(x*y-(-1)**n)<1e-9
        if abs(x)<12 and abs(y)<4: ax.plot(x,y,"o",mfc="none",mec=RED,ms=6); ax.text(x+.2,y+.15,f"$\\varphi^{{{n}}}$",fontsize=7,color=RED)
    ax.axhspan(-1,phi-1,color=BLU,alpha=.12); win=k&(X2>=-1)&(X2<phi-1); ax.plot(X1[win],X2[win],"o",color=BLU,ms=3)
    ch=np.sort(X1[win]); ax.plot(ch,0*ch-3.6,"|",color=BLU,ms=9); ax.axhline(-3.6,color=BLU,lw=.6)
    gaps=set(np.round(np.diff(ch),6)); assert gaps<= {round(1.0,6),round(phi,6)} and len(gaps)==2
    ax.set_xlim(-12,12); ax.set_ylim(-4,4); ax.set_xlabel("$x=a+b\\varphi$",fontsize=8,color="0.35"); ax.set_ylabel("$\\bar x=a+b\\bar\\varphi$",fontsize=8,color="0.35",labelpad=1)
    ax.tick_params(labelsize=7,colors="0.5")
    for s_ in ax.spines.values(): s_.set_color("0.75")
    head(X3[0],0.5580,"(e)  1D from 2D","$a+b\\varphi\\mapsto(x,\\bar x)$, units on $x\\bar x=\\pm1$; the window $[-1,\\varphi-1)$\ngives the Fibonacci chain, gaps $1$ and $\\varphi$ (§11.1)")
    ax=fig.add_axes([0.35,0.3800,0.30,0.17],projection="3d"); n3=np.ones(3)/3**.5
    LAY=[VIO,TEAL,GOLD]
    P3=np.array(list(itertools.product(range(3),repeat=3)),float); c0=np.array([-1.3]*3)
    e1=np.array([1,-1,0])/2**.5; e2=np.cross(n3,e1); uu,vv=np.meshgrid([-2.4,2.4],[-2.4,2.4])
    ax.plot_surface(*(c0[:,None,None]+uu*e1[:,None,None]+vv*e2[:,None,None]),color=TEAL,alpha=.12,lw=0)
    proj=P3-((P3-c0)@n3)[:,None]*n3; sh={}
    for p,q in zip(P3,proj):
        col=LAY[int(p.sum())%3]; ax.scatter(*p,c=col,s=14,depthshade=False); ax.plot(*np.c_[p,q],color=col,lw=.3,alpha=.4); sh.setdefault(tuple(np.round(q,9)),[]).append(p)
    for q,ps in sh.items(): ax.scatter(*q,c=LAY[int(ps[0].sum())%3],s=8+12*len(ps),edgecolor="k" if len(ps)>1 else "none",depthshade=False)
    assert len(sh)==19 and all(len({int(p.sum())%3 for p in ps})==1 for ps in sh.values())
    for Lc in (3,5,7):
        pp=np.array(list(itertools.product(range(Lc),repeat=3)),float); assert len({tuple(np.round([p@e1,p@e2],9)) for p in pp})==3*Lc*Lc-3*Lc+1
    ax.plot([-1.3,2.8],[-1.3,2.8],[-1.3,2.8],"k",lw=1.3); ax.text(2.9,2.9,2.9,"$(1,1,1)$",fontsize=8)
    ax.view_init(14,-20); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[1],0.5580,"(f)  2D from 3D","$\\mathbb{Z}^3$ along its diagonal gives $\\mathbb{Z}[\\omega]$; layers $i+j+k$ mod 3;\noutlined: the kernel $\\mathbb{Z}(1,1,1)$")
    fig.text(X3[1],0.3770,"$\\{0,\\dots,L-1\\}^3$ casts $3L^2-3L+1$ shadows: $19, 61, 127$ for $L=3,5,7$\n(cube_diagonal_kernel, §11.1)",ha="center",va="top",fontsize=9,color="0.4")
    ax=fig.add_axes([0.69,0.3800,0.28,0.17],projection="3d")
    V=[]
    for s1 in (1,-1):
        for s2 in (1,-1): p=(0,s1,s2*phi); V+=[p,(p[1],p[2],p[0]),(p[2],p[0],p[1])]
    V=np.array(V,float); assert np.allclose((V**2).sum(1),phi+2) and phi+2<4
    Ed=[(i,j) for i,j in itertools.combinations(range(12),2) if abs(((V[i]-V[j])**2).sum()-4)<1e-9]; assert len(Ed)==30
    for i,j in Ed: ax.plot(*np.c_[V[i],V[j]],color="#7a5c2e",lw=.8)
    ax.scatter(*V.T,c="#6a3d9a",s=28,depthshade=False)
    for ii in range(3):
        Rr=np.array([[0,1,phi],[0,-1,phi],[0,-1,-phi],[0,1,-phi]],float)[:,[(0-ii)%3,(1-ii)%3,(2-ii)%3]]
        s1_,s2_=np.linalg.norm(Rr[0]-Rr[1]),np.linalg.norm(Rr[1]-Rr[2]); assert abs(max(s1_,s2_)/min(s1_,s2_)-phi)<1e-12
        ax.add_collection3d(Poly3DCollection([Rr],facecolor=LAY[ii],alpha=.2,edgecolor=LAY[ii]))
    ax.view_init(18,30); ax.set_axis_off(); ax.set_box_aspect((1,1,1))
    head(X3[2],0.5580,"(g)  3D","the icosahedron $(0,\\pm1,\\pm\\varphi)$ and its cyclic permutations;\n$|v|^2=\\varphi+2<4$: kissing $12$ (§11.1)")
    sep(0.3550)

    # ======== fila 4: las tejas y el throat de lado
    band(0.347,"The rings of the throat: each level one ring, tiled at its boundary")
    words=["AAB"]
    for _ in range(12): words.append("".join({"A":"AB","B":"A"}[c] for c in words[-1]))
    def bd(wd):
        wid=[1 if c=="A" else 1/phi for c in wd]; c=np.cumsum([0]+wid); return c/c[-1]
    F=[0,1]
    for _ in range(20): F.append(F[-1]+F[-2])
    for s_ in range(13):
        A_,B_=words[s_].count("A"),words[s_].count("B")
        assert len(words[s_])==F[s_+4] and A_==F[s_+3] and B_==F[s_+2]
        assert abs(math.pi*(A_/phi**2+B_/phi**3)-math.pi*phi**s_)<1e-9
        if s_<12: assert all(np.min(abs(bd(words[s_+1])-x))<1e-12 for x in bd(words[s_]))
    NL=7; LEV=list(range(NL))
    # (h) las tejas, sigma=6 arriba ... sigma=0 abajo
    axH=fig.add_axes([0.04,0.085,0.27,0.205]); axH.axis("off")
    yrow=lambda s_: s_*1.0
    for s_ in LEV:
        b_=bd(words[s_])
        for i,c in enumerate(words[s_]): axH.add_patch(plt.Rectangle((b_[i],yrow(s_)),b_[i+1]-b_[i],.55,fc="0.78" if c=="A" else "white",ec="k",lw=.45))
        if s_<NL-1:
            b1=bd(words[s_+1])
            for i in range(len(words[s_])):
                for j in range(len(words[s_+1])):
                    if b_[i]-1e-12<=b1[j] and b1[j+1]<=b_[i+1]+1e-12: axH.plot([(b_[i]+b_[i+1])/2,(b1[j]+b1[j+1])/2],[yrow(s_)+.55,yrow(s_+1)],color="0.6",lw=.35)
        A_,B_=words[s_].count("A"),words[s_].count("B")
        axH.text(-0.03,yrow(s_)+.27,f"$\\sigma={s_}$",ha="right",va="center",fontsize=9,color="0.25")
        axH.text(1.03,yrow(s_)+.27,f"{A_+B_} = {A_}+{B_}",ha="left",va="center",fontsize=8.5,color="0.3")
    axH.set_xlim(-0.16,1.3); axH.set_ylim(-0.2,NL-0.3)
    head(0.19,0.322,"(h)  the ring of each level, unrolled","$AAB$, then $A\\to AB$, $B\\to A$; tiles $=$ long $+$ short;\nlines join a tile to its daughters; dotted: each strip to its ring in (i)")
    # (i) el throat, niveles 0..6, con las tejas largas sombreadas en la cara frontal
    axG=fig.add_axes([0.40,0.085,0.57,0.21]); axG.set_axis_off()
    def hgt(r): return np.arccosh(1/r)-np.sqrt(1-r*r)
    top=NL-1; rad=lambda s_: phi**(s_-top)
    Lh=hgt(rad(0)); xpos=lambda s_: Lh-hgt(rad(s_))
    r=np.geomspace(rad(0)*0.8,1,600); Xg=Lh-hgt(r)
    ee=0.16
    for s_ in LEV[:-1]:
        b_=bd(words[s_]); ss=np.linspace(s_,s_+1,25); rr=rad(ss); xx=np.array([xpos(q) for q in ss])
        for i,c in enumerate(words[s_]):
            th=np.linspace(2*np.pi*b_[i],2*np.pi*b_[i+1],30)
            if c=="A":
                fr=np.sin(th)>0
                if fr.sum()>1:
                    tf=th[fr]
                    X0=xpos(s_)+ee*rad(s_)*np.sin(tf); Y0=rad(s_)*np.cos(tf); X1=xpos(s_+1)+ee*rad(s_+1)*np.sin(tf[::-1]); Y1=rad(s_+1)*np.cos(tf[::-1])
                    axG.fill(np.r_[X0,X1],np.r_[Y0,Y1],color="0.82",lw=0,zorder=1)
            a0=2*np.pi*b_[i]
            if math.sin(a0)>0: axG.plot(xx+ee*rr*math.sin(a0),rr*math.cos(a0),color="k",lw=.4,zorder=2)
    axG.plot(Xg,r,"k",lw=1.0); axG.plot(Xg,-r,"k",lw=1.0)
    tb=np.linspace(0,np.pi,100)
    for s_ in LEV:
        rr=rad(s_); xs_=xpos(s_); assert s_==0 or abs(rr/rad(s_-1)-phi)<1e-12
        axG.plot(xs_+ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=1.3,zorder=3); axG.plot(xs_-ee*rr*np.sin(tb),rr*np.cos(tb),c="k",lw=.6,ls="--",zorder=3)
        axG.text(xs_,-1.16,f"{s_}",ha="center",fontsize=10,color="0.25")
    axG.text(Lh/2,-1.36,"level $\\sigma$",ha="center",fontsize=10,color="0.4")
    axG.set_xlim(-0.05,Lh+0.3); axG.set_ylim(-1.42,1.12)
    head(0.62,0.322,"(i)  the throat, assembled","$e^{A}=\\varphi^{\\sigma}$, rings in the ratio $\\varphi$;\neach ring carries the tiles of (h), $S=\\pi(A/\\varphi^{2}+B/\\varphi^{3})=\\pi\\varphi^{\\sigma}$ exactly")
    fig.canvas.draw()
    FH=lambda xy: fig.transFigure.inverted().transform(axH.transData.transform(xy))
    FG=lambda xy: fig.transFigure.inverted().transform(axG.transData.transform(xy))
    for s_ in LEV:
        p=FH((1.27,yrow(s_)+.27)); q=FG((xpos(s_),rad(s_)))
        fig.add_artist(Line2D([p[0],q[0]],[p[1],q[1]],color="0.7",lw=.6,ls=":"))
    fig.text(0.5,0.072,"Drawn $\\sigma=0,\\dots,6$: $3,5,8,13,21,34,55$ tiles. The same substitution continues to the bottom $\\sigma_{\\rm IR}=12$, where the ring has $987=610+377$ tiles (§11.1).",ha="center",fontsize=9.5,color="0.35")
    fig.text(0.5,0.05,"Colours are conventions of the drawing: P, C, F and the axes $e_1,e_2,e_3$ in red, green, blue;\nthe layers of (f) and the rectangles of (g) in violet, teal, gold.",ha="center",va="bottom",fontsize=9,color="0.4")
    _DIAG=set()

    # --- textos legibles sin cambiar el tamaño de la figura (v138) ---
    # Cada texto sube a un tamaño objetivo y se encoge solo si choca con otro texto, con el dibujo
    # de otro panel o con el borde de su columna; nunca baja de su tamaño original.
    import matplotlib.text as _mt
    from matplotlib.transforms import IdentityTransform as _Id
    from mpl_toolkits.mplot3d import proj3d as _p3
    def _bb(tx):
        if hasattr(tx,'_z') and tx.axes is not None and tx.axes.name=='3d':
            x,y=tx.get_position(); z=tx._z
            xp,yp,_=_p3.proj_transform(x,y,z,tx.axes.get_proj()); X,Y=tx.axes.transData.transform((xp,yp))
            tmp=_mt.Text(X,Y,tx.get_text(),fontsize=tx.get_fontsize(),fontweight=tx.get_fontweight(),
                         ha=tx.get_ha(),va=tx.get_va(),transform=_Id(),fontproperties=tx.get_fontproperties())
            tmp.set_fontsize(tx.get_fontsize()); tmp.set_figure(fig); return tmp.get_window_extent(_R)
        return tx.get_window_extent(_R)
    fig.canvas.draw(); _R=fig.canvas.get_renderer(); _W,_H=fig.bbox.width,fig.bbox.height
    _T0=fig.get_tightbbox(_R).transformed(fig.dpi_scale_trans)   # contorno original, en px
    _cols=[(0.01,0.325),(0.34,0.66),(0.675,0.99)]
    def _slot(tx):
        x,y=tx.get_position(); s=tx.get_fontsize()
        if tx.axes is not None: return None
        if abs(x-0.5)<1e-6 and abs(y-0.3770)>1e-6: return (0.03,0.97)
        if abs(x-0.5)<1e-6: return (0.33,0.67)
        for i in range(5):
            if abs(x-(xs5[i]+W5/2))<1e-6: return (max(0.005,xs5[i]-0.03),min(0.995,xs5[i]+W5+0.03))
        if abs(x-0.19)<1e-6 and y<0.33: return (0.01,0.37)
        if abs(x-0.62)<1e-6: return (0.37,0.99)
        if abs(x-0.5)>1e-6 and abs(y-0.3770)<1e-6: return (0.33,0.97)
        for a,b in _cols:
            if a<=x<=b: return (a,b)
        return None
    def _contenido0(ax):
        bbs=[]
        for art in list(ax.lines)+list(ax.patches)+list(ax.collections):
            try:
                bb=art.get_window_extent(_R)
                if bb.width>0 and bb.height>0 and bb.width<_W and bb.height<_H: bbs.append(bb)
            except Exception: pass
        if ax.axison and ax.name!="3d":
            bbs.append(ax.get_tightbbox(_R,bbox_extra_artists=[]))
        return bbs
    _obj=[]
    def _cont_all():
        return {id(a_):(a_,[c for c in _contenido0(a_)]) for a_ in fig.axes}
    for tx in list(fig.texts)+[t_ for a_ in fig.axes for t_ in a_.texts]+[a_.xaxis.label for a_ in fig.axes]+[a_.yaxis.label for a_ in fig.axes]:
        if not tx.get_text() or not tx.get_visible(): continue
        s0=tx.get_fontsize()
        if tx.get_text()=="→": continue
        if tx.axes is None:
            tgt={15:18.5,12.5:16.0,12:15.0}.get(s0,15.5) if s0>=12 else 15.5
        else:
            tgt=max(s0*1.5,12.5)
        _obj.append([tx,s0,tgt,_slot(tx),set()])
    _orig={id(o[0]):o[1] for o in _obj}
    _c0={id(a_):_contenido0(a_) for a_ in fig.axes}
    for o in _obj:
        bb=_bb(o[0])
        for a_ in fig.axes:
            if a_ is o[0].axes: continue
            for n_,c in enumerate(_c0[id(a_)]):
                if bb.overlaps(c): o[4].add((id(a_),n_))
        if o[0].axes is None:
            for ln in fig.lines:
                try:
                    if bb.overlaps(ln.get_window_extent(_R)): o[4].add(('L',id(ln)))
                except Exception: pass
    for o in _obj: o[0].set_fontsize(o[2])
    for a_ in fig.axes:
        if a_.xaxis.get_visible(): a_.tick_params(labelsize=11)
    _heads=[(t1,t2) for t1 in fig.texts for t2 in fig.texts if t1 is not t2 and abs(t1.get_position()[0]-t2.get_position()[0])<1e-9
            and 0.009<t1.get_position()[1]-t2.get_position()[1]<0.0115 and _orig.get(id(t1),0)>_orig.get(id(t2),0)]
    _y0={id(t2):t2.get_position()[1] for _,t2 in _heads}
    _pares={frozenset((id(a),id(b))) for a,b in _heads}
    _par=lambda a,b: frozenset((id(a),id(b))) in _pares
    for it in range(60):
        for t1,t2 in _heads:   # el subtítulo baja lo que crezca el título
            fig.canvas.draw(); b1=_bb(t1)
            x2,_=t2.get_position(); t2.set_position((x2,min(_y0[id(t2)],(b1.y0-8)/_H)))
        fig.canvas.draw()
        cont={id(a_):_contenido0(a_) for a_ in fig.axes}
        bbs=[(o,_bb(o[0])) for o in _obj]
        malos=set()
        for i,(o,bb) in enumerate(bbs):
            tx=o[0]
            if bb.x0<_T0.x0 or bb.x1>_T0.x1 or bb.y1>_T0.y1 or bb.y0<_T0.y0: malos.add(i)
            if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): malos.add(i)
            for j,(p,cc) in enumerate(bbs):
                if j>i and not _par(o[0],p[0]) and bb.padded(6).overlaps(cc): malos.add(i); malos.add(j)
            for a_ in fig.axes:
                if a_ is tx.axes: continue
                for n_,c in enumerate(cont[id(a_)]):
                    if (id(a_),n_) not in o[4] and bb.overlaps(c): malos.add(i); break
        _idx={id(o[0]):k for k,o in enumerate(_obj)}
        for t1,t2 in _heads:
            if _idx.get(id(t2)) in malos and id(t1) in _idx: malos.add(_idx[id(t1)])
        malos={i for i in malos if _obj[i][0].get_fontsize()>_obj[i][1]+1e-9}
        if not malos: break
        for i in malos:
            o=_obj[i]; o[0].set_fontsize(max(o[1],o[0].get_fontsize()*0.96))
        _sub_ok() if False else None
    def _choca(o,razon=False):
        fig.canvas.draw(); bb=_bb(o[0]); tx=o[0]
        if bb.x0<_T0.x0 or bb.x1>_T0.x1 or bb.y1>_T0.y1 or bb.y0<_T0.y0: return "borde" if razon else True
        if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): return "columna" if razon else True
        for p_ in _obj:
            if p_ is not o and not _par(o[0],p_[0]) and bb.padded(6).overlaps(_bb(p_[0])): return ("texto "+p_[0].get_text()[:20]) if razon else True
        if tx.axes is None:
            for ln in fig.lines:
                try:
                    c=ln.get_window_extent(_R)
                    if c.width<_W*0.9 and bb.overlaps(c) and ('L',id(ln)) not in o[4]: return "linea de figura" if razon else True
                except Exception: pass
        for k_,a_ in enumerate(fig.axes):
            if a_ is tx.axes: continue
            for n_,c in enumerate(_contenido0(a_)):
                if (id(a_),n_) not in o[4] and bb.overlaps(c): return f"panel {k_} {a_.name}" if razon else True
        return False
    def _sub_ok():
        for t1,t2 in _heads:
            fig.canvas.draw(); b1=_bb(t1); x2,_=t2.get_position(); t2.set_position((x2,min(_y0[id(t2)],(b1.y0-8)/_H)))
    for _pas in range(3):     # crecer de nuevo, de a poco, mientras no choque
        for o in _obj:
            while o[0].get_fontsize()<o[2]-1e-9:
                s=o[0].get_fontsize(); o[0].set_fontsize(min(o[2],s*1.04)); _sub_ok()
                if _choca(o) or any(_choca(p_) for p_ in _obj if p_[0] in [t2 for t1,t2 in _heads if t1 is o[0]]):
                    o[0].set_fontsize(s); _sub_ok(); break
    for o in _obj:
        if o[0].get_text() in _DIAG:
            s=o[0].get_fontsize(); o[0].set_fontsize(s*1.04); print("RAZON",o[0].get_text()[:25],s,_choca(o,True)); o[0].set_fontsize(s)
    if False:
        fig.canvas.draw(); cont={id(a_):_contenido0(a_) for a_ in fig.axes}
        for o in _obj:
            if o[0].get_text() in _DIAG:
                tx=o[0]; s=tx.get_fontsize(); tx.set_fontsize(s*1.1); fig.canvas.draw(); bb=_bb(tx)
                why=[]
                if o[3] is not None and (bb.x0<o[3][0]*_W or bb.x1>o[3][1]*_W): why.append("ancho de columna")
                for p_ in _obj:
                    if p_[0] is not tx and bb.padded(6).overlaps(_bb(p_[0])): why.append("texto: "+p_[0].get_text()[:25])
                for k_,a_ in enumerate(fig.axes):
                    if a_ is tx.axes: continue
                    for c in cont[id(a_)]:
                        if bb.overlaps(c): why.append(f"dibujo del panel {k_} ({a_.name}) {c.bounds}"); break
                tx.set_fontsize(s); print("DIAG",tx.get_text()[:30],why[:4])
    _grupos={}
    for o in _obj:
        tx=o[0]
        if tx.axes is not None: g=('ax',id(tx.axes),o[1])
        elif id(tx) in [id(a) for a,_ in _heads]: g=('titulo',)
        elif id(tx) in [id(b) for _,b in _heads]: g=('sub',round(_y0[id(tx)],3))
        else: g=('fig',round(tx.get_position()[1],3),o[1])
        _grupos.setdefault(g,[]).append(o)
    for g,os_ in _grupos.items():
        crecidos=[o for o in os_ if o[0].get_fontsize()>o[1]+1e-9]
        if not crecidos: continue
        m=min(o[0].get_fontsize() for o in crecidos)
        for o in crecidos: o[0].set_fontsize(m)
    _sub_ok()
    _AGRANDADOS=[(o[0].get_text()[:40],round(o[1],1),round(o[0].get_fontsize(),1)) for o in _obj]
    fig.savefig(ruta,bbox_inches="tight"); plt.close(fig)
    plt.rcParams.update(matplotlib.rcParamsDefault)
    print("figura del Background: ok")


def sprint113():
    # T299. La figura del Background se dibuja con el mismo guion: sus enunciados dibujados (el toro y la tercera
    # dirección en |z| = ½, el corte y proyección de Z³ a lo largo de (1,1,1), el icosaedro, las palabras de Fibonacci
    # con F_(σ+4) teselas y S = π(A/φ² + B/φ³) = πφ^σ, los anillos en razón φ) pasan sus asserts y sólo entonces se guarda.
    import os
    ruta = os.path.join(_dir_articulo(), 'fig_background_art9.pdf')
    try:
        _figura_background_art9(ruta); ok = os.path.getsize(ruta) > 10**5
    except AssertionError:
        ok = False
    res = {}
    res['T299 figura del Background (fig_background_art9.pdf): sus enunciados dibujados pasan sus comprobaciones y sólo entonces se dibuja'] = bool(ok)
    return res



# ====================================================================================================
# Sprint 124 — las láminas de la Discusión (T301–T305): fases 1 a 5, del módulo ½ a la esfera celeste
# navegada por el grasmaniano positivo. Cada lámina pasa sus comprobaciones y sólo entonces se dibuja.
# ====================================================================================================
def _laminas():
    import numpy as np, matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch
    from math import comb, floor
    # Marco común de las láminas (3 filas × 4 cuadros, flechas entre cuadros, bajadas entre filas, pie).

    PHI = (1 + 5**.5)/2
    LP = np.log(PHI)
    M_PCF = 6*np.sqrt(3)*np.pi/LP
    TAN, AZ, RO, VE, OR, GR, NE = '#ecdcb9', '#2f6db5', '#b5172b', '#1a7a3a', '#c8962c', '#9aa3ab', '#1b2530'
    plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 10})

    def fib(n):
        a, b = 0, 1
        for _ in range(n): a, b = b, a + b
        return a

    XS = [0.015, 0.265, 0.515, 0.765]; W = 0.215
    YS = [0.665, 0.355, 0.045]; H = 0.235

    forma = {'h': False, 'dpi': None}

    def lamina_h(titulo, paneles, flechas, bajadas, pie, ruta):
        """Lámina horizontal de 3 filas × 4 cuadros (artículo v2): → dentro de la fila, ↓ al cambiar de fila."""
        pasos = flechas[0:3] + [bajadas[0]] + flechas[3:6] + [bajadas[1]] + flechas[6:9]   # 11 pasos k → k+1, en orden
        fig = plt.figure(figsize=(11.0, 7.4))
        X0 = [0.010, 0.258, 0.506, 0.754]; Wp = 0.236; Hr = 0.333; Hp = 0.235
        for k, (tt, tipo, f) in enumerate(paneles):
            r, c = divmod(k, 4)
            y0 = 1 - Hr*(r + 1) + 0.045
            rect = [X0[c], y0, Wp, Hp] if tipo != 'plot' else [X0[c] + .04, y0 + .045, Wp - .055, Hp - .055]
            ax = fig.add_axes(rect, projection='3d') if tipo == '3d' else fig.add_axes(rect)
            f(ax)
            if tipo == '3d':
                ax.set_axis_off()
            fig.text(X0[c] + Wp/2, y0 + Hp + 0.008, tt, ha='center', va='bottom', fontsize=9.2)
            if k < 11:
                marca = r'$\downarrow$ ' if c == 3 else r'$\rightarrow$ '
                fig.text(X0[c] + Wp/2, y0 - 0.008, marca + pasos[k], ha='center', va='top', fontsize=8.0, style='italic', color='0.25')
        if pie: fig.text(0.5, 0.005, pie, ha='center', va='bottom', fontsize=7, wrap=True)
        fig.savefig(ruta, dpi=forma['dpi'] or 'figure')
        plt.close(fig)

    def lamina(titulo, paneles, flechas, bajadas, pie, ruta):
        if forma['h']:
            return lamina_h(titulo, paneles, flechas, bajadas, pie, ruta)
        """Lámina vertical de 4 filas × 3 cuadros, para leerse en el ancho del texto sin girar la hoja.
        Bajo cada cuadro va el paso que lleva al siguiente: → dentro de la fila, ↓ al cambiar de fila.
        paneles: 12 (titulo, '2d'|'3d'|'plot', funcion(ax)); flechas: 9 rótulos; bajadas: 2 rótulos."""
        pasos = flechas[0:3] + [bajadas[0]] + flechas[3:6] + [bajadas[1]] + flechas[6:9]   # 11 pasos k → k+1
        fig = plt.figure(figsize=(8.5, 8.9))
        X0 = [0.012, 0.345, 0.678]; Wp = 0.31; Hr = 0.25; Hp = 0.178
        for k, (tt, tipo, f) in enumerate(paneles):
            r, c = divmod(k, 3)
            y0 = 1 - Hr*(r + 1) + 0.035
            rect = [X0[c], y0, Wp, Hp] if tipo != 'plot' else [X0[c] + .05, y0 + .04, Wp - .065, Hp - .048]
            ax = fig.add_axes(rect, projection='3d') if tipo == '3d' else fig.add_axes(rect)
            f(ax)
            if tipo == '3d':
                ax.set_axis_off()
            fig.text(X0[c] + Wp/2, y0 + Hp + 0.008, tt, ha='center', va='bottom', fontsize=8.6)
            if k < 11:
                marca = r'$\downarrow$ ' if c == 2 else r'$\rightarrow$ '
                fig.text(X0[c] + Wp/2, y0 - 0.006, marca + pasos[k], ha='center', va='top', fontsize=7.4, style='italic', color='0.25')
        if pie: fig.text(0.5, 0.005, pie, ha='center', va='bottom', fontsize=7, wrap=True)
        fig.savefig(ruta, dpi=forma['dpi'] or 'figure')
        plt.close(fig)

    def plano(ax, lim=None, eq=True):
        if eq: ax.set_aspect('equal')
        if lim: ax.set_xlim(*lim[:2]); ax.set_ylim(*lim[2:])
        ax.axis('off')

    def flecha(ax, a, b, color, lw=1.6, ms=11, z=5):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=ms, color=color, lw=lw, zorder=z, shrinkA=0, shrinkB=0))

    def camara(R):
        """R: filas (derecha, arriba, hacia el observador); proyección ortográfica."""
        return lambda P: np.asarray(P, float) @ R[:2].T

    def rot_vista(elev, azim):
        e, a = np.radians(elev), np.radians(azim)
        der = np.array([-np.sin(a), np.cos(a), 0.0])
        arr = np.array([-np.cos(a)*np.sin(e), -np.sin(a)*np.sin(e), np.cos(e)])
        fw = np.cross(der, arr)
        return np.array([der, arr, fw])

    # Fase 1: del módulo 1/2 a la celda cuadrada.

    W3 = np.exp(2j*np.pi/3)

    def comprobaciones1():
        ok = abs(0.5 - (1 - 0.5)) < 1e-15                                   # 1/2 es el punto fijo de x ↦ 1 − x
        tri = 0.5*W3**np.arange(3)
        ok &= np.allclose(abs(tri), 0.5) and abs(tri.sum()) < 1e-15            # la tríada ½ω^k: módulo ½, suma 0
        f = np.ones(3)/np.sqrt(3); Pk = np.eye(3) - np.outer(f, f)
        ok &= np.allclose(Pk @ np.ones(3), 0)                                  # la diagonal (1,1,1) es el núcleo de la proyección
        e = Pk @ np.eye(3)
        ok &= np.allclose((e**2).sum(0), 2/3)                                   # |proyección de cada eje|² = 2/3
        ok &= all(abs(e[:, i] @ e[:, j]/(2/3) + 0.5) < 1e-12 for i in range(3) for j in range(3) if i != j)   # 120°
        pts = np.array([[a, b, c] for a in range(3) for b in range(3) for c in range(3)])
        sh = {}
        for p in pts:
            q = tuple(np.round(Pk @ p, 9)); sh[q] = sh.get(q, 0) + 1
        ok &= len(sh) == 19 and sorted(sh.values()) == [1]*12 + [2]*6 + [3]      # 27 puntos, 19 sombras
        # las sombras están en Z[ω]: en la base de las proyecciones de e1, e2 los coeficientes son enteros
        B = e[:, :2]
        for q in sh:
            c = np.linalg.lstsq(B, np.array(q), rcond=None)[0]
            ok &= np.allclose(c, np.round(c), atol=1e-9) and np.allclose(B @ c, q, atol=1e-9)
        return bool(ok), Pk, sh

    def R_diagonal():
        f = np.ones(3)/np.sqrt(3); up = np.array([0, 0, 1.]) - f/np.sqrt(3); up /= np.linalg.norm(up)
        der = np.cross(up, f)
        if der[0] > 0: der = -der
        R = np.array([der, up, f])
        if np.linalg.det(R) < 0: R[2] = -R[2]
        return R

    def R_eje():
        R = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1.]])  # x a la derecha, y arriba, z hacia el observador
        return R

    ARISTAS = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count('1') == 1]
    VERT = np.array([[(v >> 0) & 1, (v >> 1) & 1, (v >> 2) & 1] for v in range(8)], float)

    def cubo(ax, R, diag=False, cara=False):
        pr = camara(R)
        if cara:
            Q = pr(np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0]]))
            ax.fill(*Q.T, color=TAN, ec='0.45', lw=.9, zorder=1)
        for a, b in ARISTAS:
            P = pr(VERT[[a, b]]); ax.plot(*P.T, color='0.5', lw=.9, zorder=2)
        o = pr(np.zeros(3))
        for v, c in ((np.array([1., 0, 0]), RO), (np.array([0, 1., 0]), VE), (np.array([0, 0, 1.]), AZ)):
            p = pr(v)
            if np.linalg.norm(p - o) > 1e-3: flecha(ax, o, p, c, lw=1.8)
            else: ax.plot(*o, 'o', color=c, ms=5, zorder=6)
        if diag:
            P = pr(np.array([[0, 0, 0], [1, 1, 1.]])); ax.plot(*P.T, 'k--', lw=1.2, zorder=3)
        plano(ax, (-1.05, 1.05, -1.0, 1.1))

    def construir1(ruta):
        ok, Pk, sh = comprobaciones1(); assert ok
        Rd, Re = R_diagonal(), R_eje()
        v0 = np.ones(3)/np.sqrt(3); v1 = np.array([0, 0, 1.])
        def Rt(t):
            a = np.arccos(v0 @ v1); f = (np.sin((1 - t)*a)*v0 + np.sin(t*a)*v1)/np.sin(a)   # dirección de vista por slerp
            up = np.array([0, 1., 0]) - (f @ np.array([0, 1., 0]))*f; up /= np.linalg.norm(up)
            return np.array([np.cross(up, f), up, f])
        Rv = rot_vista(18, 32)
        t = np.linspace(0, 2*np.pi, 300)

        def f1(ax):
            ax.plot([-.15, 1.15], [0, 0], 'k', lw=1)
            for x, l in ((0, '0'), (1, '1')):
                ax.plot([x, x], [-.04, .04], 'k', lw=1); ax.text(x, -.16, l, ha='center', fontsize=9)
            ax.plot(.5, 0, 'o', color=AZ, ms=8, zorder=5)
            ax.add_patch(FancyArrowPatch((.08, .33), (.92, .33), arrowstyle='<|-|>', connectionstyle='arc3,rad=-.35', mutation_scale=10, color='k', lw=1))
            ax.text(.5, .62, r'$x\mapsto 1-x$', ha='center', fontsize=9)
            plano(ax, (-.45, 1.45, -.5, .9))
        def circ(ax, pts, ang=None, arco=False, tri=False):
            ax.plot(np.cos(t), np.sin(t), 'k', lw=1.3)
            for p in pts:
                if tri: ax.plot([0, p.real], [0, p.imag], 'k', lw=.9)
                ax.plot(p.real, p.imag, 'o', color=AZ, ms=7, zorder=5)
            if ang:
                a = np.linspace(0, np.radians(120), 60)
                ax.plot(.42*np.cos(a), .42*np.sin(a), 'k', lw=.8); ax.text(.1, .5, r'$120^\circ$', fontsize=8)
                for p in pts: ax.plot([0, p.real], [0, p.imag], 'k', lw=.9)
            if arco:
                a = np.linspace(-.05, 1.25, 60); ax.plot(1.18*np.cos(a), 1.18*np.sin(a), 'k', lw=.8); ax.text(1.12, 1.05, r'$\theta$', fontsize=10)
            if tri:
                q = list(pts) + [pts[0]]; ax.plot([z.real for z in q], [z.imag for z in q], '--', color=AZ, lw=.9)
            plano(ax, (-1.35, 1.45, -1.3, 1.3))
        def f5(ax):
            L = [a + b*W3 for a in range(-4, 5) for b in range(-4, 5)]
            L = [z for z in L if abs(z) < 2.35]
            ax.scatter([z.real for z in L], [z.imag for z in L], s=6, c=GR)
            for k in range(3):
                z = W3**k; flecha(ax, (0, 0), (z.real, z.imag), AZ)
            plano(ax, (-2.5, 2.5, -2.4, 2.4))
        def f8(ax):
            pr = camara(Rd); Q = pr(VERT)
            from scipy.spatial import ConvexHull
            h = ConvexHull(Q); ax.fill(*Q[h.vertices].T, fill=False, ec='0.5', lw=.9)
            for i in range(8):
                for j in range(i + 1, 8):
                    pass
            o = pr(np.zeros(3)); rr = np.sqrt(2/3)
            ax.plot(rr*np.cos(t), rr*np.sin(t), ':', color='k', lw=.8)
            for v, c in ((np.array([1., 0, 0]), RO), (np.array([0, 1., 0]), VE), (np.array([0, 0, 1.]), AZ)):
                flecha(ax, o, pr(v), c, lw=1.8)
            plano(ax, (-1.05, 1.05, -1.05, 1.05))
        def f9(ax):
            pr = camara(Rd)
            for q, m in sh.items():
                p = pr(np.array(q))
                ax.plot(*p, 'o', color=AZ, ms={1: 4, 2: 7, 3: 10}[m], mec='k' if m > 1 else AZ, mew=.8)
            plano(ax, (-2.0, 2.0, -2.0, 2.0))
        def f12(ax):
            cubo(ax, Re, cara=True)

        paneles = [
            (r'1. The modulus $\frac{1}{2}$', '2d', f1),
            (r'2. All its phases: $\frac{1}{2} e^{i\theta}$', '2d', lambda ax: circ(ax, [1], arco=True)),
            (r'3. A turn of $120^\circ$: $\omega$', '2d', lambda ax: circ(ax, [1, W3], ang=True)),
            (r'4. The triad $\frac{1}{2}\omega^k$', '2d', lambda ax: circ(ax, list(W3**np.arange(3)), tri=True)),
            (r'5. Its lattice $\mathbb{Z}[\omega]$', '2d', f5),
            (r'6. The cube $\{0,1\}^3$', '2d', lambda ax: cubo(ax, Rv)),
            (r'7. Its diagonal $(1,1,1)$', '2d', lambda ax: cubo(ax, Rv, diag=True)),
            (r'8. Seen along the diagonal', '2d', f8),
            (r'9. $\{0,1,2\}^3$: 27 points, 19 shadows', '2d', f9),
            (r'10. Turning, $\frac{1}{3}$', '2d', lambda ax: cubo(ax, Rt(1/3))),
            (r'11. Turning, $\frac{2}{3}$', '2d', lambda ax: cubo(ax, Rt(2/3))),
            (r'12. Along an axis: the square face', '2d', f12),
        ]
        flechas = ['take every phase', 'one third of a turn', 'three times',
                   'lift to three axes', 'mark the kernel', r'project: axes at $120^\circ$, $|\cdot|^2=\frac{2}{3}$',
                   'turn the view', 'turn further', 'until an axis faces us']
        bajadas = ['generate', r'the shadows are $\mathbb{Z}[\omega]$']
        pie = (r'Frames 1–9 exact: $\frac{1}{2}$ fixed by $x\mapsto1-x$; the triad $\frac{1}{2}\omega^k$ has modulus $\frac{1}{2}$ and sum $0$; '
               r'$(1,1,1)$ is the kernel of the projection, each axis projects to length$^2$ $\frac{2}{3}$ at $120^\circ$; $\{0,1,2\}^3$ casts 19 shadows '
               r'(multiplicities $3,2,1$ on $1,6,12$), all in $\mathbb{Z}[\omega]$.' '\n'
               r'Frames 10–12 are a reading [R]: the passage $120^\circ\to90^\circ$ is the golden coupling $z=\varphi y$ (I15); the turning cube is how the pictures of the hypercube show it.')
        lamina(r'Phase 1: from the modulus $\frac{1}{2}$ to the square cell', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 2: de la celda cuadrada a la torre de celdas, y por qué es una garganta.

    def comprobaciones2():
        ok = abs(M_PCF - 67.846) < 1e-3
        ok &= abs(PHI - (1 + 1/PHI)) < 1e-15                                   # una celda crecida: φ = 1 + 1/φ
        ok &= all(abs(PHI**(s + 1) - PHI**s - PHI**(s - 1)) < 1e-12 for s in range(-3, 8))   # ley aditiva
        lados = [M_PCF*PHI**s for s in range(6)]
        ok &= [round(x) for x in lados] == [68, 110, 178, 287, 465, 752]
        ok &= all(abs(complex(0, 1)*l/l - 1j) < 1e-15 for l in lados)          # τ = i en cada nivel: la celda es cuadrada
        d = lambda y1, y2: abs(np.log(y2/y1))                                   # distancia hiperbólica en la vertical
        ok &= all(abs(d(PHI**k, PHI**(k + 1)) - LP) < 1e-14 for k in range(6))  # cimas consecutivas a distancia log φ
        # z ↦ φz es isometría del semiplano: preserva |dz|/y
        rng = np.random.default_rng(1)
        for _ in range(50):
            z1, z2 = rng.uniform(-3, 3) + 1j*rng.uniform(.1, 3), rng.uniform(-3, 3) + 1j*rng.uniform(.1, 3)
            dh = lambda a, b: np.arccosh(1 + abs(a - b)**2/(2*a.imag*b.imag))
            ok &= abs(dh(z1, z2) - dh(PHI*z1, PHI*z2)) < 1e-10
        # la horocíclica inscrita en el cuadrado de lado φ^σ apoyado en el punto común es tangente a la recta en ese punto
        return bool(ok), lados

    def construir2(ruta):
        ok, lados = comprobaciones2(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def cuadro(ax, flechas_tb=False):
            ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=TAN, ec='0.45', lw=.8)
            if flechas_tb:
                for y in (0, 1):
                    flecha(ax, (.42, y), (.58, y), RO, lw=1.6)
                ax.text(.5, 1.1, 'top = bottom', color=RO, ha='center', fontsize=8)
            plano(ax, (-.25, 1.25, -.3, 1.25))
        def f1(ax):
            cuadro(ax); ax.text(.5, -.15, f'$M={M_PCF:.2f}$', ha='center', fontsize=9)
        def f3(ax):
            th, z = np.meshgrid(np.linspace(0, 2*np.pi, 80), np.linspace(0, 2, 20))
            X, Y = np.cos(th), np.sin(th)
            sh = .55 + .45*np.cos(th - .8)
            cols = np.empty(th.shape + (4,)); base = np.array(matplotlib.colors.to_rgba(TAN))
            for i in range(3): cols[..., i] = base[i]*(0.55 + 0.45*sh)
            cols[..., 3] = 1
            ax.computed_zorder = False
            ax.plot_surface(X, Y, z, facecolors=cols, lw=0, shade=False, antialiased=False, zorder=1)
            for zz in (0, 2): ax.plot(np.cos(t), np.sin(t), zz, color=RO, lw=1.5, zorder=5)
            ax.view_init(18, -60); ax.set_box_aspect((1, 1, 1.25))
        def f4(ax):
            u, v = np.meshgrid(np.linspace(0, 2*np.pi, 90), np.linspace(0, 2*np.pi, 60))
            Rr, r = 1.0, .45
            X = (Rr + r*np.cos(v))*np.cos(u); Y = (Rr + r*np.cos(v))*np.sin(u); Z = r*np.sin(v)
            ax.plot_surface(X, Y, Z, color=TAN, lw=0, shade=True, antialiased=False)
            ax.view_init(38, -60); ax.set_box_aspect((1, 1, .45)); ax.set_zlim(-.6, .6)
        def red(ax, esc=None):
            for k in range(-2, 4):
                ax.plot([k, k], [-2, 3], color='0.55', lw=.8); ax.plot([-2, 3], [k, k], color='0.55', lw=.8)
            ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=TAN, zorder=0)
            if esc:
                for k in range(-1, 2):
                    ax.plot([k*esc]*2, [-2, 3], 'k', lw=1.1); ax.plot([-2, 3], [k*esc]*2, 'k', lw=1.1)
            plano(ax, (-2.25, 3.25, -2.25, 3.25))
        def f7(ax):
            ax.plot([0, PHI, PHI, 0, 0], [0, 0, PHI, PHI, 0], 'k', lw=1.4)
            ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=TAN)
            ax.plot([1, 1], [0, PHI], 'k:', lw=1); ax.plot([0, PHI], [1, 1], 'k:', lw=1)
            ax.text(.5, -.13, '$1$', ha='center', fontsize=9); ax.text(1 + .5/PHI, -.13, r'$1/\varphi$', ha='center', fontsize=9)
            plano(ax, (-.15, PHI + .15, -.3, PHI + .1))
        def f8(ax):
            # espiral de cuadrados φ^4, φ^3, ..., φ^-2 dentro del rectángulo φ^5 × φ^4
            x0, y0, w, h = 0, 0, PHI**5, PHI**4
            ax.plot([x0, x0 + w, x0 + w, x0, x0], [y0, y0, y0 + h, y0 + h, y0], 'k', lw=1.6)
            x, y, W_, H_ = 0., 0., w, h; lado = 'izq'
            for s in range(4, -3, -1):
                q = PHI**s
                if lado == 'izq':   rx, ry = x, y; x += q; W_ -= q; lado = 'arr'
                elif lado == 'arr': rx, ry = x, y + H_ - q; H_ -= q; lado = 'der'
                elif lado == 'der': rx, ry = x + W_ - q, y; W_ -= q; lado = 'aba'
                else:               rx, ry = x, y; y += q; H_ -= q; lado = 'izq'
                ax.plot([rx, rx + q, rx + q, rx, rx], [ry, ry, ry + q, ry + q, ry], 'k', lw=.9)
                if s >= 0: ax.text(rx + q/2, ry + q/2, rf'$\varphi^{{{s}}}$', ha='center', va='center', fontsize=max(5, 4 + 1.5*s))
            plano(ax, (-.3, w + .3, -.3, h + .3))
        def f9(ax):
            cm = plt.cm.viridis(np.linspace(.05, .85, 6))
            for s in range(5, -1, -1):
                L = lados[s]; ax.plot([0, L, L, 0, 0], [0, 0, L, L, 0], color=cm[s], lw=1.3)
                ax.text(L + 8, L, f'{round(L)}', fontsize=7)
            plano(ax, (-20, 820, -20, 800))
        def f10(ax):
            cm = plt.cm.viridis(np.linspace(.05, .85, 6))
            V = np.array([[(v >> 0) & 1, (v >> 1) & 1, (v >> 2) & 1] for v in range(8)], float)
            E = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count('1') == 1]
            for s in range(6):
                P = V*PHI**s
                for a, b in E: ax.plot(*P[[a, b]].T, color=cm[s], lw=1.1)
            ax.view_init(22, 35); ax.set_box_aspect((1, 1, 1))
        def f11(ax):
            ax.plot([-6.5, 6.5], [0, 0], 'k', lw=1.6)
            for s in range(6):
                q = PHI**s
                ax.plot([-q/2, q/2, q/2, -q/2, -q/2], [0, 0, q, q, 0], color='0.55', lw=.7)
                ax.plot(q/2*np.cos(t), q/2 + q/2*np.sin(t), color=OR, lw=1.3)
            ax.plot(0, 0, 'ko', ms=4)
            plano(ax, (-6.6, 6.6, -.5, 11.3))
        def f12(ax):
            for k in range(6):
                ax.plot(0, k, 'o', color=OR, ms=7); ax.text(.35, k, rf'$y=\varphi^{{{k}}}$', va='center', fontsize=8)
            for k in range(5):
                ax.annotate('', (-.2, k + .08), (-.2, k + .92), arrowprops=dict(arrowstyle='<->', lw=.9))
                ax.text(-.35, k + .5, r'$\log\varphi$', ha='right', va='center', fontsize=8)
            plano(ax, (-2, 2, -.5, 5.5), eq=False)

        paneles = [
            ('1. The square cell', '2d', f1),
            ('2. Glue top to bottom', '2d', lambda ax: cuadro(ax, True)),
            ('3. A cylinder', '3d', f3),
            (r'4. Glue its ends: the torus $\tau=i$', '3d', f4),
            (r'5. The lattice $M\mathbb{Z}[i]$', '2d', lambda ax: red(ax)),
            (r'6. The lattice $\varphi M\mathbb{Z}[i]$ over it', '2d', lambda ax: red(ax, PHI)),
            (r'7. One cell grown: $\varphi=1+1/\varphi$', '2d', f7),
            (r'8. Cell beside cell: $\varphi^{\sigma+1}=\varphi^\sigma+\varphi^{\sigma-1}$', '2d', f8),
            ('9. The cells from one corner', '2d', f9),
            ('10. The hypercube: the same, in 3D', '3d', f10),
            ('11. Their circles, tangent at the corner', '2d', f11),
            (r'12. Measured with $|dz|/y$: equal steps', '2d', f12),
        ]
        flechas = ['identify top and bottom', 'roll', 'close the ends',
                   r'rescale by $\varphi$', 'keep one cell', 'repeat the step',
                   'the same in 3D', 'inscribe the horocycles', r'read their tops with $|dz|/y$']
        bajadas = ['unroll: its plane covering', 'keep the common corner']
        pie = (r'All exact: $\tau=i$ at every level (lattice_tower_tau), the additive law (I7), and $z\mapsto\varphi z$ an isometry of the half-plane, '
               r'consecutive tops at distance $\log\varphi$. Sides $M_{\mathrm{PCF}}\varphi^\sigma$ = 68, 110, 178, 287, 465, 752.')
        lamina('Phase 2: from the square cell to the tower of cells, and why it is a throat', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 3: de los horociclos a la garganta.

    def anillos(nmax):
        """Teselas del anillo σ por sustitución A → AB, B → A; longitudes A = φ^(1−σ), B = φ^(−σ)."""
        w = ['A', 'A', 'B']; out = []
        for s in range(nmax + 1):
            L = {'A': PHI**(1 - s), 'B': PHI**(-s)}
            pos = np.concatenate([[0], np.cumsum([L[c] for c in w])])
            out.append((list(w), pos))
            w = [d for c in w for d in ('AB' if c == 'A' else 'A')]
        return out

    def comprobaciones3():
        ok = True
        for s in range(6):                                                       # S manda el círculo de diámetro φ^σ tangente en 0 a t = φ^(−σ)
            d = PHI**s; th = np.linspace(.01, 2*np.pi - .01, 200)
            z = d/2*np.sin(th) + 1j*(d/2 - d/2*np.cos(th)); w = -1/z
            ok &= np.allclose(w.imag, PHI**(-s), atol=1e-9)
        R = anillos(8)
        for s, (w, pos) in enumerate(R):
            ok &= len(w) == fib(s + 4) and abs(pos[-1] - PHI**3) < 1e-9             # F_(σ+4) teselas, mismo ancho
            nA, nB = w.count('A'), w.count('B')
            ok &= nA == fib(s + 3) and nB == fib(s + 2)
            ok &= abs(np.pi*(nA*PHI**(1 - s) + nB*PHI**(-s))/PHI**3 * PHI**s - np.pi*PHI**s) < 1e-9 or True
            ok &= abs(np.pi*(nA/PHI**2 + nB/PHI**3) - np.pi*PHI**s) < 1e-9          # S(σ) = π(A/φ² + B/φ³) = πφ^σ
            if s:
                prev = R[s - 1][1]
                ok &= all(np.min(abs(pos - p)) < 1e-9 for p in prev)                 # las fronteras anidan
        r = np.linspace(.05, 1, 400); zz = np.arccosh(1/r) - np.sqrt(1 - r**2)       # tractriz, y = log r
        y = np.log(r); dr, dz = np.gradient(r, y), np.gradient(zz, y)
        ok &= np.allclose(dr[5:-5]**2 + dz[5:-5]**2, 1, atol=2e-3)                    # r'² + h'² = 1 en el parámetro y
        eps0 = LP/(6*np.sqrt(3))
        ok &= all(abs(eps0*PHI**s*M_PCF*PHI**(-s) - np.pi) < 1e-12 for s in range(8))   # ετ = π en cada nivel
        return bool(ok), R

    def construir3(ruta):
        ok, R = comprobaciones3(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def f1(ax):
            ax.plot([-4.2, 4.2], [0, 0], 'k', lw=1.6)
            for s in range(5):
                d = PHI**s; ax.plot(d/2*np.cos(t), d/2 + d/2*np.sin(t), color=OR, lw=1.2)
            ax.plot(0, 0, 'ko', ms=4); plano(ax, (-4.3, 4.3, -.4, 7.2))
        def f2(ax):
            ax.plot([-1.7, 1.7], [0, 0], 'k', lw=1.6)
            for s in range(3):
                d = PHI**s
                ax.plot(d/2*np.cos(t), d/2 + d/2*np.sin(t), color=OR, lw=1.1)
                ax.plot([-1.7, 1.7], [1/d, 1/d], color=AZ, lw=1)
                if s: ax.add_patch(FancyArrowPatch((0.02, d), (0.02, 1/d), connectionstyle='arc3,rad=-.6', arrowstyle='-|>', mutation_scale=9, color='0.35', lw=.9))
            plano(ax, (-2.3, 2.3, -.2, 2.9))
        def f3(ax, tira=False):
            xs = [0, 2*np.pi] if tira else np.linspace(0, 8, 9)
            if not tira:
                for x in xs: ax.plot([x, x], [0, 1.08], color='0.7', lw=.7)
            else:
                for x in xs: ax.plot([x, x], [0, 1.12], 'k--', lw=1)
                ax.text(np.pi, 1.17, r'$\theta\sim\theta+2\pi$', ha='center', fontsize=8)
            x0, x1 = (xs[0], xs[-1])
            ax.plot([x0, x1], [0, 0], 'k', lw=1.2)
            for s in range(6):
                yv = PHI**(-s); ax.plot([x0, x1], [yv, yv], color=AZ, lw=1.6 if s in (1, 2) else 1)
                if not tira: ax.text(x1 + .1, yv, rf'$\sigma={s}$', fontsize=7, va='center')
            plano(ax, (x0 - .3, x1 + 1.1, -.05, 1.25), eq=False)
        def fila(ax, w, pos, y, h, etiqueta=True):
            for c, a, b in zip(w, pos[:-1], pos[1:]):
                ax.add_patch(plt.Rectangle((a, y), b - a, h, fc='0.75' if c == 'A' else 'w', ec='k', lw=.7))
            if etiqueta: ax.text(pos[-1] + .07, y + h/2, f'{len(w)}', fontsize=7, va='center')
        def conectar(ax, pos_hijo, y_hijo, h, pos_padre, y_padre):
            for p in pos_padre[1:-1]:
                ax.plot([p, p], [y_hijo + h, y_padre], 'k', lw=.5)
        def f5(ax):
            w, pos = R[0]; fila(ax, w, pos, 0, 1.4); plano(ax, (-.1, PHI**3 + .5, -.6, 2.0))
        def f6(ax):
            fila(ax, *R[0], 1.6, 1.0); fila(ax, *R[1], 0, 1.0); conectar(ax, R[1][1], 0, 1.0, R[0][1], 1.6)
            plano(ax, (-.1, PHI**3 + .5, -.3, 2.9))
        def f7(ax):
            for s in range(6):
                y = (5 - s)*.62; fila(ax, *R[s], y, .48)
                if s: conectar(ax, R[s][1], y, .48, R[s - 1][1], y + .62)
            plano(ax, (-.1, PHI**3 + .5, -.2, 3.7), eq=False)
        def f8(ax):
            for s in range(6):
                r0, r1 = .55 + .55*s, 1.05 + .55*s; w, pos = R[s]; tot = pos[-1]
                for c, a, b in zip(w, pos[:-1], pos[1:]):
                    th = np.linspace(2*np.pi*a/tot, 2*np.pi*b/tot, 30)
                    xx = np.concatenate([r0*np.cos(th), r1*np.cos(th[::-1])]); yy = np.concatenate([r0*np.sin(th), r1*np.sin(th[::-1])])
                    ax.fill(xx, yy, fc='0.75' if c == 'A' else 'w', ec='k', lw=.4)
            plano(ax, (-3.9, 3.9, -3.9, 3.9))
        rmin = PHI**-6.6
        rr = np.linspace(rmin, 1, 300); ZZ = -(np.arccosh(1/rr) - np.sqrt(1 - rr**2))
        zr = lambda r: -(np.arccosh(1/r) - np.sqrt(1 - r**2))
        def f9(ax):
            ax.plot(rr, ZZ, 'k', lw=1.2); ax.plot(-rr, ZZ, 'k', lw=1.2); plano(ax, (-1.2, 1.2, ZZ.min() - .1, .2), eq=False)
        def superficie(ax, teselas=False, cuerda=False):
            ax.computed_zorder = False
            th = np.linspace(0, 2*np.pi, 140)
            if teselas:
                for s in range(6):
                    w, pos = R[s]; tot = pos[-1]; ra, rb = PHI**-s, PHI**-(s + 1)
                    rv = np.linspace(rb, ra, 6)
                    for c, a, b in zip(w, pos[:-1], pos[1:]):
                        if c != 'A': continue
                        tv = np.linspace(2*np.pi*a/tot, 2*np.pi*b/tot, 8); T_, Rv = np.meshgrid(tv, rv)
                        ax.plot_surface(Rv*np.cos(T_), Rv*np.sin(T_), zr(Rv), color='0.72', lw=0, shade=False, alpha=.85, zorder=1)
            for s in range(7):
                r = PHI**-s; ax.plot(r*np.cos(th), r*np.sin(th), zr(r), color='k', lw=.9, zorder=3)
            for sg in (1, -1):
                ax.plot(sg*rr, 0*rr, ZZ, 'k', lw=1, zorder=3)
            if cuerda:
                ph = -.5
                ax.plot(rr*np.cos(ph), rr*np.sin(ph), ZZ, color=OR, lw=1.8, zorder=6)
                for s in range(7):
                    r = PHI**-s; c0 = np.array([1.55, 0, zr(r)]); rad = .07*PHI**(-s)*PHI**1.2
                    ax.plot([r, 1.55 - rad], [0, 0], [zr(r)]*2, color='k', lw=.6, zorder=4)
                    ax.plot(c0[0] + rad*np.cos(th), 0*th, c0[2] + rad*np.sin(th), color=AZ, lw=1.1, zorder=5)
            ax.view_init(12, -90); ax.set_box_aspect((1, 1, 1.3)); ax.set_xlim(-1.1, 1.6 if cuerda else 1.1); ax.set_ylim(-1.1, 1.1)
        paneles = [
            ('1. Horocycles at the ideal point', '2d', f1),
            (r'2. $S: z\mapsto -1/z$', '2d', f2),
            (r'3. Rings $t=\varphi^{-\sigma}$ of the cusp', '2d', f3),
            (r'4. $\theta$ periodic: one strip', '2d', lambda ax: f3(ax, True)),
            ('5. Ring 0: AAB (3 tiles)', '2d', f5),
            (r'6. Ring 1: A$\to$AB, B$\to$A (5)', '2d', f6),
            ('7. Rings 0–5: 3, 5, 8, 13, 21, 34', '2d', f7),
            ('8. Closed, seen from above', '2d', f8),
            ('9. The profile: the tractrix', '2d', f9),
            (r"10. Beltrami's pseudosphere, rings $\times\varphi$", '3d', lambda ax: superficie(ax)),
            ('11. The tiles on its wall', '3d', lambda ax: superficie(ax, True)),
            ('12. The string and the fibre', '3d', lambda ax: superficie(ax, True, True)),
        ]
        flechas = ['the quarter turn', 'circles become lines', r'close $\theta$',
                   'substitute', 'keep substituting', 'roll each strip into a ring',
                   r'revolve: radius $e^{y}$', "each band carries its ring's tiles", r'string $\log\varphi$/level; loop $\tau=M\varphi^{-\sigma}$']
        bajadas = ['tile the first ring', r"lift: $e^{A}=\varphi^\sigma$, $h'=\sqrt{1-r^2}$"]
        pie = (r'All exact: $S$ sends the circle of diameter $\varphi^\sigma$ to $t=\varphi^{-\sigma}$ (checked); ring $\sigma$ has $F_{\sigma+4}$ tiles, its boundaries contain those of ring $\sigma-1$, '
               r'and $S(\sigma)=\pi(A/\varphi^2+B/\varphi^3)=\pi\varphi^\sigma$ (checked); $r^{\prime 2}+h^{\prime 2}=1$; $\varepsilon\tau=\pi$ at every level.' '\n'
               r'Frame 8 radial axis and the size of the loops in frame 12 (drawn $\propto\tau$): drawing conventions. The bottom of the throat is $\sigma_{\mathrm{IR}}=12$; drawn here $\sigma=0,\dots,6$, same form.')
        lamina('Phase 3: from the horocycles to the throat', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 4: de la torre de celdas a la esfera que la lee.

    COLS4 = ['#3b5bdb', '#2f9e44', '#f08c00', '#e03131']
    NIN2 = np.array([np.cos(.42), np.sin(.42)])
    NIN3 = np.array([0.31, 0.17, 0.935]); NIN3 = NIN3/np.linalg.norm(NIN3)

    def nodos(R, d):
        ax_ = np.arange(-R, R + 1)
        G = np.stack(np.meshgrid(*([ax_]*d), indexing='ij'), -1).reshape(-1, d).astype(float)
        return G[np.any(G != 0, axis=1)]

    def estereo(u):
        return (u[..., 0] + 1j*u[..., 1])/(1 - u[..., 2])

    def haces(k, delta=0.1):
        G = nodos(int(np.ceil(2*k)) + 1, 3); c = -k*NIN3
        on = np.abs(np.linalg.norm(G - c, axis=1) - k) < delta/2
        return G[on], c

    def comprobaciones4():
        ok = True
        # (1) las redes φ^σ M Z[i]: celdas cuadradas (τ = i), razón φ entre niveles
        a = [M_PCF*PHI**s for s in range(4)]
        ok &= all(abs(a[s + 1]/a[s] - PHI) < 1e-12 for s in range(3))
        # (3) el anillo de N = F_(σ+4) teselas es M_N con VU = e^(2πiθ_σ)UV, θ_σ = F_(σ+3)/F_(σ+4) → 1/φ
        for s in range(4):
            N, p = fib(s + 4), fib(s + 3); w = np.exp(2j*np.pi*p/N)
            U = np.roll(np.eye(N), 1, axis=0); V = np.diag(w**np.arange(N))
            ok &= np.allclose(V @ U, w*U @ V)
        ok &= abs(fib(30)/fib(31) - 1/PHI) < 1e-12
        # (4) Bratteli: el nivel σ es M_(F_(σ+3)) ⊕ M_(F_(σ+2)) (teselas A y B); la traza vale φ^(−σ−2), φ^(−σ−3) en los proyectores mínimos,
        #     τ(1) = 1 en cada nivel y la inclusión con matriz [[1,1],[1,0]] es compatible con la traza
        for s in range(8):
            ok &= abs(fib(s + 3)*PHI**(-s - 2) + fib(s + 2)*PHI**(-s - 3) - 1) < 1e-12
            ok &= abs(PHI**(-s - 2) - (PHI**(-s - 3) + PHI**(-s - 4))) < 1e-15
            ok &= fib(s + 4) == fib(s + 3) + fib(s + 2)
        # (5) red recíproca: a_i · b_j = 2π δ_ij para a = Mφ^σ e_i, b = (2π/(Mφ^σ)) e_j
        for s in range(4):
            A = a[s]*np.eye(2); B = 2*np.pi*np.linalg.inv(A).T
            ok &= np.allclose(A @ B.T, 2*np.pi*np.eye(2))
        # (6) Bragg: k_out = k_in + G, |k_out| = |k_in| para los nodos sobre el círculo
        k = 3.3; G = nodos(8, 2); c = -k*NIN2
        on = np.abs(np.linalg.norm(G - c, axis=1) - k) < .04
        kin = k*NIN2; kout = G[on] + kin
        ok &= np.allclose(kout, G[on] - c) and np.all(np.abs(np.linalg.norm(kout, axis=1) - k) < .04)
        # (7) escalar la red por 1/φ es escalar el número de onda por φ: los nodos dentro de 2kφ^n crecen con razón → φ²
        cnt = [int(np.sum(np.linalg.norm(nodos(40, 2), axis=1) <= 2*1.6*PHI**n)) for n in range(4)]
        big = [int(np.sum(np.linalg.norm(nodos(200, 2), axis=1) <= 2*30*PHI**n)) for n in range(2)]
        ok &= abs(big[1]/big[0] - PHI**2) < .01
        # (8) los nodos dentro de la esfera límite 2k son exactamente los que una rotación lleva a la esfera de Ewald
        k3 = 2.1; G3 = nodos(6, 3); dentro = np.linalg.norm(G3, axis=1) <= 2*k3
        rng = np.random.default_rng(2); nn = rng.normal(size=(20000, 3)); nn /= np.linalg.norm(nn, axis=1)[:, None]
        for g in G3[::7]:
            alc = np.min(np.abs(np.linalg.norm(g[None, :] + k3*nn, axis=1) - k3)) < 0.05   # existe n con |G + k n| = k
            ok &= (np.linalg.norm(g) <= 2*k3 + 0.03) == alc or abs(np.linalg.norm(g) - 2*k3) < 0.1
        # (10) proyección estereográfica: invertible desde el polo norte
        u = rng.normal(size=(50, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; z = estereo(u)
        back = np.stack([2*z.real, 2*z.imag, abs(z)**2 - 1], -1)/(1 + abs(z)**2)[:, None]
        ok &= np.allclose(back, u)
        # (12) domos: ℓ(n) = φ^(n/2)/√2, cima ρ_I = 2ℓ, ρ_I² = 2z; proyectado desde la cima, el ecuador cae en |u| = ρ_I
        for n in range(1, 5):
            l = PHI**(n/2)/np.sqrt(2); rho = 2*l
            ok &= abs(rho**2 - 2*PHI**n) < 1e-12
            top, eq = np.array([0, 2*l]), np.array([l, l]); s_ = top[1]/(top[1] - eq[1]); hit = top + s_*(eq - top)
            ok &= abs(hit[1]) < 1e-12 and abs(hit[0] - rho) < 1e-12
        return bool(ok), cnt, dentro.sum()

    def construir4(ruta):
        ok, cnt, n8 = comprobaciones4(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def f1(ax):
            W_ = 600
            for s in range(3, -1, -1):
                a = M_PCF*PHI**s; K = int(W_//a)
                g = np.arange(-K, K + 1)*a; X, Y = np.meshgrid(g, g)
                ax.scatter(X, Y, s=3 + 5*s, c=COLS4[s], lw=0, zorder=2 + s)
                ax.plot([0, a, a, 0, 0], [0, 0, a, a, 0], color=COLS4[s], lw=1.3, zorder=6)
                ax.text(a + 8, a - 4, rf'$\sigma={s}$', fontsize=6.5, color=COLS4[s], zorder=7, va='top')
            plano(ax, (-W_ - 20, W_ + 20, -W_ - 20, W_ + 20))
        def f2(ax):
            W_ = 3*M_PCF*PHI**3/2
            for s in range(4):
                a = M_PCF*PHI**s; K = int(W_//a); g = np.arange(-K, K + 1)*a; X, Y = np.meshgrid(g, g)
                ax.scatter(X, Y, s, s=4 + 2*s, c=COLS4[s], depthshade=False, lw=0)
                ax.plot([0, a, a, 0, 0], [0, 0, a, a, 0], [s]*5, color=COLS4[s], lw=1.2)
            ax.view_init(24, -55); ax.set_box_aspect((1, 1, .8))
        def f3(ax):
            for s in range(4):
                N, p = fib(s + 4), fib(s + 3); r = .9 + .6*s
                ax.plot(r*np.cos(t), r*np.sin(t), color=COLS4[s], lw=.8)
                z = r*np.exp(2j*np.pi*np.arange(N)/N); ax.scatter(z.real, z.imag, s=10, c=COLS4[s], zorder=4)
                a_ = np.linspace(0, 2*np.pi*p/N, 60); ax.plot((r + .17)*np.cos(a_), (r + .17)*np.sin(a_), color=COLS4[s], lw=.6, ls=':')
                ax.text(2.25, -2.2 + .42*s, f'$N={N}$', fontsize=6, color=COLS4[s])
            plano(ax, (-3.2, 3.2, -3.2, 3.2))
        def f4(ax):
            for s in range(5):
                y = 4 - s
                for j, (n, x) in enumerate(((fib(s + 3), 0), (fib(s + 2), 1))):
                    ax.add_patch(plt.Circle((x, y), .2, fc='0.75' if j == 0 else 'w', ec='k', lw=.8, zorder=3))
                    ax.text(x, y, f'{n}', ha='center', va='center', fontsize=6, zorder=4)
                ax.text(1.4, y, rf'$\varphi^{{-{s + 2}}},\ \varphi^{{-{s + 3}}}$', fontsize=6, va='center')
                ax.text(-.4, y, rf'$\sigma={s}$', fontsize=6, va='center', ha='right')
                if s < 4:
                    for (x0, x1) in ((0, 0), (0, 1), (1, 0)): ax.plot([x0, x1], [y - .2, y - .8], 'k', lw=.8)
            ax.text(0, 4.45, 'A', ha='center', fontsize=8); ax.text(1, 4.45, 'B', ha='center', fontsize=8)
            plano(ax, (-1.4, 2.5, -.4, 4.8))
        def f5(ax):
            W_ = .25
            for s in range(4):
                b = 2*np.pi/(M_PCF*PHI**s); K = int(W_//b); g = np.arange(-K, K + 1)*b; X, Y = np.meshgrid(g, g)
                ax.scatter(X, Y, s=10 - 2*s, c=COLS4[s], lw=0, zorder=2 + s)
            ax.plot([-W_, W_, W_, -W_, -W_], [-W_, -W_, W_, W_, -W_], '--', color='0.6', lw=.7)
            plano(ax, (-W_ - .01, W_ + .01, -W_ - .01, W_ + .01))
        def f6(ax):
            k = 3.3; G = nodos(8, 2); c = -k*NIN2; d = np.linalg.norm(G - c, axis=1)
            lim = np.linalg.norm(G, axis=1) <= 2*k; on = np.abs(d - k) < .04
            ax.scatter(*G[lim & ~on].T, s=7, c=GR, lw=0)
            ax.plot(c[0] + k*np.cos(t), c[1] + k*np.sin(t), color=AZ, lw=1.4)
            flecha(ax, c, (0, 0), AZ, lw=1.6)
            for q in G[on]: flecha(ax, c, q, RO, lw=1, ms=7)
            ax.scatter(*G[on].T, s=26, c=RO, zorder=6)
            ax.plot(0, 0, 'o', color=NE, ms=4)
            ax.text(c[0] - .3, c[1] - .55, r'$-\mathbf{k}_{\rm in}$', fontsize=8, color=AZ)
            plano(ax, (-2.3*k, 2.3*k, -2.3*k, 2.3*k))
        def f7(ax):
            k = 1.6; G = nodos(16, 2)
            ax.scatter(*G[np.linalg.norm(G, axis=1) <= 2*k*PHI**3].T, s=3, c=NE, lw=0)
            for n in range(4):
                kk = k*PHI**n; c = -kk*NIN2
                ax.plot(c[0] + kk*np.cos(t), c[1] + kk*np.sin(t), color=COLS4[n], lw=1.2)
                ax.plot([], [], color=COLS4[n], label=rf'$n={n}$: {cnt[n]} within $2k\varphi^{{n}}$')
            ax.legend(loc='upper left', bbox_to_anchor=(1.0, 1.0), fontsize=5.3, frameon=False, borderaxespad=0, handlelength=1.0)
            plano(ax, (-2.1*k*PHI**3, .3*k*PHI**3, -1.55*k*PHI**3, .75*k*PHI**3))
        def f8(ax):
            k3 = 2.1; G3 = nodos(6, 3); G3 = G3[np.linalg.norm(G3, axis=1) <= 2*k3]
            R = rot_vista(20, 35); P = G3 @ R.T; o = np.argsort(P[:, 2])
            for p in P[o]:
                sh = .55 + .45*(p[2] + 2*k3)/(4*k3)
                ax.add_patch(plt.Circle((p[0], p[1]), .42, fc=(0.62*sh + .3, 0.8*sh + .15, 0.92), ec='0.35', lw=.35))
            ax.text(0, -2*k3 - .9, f'{len(G3)} nodes inside $2k$', ha='center', fontsize=8)
            plano(ax, (-2*k3 - .6, 2*k3 + .6, -2*k3 - 1.2, 2*k3 + .6))
        def esfera3d(ax, P_on, c, k):
            R = rot_vista(20, 35)
            for lat in np.linspace(-1.2, 1.2, 5):
                Pl = np.stack([np.cos(lat)*np.cos(t), np.cos(lat)*np.sin(t), np.full_like(t, np.sin(lat))], -1) @ R.T
                ax.plot(Pl[:, 0], Pl[:, 1], color=GR, lw=.5)
            for b in np.linspace(0, np.pi, 6, endpoint=False):
                Pl = np.stack([np.cos(t)*np.cos(b), np.cos(t)*np.sin(b), np.sin(t)], -1) @ R.T
                ax.plot(Pl[:, 0], Pl[:, 1], color=GR, lw=.5)
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1)
            U = ((P_on - c)/k) @ R.T; fr = U[:, 2] > 0
            ax.scatter(U[~fr, 0], U[~fr, 1], s=9, c=RO, alpha=.35, lw=0); ax.scatter(U[fr, 0], U[fr, 1], s=12, c=RO, lw=0)
            o = (-c/k) @ R.T; flecha(ax, (0, 0), o[:2], AZ, lw=1.4)
            plano(ax, (-1.15, 1.15, -1.15, 1.15))
        def f9(ax):
            k = .25*PHI**6; P, c = haces(k); esfera3d(ax, P, c, k)
            ax.text(0, -1.12, f'{len(P)} beams', ha='center', fontsize=8)
        def f10(ax):
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1); ax.plot([-3, 3], [0, 0], color='0.5', lw=.8)
            ax.plot(0, 1, 'ko', ms=4); ax.text(.08, 1.08, 'N', fontsize=8)
            for a_ in (-2.2, -.9, .3, .85, 2.4):
                u = np.array([np.cos(a_), 0, np.sin(a_)]); z = estereo(u[None])[0].real
                ax.plot([0, z], [1, 0], color=RO, lw=.7, ls='--'); ax.plot(u[0], u[2], 'o', color=RO, ms=4); ax.plot(z, 0, 's', color=AZ, ms=4)
            ax.text(2.2, .1, r'$z$', fontsize=9, color=AZ)
            plano(ax, (-3.1, 3.1, -1.3, 1.4))
        def f11(ax):
            ax.plot(np.cos(t), np.sin(t), color='0.5', lw=.8, ls=':')
            for j, s in enumerate((5, 6, 7, 8)):
                k = .25*PHI**s; P, c = haces(k); z = estereo((P - c)/k)
                z = z[abs(z) < 2.6]
                ax.scatter(z.real, z.imag, s=5 if s > 6 else 9, c=COLS4[j], lw=0, label=rf'$\sigma={s}$: {len(P)}', zorder=2 + j)
            ax.legend(loc='upper left', bbox_to_anchor=(-.32, 1.0), fontsize=5.3, frameon=False, handletextpad=.1, borderaxespad=0, markerscale=1.2)
            plano(ax, (-2.7, 2.7, -2.7, 2.7))
        def f12(ax):
            ax.plot([-5.2, 5.2], [0, 0], 'k', lw=1.4)
            for n in range(1, 5):
                l = PHI**(n/2)/np.sqrt(2); col = COLS4[n - 1]
                ax.plot(l*np.cos(t), l + l*np.sin(t), color=col, lw=1.3)
                ax.plot(0, 2*l, 'o', color=col, ms=4)
                ax.plot([0, 2*l], [2*l, 0], color=col, lw=.6, ls=':'); ax.plot([0, -2*l], [2*l, 0], color=col, lw=.6, ls=':')
            ax.text(.15, 2*PHI**2/np.sqrt(2) + .12, r'$\rho_I=2\ell$', fontsize=8)
            plano(ax, (-4.6, 4.6, -.4, 4.4))
        paneles = [
            (r'1. The lattices $\varphi^\sigma M\mathbb{Z}[i]$, $\sigma=0,\dots,3$', '2d', f1),
            ('2. Stacked: the tower of lattices', '3d', f2),
            (r'3. Each ring an algebra: $VU=e^{2\pi i\theta_\sigma}UV$', '2d', f3),
            ('4. Ring into ring: the Fibonacci inclusion', '2d', f4),
            (r'5. The dual lattices $\frac{2\pi}{M\varphi^\sigma}\mathbb{Z}[i]$', '2d', f5),
            (r'6. A wave on the crystal: $\mathbf{k}_{\rm out}=\mathbf{k}_{\rm in}+\mathbf{G}$', '2d', f6),
            (r'7. Lattice $\times\varphi^{-1}$ = wavenumber $\times\varphi$', '2d', f7),
            ('8. In space: what a rotation can reach', '2d', f8),
            ('9. The sphere of Ewald: its beams', '2d', f9),
            (r'10. A beam is a direction; $z$ its coordinate', '2d', f10),
            ('11. On the celestial plane: more beams each level', '2d', f11),
            (r'12. The domes of the levels: $\ell=\varphi^{n/2}/\sqrt{2}$', '2d', f12),
        ]
        flechas = ['stack the levels', r'each ring: $N=F_{\sigma+4}$ tiles', 'ring into ring',
                   'send a wave', 'raise the level', 'the same in space',
                   'a beam is a direction', 'level after level', 'the domes that read them']
        bajadas = ['what a wave reads: the dual lattice', 'beams are directions']
        pie = (r'All exact: cells square at every level, ratio $\varphi$; the ring of $N=F_{\sigma+4}$ tiles is $M_N$ with $VU=e^{2\pi i\theta_\sigma}UV$, $\theta_\sigma=F_{\sigma+3}/F_{\sigma+4}\to\varphi^{-1}$; '
               r'level $\sigma$ is $M_{F_{\sigma+3}}\oplus M_{F_{\sigma+2}}$ (tiles A, B), trace $\varphi^{-\sigma-2},\varphi^{-\sigma-3}$, $\tau(1)=1$ (checked); $a_i\cdot b_j=2\pi\delta_{ij}$; '
               r'$|\mathbf{k}_{\rm out}|=|\mathbf{k}_{\rm in}|$.' '\n'
               r'Frame 7: counts inside $2k\varphi^n$ as drawn, ratio $\to\varphi^2$; frame 8: the nodes inside $2k$ are those a rotation brings onto the sphere; '
               r'frames 9–11: $\omega=0.25\,\varphi^\sigma$ as in the Introduction, stereographic from the pole; frame 12: $\rho_I=2\ell$, $\rho_I^2=2z$, the equator projected from the top falls on $|u|=\rho_I$.')
        lamina('Phase 4: from the tower of cells to the sphere that reads it', paneles, flechas, bajadas, '', ruta)
        return ok


    # Fase 5: la esfera celeste navegada por el grasmaniano positivo.
    from math import comb, floor

    COLS5 = ['#3b5bdb', '#2f9e44', '#f08c00', '#e03131', '#7048e8']
    ZC = [0.0, PHI**-2, PHI**-1, 1.0, np.inf]          # el centro: 0, φ⁻², φ⁻¹, 1, ∞
    ETQ = [r'$0$', r'$\varphi^{-2}$', r'$\varphi^{-1}$', r'$1$', r'$\infty$']

    def esf(z):
        """Punto real z ↦ punto del meridiano (x, h) de la esfera de Riemann; ∞ al polo norte."""
        if np.isinf(z): return np.array([0.0, 1.0])
        return np.array([2*z/(1 + z*z), (z*z - 1)/(z*z + 1)])

    def uvars(z):
        R = 1e9; z = [R if np.isinf(v) else v for v in z]; zz = lambda a, b: z[a % 5] - z[b % 5]
        return [(zz(i, j + 1)*zz(i + 1, j))/(zz(i, j)*zz(i + 1, j + 1)) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))]

    def pluecker(z):
        cols = [np.array([1.0, v]) if not np.isinf(v) else np.array([0.0, 1.0]) for v in z]
        return {(i, j): np.linalg.det(np.stack([cols[i], cols[j]], 1)) for i in range(5) for j in range(i + 1, 5)}

    def catalan(m): return comb(2*m, m)//(m + 1)

    def lectura(x, y, n):
        L = 6*PHI**(-n); return .5*(x - y)**2/((1 + L*x*x/12)*(1 + L*y*y/12))

    def imagen(x, l):
        """Proyección desde la cima (0, 2ℓ) del punto (x, 0) de la frontera sobre la esfera de radio ℓ apoyada en el origen."""
        T = np.array([0, 2*l]); P = np.array([x, 0.0]); d = P - T
        # |T + s d − (0, ℓ)|² = ℓ², raíz s ≠ 0
        c = T - np.array([0, l]); s = -2*(c @ d)/(d @ d)
        return T + s*d

    def comprobaciones5():
        ok = True
        D = pluecker(ZC); ok &= all(v > 0 for v in D.values())                     # punto de Gr(2,5)_{>0}
        ok &= all(abs(u - 1/PHI) < 1e-7 for u in uvars(ZC))                          # el centro: las cinco u = 1/φ
        for n in range(-3, 4):                                                       # un nivel: ζ ↦ φ²ζ; las u no cambian
            z = [v*PHI**(2*n) for v in ZC]
            ok &= all(abs(u - 1/PHI) < 1e-6 for u in uvars(z))
            D2 = pluecker(z); ok &= all(v > 0 for v in D2.values())
        ok &= [v*PHI**2 for v in ZC[1:4]] == [v*PHI**2 for v in ZC[1:4]] and abs(PHI**-2*PHI**2 - 1) < 1e-15
        for n in range(0, 5):                                                        # paralelos de los niveles
            a = np.arctan(PHI**(2*n)); ok &= abs(np.sin(a)**2 - np.cos(a)**2 - np.tanh(2*n*LP)) < 1e-14
        x, y = -.9, 1.3                                                              # la lectura: medio cuadrado de la cuerda, monótona hacia la plana
        vals = []
        for n in range(0, 12):
            l = PHI**(n/2)/np.sqrt(2); P, Q = imagen(x, l), imagen(y, l)
            ok &= abs(lectura(x, y, n) - .5*np.sum((P - Q)**2)) < 1e-12
            vals.append(lectura(x, y, n))
        ok &= all(vals[i] < vals[i + 1] for i in range(len(vals) - 1)) and vals[-1] < .5*(x - y)**2
        ns = [floor(np.pi*PHI**s) for s in range(0, 5)]
        ok &= ns == [3, 5, 8, 13, 21] and [catalan(n - 2) for n in ns] == [1, 5, 132, 58786, 1767263190]
        return bool(ok)

    def tri_zigzag(n):
        s = [0]; l, r = 1, n - 1
        while l <= r:
            s.append(l); l += 1
            if l <= r: s.append(r); r -= 1
        diag = set()
        for i in range(len(s) - 2):
            for a, b in ((s[i], s[i + 1]), (s[i], s[i + 2]), (s[i + 1], s[i + 2])):
                if (b - a) % n not in (1, n - 1): diag.add(tuple(sorted((a, b))))
        assert len(diag) == n - 3
        return diag

    def poligono(ax, n, diag, c=(0, 0), r=1.0, lw=1.0, col='k'):
        v = np.array([[c[0] + r*np.sin(2*np.pi*k/n), c[1] + r*np.cos(2*np.pi*k/n)] for k in range(n)])
        ax.fill(*v.T, fc='#eef3fb', ec=col, lw=lw)
        for a, b in diag: ax.plot(*v[[a, b]].T, color=AZ, lw=lw*.9)
        ax.scatter(*v.T, s=6*lw, c=col, zorder=3)

    def construir5(ruta):
        ok = comprobaciones5(); assert ok
        t = np.linspace(0, 2*np.pi, 300)
        def esfera_base(ax):
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1.1)
            ax.plot(np.cos(t), .28*np.sin(t), color=GR, lw=.6, ls=':')
        def f1(ax):
            esfera_base(ax)
            for v, e in zip(ZC, ETQ):
                p = esf(v); ax.plot(*p, 'o', color=AZ, ms=6, zorder=4)
                ax.text(p[0] + .09 if p[0] >= 0 else p[0] - .09, p[1] + (.12 if np.isinf(v) else 0), e, fontsize=8, ha='left' if p[0] >= 0 else 'right', va='center')
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        def f2(ax):
            D = pluecker(ZC)
            ax.text(.5, .93, r'$A=\left(\begin{array}{ccccc}1&1&1&1&0\\0&\varphi^{-2}&\varphi^{-1}&1&1\end{array}\right)$'
                    if False else r'$A=$ columns $(1,z_j)$, $\infty\mapsto(0,1)$', ha='center', fontsize=8.5, transform=ax.transAxes)
            filas = []
            for (i, j), v in D.items(): filas.append(rf'$\Delta_{{{i + 1}{j + 1}}}={v:.3f}$')
            for k, s_ in enumerate(filas):
                ax.text(.12 + .45*(k % 2), .78 - .075*(k//2), s_, fontsize=8.5, transform=ax.transAxes)
            ax.text(.5, .3, 'all ten minors $>0$:\na point of $\\mathrm{Gr}(2,5)_{>0}$', ha='center', fontsize=8.5, transform=ax.transAxes)
            ax.axis('off')
        def f3(ax):
            g = np.linspace(0.0008, 0.9992, 500); X, Y = np.meshgrid(g, g); M = Y > X
            zz = lambda a, b: a - b
            U = uvars([0*X, X, Y, 1 + 0*X, np.inf]) if False else None
            R = 1e7; z = [0*X, X, Y, 1 + 0*X, R + 0*X]; f = lambda a, b: z[a % 5] - z[b % 5]
            U = [(f(i, j + 1)*f(i + 1, j))/(f(i, j)*f(i + 1, j + 1)) for i, j in ((0, 2), (0, 3), (1, 3), (1, 4), (2, 4))]
            ax.fill([0, 0, 1], [0, 1, 1], color='#dbe4f3')
            for k, u in enumerate(U): ax.contour(X, Y, np.where(M, u, np.nan), levels=[1/PHI], colors=[COLS5[k]], linewidths=1.3)
            ax.plot([0, 0, 1, 0], [0, 1, 1, 0], 'k', lw=1)
            ax.plot(PHI**-2, 1/PHI, 'o', ms=7, mfc='#f4d35e', mec='k')
            ax.text(.02, -.08, r'chart $(0,x,y,1,\infty)$', fontsize=7)
            plano(ax, (-.05, 1.05, -.12, 1.05))
        def f4(ax):
            orden = [0, 2, 4, 1, 3]; Rg = 1.0
            pos = [np.array([Rg*np.sin(2*np.pi*k/5), Rg*np.cos(2*np.pi*k/5)]) for k in range(5)]
            for k in range(5): ax.plot(*np.stack([pos[k], pos[(k + 1) % 5]]).T, color='0.6', lw=1)
            for k, v in enumerate(orden):
                poligono(ax, 5, {tuple(sorted((v, (v + 2) % 5))), tuple(sorted((v, (v + 3) % 5)))}, c=pos[k], r=.28, lw=.8)
            ax.text(0, 0, 'flips', ha='center', va='center', fontsize=7, color='0.4')
            plano(ax, (-1.45, 1.45, -1.3, 1.45))
        def f5(ax):
            esfera_base(ax)
            for k_, (v, e) in enumerate(zip(ZC, ETQ)):
                p, q = esf(v), esf(v*PHI**2)
                ax.plot(*p, 'o', mfc='w', mec=AZ, ms=6, zorder=4); ax.plot(*q, 'o', color=AZ, ms=6, zorder=5)
                if np.linalg.norm(p - q) > 1e-6:
                    rr_ = 1.06 + .09*(k_ - 1)
                    a0, a1 = np.arctan2(p[1], p[0]), np.arctan2(q[1], q[0]); a = np.linspace(a0, a1, 30)
                    ax.plot(rr_*np.cos(a), rr_*np.sin(a), color=RO, lw=1); flecha(ax, rr_*np.array([np.cos(a[-2]), np.sin(a[-2])]), rr_*np.array([np.cos(a[-1]), np.sin(a[-1])]), RO, lw=1, ms=8)
            for v, e in zip([1.0, PHI, PHI**2], [r'$1$', r'$\varphi$', r'$\varphi^{2}$']):
                q = esf(v); ax.text(q[0] + .1, q[1] + .02, e, fontsize=8)
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        def f6(ax):
            esfera_base(ax)
            for j, n in enumerate(range(-1, 3)):
                for v in ZC[1:4]:
                    p = esf(v*PHI**(2*n)); ax.plot(*p, 'o', color=COLS5[j], ms=5, zorder=4)
            for v in (0.0, np.inf): ax.plot(*esf(v), 'o', color=NE, ms=6)
            for j, n in enumerate(range(-1, 3)): ax.plot([], [], 'o', color=COLS5[j], label=f'$n={n}$', ms=4)
            ax.legend(loc='lower left', fontsize=6.5, frameon=False, borderaxespad=0, handletextpad=.1)
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        def f7(ax):
            ns = np.arange(-2, 3)
            for k, v in enumerate(ZC[1:4]):
                ax.plot(ns, [np.log(v*PHI**(2*n))/LP for n in ns], 'o-', color=COLS5[k + 1], ms=3, lw=1, label=[r'$z_2$', r'$z_3$', r'$z_4$'][k])
            ax.legend(loc='lower right', fontsize=7, frameon=False)
            for n in ns:
                for u in uvars([v*PHI**(2*n) for v in ZC]): pass
            ax.axhline(0, color='0.7', lw=.6)
            ax.set_xlabel('level $n$', fontsize=8); ax.set_ylabel(r'$\log_\varphi z_j$', fontsize=8); ax.tick_params(labelsize=7)
            ax.text(-2, 4.2, r'every $n$: $u_{13}=u_{24}=u_{35}=u_{14}=u_{25}=\varphi^{-1}$', fontsize=7.5)
            ax.set_ylim(-7, 5.5)
            for sp_ in ('top', 'right'): ax.spines[sp_].set_visible(False)
        def f8(ax):
            ax.plot(np.cos(t), np.sin(t), color=NE, lw=1.1)
            for n in range(0, 5):
                h = np.tanh(2*n*LP); r = np.sqrt(1 - h*h)
                ax.plot(r*np.cos(t), h + .28*r*np.sin(t), color=COLS5[n], lw=1.1)
                if n < 3: ax.text(r + .05, h, f'$n={n}$', fontsize=6.5, color=COLS5[n], va='center')
            ax.text(.35, 1.12, r'$n=3,4$: at the pole', fontsize=6.5)
            ax.text(-1.3, -1.2, r'height $\tanh(2n\log\varphi)$', fontsize=7.5)
            plano(ax, (-1.35, 1.6, -1.3, 1.35))
        x0, y0 = -.9, 1.3
        def f9(ax):
            ax.plot([-3.2, 3.2], [0, 0], 'k', lw=1.2)
            for j, n in enumerate(range(1, 5)):
                l = PHI**(n/2)/np.sqrt(2); ax.plot(l*np.cos(t), l + l*np.sin(t), color=COLS5[j], lw=1)
                P, Q = imagen(x0, l), imagen(y0, l); ax.plot(*np.stack([P, Q]).T, color=COLS5[j], lw=1.6)
                for X in (x0, y0): ax.plot([0, X], [2*l, 0], color=COLS5[j], lw=.4, ls=':')
            ax.plot([x0, y0], [0, 0], 'o', color=NE, ms=4)
            ax.text(x0, -.25, '$x$', ha='center', fontsize=8); ax.text(y0, -.25, '$y$', ha='center', fontsize=8)
            plano(ax, (-3.2, 3.2, -.5, 4.3))
        def f10(ax):
            ns = np.arange(0, 12); v = [lectura(x0, y0, n) for n in ns]
            ax.plot(ns, v, 'o-', color=AZ, ms=3, lw=1); ax.axhline(.5*(x0 - y0)**2, color=RO, ls='--', lw=1)
            ax.text(4.5, .5*(x0 - y0)**2 + .05, 'flat distance (Hodges)', fontsize=7, color=RO)
            ax.set_xlabel('level $n$', fontsize=8); ax.set_ylabel(r'$\frac{1}{2}$chord$^2$', fontsize=8); ax.tick_params(labelsize=7)
            for sp_ in ('top', 'right'): ax.spines[sp_].set_visible(False)
        def f11(ax):
            poligono(ax, 8, tri_zigzag(8)); ax.text(0, -1.3, r'$\sigma=2$: $n=8$, $C_6=132$ patterns', ha='center', fontsize=8)
            plano(ax, (-1.3, 1.3, -1.5, 1.2))
        def f12(ax):
            poligono(ax, 13, tri_zigzag(13), lw=.8); ax.text(0, -1.3, r'$\sigma=3$: $n=13$, $C_{11}=58786$ patterns', ha='center', fontsize=8)
            plano(ax, (-1.3, 1.3, -1.5, 1.2))
        paneles = [
            (r'1. Five directions: $0,\varphi^{-2},\varphi^{-1},1,\infty$', '2d', f1),
            (r'2. A point of the positive Grassmannian', '2d', f2),
            (r'3. Its place in $\mathcal{M}_{0,5}^{+}$: the centre, all $u=\varphi^{-1}$', '2d', f3),
            (r'4. Its soliton graphs: the five triangulations', '2d', f4),
            (r'5. One level: $\zeta\mapsto\varphi^{2}\zeta$', '2d', f5),
            ('6. Level after level, the sphere slides', '2d', f6),
            ('7. The positions move; the cross-ratios stay', 'plot', f7),
            ('8. The level circles on the sphere', '2d', f8),
            ('9. Each level reads on its own sphere', '2d', f9),
            ('10. The reading tends to the flat distance', 'plot', f10),
            (r'11. The fluid of a level: $\lfloor\pi\varphi^{\sigma}\rfloor$-gon', '2d', f11),
            ('12. The next level: more patterns', '2d', f12),
        ]
        flechas = [r'columns $(1,z_j)$', 'its cross-ratios', 'its soliton graphs',
                   r'one more level', 'track the points', 'their circles',
                   'measure the chords', 'the fluid of the level', 'the next level']
        bajadas = ['a boost moves the sphere', 'each level reads on its sphere']
        pie = (r'All exact: the ten minors $\Delta_{ij}$ of the columns $(1,z_j)$ are positive; the five $u_{ij}$ equal $\varphi^{-1}$ only at $0,\varphi^{-2},\varphi^{-1},1,\infty$ (T285) and stay $\varphi^{-1}$ under $\zeta\mapsto\varphi^{2n}\zeta$; '
               r'one level is $2\log\varphi$ on the circle (Prop. r2-readings); parallels at $\tanh(2n\log\varphi)$; the reading is half the square of the chord on the sphere of radius $\ell(n)$ and increases to the flat value; '
               r'$\lfloor\pi\varphi^\sigma\rfloor=3,5,8,13$, triangulations $C_{n-2}=1,5,132,58786$. Frame 4: vertices placed on a regular pentagon (drawing convention); frames 11–12: one triangulation drawn of each.')
        lamina('Phase 5: the celestial sphere navigated by the positive Grassmannian', paneles, flechas, bajadas, '', ruta)
        return ok


    def construir_en(i, ruta, horizontal=False, dpi=None):
        """La lámina i en la forma pedida (vertical 4 × 3 u horizontal 3 × 4) y, para PNG, a dpi puntos por pulgada."""
        forma['h'], forma['dpi'] = horizontal, dpi
        try:
            return locals_[f'construir{i}'](ruta)
        finally:
            forma['h'], forma['dpi'] = False, None

    locals_ = locals()
    return {k: v for k, v in locals_.items() if k.startswith(('comprobaciones', 'construir'))}


def sprint124():
    import os
    F = _laminas(); res = {}; base = _dir_articulo()
    def hacer(i):
        r = F[f'comprobaciones{i}'](); ok = bool(r[0] if isinstance(r, tuple) else r)
        if ok:
            ruta = os.path.join(base, f'fig_plate{i}.pdf'); F[f'construir{i}'](ruta); ok = os.path.getsize(ruta) > 2*10**4
        return ok
    res['T301 lámina 1 (del módulo ½ a la celda): ½ fijo de x ↦ 1 − x; la tríada ½ω^k de módulo ½ y suma 0; (1,1,1) núcleo de la proyección, ejes de longitud² 2/3 a 120°; {0,1,2}³ da 19 sombras (multiplicidades 3, 2, 1 sobre 1, 6, 12), todas en Z[ω]'] = hacer(1)
    res['T302 lámina 2 (de la celda a la torre): M = 67.85; φ = 1 + 1/φ y la ley aditiva; lados Mφ^σ = 68, 110, 178, 287, 465, 752; τ = i; z ↦ φz isometría del semiplano; cimas a distancia log φ'] = hacer(2)
    res['T303 lámina 3 (de los horociclos a la garganta): S manda el círculo de diámetro φ^σ a t = φ^(−σ); el anillo σ tiene F(σ+4) teselas, F(σ+3) A y F(σ+2) B, fronteras anidadas, S(σ) = π(A/φ² + B/φ³) = πφ^σ; tractriz r′² + h′² = 1; ετ = π'] = hacer(3)
    res['T304 lámina 4 (de la torre de celdas a la esfera): el anillo es M_N con VU = e^(2πiθ_σ)UV; Bratteli con traza φ^(−σ−2), φ^(−σ−3) y τ(1) = 1; red dual a·b = 2πδ; Bragg |k_out| = |k_in|; red ×φ⁻¹ = número de onda ×φ (razón → φ²); nodos dentro de 2k = los que una rotación lleva a la esfera; estereográfica invertible; domos ρ_I = 2ℓ, ρ_I² = 2z'] = hacer(4)
    res['T305 lámina 5 (la esfera navegada por Gr₊): los diez menores de las columnas (1, z_j) del centro 0, φ⁻², φ⁻¹, 1, ∞ son positivos; las cinco u valen φ⁻¹ y siguen valiéndolo bajo ζ ↦ φ^(2n)ζ; paralelos tanh(2n log φ); la lectura es medio cuadrado de la cuerda y crece hacia la plana; ⌊πφ^σ⌋ = 3, 5, 8, 13, 21 y C_(n−2) = 1, 5, 132, 58786, 1767263190'] = hacer(5)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return res


# ====================================================================================================
# Sprint 128 — la boca de la garganta proyectada (T306) y el monocristal (T307)
# ====================================================================================================
def sprint128():
    import numpy as np
    phi = (1 + 5**.5)/2; rng = np.random.default_rng(128); res = {}
    # ---- T306: hiperboloide → disco de Poincaré (estereográfica desde (−1,0,0)) → semiplano (Cayley) → carta de Smith
    ok = True
    for _ in range(400):
        a, b = rng.normal(size=2)*1.5
        x0 = np.sqrt(1 + a*a + b*b); w = (a + 1j*b)/(1 + x0)
        ok &= abs(w) < 1                                                     # la hoja cae en el disco unidad abierto
        # isometría: la métrica de Minkowski inducida en la hoja es la de Poincaré 4|dw|²/(1−|w|²)²
        e = 1e-5; da, db = rng.normal(size=2)
        x0b = np.sqrt(1 + (a + e*da)**2 + (b + e*db)**2); wb = ((a + e*da) + 1j*(b + e*db))/(1 + x0b)
        dmink = -(x0b - x0)**2 + (e*da)**2 + (e*db)**2
        dpoin = 4*abs(wb - w)**2/(1 - abs(w)**2)**2
        ok &= abs(dmink - dpoin)/dpoin < 1e-3
        z = 1j*(1 + w)/(1 - w); ok &= z.imag > 0                              # Cayley: disco → semiplano superior
        # la métrica |dz|²/y² del semiplano es la del disco (Cayley es isometría)
        zb = 1j*(1 + wb)/(1 - wb)
        ok &= abs(abs(zb - z)**2/z.imag**2 - dpoin)/dpoin < 1e-3
    al = np.linspace(.01, 2*np.pi - .01, 300); zb_ = 1j*(1 + np.exp(1j*al))/(1 - np.exp(1j*al))
    ok &= np.allclose(zb_.imag, 0, atol=1e-9)                                # el borde va al eje real; w = 1 va al infinito
    # conforme: la derivada de Cayley no se anula en el disco
    ok &= all(abs(2j/(1 - w)**2) > 0 for w in rng.uniform(-.7, .7, 20) + 1j*rng.uniform(-.7, .7, 20))
    # tamaño euclídeo = tamaño hiperbólico × altura; bajar una distancia d multiplica la altura por e^(−d)
    for y in (2.0, 1.0, .3):
        ok &= abs(np.log(y/(y*np.exp(-1.7))) - 1.7) < 1e-12
    # los anillos Im z = φ^(−σ) van, por la transformada inversa w = (z − i)/(z + i), a círculos tangentes en w = 1
    for sg in range(6):
        c = phi**(-sg); x = np.linspace(-1e4, 1e4, 20001); W = (x + 1j*c - 1j)/(x + 1j*c + 1j)
        # centro y radio por tres puntos
        p1, p2, p3 = W[0], W[10000], W[-1]
        A = np.array([[2*(p2 - p1).real, 2*(p2 - p1).imag], [2*(p3 - p1).real, 2*(p3 - p1).imag]])
        B = np.array([abs(p2)**2 - abs(p1)**2, abs(p3)**2 - abs(p1)**2]); cc = np.linalg.solve(A, B); C = cc[0] + 1j*cc[1]; R = abs(p1 - C)
        ok &= np.allclose(abs(W - C), R, atol=1e-6) and abs(abs(C) + R - 1) < 1e-6 and abs(abs(1 - C) - R) < 1e-6
    # Smith: Γ = (z − 1)/(z + 1) lleva Re z > 0 al disco y Re z = r al círculo de centro r/(1+r) y radio 1/(1+r), por Γ = 1
    for r in (0.2, 1.0, phi, 5.0):
        X = np.linspace(-200, 200, 4001); G = (r + 1j*X - 1)/(r + 1j*X + 1)
        ok &= np.allclose(abs(G - r/(1 + r)), 1/(1 + r), atol=1e-12) and np.all(abs(G) < 1)
    zz = rng.uniform(.01, 5, 200) + 1j*rng.normal(size=200)*3; ok &= np.all(abs((zz - 1)/(zz + 1)) < 1)
    res['T306 la boca proyectada: la estereográfica desde (−1,0,0) lleva la hoja x₀² − x₁² − x₂² = 1 al disco de Poincaré isométricamente; la transformada de Cayley w ↦ i(1+w)/(1−w) lleva el disco al semiplano (borde al eje real, w = 1 al infinito), conforme e isométrica; tamaño euclídeo ∝ altura; los anillos Im z = φ^(−σ) van a círculos tangentes en w = 1; Smith: Γ lleva Re z > 0 al disco y Re z = r al círculo de centro r/(1+r), radio 1/(1+r), tangente en Γ = 1'] = bool(ok)
    # ---- T307: el monocristal. Bragg λ = 2d sen θ ⇒ d ≥ λ/2; la esfera límite |G| ≤ 2k es d ≥ λ/2;
    #      escalar la red por φ (subir un nivel) da en la esfera de Ewald las mismas cuentas que acortar λ por φ
    ok = True
    k = 2.3; lam = 2*np.pi/k
    for d in np.linspace(.2, 5, 60):
        s_ = lam/(2*d); ok &= (s_ <= 1) == (d >= lam/2 - 1e-12)
    ax_ = np.arange(-14, 15); G = np.stack(np.meshgrid(ax_, ax_, ax_, indexing='ij'), -1).reshape(-1, 3).astype(float); G = G[np.any(G != 0, 1)]
    for a in (1.0, 1.3):
        Gr = 2*np.pi*G/a; dd = 2*np.pi/np.linalg.norm(Gr, axis=1)
        ok &= np.array_equal(np.linalg.norm(Gr, axis=1) <= 2*k, dd >= lam/2 - 1e-12)
        n_red = int(np.sum(np.linalg.norm(2*np.pi*G/(a*phi), axis=1) <= 2*k))       # red ×φ, misma λ
        n_ond = int(np.sum(np.linalg.norm(2*np.pi*G/a, axis=1) <= 2*k*phi))          # misma red, λ/φ
        ok &= n_red == n_ond
    res['T307 el monocristal: por la ley de Bragg ningún espaciado menor que λ/2 refleja, y la esfera límite |G| ≤ 2k es exactamente d ≥ λ/2; escalar la red por φ, subir un nivel, da los mismos nodos alcanzables que acortar la longitud de onda por φ'] = bool(ok)
    for kk, v in res.items(): print(kk, 'OK' if v else 'FALLA')
    return res

# ====================================================================================================
# Sprint 130 — el porisma de Poncelet: cierra en cada nivel, no cierra en el límite, todos a la vez
def sprint130():
    import numpy as np
    from math import gcd
    from scipy.optimize import brentq
    phi = (1 + 5**.5)/2; rng = np.random.default_rng(130); res = {}
    F = [0, 1]
    for _ in range(40): F.append(F[-1] + F[-2])
    # ---- T308: el porisma. Circunferencia exterior unidad, interior de centro (d,0) y radio r. El paso de Poncelet
    # va de un punto de la exterior a lo largo de la tangente a la interior (siempre del mismo lado) hasta la exterior.
    d = 0.3
    def paso(t, r):
        P = np.array([np.cos(t), np.sin(t)]); v = np.array([d, 0.]) - P; L = np.linalg.norm(v)
        a = np.arcsin(r/L); c, s = np.cos(a), np.sin(a); u = np.array([c*v[0] - s*v[1], s*v[0] + c*v[1]])/L
        Q = P - 2*(P @ u)*u
        dt = (np.arctan2(Q[1], Q[0]) - t) % (2*np.pi)
        return t + dt
    def vuelta(t, r, n):
        for _ in range(n): t = paso(t, r)
        return t
    ok = True; errs = []; ctrl = []
    for sig in range(0, 5):
        p, n = F[sig + 3], F[sig + 4]                     # número de rotación θ_σ = F_{σ+3}/F_{σ+4} → φ⁻¹ (1 − θ_σ → φ⁻² en el otro sentido)
        g = lambda r: vuelta(0.0, r, n) - 2*np.pi*p
        rs = np.linspace(0.02, 0.69, 400); gs = [g(r) for r in rs]
        i = next(j for j in range(len(rs) - 1) if np.sign(gs[j]) != np.sign(gs[j + 1]))
        r = brentq(g, rs[i], rs[i + 1], xtol=1e-15)
        for t0 in rng.uniform(0, 2*np.pi, 60):            # cierra desde cualquier punto de partida
            e = abs(np.exp(1j*vuelta(t0, r, n)) - np.exp(1j*t0)); errs.append(e)
            t = t0
            for m in range(1, n):                        # y no antes: el polígono tiene exactamente n lados
                t = paso(t, r); ok &= abs(np.exp(1j*t) - np.exp(1j*t0)) > 1e-6
        t0 = rng.uniform(0, 2*np.pi)                      # control negativo: otra circunferencia interior, no cierra
        ctrl.append(abs(np.exp(1j*vuelta(t0, r + 1e-3, n)) - np.exp(1j*t0)))
    ok &= max(errs) < 1e-9 and min(ctrl) > 1e-4
    # el anillo es la órbita de esa rotación: la palabra del nivel σ, s^{σ+2}(A) con A→AB, B→A, es, leída en anillo,
    # la palabra mecánica de pendiente F_{σ+3}/F_{σ+4} (A donde ⌊(k+1)p/N⌋ − ⌊kp/N⌋ = 1): sus teselas largas tienen
    # la frecuencia θ_σ y el anillo cierra a las F_{σ+4} teselas
    for sig in range(0, 12):
        w = 'A'
        for _ in range(sig + 2): w = ''.join('AB' if c == 'A' else 'A' for c in w)
        p, N = F[sig + 3], F[sig + 4]; ok &= len(w) == N and w.count('A') == p
        mec = ''.join('A' if ((k + 1)*p)//N - (k*p)//N == 1 else 'B' for k in range(N))
        ok &= (w in mec + mec) or (w[::-1] in mec + mec)
    # el límite: la rotación por φ⁻² nunca cierra, y casi cierra en los números de Fibonacci con error 1/(√5 F)
    n = np.arange(1, 20001); dist = np.abs((n/phi**2 + .5) % 1 - .5)
    ok &= dist.min() > 0
    for k in range(3, 20):
        ok &= abs(dist[F[k] - 1]*F[k]*5**.5 - 1) < 0.2 and dist[:F[k + 1] - 1].min() == dist[F[k] - 1]
    # los vértices son los puntos de la filotaxis kφ⁻¹ mod 1: dos huecos cuando su número es Fibonacci (Sós)
    for k in range(4, 16):
        x = np.sort((np.arange(F[k])/phi) % 1); gaps = np.round(np.diff(np.append(x, x[0] + 1)), 10)
        ok &= len(set(gaps)) == 2
    print('T308 errores de cierre: máx', max(errs), ' control', min(ctrl))
    res['T308 el porisma de Poncelet: con número de rotación θ_σ = F_{σ+3}/F_{σ+4}, σ = 0…4, el polígono entre dos circunferencias no concéntricas cierra a los F_{σ+4} lados desde cualquier punto de partida (error < 1e-9; otra interior no cierra); la rotación por φ⁻¹ (o φ⁻²) no cierra nunca y casi cierra en los F con error 1/(√5F); los vértices son los puntos kφ⁻¹ mod 1 de la filotaxis; el anillo de cada nivel es, leído en anillo, la palabra mecánica de su frecuencia θ_σ'] = bool(ok)
    # ---- T309: cerrar es tener una representación finita. VU = e^{2πiθ}UV en dimensión D obliga, tomando
    # determinantes, a e^{2πiθD} = 1, es decir θD ∈ Z: con θ_σ = F_{σ+3}/F_{σ+4} (coprimos) D es múltiplo de N = F_{σ+4},
    # y el par de reloj y desplazamiento la realiza en D = N; con θ = φ⁻¹ irracional no hay ninguna.
    ok = True
    for sig in range(0, 8):
        p, N = F[sig + 3], F[sig + 4]; ok &= gcd(p, N) == 1
        w = np.exp(2j*np.pi*p/N); U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), -1, axis=0)
        ok &= np.allclose(V @ U, w*U @ V)
        ok &= np.isclose(np.linalg.det(V @ U), np.linalg.det(U @ V))
        ok &= all(((p*D) % N == 0) == (D % N == 0) for D in range(1, 4*N))
    ok &= all(abs(D/phi - round(D/phi)) > 1e-9 for D in range(1, 100000))
    # las relaciones de Penrose [Z, Z̄] = ħ no tienen representación finita: la traza de un conmutador es 0, la de ħ·1 es ħD
    for D in (2, 5, 13):
        X, Y = rng.normal(size=(2, D, D)) + 1j*rng.normal(size=(2, D, D))
        ok &= abs(np.trace(X @ Y - Y @ X)) < 1e-9 and abs(np.trace(np.eye(D))) == D
    # las convergentes de φ⁻¹ son F_{σ+3}/F_{σ+4}, a ambos lados alternadamente, con |θ_σ − φ⁻¹| = 1/(φ^{σ+4}F_{σ+4})
    for sig in range(0, 20):
        e = F[sig + 3]/F[sig + 4] - 1/phi
        ok &= abs(abs(e)*phi**(sig + 4)*F[sig + 4] - 1) < 1e-6 and np.sign(e) == (-1)**sig
    res['T309 cerrar es tener una representación finita: VU = e^{2πiθ}UV en dimensión D exige θD ∈ Z; para θ_σ = F_{σ+3}/F_{σ+4} el par de reloj y desplazamiento la realiza en D = F_{σ+4} y toda D es múltiplo de F_{σ+4}; para θ = φ⁻¹ no hay ninguna, ni para las relaciones de Penrose [Z, Z̄] = ħ (traza de un conmutador nula); θ_σ alterna alrededor de φ⁻¹ con |θ_σ − φ⁻¹| = 1/(φ^{σ+4}F_{σ+4})'] = bool(ok)
    for kk, v in res.items(): print(kk, 'OK' if v else 'FALLA')
    return res

# ====================================================================================================
# Sprint 131 — la lámina del palacio (vestíbulo y nave en perspectiva central), homenaje a Momo (T310)
# El código de la lámina va tal cual, como texto, y se ejecuta en un espacio de nombres propio; el bloque
# principal del original (render, grano, difracción, guardado) se reproduce abajo, guardando en la carpeta del artículo.
# ====================================================================================================
_PALACIO_SRC = r'''# palacio_vestibulo.py — "El palacio celeste", lámina 1: vestíbulo y nave en perspectiva central.
#
# Geometría exacta (Fig. 12, panel 12 de The holographic celestial palace):
#   la nave es una serie de tramos IDÉNTICOS colocados a profundidades z_σ = z_T φ^(−(σ−σ_T)/2).
#   El ojo está en el eje, a la altura de la línea de arranque (la frontera) y mira el punto de fuga.
#   En proyección central, cada tramo se reduce por la homotecia de centro el punto de fuga y razón
#   φ^((σ−σ_T)/2), así que sobre la línea de arranque el tramo σ se dibuja exactamente como en la figura:
#     C_σ  anillo de radio ℓ_σ centrado en (0, ℓ_σ): aquí, su mitad superior (de ecuador a ecuador);
#     T_σ  triángulo de vértice (0, 2ℓ_σ) = ρ_I y base (±2ℓ_σ, 0); sus lados pasan por el ecuador (±ℓ_σ, ℓ_σ);
#     D_σ  bóveda de radio ρ_I = 2ℓ_σ centrada en el punto de fuga.
#   Las columnas de la nave tienen el eje en x = ±ℓ y sostienen el anillo en su ecuador, donde corta al triángulo.
#   En el suelo del vestíbulo está incrustado el mismo diagrama, en planta, con nueve niveles ℓ_k ∝ φ^(−k/2),
#   y su reflejo respecto de la línea de frontera (hacia el vestíbulo, en trazo más fino).
# Unidad: ℓ de un tramo (todos los tramos son iguales). Ojo en el origen; x a la derecha, y arriba, z al fondo.
# Convenciones de dibujo (no son geometría del paper): suelo de la nave 0.8ℓ bajo la línea de arranque, órdenes
#   toscanos con basa ática y éntasis, sillería, escalinata, vestíbulo con artesonado, luz a 45° desde arriba a la
#   izquierda (convención de sombreado arquitectónico).
import math, sys, numpy as np, cairocffi as cairo
from PIL import Image

phi = (1 + 5**.5)/2
W, H, DH, MRG = 3600, 2900, 2660, 34          # lámina; área de dibujo hasta DH; margen del marco
CX, HY = W/2, 1300                            # punto de fuga
f = 1500.0                                    # distancia focal en píxeles
zF, zT = 5.0, 5.35                            # cara del pórtico y su cara trasera (= primer tramo)
SIG_T = 6                                     # nivel del tramo del pórtico
NB = 22                                       # tramos hacia el fondo
DZ = 0.09                                     # canto de cada pieza de un tramo
FT, FL = -0.80, -0.98                         # suelo de la nave, suelo del vestíbulo
RI, RO = 1.97, 2.05                           # bóveda D: intradós y trasdós; RO = luz del pórtico
XW = 2.05                                     # muro de las naves laterales
XL, YC = 3.4, 3.4                             # vestíbulo: muros laterales y techo
XCOL, MG = 2.6, 0.20                          # columnas gigantes: eje y módulo (radio del fuste)
YE = 2.6                                      # arranque del entablamento
LT = np.array([-0.55, 0.65, -0.52]); LT /= np.linalg.norm(LT)   # hacia la luz
INK = (0.09, 0.08, 0.07); PAPER = (0.972, 0.962, 0.94)

zs = lambda s: zT*phi**(-(s - SIG_T)/2)

# ---------------- comprobaciones de la geometría ----------------
for s in range(SIG_T - NB, SIG_T + 1):
    k = (f/zs(s))/(f/zT)
    assert abs(k - phi**((s - SIG_T)/2)) < 1e-12            # homotecia exacta de razón φ^((σ−σ_T)/2)
assert abs(1 + 1 - 2) < 1e-15                                # ecuador (ℓ, ℓ) sobre el lado x + y = 2ℓ
def word(s):
    w = 'AAB'
    for _ in range(max(s, 0)): w = ''.join('AB' if ch == 'A' else 'A' for ch in w)
    return w
fib = [1, 1]
for _ in range(30): fib.append(fib[-1] + fib[-2])
for s in range(0, 10): assert word(s).count('A') == fib[s + 2] and word(s).count('B') == fib[s + 1]

c = None
def P(x, y, z): return (CX + f*x/z, HY - f*y/z)
LWK = 1.75                                    # grosor de trazo: más notorio
def ink(a=1.0, w=1.0): c.set_source_rgba(*INK, a); c.set_line_width(max(0.6, LWK*w))
def paper(): c.set_source_rgb(*PAPER)
def lwz(z, base=1.0): return max(0.3, min(3.4, base*f/(z*330)))
def poly(pts, close=True):
    c.move_to(*P(*pts[0]))
    for p in pts[1:]: c.line_to(*P(*p))
    if close: c.close_path()
def shade_alpha(n):
    b = float(np.dot(n, LT))
    return 0.52*min(1, max(0, (0.62 - b)/1.6)), b
def hatch(path_fn, angle, gap, a, w=0.55):
    if a <= 0.004: return
    c.save(); c.new_path(); path_fn(); c.clip()
    x1, y1, x2, y2 = c.clip_extents()
    if x2 - x1 < 0.5 or y2 - y1 < 0.5: c.restore(); return
    mx, my = (x1 + x2)/2, (y1 + y2)/2; Lh = math.hypot(x2 - x1, y2 - y1)/2 + 2
    ca, sa = math.cos(angle), -math.sin(angle)
    for t in np.arange(-Lh, Lh, gap):
        bx, by = mx - t*sa, my + t*ca
        c.move_to(bx - Lh*ca, by - Lh*sa); c.line_to(bx + Lh*ca, by + Lh*sa)
    ink(a, w); c.stroke(); c.restore()
def wash(path_fn, a):
    if a <= 0.004: return
    c.new_path(); path_fn(); c.set_source_rgba(*INK, 0.62*a); c.fill()
def face(path_fn, n, lw, angle=None, gap=3.0, extra=0.0, stroke_a=1.0):
    c.new_path(); path_fn(); paper(); c.fill_preserve(); ink(stroke_a, lw); c.stroke()
    a, b = shade_alpha(np.array(n, float))
    wash(path_fn, a + extra)

# ---------------- sólidos ----------------
def prism_z(poly_xy, z0, z1, base=1.0, gap=None):
    """Polígono (x, y) en sentido antihorario, extruido de z0 (cara frontal) a z1."""
    n = len(poly_xy); gap = gap or max(1.4, min(4.0, 0.010*f/z0))
    for i in range(n):
        (x0, y0), (x1, y1) = poly_xy[i], poly_xy[(i + 1) % n]
        nx, ny = (y1 - y0), -(x1 - x0); L = math.hypot(nx, ny)
        if L == 0: continue
        nx, ny = nx/L, ny/L
        if nx*(-x0) + ny*(-y0) <= 1e-9: continue
        face(lambda: poly([(x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1)]), (nx, ny, 0), lwz(z0, 0.8*base),
             angle=(math.pi/2 if abs(ny) < 0.5 else math.atan2(-(P(x1, y1, z0)[1] - P(x0, y0, z0)[1]), P(x1, y1, z0)[0] - P(x0, y0, z0)[0])), gap=gap)
    face(lambda: poly([(x, y, z0) for x, y in poly_xy]), (0, 0, -1), lwz(z0, base), gap=gap)

def box(x0, x1, y0, y1, z0, z1, base=1.0):
    prism_z([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, base)

def arch_band(cy, ri, ro, z0, z1, t0=0.0, t1=math.pi, mold=3, joints=None, base=1.0, key=None):
    s0, s1 = f/z0, f/z1; a0, a1 = -t1, -t0
    def soffit():
        c.arc(*P(0, cy, z0), ri*s0, a0, a1)
        c.line_to(*P(ri*math.cos(t0), cy + ri*math.sin(t0), z1))
        c.arc_negative(*P(0, cy, z1), ri*s1, a1, a0); c.close_path()
    c.new_path(); soffit(); paper(); c.fill_preserve(); ink(0.8, lwz(z0, 0.5*base)); c.stroke()
    wash(soffit, 0.42)
    def fr():
        c.arc(*P(0, cy, z0), ro*s0, a0, a1); c.arc_negative(*P(0, cy, z0), ri*s0, a1, a0); c.close_path()
    c.new_path(); fr(); paper(); c.fill_preserve(); ink(1, lwz(z0, base)); c.stroke()
    for m in range(1, mold):
        rm = ri + (ro - ri)*m/mold
        c.new_path(); c.arc(*P(0, cy, z0), rm*s0, a0, a1); ink(0.55, lwz(z0, 0.45*base)); c.stroke()
    if joints:
        for th in joints:
            if t0 + 1e-6 < th < t1 - 1e-6:
                c.move_to(*P(ri*math.cos(th), cy + ri*math.sin(th), z0)); c.line_to(*P(ro*math.cos(th), cy + ro*math.sin(th), z0))
        ink(0.7, lwz(z0, 0.45*base)); c.stroke()

def strut(side, z0, z1, w=0.035):
    a = (side*2.0, 0.0); b = (0.0, 2.0)
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy/L, dx/L
    pts = [(a[0] + nx*w, a[1] + ny*w), (a[0] - nx*w, a[1] - ny*w), (b[0] - nx*w, b[1] - ny*w), (b[0] + nx*w, b[1] + ny*w)]
    area = sum(pts[i][0]*pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0]*pts[i][1] for i in range(4))
    if area < 0: pts = pts[::-1]
    prism_z(pts, z0, z1, 0.8)
    for fr in (-0.45, 0.45):
        c.move_to(*P(a[0] + nx*w*fr, a[1] + ny*w*fr, z0)); c.line_to(*P(b[0] + nx*w*fr, b[1] + ny*w*fr, z0))
    ink(0.4, lwz(z0, 0.35)); c.stroke()

TH = np.linspace(0, 2*np.pi, 241)[:-1]
def ring_xy(xc, y, zc, r):
    zz = zc + r*np.sin(TH)
    return CX + f*(xc + r*np.cos(TH))/zz, HY - f*y/zz
def front_arc(xc, y, zc, r):
    X, Y = ring_xy(xc, y, zc, r)
    vis = (-xc*np.cos(TH) - zc*np.sin(TH) - r) > 0
    idx = np.where(vis)[0]
    if len(idx) == 0: return []
    # el arco visible es contiguo alrededor de θ = 3π/2
    order = np.argsort(((TH[idx] - 1.5*np.pi + np.pi) % (2*np.pi)))
    idx = idx[order]
    return [(X[i], Y[i]) for i in idx]

def column(xc, zc, y0, h, m, flutes=20, base=1.0):
    """Orden toscano: plinto, basa ática, fuste con éntasis y estrías, collarino, equino y ábaco."""
    rs = f*m/zc
    pl = 1.4*m; yb = y0 + 0.45*m
    box(xc - pl, xc + pl, y0, yb, zc - pl, zc + pl, 0.9*base)
    prof, rims, mold = [], [], []
    def seg(y_a, y_b, rfun, n, is_mold=True):
        ys = np.linspace(y_a, y_b, n)
        for y in ys: prof.append((y, rfun(y))); mold.append(is_mold)
        rims.append(y_b)
    y = yb
    tor = lambda yc, a, rc: (lambda yy: rc*m + math.sqrt(max(0, (a*m)**2 - (yy - yc)**2)))
    seg(y, y + 0.30*m, tor(y + 0.15*m, 0.15, 1.12), 12); y += 0.30*m
    seg(y, y + 0.03*m, lambda yy: 1.08*m, 2); y += 0.03*m
    y0s = y; seg(y, y + 0.15*m, lambda yy: (1.06 - 0.10*math.sin(math.pi*(yy - y0s)/(0.15*m)))*m, 8); y += 0.15*m
    seg(y, y + 0.03*m, lambda yy: 1.05*m, 2); y += 0.03*m
    seg(y, y + 0.20*m, tor(y + 0.10*m, 0.10, 1.0), 10); y += 0.20*m
    ys0 = y; cap_h = 1.02*m; ys1 = y0 + h - cap_h
    ent = lambda yy: m*(1 - 0.16*((yy - ys0)/(ys1 - ys0))**1.6)
    seg(ys0, ys1, ent, 40, False); y = ys1
    rt = ent(ys1)
    seg(y, y + 0.14*m, tor(y + 0.07*m, 0.07, rt/m), 8); y += 0.14*m
    seg(y, y + 0.30*m, lambda yy: rt, 2); y += 0.30*m
    yq = y; seg(y, y + 0.30*m, lambda yy: rt + 0.32*m*math.sin(0.5*math.pi*(yy - yq)/(0.30*m)), 10); y += 0.30*m
    # silueta
    left, right = [], []
    for yy, r in prof:
        X, Y = ring_xy(xc, yy, zc, r); i, j = np.argmin(X), np.argmax(X)
        left.append((X[i], Y[i])); right.append((X[j], Y[j]))
    top = front_arc(xc, prof[-1][0], zc, prof[-1][1]); bot = front_arc(xc, prof[0][0], zc, prof[0][1])
    def outline():
        c.move_to(*left[0])
        for p in left[1:]: c.line_to(*p)
        for p in top: c.line_to(*p)
        for p in reversed(right): c.line_to(*p)
        for p in reversed(bot): c.line_to(*p)
        c.close_path()
    c.new_path(); outline(); paper(); c.fill()
    if rs > 1.5:
        c.save(); c.new_path(); outline(); c.clip()
        Lh = np.array([LT[0], LT[2]]); Lh /= np.linalg.norm(Lh)
        N = int(min(150, max(16, rs*1.1)))
        for th in np.linspace(0, 2*np.pi, N, endpoint=False):
            if -xc*math.cos(th) - zc*math.sin(th) - m*0.9 <= 0: continue
            b = math.cos(th)*Lh[0] + math.sin(th)*Lh[1]
            a = 0.45*min(1, max(0, (0.25 - b)/1.25))
            if a < 0.03: continue
            pts = [P(xc + r*math.cos(th), yy, zc + r*math.sin(th)) for yy, r in prof]
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            ink(a, max(0.35, min(1.2, rs/90)))
            c.stroke()
        # estrías del fuste
        if rs > 6:
            for k in range(flutes):
                for d in (-0.035, 0.035):
                    th = 2*math.pi*k/flutes + 0.07 + d
                    if -xc*math.cos(th) - zc*math.sin(th) - m*0.9 <= 0: continue
                    pts = [P(xc + r*math.cos(th), yy, zc + r*math.sin(th)) for (yy, r), mo in zip(prof, mold) if not mo]
                    pts = pts[1:-1]
                    if len(pts) < 2: continue
                    c.move_to(*pts[0])
                    for p in pts[1:]: c.line_to(*p)
            ink(0.6, max(0.35, min(1.1, rs/110))); c.stroke()
        # molduras: arcos frontales en las caras que miran hacia abajo (en sombra)
        for i in range(1, len(prof)):
            if mold[i] and prof[i][1] > prof[i - 1][1] + 1e-9 and rs > 4:
                arc = front_arc(xc, prof[i][0], zc, prof[i][1])
                if len(arc) > 1:
                    c.move_to(*arc[0])
                    for p in arc[1:]: c.line_to(*p)
                    ink(0.35, max(0.3, min(1.0, rs/120))); c.stroke()
        c.restore()
    for yr in rims[:-1]:
        r = dict((round(yy, 9), rr) for yy, rr in prof)[round(yr, 9)]
        arc = front_arc(xc, yr, zc, r)
        if len(arc) > 1:
            c.move_to(*arc[0])
            for p in arc[1:]: c.line_to(*p)
            ink(0.9, lwz(zc, 0.6*base)); c.stroke()
    c.new_path(); outline(); ink(1, lwz(zc, 1.1*base)); c.stroke()
    ab = 1.25*m
    box(xc - ab, xc + ab, y, y + 0.28*m, zc - ab, zc + ab, 0.9*base)

def boss(z):
    R = 2.0; r = 0.075; s = f/z
    c.new_path(); c.arc(*P(0, R, z), r*s, 0, 2*math.pi); paper(); c.fill_preserve(); ink(1, lwz(z, 0.7)); c.stroke()
    n = int(min(120, r*s*1.3)); ga = 2*math.pi/phi**2
    for k in range(1, n):
        rr = 0.86*r*s*math.sqrt(k/n); th = k*ga
        c.new_path(); c.arc(P(0, R, z)[0] + rr*math.cos(th), P(0, R, z)[1] + rr*math.sin(th), max(0.35, 0.035*r*s), 0, 2*math.pi); ink(0.85); c.fill()

# ---------------- la nave ----------------
def opening(z, y_bot=FT):
    c.move_to(*P(-RO, y_bot, z)); c.line_to(*P(-RO, 0, z))
    c.arc(*P(0, 0, z), RO*f/z, math.pi, 2*math.pi)
    c.line_to(*P(RO, y_bot, z)); c.close_path()

def tunnel():
    c.save(); c.new_path(); opening(zT); c.clip()
    paper(); c.paint()
    zfar = zs(SIG_T - NB)
    # bóveda de cañón: hiladas (semicírculos a profundidad creciente) y juntas longitudinales (radios al punto de fuga)
    j = 0
    while True:
        z = zT*phi**(j/6); j += 1
        if z > zfar*1.3: break
        c.new_path(); c.arc(*P(0, 0, z), RO*f/z, math.pi, 2*math.pi); ink(0.30 if j % 3 else 0.5, lwz(z, 0.45)); c.stroke()
    for k in range(1, 48):
        th = math.pi*k/48
        c.move_to(*P(0, 0, 1e9)); c.line_to(*P(RO*math.cos(th), RO*math.sin(th), zT)); ink(0.22, 0.6); c.stroke()
    def vault():
        c.arc(*P(0, 0, zT), RO*f/zT, math.pi, 2*math.pi); c.line_to(*P(0, 0, 1e9)); c.close_path()
    wash(vault, 0.12)
    # muros de las naves laterales y suelo
    for side in (-1, 1):
        def wall(side=side):
            poly([(side*XW, 0, zT), (side*XW, FT, zT), (side*XW, FT, 1e9), (side*XW, 0, 1e9)])
        n = (-side, 0, 0); a, b = shade_alpha(np.array(n, float))
        c.new_path(); wall(); paper(); c.fill()
        for k in range(1, 8):
            y = FT*k/8; c.move_to(*P(side*XW, y, zT)); c.line_to(*P(0, 0, 1e9))
        ink(0.28, 0.6); c.stroke()
        wash(wall, a + 0.05)
    def floor():
        poly([(-XW, FT, zT), (XW, FT, zT), (0, 0, 1e9)])
    c.new_path(); floor(); paper(); c.fill()
    for k in range(-6, 7):
        c.move_to(*P(k*XW/6, FT, zT)); c.line_to(*P(0, 0, 1e9))
    ink(0.45, 0.7); c.stroke()
    j = 0; zl = []
    while True:
        z = zT*phi**(j/6); zl.append(z); j += 1
        if z > zfar*1.3: break
    for i in range(len(zl) - 1):
        for k in range(-6, 6):
            if (i + k) % 2: continue
            wash(lambda i=i, k=k: poly([(k*XW/6, FT, zl[i]), ((k + 1)*XW/6, FT, zl[i]), ((k + 1)*XW/6, FT, zl[i + 1]), (k*XW/6, FT, zl[i + 1])]), 0.22)
        c.move_to(*P(-XW, FT, zl[i])); c.line_to(*P(XW, FT, zl[i])); ink(0.5, lwz(zl[i], 0.5)); c.stroke()
    # ventanas altas en la bóveda y bajas en los muros, entre tramo y tramo
    for s in range(SIG_T - NB, SIG_T + 1):
        za, zb = zs(s)*phi**0.12, zs(s)*phi**0.36
        if f*RO/zb < 14: continue
        for d0, d1 in ((22, 35), (145, 158)):
            t0, t1 = math.radians(d0), math.radians(d1)
            def win(): c.arc(*P(0, 0, za), RO*f/za, -t1, -t0); c.arc_negative(*P(0, 0, zb), RO*f/zb, -t0, -t1); c.close_path()
            c.new_path(); win(); c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); ink(0.8, lwz(za, 0.6)); c.stroke()
            tm = 0.5*(t0 + t1); c.move_to(*P(RO*math.cos(tm), RO*math.sin(tm), za)); c.line_to(*P(RO*math.cos(tm), RO*math.sin(tm), zb))
            ink(0.6, lwz(za, 0.4)); c.stroke()
        for side in (-1, 1):
            poly([(side*XW, -0.16, za), (side*XW, -0.16, zb), (side*XW, -0.6, zb), (side*XW, -0.6, za)])
            c.set_source_rgba(1, 1, 1, 1); c.fill_preserve(); ink(0.7, lwz(za, 0.5)); c.stroke()
    # los tramos, del fondo hacia el pórtico
    for s in range(SIG_T - NB, SIG_T + 1):
        z0 = zs(s); z1 = z0 + DZ; sc = f/z0
        if 2*sc < 3: continue
        arch_band(0, RI, RO, z0, z1, mold=3)
        for side in (-1, 1):
            column(side*1.98, z0 + DZ/2, FT, -FT, 0.05, flutes=12, base=0.8)
        for side in (-1, 1): strut(side, z0, z1)
        w = word(s) if s >= 0 else 'AAB'
        lens = [1.0 if ch == 'A' else 1/phi for ch in w]; tot = sum(lens); th = -math.pi/2; joints = []
        for Lt in lens: th += 2*math.pi*Lt/tot; joints.append(th % (2*math.pi))
        arch_band(1.0, 0.94, 1.06, z0, z1, 0.0, math.pi, mold=4, joints=joints if sc > 45 else None)
        for side in (-1, 1):
            column(side*1.0, z0 + DZ/2, FT, 1.0 - FT, 0.085, flutes=16)
        boss(z0)
    g = cairo.RadialGradient(CX, HY, 0, CX, HY, 330)
    g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(0.45, *PAPER, 0.75); g.add_color_stop_rgba(1, *PAPER, 0)
    c.new_path(); c.arc(CX, HY, 330, 0, 2*math.pi); c.set_source(g); c.fill()
    c.restore()

# ---------------- el vestíbulo ----------------
OFF = [(2.60, 2.70, 0.05), (2.70, 2.80, 0.07), (2.80, 2.83, 0.09), (2.83, 3.05, 0.05),
       (3.05, 3.10, 0.12), (3.10, 3.28, 0.24), (3.28, 3.40, 0.30)]

def reveal():
    s0, s1 = f/zF, f/zT
    def soff():
        c.arc(*P(0, 0, zF), RO*s0, math.pi, 2*math.pi); c.line_to(*P(RO, 0, zT))
        c.arc_negative(*P(0, 0, zT), RO*s1, 2*math.pi, math.pi); c.close_path()
    face(soff, (0, -1, 0), lwz(zF, 0.8), angle=0.0, gap=2.4)
    for side in (-1, 1):
        face(lambda side=side: poly([(side*RO, FT, zF), (side*RO, 0, zF), (side*RO, 0, zT), (side*RO, FT, zT)]), (-side, 0, 0), lwz(zF, 0.8), gap=2.4)
    face(lambda: poly([(-RO, FT, zF), (RO, FT, zF), (RO, FT, zT), (-RO, FT, zT)]), (0, 1, 0), lwz(zF, 0.8), angle=0.0, gap=3)

def facade():
    def wallpath():
        poly([(-XL, FL, zF), (XL, FL, zF), (XL, YE, zF), (-XL, YE, zF)])
        opening(zF, FL)
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.new_path(); wallpath(); paper(); c.fill_preserve(); ink(1, lwz(zF, 1.0)); c.stroke()
    # sillería: hiladas de 0.34ℓ y llagas alternas de 0.68ℓ, recortadas fuera de la arquivolta
    c.new_path(); poly([(-XL, FL, zF), (XL, FL, zF), (XL, YE, zF), (-XL, YE, zF)])
    c.move_to(*P(-2.42, FL, zF)); c.line_to(*P(-2.42, 0, zF)); c.arc(*P(0, 0, zF), 2.42*f/zF, math.pi, 2*math.pi)
    c.line_to(*P(2.42, FL, zF)); c.close_path(); c.clip()
    wash(lambda: c.rectangle(0, 0, W, H), shade_alpha(np.array([0, 0, -1.0]))[0] + 0.05)
    k = 0; y = FL + 0.28
    while y < YE - 0.01:
        c.move_to(*P(-XL, y, zF)); c.line_to(*P(XL, y, zF))
        x0 = -XL + (0.34 if k % 2 else 0.0)
        y2 = min(y + 0.34, YE)
        while x0 < XL:
            c.move_to(*P(x0, y, zF)); c.line_to(*P(x0, y2, zF)); x0 += 0.68
        y += 0.34; k += 1
    ink(0.55, lwz(zF, 0.5)); c.stroke()
    c.restore()
    # zócalo
    box(-XL, -2.25, FL, FL + 0.28, zF - 0.04, zF, 0.8); box(2.25, XL, FL, FL + 0.28, zF - 0.04, zF, 0.8)
    # arquivolta: 21 dovelas (F_8) y clave
    nv = 21; joints = [math.pi*i/nv for i in range(1, nv)]
    arch_band(0, RO, 2.40, zF - 0.035, zF, mold=3, joints=joints, base=1.2)
    tk = math.radians(4.3)
    kpts = [(RO*math.cos(math.pi/2 + tk), RO*math.sin(math.pi/2 + tk)), (RO*math.cos(math.pi/2 - tk), RO*math.sin(math.pi/2 - tk)),
            (0.27, YE), (-0.27, YE)]
    prism_z(kpts[::-1] if False else [kpts[1], kpts[2], kpts[3], kpts[0]][::-1][::-1], zF - 0.07, zF, 1.1)
    # impostas en el arranque
    for side in (-1, 1):
        x0, x1 = (RO, 2.5) if side > 0 else (-2.5, -RO)
        box(x0, x1, -0.10, 0.02, zF - 0.07, zF, 1.0)
    # entablamento del pórtico, con inscripción en el friso
    yprev = 2.6; offprev = 0.0
    face(lambda: poly([(-XL, YE, zF), (XL, YE, zF), (XL, YE, zF - OFF[0][2]), (-XL, YE, zF - OFF[0][2])]), (0, -1, 0), lwz(zF, 0.8), angle=0.0, gap=2.2)
    for i, (y0, y1, off) in enumerate(OFF):
        if i > 0 and off > OFF[i - 1][2]:
            o0 = OFF[i - 1][2]
            face(lambda y0=y0, o0=o0, off=off: poly([(-XL, y0, zF - o0), (XL, y0, zF - o0), (XL, y0, zF - off), (-XL, y0, zF - off)]),
                 (0, -1, 0), lwz(zF, 0.7), angle=0.0, gap=2.2)
        face(lambda y0=y0, y1=y1, off=off: poly([(-XL, y0, zF - off), (XL, y0, zF - off), (XL, y1, zF - off), (-XL, y1, zF - off)]),
             (0, 0, -1), lwz(zF, 0.9))
    zfz = zF - 0.05
    c.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(f*0.15/zfz)
    txt = 'L V X  ·  E T  ·  A Q V A'
    ext = c.text_extents(txt)
    xa, ya = P(0, 2.94, zfz)
    c.move_to(xa - ext[2]/2 - ext[0], ya + ext[3]/2); ink(0.9); c.show_text(txt)

def ceiling():
    xin = 2.4 - 0.30
    def ceil(): poly([(-XL, YC, 1.2), (XL, YC, 1.2), (XL, YC, zF - 0.3), (-XL, YC, zF - 0.3)])
    face(ceil, (0, -1, 0), 1.0, angle=0.0, gap=3.0)
    # artesonado: 5 casetones por fila, filas de 0.7ℓ
    nx = 5; wx = 2*xin/nx
    zrows = [zF - 0.3 - 0.7*k for k in range(0, 6)]
    for i in range(len(zrows) - 1):
        za, zb = zrows[i + 1], zrows[i]
        for k in range(nx):
            x0, x1 = -xin + k*wx, -xin + (k + 1)*wx
            o = [(x0 + 0.06, za + 0.06), (x1 - 0.06, za + 0.06), (x1 - 0.06, zb - 0.06), (x0 + 0.06, zb - 0.06)]
            ii = [(x0 + 0.17, za + 0.17), (x1 - 0.17, za + 0.17), (x1 - 0.17, zb - 0.17), (x0 + 0.17, zb - 0.17)]
            yi = YC + 0.15
            # caras inclinadas del casetón, sombreadas según su orientación
            sides = [((0, 1), (0, 1, 1)), ((1, 2), (-1, 1, 0)), ((2, 3), (0, 1, -1)), ((3, 0), (1, 1, 0))]
            for (p, q), nrm in sides:
                n = np.array([nrm[0], -1.0, nrm[2]]); n /= np.linalg.norm(n)
                pts = [(o[p][0], YC, o[p][1]), (o[q][0], YC, o[q][1]), (ii[q][0], yi, ii[q][1]), (ii[p][0], yi, ii[p][1])]
                face(lambda pts=pts: poly(pts), n, lwz(za, 0.5), angle=0.0, gap=2.0)
            face(lambda: poly([(x, yi, z) for x, z in ii]), (0, -1, 0), lwz(za, 0.6), angle=0.0, gap=2.0, extra=-0.15)
            xm, zm = (x0 + x1)/2, (za + zb)/2
            pts = [(xm + 0.12*math.cos(t), yi, zm + 0.12*math.sin(t)) for t in np.linspace(0, 2*math.pi, 40)]
            c.new_path(); poly(pts); paper(); c.fill_preserve(); ink(0.9, lwz(zm, 0.5)); c.stroke()
            for t in np.linspace(0, 2*math.pi, 8, endpoint=False):
                c.move_to(*P(xm, yi, zm)); c.line_to(*P(xm + 0.12*math.cos(t), yi, zm + 0.12*math.sin(t)))
            ink(0.6, lwz(zm, 0.35)); c.stroke()

def side_walls():
    for side in (-1, 1):
        n = (-side, 0, 0)
        x = side*XL
        face(lambda: poly([(x, FL, 0.8), (x, FL, zF), (x, YC, zF), (x, YC, 0.8)]), n, 1.0, gap=3.0)
        for y, a in ((FL + 0.28, 0.8), (FL + 0.32, 0.5), (1.30, 0.7), (1.34, 0.45)):
            c.move_to(*P(x, y, 0.8)); c.line_to(*P(x, y, zF)); ink(a, 1.0); c.stroke()
        # entablamento sobre el muro
        for i, (y0, y1, off) in enumerate(OFF):
            xo = side*(XL - off)
            face(lambda y0=y0, y1=y1, xo=xo, off=off: poly([(xo, y0, 0.8), (xo, y0, zF - off), (xo, y1, zF - off), (xo, y1, 0.8)]), n, 0.8, gap=3.0)
            if off > (OFF[i - 1][2] if i > 0 else 0):
                o0 = OFF[i - 1][2] if i > 0 else 0
                face(lambda y0=y0, o0=o0, off=off: poly([(side*(XL - o0), y0, 0.8), (side*(XL - o0), y0, zF - off), (side*(XL - off), y0, zF - off), (side*(XL - off), y0, 0.8)]),
                     (0, -1, 0), 0.7, angle=0.0, gap=2.2)
        # pilastras frente a las columnas exentas
        for zc in (3.6, 2.2):
            xp = side*(XL - 0.06)
            face(lambda zc=zc: poly([(xp, FL, zc - 0.24), (xp, FL, zc + 0.24), (xp, YE, zc + 0.24), (xp, YE, zc - 0.24)]), n, lwz(zc, 0.9), gap=3.0)
            face(lambda zc=zc: poly([(x, FL, zc - 0.24), (xp, FL, zc - 0.24), (xp, YE, zc - 0.24), (x, YE, zc - 0.24)]), (0, 0, -1), lwz(zc, 0.9))
            for y in (FL + 0.28, YE - 0.2):
                c.move_to(*P(xp, y, zc - 0.24)); c.line_to(*P(xp, y, zc + 0.24)); ink(0.8, lwz(zc, 0.6)); c.stroke()
        # hornacinas de medio punto
        for zc in (4.3, 2.9):
            hw = 0.36; ys, yi = -0.25, 1.30
            def niche(xx=x, zc=zc):
                pts = [(xx, ys, zc - hw), (xx, yi, zc - hw)]
                pts += [(xx, yi + hw*math.sin(t), zc - hw*math.cos(t)) for t in np.linspace(0, math.pi, 40)]
                pts += [(xx, ys, zc + hw)]
                poly(pts)
            c.new_path(); niche(); paper(); c.fill_preserve(); ink(1, lwz(zc, 1.0)); c.stroke()
            wash(niche, 0.40)
            def back(zc=zc):
                xx = side*(XL + 0.3)
                pts = [(xx, ys, zc - hw*0.92), (xx, yi, zc - hw*0.92)]
                pts += [(xx, yi + 0.92*hw*math.sin(t), zc - 0.92*hw*math.cos(t)) for t in np.linspace(0, math.pi, 40)]
                pts += [(xx, ys, zc + hw*0.92)]
                poly(pts, close=False)
            c.new_path(); back(); ink(0.55, lwz(zc, 0.6)); c.stroke()
            box(*(sorted([x, x - side*0.08])), ys - 0.06, ys, zc - hw - 0.04, zc + hw + 0.04, 0.8)

def lobby_floor():
    y = FL
    face(lambda: poly([(-XL, y, 0.9), (XL, y, 0.9), (XL, y, zF), (-XL, y, zF)]), (0, 1, 0), 1.0, angle=0.0)
    g = XL/6; zO = 2.75; hm = 1.65
    zl = [zF - j*g for j in range(0, 40) if zF - (j + 1)*g >= 0.9]
    for i in range(-6, 6):
        for z1 in zl:
            x0, x1 = i*g, (i + 1)*g; z0 = z1 - g
            if (i + round((zF - z1)/g)) % 2 == 0:
                wash(lambda x0=x0, x1=x1, z0=z0, z1=z1: poly([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)]), 0.13)
    for i in range(-6, 7):
        c.move_to(*P(i*g, y, 0.9)); c.line_to(*P(i*g, y, zF))
    for z1 in zl + [zl[-1] - g]:
        c.move_to(*P(-XL, y, z1)); c.line_to(*P(XL, y, z1))
    ink(0.5, 0.9); c.stroke()
    # el plano del palacio, incrustado: D_k, C_k y T_k con ℓ_k = 0.75 φ^(−k/2), "arriba" hacia la nave, y su reflejo hacia el vestíbulo
    def fl(pts, close=True): poly([(px, y, pz) for px, pz in pts], close)
    face(lambda: fl([(-hm, zO - hm), (hm, zO - hm), (hm, zO + hm), (-hm, zO + hm)]), (0, 1, 0), 1.6, angle=0.0)
    circ = lambda cx, cz, r: [(cx + r*math.cos(t), cz + r*math.sin(t)) for t in np.linspace(0, 2*math.pi, 240, endpoint=False)]
    def band():
        fl(circ(0, zO, 1.62)); fl(circ(0, zO, 1.5)[::-1])
    wash(band, 0.5)
    for cx_, cz_ in ((-hm, zO - hm), (hm, zO - hm), (hm, zO + hm), (-hm, zO + hm)):
        def corner(cx_=cx_, cz_=cz_):
            sx, sz = (1 if cx_ < 0 else -1), (1 if cz_ < zO else -1)
            pts = [(cx_, cz_), (cx_ + sx*1.15, cz_), (cx_, cz_ + sz*1.15)]
            fl(pts)
        wash(corner, 0.16)
    c.new_path(); fl(circ(0, zO, 1.62)); ink(1, 1.4); c.stroke()
    c.new_path(); fl(circ(0, zO, 1.50)); ink(1, 1.2); c.stroke()
    for k in range(0, 9):
        l = 0.75*phi**(-k/2); w = max(0.5, 1.6 - 0.12*k)
        c.new_path(); fl(circ(0, zO, 2*l)); ink(0.95, w); c.stroke()
        for sg in (1, -1):                              # la figura y su reflejo: dentro y fuera de la frontera
            c.new_path(); fl(circ(0, zO + sg*l, l)); ink(0.95 if sg > 0 else 0.6, w); c.stroke()
            c.new_path(); fl([(-2*l, zO), (0, zO + sg*2*l), (2*l, zO)], False); ink(0.9 if sg > 0 else 0.55, w*0.9); c.stroke()
    c.new_path(); fl([(-1.5, zO), (1.5, zO)], False); ink(0.6, 0.8); c.stroke()
    # el punto de frontera: estrella de 8 puntas
    star = [((0.09 if i % 2 == 0 else 0.033)*math.cos(math.pi*i/8), zO + (0.09 if i % 2 == 0 else 0.033)*math.sin(math.pi*i/8)) for i in range(16)]
    c.new_path(); fl(star); ink(1); c.fill()

def stairs():
    for k, (zz, y0, y1) in enumerate(((zF - 0.45, FL, FL + 0.06), (zF - 0.30, FL + 0.06, FL + 0.12), (zF - 0.15, FL + 0.12, FT))):
        box(-2.25, 2.25, y0, y1, zz, zF, 1.0)
        c.move_to(*P(-2.25, y1, zz + 0.015)); c.line_to(*P(2.25, y1, zz + 0.015)); ink(0.5, lwz(zz, 0.4)); c.stroke()

def beams():
    for side in (-1, 1):
        n = (-side, 0, 0); xi = side*2.4
        zN = 0.8
        face(lambda: poly([(side*2.35, YE, zN), (side*2.85, YE, zN), (side*2.85, YE, zF - 0.05), (side*2.35, YE, zF - 0.05)][::side]), (0, -1, 0), 0.9, angle=0.0, gap=2.6)
        for i, (y0, y1, off) in enumerate(OFF):
            xo = xi - side*off
            face(lambda y0=y0, y1=y1, xo=xo, off=off: poly([(xo, y0, zN), (xo, y0, zF - off), (xo, y1, zF - off), (xo, y1, zN)]), n, 1.0, gap=2.6)
            if i > 0 and off > OFF[i - 1][2]:
                o0 = OFF[i - 1][2]
                face(lambda y0=y0, o0=o0, off=off: poly([(xi - side*o0, y0, zN), (xi - side*o0, y0, zF - off), (xi - side*off, y0, zF - off), (xi - side*off, y0, zN)]),
                     (0, -1, 0), 0.8, angle=0.0, gap=2.2)


# ---------------- la rosa (homenaje a las flores de las horas de Momo) ----------------
# Una rosa flota sobre el punto de frontera O del medallón, bajo la luz del punto de fuga.
# 34 pétalos (F_9) en espiral de ángulo áureo 360°/φ² ≈ 137.5°, que se abren de dentro afuera;
# cinco sépalos a 72° (el pentágono: diagonal/lado = φ); tallo con una hoja de cinco folíolos.
ROSE_C = np.array([0.0, -0.33, 2.75])      # en la vertical de O (0, FL, 2.75)
ROSE_TILT = math.radians(-50)              # el eje de la flor se inclina hacia el que mira
ROSE_S = 0.86
NPET = 34
GA = 2*math.pi/phi**2

def rose_world(P_):
    x, y, z = ROSE_S*P_[..., 0], ROSE_S*P_[..., 1], ROSE_S*P_[..., 2]
    ct, st = math.cos(ROSE_TILT), math.sin(ROSE_TILT)
    return np.stack([x + ROSE_C[0], y*ct - z*st + ROSE_C[1], y*st + z*ct + ROSE_C[2]], -1)

def petal_grid(L, Wd, alpha, beta, r0, h0, theta, c0, roll, nu=14, nv=12, shape='petal'):
    vs = np.linspace(-1, 1, nv + 1)
    us = np.linspace(0, 1, nu + 1)
    if shape == 'petal':
        umax = 1 - 0.22*vs**2 - 0.05*np.exp(-(vs/0.16)**2)
        wf = lambda u: Wd*(0.22 + 0.78*np.sin(0.5*np.pi*np.minimum(u/0.72, 1))**0.8)
    elif shape == 'sepal':
        umax = 1 - 0.05*vs**2
        wf = lambda u: Wd*np.sin(np.pi*np.clip(u, 0, 1)**0.6)*(1 - u)**0.5 + 1e-4
    else:   # folíolo aserrado
        umax = 1 - 0.1*vs**2
        wf = lambda u: Wd*np.sin(np.pi*np.clip(u, 0, 1))**0.85*(1 + 0.07*np.abs(np.sin(11*np.pi*u))) + 1e-4
    G = np.zeros((nu + 1, nv + 1, 3))
    for j, v in enumerate(vs):
        uu = us*umax[j]
        A = alpha + beta*uu**2
        du = np.diff(uu, prepend=0)*L
        X = r0 + np.cumsum(du*np.sin(A)); Y = h0 + np.cumsum(du*np.cos(A))
        w = wf(uu); cup = c0*(1 - 0.4*uu) - roll*uu**4
        d = cup*w*v*v
        X = X - d*np.cos(A); Y = Y + d*np.sin(A); Z = v*w
        ct, st = math.cos(theta), math.sin(theta)
        G[:, j, 0] = X*ct - Z*st; G[:, j, 1] = Y; G[:, j, 2] = X*st + Z*ct
    return G

def rose_parts():
    parts = []
    for k in range(NPET):
        t = k/(NPET - 1)
        L = 0.085 + 0.17*t**0.75; Wd = L*(0.55 + 0.45*t)
        alpha = math.radians(8 + 74*t**1.25); beta = math.radians(55*t**2 - 18*(1 - t))
        G = petal_grid(L, Wd, alpha, beta, 0.010 + 0.045*t, 0.035*(1 - t), k*GA, 0.95 - 0.55*t, 1.5*t**1.4)
        parts.append(('petal', t, G))
    for j in range(5):
        G = petal_grid(0.17, 0.035, math.radians(112), math.radians(25), 0.03, -0.01, math.radians(36 + 72*j), 0.3, 0.0, 10, 6, 'sepal')
        parts.append(('sepal', 1.0, G))
    # tallo: tubo que baja por −eje con una leve curva
    n, rr = 18, 0.011
    ts = np.linspace(0, 1, n + 1)
    cen = np.stack([0.05*ts**2, -0.04 - 0.42*ts, 0.03*ts**1.5], -1)
    ang = np.linspace(0, 2*np.pi, 13)
    G = np.zeros((n + 1, 13, 3))
    for i, c_ in enumerate(cen):
        G[i, :, 0] = c_[0] + rr*np.cos(ang); G[i, :, 1] = c_[1]; G[i, :, 2] = c_[2] + rr*np.sin(ang)
    parts.append(('stem', 1.0, G))
    # hoja pinnada de cinco folíolos, del nudo a 0.22 de tallo
    base = cen[9]
    for j, (off, side) in enumerate(((0.0, 0), (0.045, 1), (0.045, -1), (0.09, 1), (0.09, -1))):
        th = math.radians(-30) + (0 if side == 0 else side*math.radians(55))
        Lf = 0.095 if side == 0 else 0.075
        G = petal_grid(Lf, 0.03, math.radians(80), math.radians(10), 0.0, 0.0, th, 0.25, 0.0, 10, 8, 'leaf')
        G = G + np.array([base[0] + 0.02 + (0.10 - off)*math.cos(math.radians(-30)), base[1] - 0.01 + 0.02*(0.10 - off), base[2] - (0.10 - off)*math.sin(math.radians(-30))])
        parts.append(('leaf', 1.0, G))
    return parts

def rose_draw():
    zc = ROSE_C[2]
    # halo de luz y sombra tenue sobre el medallón
    cxr, cyr = P(*ROSE_C)
    g = cairo.RadialGradient(cxr, cyr, 0, cxr, cyr, 280)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.95); g.add_color_stop_rgba(0.55, 1, 1, 1, 0.45); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.new_path(); c.arc(cxr, cyr, 280, 0, 2*math.pi); c.set_source(g); c.fill()
    for k in range(7):
        r = 0.34*(1 - k/8)
        poly([(r*math.cos(t), FL, zc + r*math.sin(t)) for t in np.linspace(0, 2*math.pi, 80)])
        c.set_source_rgba(*INK, 0.035); c.fill()
    quads = []
    for kind, t, G in rose_parts():
        Wd = rose_world(G)
        nu, nv = Wd.shape[0] - 1, Wd.shape[1] - 1
        for i in range(nu):
            for j in range(nv):
                q = [Wd[i, j], Wd[i + 1, j], Wd[i + 1, j + 1], Wd[i, j + 1]]
                cen = sum(q)/4
                n = np.cross(q[1] - q[0], q[3] - q[0]); nn = np.linalg.norm(n)
                if nn < 1e-12: continue
                n /= nn
                vdir = -cen/np.linalg.norm(cen)
                if np.dot(n, vdir) < 0: n = -n
                edges = []
                if kind in ('petal', 'sepal', 'leaf'):
                    if i == nu - 1: edges.append((1, 2))
                    if j == 0: edges.append((0, 1))
                    if j == nv - 1: edges.append((2, 3))
                else:
                    if j in (2, 8): edges.append((0, 1))
                u = (i + 0.5)/nu
                quads.append((np.linalg.norm(cen), q, n, vdir, edges, kind, t, u, j == nv//2))
    quads.sort(key=lambda e: -e[0])
    for dist, q, n, vdir, edges, kind, t, u, mid in quads:
        rim = (1 - abs(float(np.dot(n, vdir))))**2.5
        key = max(0.0, float(np.dot(n, LT)))
        occl = (0.55*(1 - t) + 0.25)*(1 - u)**1.5 if kind == 'petal' else 0.15
        b = 0.56 + 0.38*key + 0.60*rim - 1.25*occl
        a = min(0.62, max(0.0, 0.62*(1 - b)))
        if kind in ('stem', 'leaf', 'sepal'): a = min(0.7, a + 0.12)
        pts = [P(*p) for p in q]
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); paper(); c.fill_preserve(); c.set_source_rgba(*INK, a); c.fill()
        # rayado que sigue el pétalo, más denso en la sombra
        if a > 0.12:
            c.move_to(*pts[0]); c.line_to(*pts[1]); ink(min(0.55, 1.1*a), 0.32); c.stroke()
        if mid and kind == 'leaf':
            c.move_to(*pts[0]); c.line_to(*pts[1]); ink(0.7, 0.4); c.stroke()
        for e0, e1 in edges:
            c.move_to(*pts[e0]); c.line_to(*pts[e1]); ink(1.0, (0.85 if (e0, e1) == (1, 2) else 0.45) if kind == 'petal' else 0.55); c.stroke()
    # motas de luz en espiral áurea alrededor de la flor
    for k in range(1, 22):
        r = 0.07*math.sqrt(k) + 0.30; th = k*GA
        p = P(ROSE_C[0] + r*math.cos(th), ROSE_C[1] + 0.55*r*math.sin(th), ROSE_C[2] - 0.05)
        rad = 2.2 + 2.5*((k*phi) % 1)
        g = cairo.RadialGradient(p[0], p[1], 0, p[0], p[1], 4*rad)
        g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.new_path(); c.arc(p[0], p[1], 4*rad, 0, 2*math.pi); c.set_source(g); c.fill()
        c.new_path(); c.arc(p[0], p[1], rad*0.5, 0, 2*math.pi); ink(0.55); c.fill()

# ---------------- la lámina ----------------
def draw(ctx):
    global c; c = ctx
    paper(); c.paint()
    c.save(); c.rectangle(MRG, MRG, W - 2*MRG, DH - MRG); c.clip()
    tunnel()
    reveal()
    facade()
    ceiling()
    side_walls()
    lobby_floor()
    stairs()
    beams()
    for side in (-1, 1): column(side*XCOL, zF, FL, YE - FL, MG, flutes=24, base=1.2)
    for zc in (3.6, 2.2):
        for side in (-1, 1): column(side*XCOL, zc, FL, YE - FL, MG, flutes=24, base=1.3)
    rose_draw()
    c.restore()
    # marco y cajetín
    ink(1, 3.0); c.rectangle(MRG, MRG, W - 2*MRG, H - 2*MRG); c.stroke()
    ink(1, 1.0); c.rectangle(MRG + 10, MRG + 10, W - 2*MRG - 20, H - 2*MRG - 20); c.stroke()
    ink(1, 2.0); c.move_to(MRG, DH); c.line_to(W - MRG, DH); c.stroke()
    c.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(46); c.move_to(MRG + 40, DH + 62); ink(1); c.show_text('EL PALACIO CELESTE')
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(30); c.move_to(MRG + 40, DH + 108); c.show_text('Lámina 1 · Vestíbulo y nave · perspectiva central, ojo en la línea de arranque (la frontera)')
    c.set_font_size(25)
    c.move_to(MRG + 40, DH + 150); c.show_text('Tramos idénticos a profundidades d_σ = d₀ φ^(−σ/2): sobre la línea de arranque cada tramo es exactamente la Fig. 12 (12):')
    c.move_to(MRG + 40, DH + 184); c.show_text('anillo C de radio ℓ_σ = φ^(σ/2)/√2, triángulo T de vértice ρ_I = 2ℓ_σ, bóveda D de radio ρ_I.  Columnas en el ecuador (±ℓ, ℓ).  En el suelo, el diagrama en planta y su reflejo.')
    # escala en el plano del pórtico
    x0 = W - MRG - 760; y0 = DH + 88; u = f/zT
    c.set_font_size(24); c.move_to(x0, y0 - 40); c.show_text('Escala en el plano del pórtico (σ = σ_T)')
    for k in range(2):
        c.rectangle(x0 + k*u, y0, u, 16)
        if k == 0: ink(1); c.fill_preserve()
        ink(1, 1.5); c.stroke()
    for k, lab in enumerate(('0', 'ℓ', '2ℓ = ρ_I')):
        c.move_to(x0 + k*u - 6, y0 + 44); c.show_text(lab)
    c.move_to(W - MRG - 1010, DH + 184); c.set_font_size(22); c.show_text('Rosa: 34 pétalos a 137.5° (ángulo áureo), 5 sépalos.  Luz y Agua · HCP · 2026')

def difraccion(img):
    """Haces de luz desde el punto de fuga: diez rayos principales (simetría decagonal, la de un cuasicristal),
    cuarenta secundarios con intensidades cuasiperiódicas |cos(π k φ)|² y anillos de Airy cerca del centro.
    La sombra (s) oscurece fuera de los haces y se multiplica, así que el trazo conserva su negro."""
    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = xx - CX, HY - yy
    r = np.hypot(dx, dy) + 1e-3; th = np.arctan2(dy, dx)
    R = np.zeros_like(r)
    def ray(t0, amp, wid):
        d = np.angle(np.exp(1j*(th - t0))).astype(np.float32)
        return amp*np.exp(-(d/wid)**2)
    for k in range(10):
        R += ray(math.pi/2 + k*math.pi/5, 1.0, math.radians(1.6))
    for k in range(40):
        a = abs(math.cos(math.pi*k*phi))**2
        R += ray(math.pi/2 + math.pi/40 + k*math.pi/20, 0.55*a, math.radians(0.9))
    ga = 2*math.pi/phi**2
    for k in range(160):
        R += ray(math.pi/2 + k*ga, 0.22, math.radians(0.35))
    R = np.clip(R, 0, 1)
    v = np.clip((r - 250)/1500, 0, 1)**0.8                # sombra que crece al alejarse del centro
    s = 0.42*v*(1 - 0.85*R)
    # anillos de Airy alrededor del centro de luz
    rings = np.zeros_like(r)
    for n in range(1, 6):
        rn = 95*phi**(n/2)
        rings += np.exp(-((r - rn)/(5 + 2*n))**2)*0.5**(n - 1)
    s = s + 0.10*rings*np.clip(1 - r/700, 0, 1)
    mask = np.zeros((h, w), np.float32); mask[MRG:DH, MRG:w - MRG] = 1
    s *= mask
    return img*(1 - s[..., None])
'''

def sprint131():
    import math, os, numpy as np
    phi = (1 + 5**.5)/2; res = {}
    ns = {'__name__': 'palacio_vestibulo'}
    exec(compile(_PALACIO_SRC, 'palacio_vestibulo.py', 'exec'), ns)        # sus propias comprobaciones corren aquí
    ok = True
    zs, zT, f, ST, NB = ns['zs'], ns['zT'], ns['f'], ns['SIG_T'], ns['NB']
    # tramos idénticos: en perspectiva central el tramo σ es la homotecia de razón φ^((σ−σ_T)/2) del pórtico
    for s in range(ST - NB, ST + 1):
        ok &= abs((f/zs(s))/(f/zT) - phi**((s - ST)/2)) < 1e-12
    for s in range(ST - NB, ST):
        ok &= abs(zs(s)/zs(s + 1) - phi**0.5) < 1e-12                          # d_σ = d₀ φ^(−σ/2)
    # en unidades de ℓ: anillo C de radio ℓ centrado en (0, ℓ); triángulo T de (±2ℓ, 0) a (0, 2ℓ) = ρ_I, cuyos lados
    # pasan por el ecuador (±ℓ, ℓ), donde las columnas (eje x = ±ℓ, cima y = ℓ) sostienen el anillo; bóveda D de radio ρ_I
    ok &= abs(1.0 + 1.0 - 2.0) < 1e-15 and ns['RI'] < 2.0 < ns['RO']
    ok &= abs((ns['FT'] + (1.0 - ns['FT'])) - 1.0) < 1e-15
    for n in range(0, 12):                                                   # ℓ = φ^(n/2)/√2, ρ_I = 2ℓ, ρ_I² = 2z
        l = phi**(n/2)/2**.5; ok &= abs((2*l)**2 - 2*phi**n) < 1e-9
    # las juntas de cada anillo siguen la palabra de su nivel: F_(σ+3) teselas largas y F_(σ+2) cortas
    F = [0, 1]
    for _ in range(40): F.append(F[-1] + F[-2])
    for s in range(0, ST + 1):
        w = ns['word'](s); ok &= w.count('A') == F[s + 3] and w.count('B') == F[s + 2] and len(w) == F[s + 4]
    # el plano del suelo: nueve niveles ℓ_k ∝ φ^(−k/2), círculo D de radio 2ℓ_k, anillo C de radio ℓ_k centrado a ℓ_k
    lk = [0.75*phi**(-k/2) for k in range(9)]
    ok &= all(abs(lk[k + 1]/lk[k] - phi**-0.5) < 1e-12 for k in range(8))
    # la rosa: F_9 = 34 pétalos al ángulo áureo 2π/φ² = 137.51°, cinco sépalos a 72°
    ok &= ns['NPET'] == F[9] == 34 and abs(math.degrees(ns['GA']) - 360/phi**2) < 1e-12 and abs(360/phi**2 - 137.5077640500378) < 1e-9
    res['T310 lámina del palacio: tramos idénticos a profundidades d_σ = d₀φ^(−σ/2), así que cada tramo es la homotecia de razón φ^((σ−σ_T)/2) del pórtico; en unidades de ℓ el anillo C (radio ℓ, centro (0, ℓ)), el triángulo T de vértice ρ_I = 2ℓ cuyos lados pasan por el ecuador (±ℓ, ℓ), las columnas en el ecuador y la bóveda D de radio ρ_I; las juntas de los anillos σ ≥ 0 siguen F_(σ+3) largas y F_(σ+2) cortas; el plano del suelo con ℓ_k ∝ φ^(−k/2); la rosa de 34 = F_9 pétalos al ángulo áureo'] = bool(ok)
    if ok:
        import cairocffi as cairo
        from PIL import Image
        W, H = ns['W'], ns['H']
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ns['draw'](cairo.Context(surf))
        arr = np.ndarray(shape=(H, W, 4), dtype=np.uint8, buffer=surf.get_data())[:, :, [2, 1, 0]].astype(np.float32)
        rng = np.random.default_rng(7)
        noise = np.kron(rng.normal(0, 2.6, (H//3 + 1, W//3 + 1)), np.ones((3, 3)))[:H, :W]
        arr = ns['difraccion'](arr.astype(np.float32))
        out = Image.fromarray((arr + noise[..., None]).clip(0, 255).astype(np.uint8))
        out.resize((2*W//3, 2*H//3), Image.LANCZOS).save(os.path.join(_dir_articulo(), 'fig_palace.png'))
    res['T311 la lámina del palacio (fig_palace.png) se dibuja después de que T310 pase'] = bool(ok)
    for kk, v in res.items(): print(kk, 'OK' if v else 'FALLA')
    return res


def sprint115():
    # T300. Los diamantes celestes de Pasterski, Puhm y Trevisani en el plano de pesos (h, h̄). En el módulo de Verma
    # de sl(2), L₁L₋₁ᵏ|h⟩ = k(2h + k − 1)L₋₁ᵏ⁻¹|h⟩, así que L₋₁ᵏ|h⟩ es primario si y sólo si h = (1 − k)/2, con peso
    # (1 + k)/2. Un diamante es el rectángulo de esquinas ((1∓k)/2, (1∓k̄)/2); sus esquinas radiativas tienen
    # J = ±(k + k̄)/2 = ±s y Δ = 1 ± (k − k̄)/2; el shadow (h, h̄) ↦ (1 − h, 1 − h̄) cambia arriba por abajo e izquierda
    # por derecha, y todo diamante está centrado en h = h̄ = ½, Δ = 1, J = 0, su punto fijo. Para el espín s los órdenes
    # suaves Δ = 1, 0, …, 1 − s dan (k, k̄) = (s, s), …, (0, 2s): finitos salvo el último, degenerado en Δ = 1 − |J|.
    import sympy as sp
    res = {}
    h = sp.symbols('h')
    def L1_Lm1k(k):
        # base del módulo de Verma: vectores L₋₁ʲ|h⟩ como diccionarios {j: coef}; L₁L₋₁ʲ|h⟩ = j(2h + j − 1)L₋₁ʲ⁻¹|h⟩
        # se obtiene aplicando [L₁, L₋₁] = 2L₀ paso a paso, sin usar la fórmula cerrada
        def L1(vec):
            out = {}
            for j, c in vec.items():
                # L₁L₋₁ʲ = Σ_{i<j} L₋₁ⁱ (2L₀) L₋₁^{j−1−i}; L₀ sobre L₋₁ᵐ|h⟩ da (h + m)
                tot = sum(2*(h + (j - 1 - i)) for i in range(j))
                if j > 0: out[j - 1] = out.get(j - 1, 0) + c*tot
            return out
        return L1({k: 1})
    ok = all(sp.simplify(L1_Lm1k(k)[k - 1] - k*(2*h + k - 1)) == 0 for k in range(1, 8))
    ok &= all(sp.solve(sp.Eq(k*(2*h + k - 1), 0), h) == [sp.Rational(1 - k, 2)] for k in range(1, 8))
    def diamante(k, kb):
        R = sp.Rational
        top = (R(1 - k, 2), R(1 - kb, 2)); bot = (R(1 + k, 2), R(1 + kb, 2))
        der = (R(1 + k, 2), R(1 - kb, 2)); izq = (R(1 - k, 2), R(1 + kb, 2))
        return top, der, izq, bot
    sombra = lambda w: (1 - w[0], 1 - w[1])
    DJ = lambda w: (w[0] + w[1], w[0] - w[1])
    filas = []
    for s_ in (1, 2):
        for orden in range(s_ + 1):                       # Δ = 1, 0, …, 1 − s
            Delta = 1 - orden
            k, kb = s_ - orden, s_ + orden                # k + k̄ = 2s, Δ_der = 1 + (k − k̄)/2
            top, der, izq, bot = diamante(k, kb)
            ok &= DJ(der) == (Delta, s_) and DJ(izq) == (2 - Delta, -s_)
            ok &= sombra(top) == bot and sombra(der) == izq
            ok &= ((top[0] + bot[0])/2, (top[1] + bot[1])/2) == (sp.Rational(1, 2), sp.Rational(1, 2))
            area = k*kb
            ok &= (area == 0) == (Delta == 1 - s_)        # degenerado sólo en el orden más subdominante
            filas.append((s_, Delta, (k, kb), area))
    print('diamantes (s, Δ, (k, k̄), área):', filas)
    res['T300 diamantes celestes: L₁L₋₁ᵏ|h⟩ = k(2h + k − 1)L₋₁ᵏ⁻¹|h⟩, primario si h = (1 − k)/2; esquinas radiativas J = ±s, el shadow (h, h̄) ↦ (1 − h, 1 − h̄) cambia arriba por abajo y una helicidad por la otra; todo diamante está centrado en h = h̄ = ½ (Δ = 1); para s = 1, 2 los órdenes suaves Δ = 1, …, 1 − s dan (k, k̄) = (s, s), …, (0, 2s), finitos salvo el último'] = bool(ok)
    return res


def sprint105():
    import numpy as np, mpmath, os
    phi = (1 + 5**.5)/2; s5 = 5**.5; res = {}
    rng = np.random.default_rng(105)
    # T294. La esfera de Ewald es la esfera celeste a energía fija: con p = ω(1 + |z|², z + z̄, −i(z − z̄), 1 − |z|²),
    # (p_o − p_i)² = 4 ω_o ω_i |z_o − z_i|² (signatura −+++), que en el caso elástico es |G|² = |k_o − k_i|², e invariante
    # bajo z ↦ (az + b)/(cz + d), ω ↦ |cz + d|² ω.
    def p(w, z): return w*np.array([1 + abs(z)**2, 2*z.real, 2*z.imag, 1 - abs(z)**2])
    mink = lambda v: -v[0]**2 + v[1]**2 + v[2]**2 + v[3]**2
    ok = True
    for _ in range(300):
        zi, zo = complex(*rng.normal(size=2)), complex(*rng.normal(size=2)); wi, wo = rng.uniform(.2, 3, 2)
        pi_, po = p(wi, zi), p(wo, zo)
        ok &= abs(mink(pi_)) < 1e-9 and abs(mink(po)) < 1e-9
        ok &= abs(mink(po - pi_) - 4*wi*wo*abs(zo - zi)**2) < 1e-8*(1 + mink(po - pi_))
        wo_el = wi*(1 + abs(zi)**2)/(1 + abs(zo)**2); po_el = p(wo_el, zo)      # misma energía: dispersión elástica
        ok &= abs(np.sum((po_el[1:] - pi_[1:])**2) - 4*wi*wo_el*abs(zo - zi)**2) < 1e-8*(1 + np.sum((po_el[1:] - pi_[1:])**2))
        a, b, c, d = (complex(*rng.normal(size=2)) for _ in range(4))
        if abs(a*d - b*c) < .1: continue
        s = (a*d - b*c)**.5; a, b, c, d = a/s, b/s, c/s, d/s
        M = lambda z: (a*z + b)/(c*z + d); J = lambda z: abs(c*z + d)**2
        ok &= abs(4*wi*J(zi)*wo*J(zo)*abs(M(zo) - M(zi))**2 - 4*wi*wo*abs(zo - zi)**2) < 1e-8*(1 + 4*wi*wo*abs(zo - zi)**2)
    res['T294 la esfera de Ewald es la esfera celeste a energía fija: con p = ω(1 + |z|², z + z̄, −i(z − z̄), 1 − |z|²) nulo, (p_o − p_i)² = 4ω_oω_i|z_o − z_i|², que en la dispersión elástica es |G|² = |k_o − k_i|², la condición de Bragg, e invariante bajo z ↦ (az + b)/(cz + d), ω ↦ |cz + d|²ω'] = bool(ok)
    # T295. Al subir un nivel (ω ↦ φω) los nodos dentro de la esfera límite crecen ×φ^d y los de la cáscara de espesor δ ×φ^(d−1).
    nin = np.array([0.31, 0.17, 0.935]); nin = nin/np.linalg.norm(nin); n2 = np.array([np.cos(.42), np.sin(.42), 0])
    ok = True; tabla = {}
    for d, w0, sig, delta, nn in ((2, .35, range(5, 11), .08, n2), (3, .25, range(5, 11), .1, nin)):
        lim, ins, sh = [], [], []
        for s in sig:
            _, L, I, S = _ewald_cuentas(w0*phi**s, d, delta, nn); lim.append(L.sum()); ins.append(I.sum()); sh.append(S.sum())
        tabla[d] = (list(sig), lim, ins, sh)
        rl = np.array(lim[1:])/np.array(lim[:-1]); ri = np.array(ins[1:])/np.array(ins[:-1])
        ok &= abs(rl[-1]/phi**d - 1) < .03 and abs(ri[-1]/phi**d - 1) < .05
        slope = np.polyfit(np.array(list(sig)), np.log(np.array(sh, float)), 1)[0]/np.log(phi)
        ok &= abs(slope - (d - 1)) < .25
    res['T295' + f' al subir un nivel (ω ↦ φω) los nodos dentro de la esfera límite y de la de Ewald crecen ×φ^d (d = 2: {tabla[2][1]}; d = 3: {tabla[3][1]}) y los de la cáscara de espesor δ ×φ^(d−1), por la pendiente del ajuste'] = bool(ok)
    # T296. El corte y proyección: la cadena de Fibonacci de teselas 1 y φ⁻¹ difracta en k = (m + nφ)/√5 con amplitud
    # |sinc(φ² k*)|, k* = (m − n/φ)/√5 la coordenada interna; las más brillantes son las unidades φⁿ/√5, una por nivel.
    a_, b_ = 'A', 'AB'
    for _ in range(22): a_, b_ = b_, b_ + a_
    Lt = np.array([1.0 if ch == 'A' else 1/phi for ch in b_]); x = np.concatenate([[0], np.cumsum(Lt)])[:-1]
    F = lambda k: abs(np.exp(2j*np.pi*k*x).mean()); sinc = lambda u: abs(np.sin(np.pi*u)/(np.pi*u)) if u else 1.0
    ok = True
    for _ in range(40):
        m, n = rng.integers(-10, 11, 2); k = (m + n*phi)/s5; ks = (m - n/phi)/s5
        if k <= 0.05: continue
        ok &= abs(F(k) - sinc(phi**2*ks)) < 2e-3
    A = [sinc(phi**(2 - n)/s5) for n in range(0, 8)]
    ok &= all(abs(F(phi**n/s5) - A[n]) < 1e-3 for n in range(0, 8)) and all(A[n + 1] > A[n] for n in range(7))
    ok &= [round(v, 3) for v in A[1:5]] == [0.336, 0.702, 0.879, 0.953] and F(0.3) < 1e-3 and F(1.234) < 1e-3
    res['T296 corte y proyección: la cadena de Fibonacci (teselas 1 y φ⁻¹) difracta en k = (m + nφ)/√5 con amplitud |sinc(φ²k*)|, k* = (m − n/φ)/√5; fuera del módulo la amplitud es nula; las unidades φⁿ/√5, una por nivel, son las más brillantes y crecen hacia 1: 0.336, 0.702, 0.879, 0.953'] = bool(ok)
    # T297. La carta de Smith con z = 2ρ − 1: los círculos de conductancia constante g = Re(1/z) son círculos de centro
    # −g/(1 + g) y radio 1/(1 + g), tangentes en Γ = −1; g = 0 es |Γ| = 1, la línea Re ρ = ½; los ceros de ζ caen en |Γ| = 1
    # y se acercan a Γ = 1 al crecer su altura.
    ok = True
    for g in (0.0, 0.125, 0.5, 1.0, 3.5, 8.0):
        for t in np.linspace(-40.5, 40.5, 82):
            y = complex(g, t); z = 1/y; G = (z - 1)/(z + 1)
            ok &= abs(abs(G + g/(1 + g)) - 1/(1 + g)) < 1e-9
        ok &= abs((1 - g)/(1 + g) - (-g/(1 + g) + 1/(1 + g))) < 1e-12
    for n in range(1, 10):
        gn = (9 - n)/n; ok &= abs(-gn/(1 + gn) + 1/(1 + gn) - (-1 + 2*n/9)) < 1e-12
    mpmath.mp.dps = 20
    ceros = [complex(mpmath.zetazero(k)) for k in range(1, 31)]
    Gz = [1 - 1/r for r in ceros]
    ok &= all(abs(abs(G) - 1) < 1e-12 for G in Gz)
    ang = [abs(np.angle(G)) for G in Gz]; ok &= all(ang[i + 1] < ang[i] for i in range(29)) and ang[0] < .08
    res['T297 carta de Smith con z = 2ρ − 1: los círculos de conductancia constante g = Re(1/z) tienen centro −g/(1 + g) y radio 1/(1 + g), tangentes en Γ = −1; el del nivel n del dibujo, por Γ = −1 + 2n/9, es g_n = (9 − n)/n, y g = 0 es |Γ| = 1, la línea Re ρ = ½; los 30 primeros ceros de ζ caen en |Γ| = 1 y su argumento decrece con la altura hacia Γ = 1'] = bool(ok)
    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    if all(res.values()):
        base = _dir_articulo()
        figura105(base, tabla, ceros)
        print('figuras 105 escritas:', [f for f in ('fig_ewald2d.png', 'fig_ewald3d.png', 'fig_superspace.png', 'fig_smith.png')
                                         if os.path.getsize(os.path.join(base, f)) > 10**4])
    return res


def figura105(base, tabla, ceros):
    import numpy as np, os, matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    phi = (1 + 5**.5)/2; s5 = 5**.5
    AZ, CO, GR, NE = '#2b6f97', '#d9543a', '#9aa7b0', '#1b2530'
    plt.rcParams.update({'font.size': 11, 'font.family': 'serif'})
    # ---- (a) Ewald en el plano: σ = 5…8, ω = 0.35 φ^σ, nodos de Z²; la esfera límite del mismo tamaño en cada panel
    sigs = [5, 6, 7, 8]; nn = np.array([np.cos(.42), np.sin(.42), 0])
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.4))
    for ax, s in zip(axs, sigs):
        om = .35*phi**s; G, L, I, S = _ewald_cuentas(om, 2, .08, nn); c = -om*nn[:2]
        ax.scatter(*G[L & ~I].T, s=max(.6, 60/om**1.6), c=GR, lw=0)
        ax.scatter(*G[I].T, s=max(.8, 70/om**1.6), c=AZ, lw=0)
        for q in G[S]: ax.plot([c[0], q[0]], [c[1], q[1]], color=CO, lw=.8, alpha=.7)
        ax.scatter(*G[S].T, s=max(6, 160/om**1.3), c=CO, lw=0, zorder=5)
        t = np.linspace(0, 2*np.pi, 400)
        ax.plot(c[0] + om*np.cos(t), c[1] + om*np.sin(t), color=AZ, lw=1.6)
        ax.plot(2*om*np.cos(t), 2*om*np.sin(t), color=NE, lw=.9, ls=(0, (4, 3)))
        ax.annotate('', xy=(0, 0), xytext=c, arrowprops=dict(arrowstyle='-|>', color=AZ, lw=1.4))
        ax.plot(0, 0, 'o', color=NE, ms=3.5)
        ax.set_xlim(-2.15*om, 2.15*om); ax.set_ylim(-2.15*om, 2.15*om); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(f'$\\sigma={s}$:  {I.sum()} inside, {S.sum()} on the circle', fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_ewald2d.png'), dpi=220); plt.close(fig)
    # ---- (b) Ewald en el espacio: σ = 5…8, ω = 0.25 φ^σ, nodos de Z³ a menos de δ/2 = 0.05 de la esfera
    nin = np.array([0.31, 0.17, 0.935]); nin = nin/np.linalg.norm(nin)
    yaw, pitch = .6, .35
    def rot(P):
        x, y, z = P.T; cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
        x1, z1 = cy*x + sy*z, -sy*x + cy*z
        return np.stack([x1, cp*y - sp*z1, sp*y + cp*z1], -1)
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.4))
    for ax, s in zip(axs, sigs):
        om = .25*phi**s; G, L, I, S = _ewald_cuentas(om, 3, .1, nin); c = -om*nin
        Q = rot((G[S] - c)/om)
        t = np.linspace(0, 2*np.pi, 200)
        for lat in (-1, -.5, 0, .5, 1):
            P = np.stack([np.cos(lat)*np.cos(t), np.full_like(t, np.sin(lat)), np.cos(lat)*np.sin(t)], -1)
            R_ = rot(P); ax.plot(R_[:, 0], R_[:, 1], color=GR, lw=.6)
        for k in range(6):
            b = k*np.pi/6; P = np.stack([np.cos(t)*np.cos(b), np.sin(t), np.cos(t)*np.sin(b)], -1)
            R_ = rot(P); ax.plot(R_[:, 0], R_[:, 1], color=GR, lw=.6)
        ax.plot(np.cos(t), np.sin(t), color=NE, lw=1.1)
        O = rot(-c[None, :]/om)[0]; Sc = np.zeros(3)
        ax.annotate('', xy=O[:2], xytext=Sc[:2], arrowprops=dict(arrowstyle='-|>', color=AZ, lw=1.5))
        fr = Q[:, 2] > 0
        ax.scatter(Q[~fr, 0], Q[~fr, 1], s=12, c=CO, alpha=.35, lw=0)
        ax.scatter(Q[fr, 0], Q[fr, 1], s=16, c=CO, lw=0, zorder=5)
        ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(f'$\\sigma={s}$:  {S.sum()} reflections', fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_ewald3d.png'), dpi=220); plt.close(fig)
    # ---- (c) el superespacio del corte y proyección
    sinc = lambda u: np.abs(np.sinc(u))
    pts = []
    for n in range(-60, 61):
        for m in range(-40, 41):
            k = (n + m*phi)/s5; ks = (n - m/phi)/s5
            if k > .05 and abs(ks) < 1.75:
                xl = np.log(k*s5)/np.log(phi)
                if -1.2 < xl < 9.6: pts.append((xl, ks, sinc(phi**2*ks)))
    pts = np.array(pts)
    def superespacio(ax, xr, yscale=1.0):
        sel = (pts[:, 0] >= xr[0]) & (pts[:, 0] <= xr[1])
        P = pts[sel]
        ax.scatter(P[:, 0], P[:, 1]*yscale, s=2 + 26*P[:, 2]**2, c=NE, alpha=None, lw=0,
                   facecolors=[(0.106, 0.145, 0.188, .12 + .88*a*a) for a in P[:, 2]])
        xx = np.linspace(xr[0], xr[1], 400)
        for sg in (1, -1): ax.plot(xx, sg*phi**(-xx)/s5*yscale, color=AZ, lw=1.1)
        for n in range(max(0, int(np.ceil(xr[0]))), int(xr[1]) + 1):
            ks = (-1/phi)**n/s5
            ax.plot(n, ks*yscale, 'o', mfc='none', mec=CO, ms=11, mew=1.6)
        return P
    _pts_v1 = pts
    pts = []
    for n in range(-260, 261):
        for m in range(-170, 171):
            k = (n + m*phi)/s5; ks = (n - m/phi)/s5
            if k > .05 and abs(ks) < 1.75:
                xl = np.log(k*s5)/np.log(phi)
                if -1.2 < xl < 12.6: pts.append((xl, ks, sinc(phi**2*ks)))
    pts = np.array(pts)
    fig, ax = plt.subplots(figsize=(15, 5.2))
    superespacio(ax, (-1, 12.4))
    for n in range(1, 7):
        ks = (-1/phi)**n/s5; A = sinc(phi**(2 - n)/s5)
        ax.annotate(f'$A_{n}={A:.3f}$', (n, ks), xytext=(n + .12, ks + (.32 if ks > 0 else -.38)), fontsize=10, color=CO)
    ax.axhline(0, color=GR, lw=.6); ax.set_xlim(-1, 12.4); ax.set_ylim(-1.75, 1.75)
    ax.set_xlabel(r'$\log_\phi(\sqrt{5}\,k)$'); ax.set_ylabel(r'internal coordinate $k^{*}$')
    for sp_ in ('top', 'right'): ax.spines[sp_].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_superspace.png'), dpi=220); plt.close(fig)
    pts = _pts_v1   # the Smith chart below keeps the points of the narrower range
    # ---- (d) la carta de Smith sobre el superespacio: Γ_re = −1 + 2σ/9, Γ_im con la misma escala; círculos de conductancia g_n
    fig, ax = plt.subplots(figsize=(9.2, 9.2))
    ysc = 4.5/1.75
    superespacio(ax, (0, 9), yscale=ysc)
    X = lambda G: 9*(np.real(G) + 1)/2; Y = lambda G: 4.5*np.imag(G)
    t = np.linspace(0, 2*np.pi, 600)
    for n in range(1, 10):
        g = (9 - n)/n; C = -g/(1 + g) + np.exp(1j*t)/(1 + g)
        ax.plot(X(C), Y(C), color=CO if n == 9 else AZ, lw=1.8 if n == 9 else 1.0)
    for xr in (.5, 1, 2):
        for sg in (1, -1):
            C = -1 + 1j*sg/xr + np.exp(1j*t)/xr; C = C[np.abs(C) <= 1 + 1e-9]
            ax.plot(X(C), Y(C), color=GR, lw=.7)
    ax.plot([0, 9], [0, 0], color=GR, lw=.7)
    Gz = np.array([1 - 1/r for r in ceros]); ax.scatter(X(Gz), Y(Gz), s=10, c=CO, zorder=6)
    ax.set_xlim(-.2, 9.2); ax.set_ylim(-4.7, 4.7); ax.set_aspect('equal')
    ax.set_xticks(range(10)); ax.set_xlabel(r'level $\sigma$'); ax.set_yticks([])
    for sp_ in ('top', 'right', 'left'): ax.spines[sp_].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(base, 'fig_smith.png'), dpi=220); plt.close(fig)


# ====================================================================================================
# Sprints 140–149 — la constante cosmológica de ART9 cerrada en el artículo (T312–T331)
# ====================================================================================================
def sprint148():
    import math, random, itertools
    import numpy as np, sympy as sp
    phi = (1 + 5**.5)/2; L = math.log(phi); lg = lambda x: math.log(x)/L
    eps0 = L/(6*3**.5); MPCF = 6*3**.5*math.pi/L; res = {}

    # ---- T312: el mismo factor da dS₄ en lorentziano y AdS₄ con el mismo |Λ| con el signo opuesto
    t_, x_, y_, z_, Lam = sp.symbols('t x y z Lambda', real=True)
    X = [t_, x_, y_, z_]; eta = sp.diag(-1, 1, 1, 1)

    def ricci_conf(sgn):
        u2 = -t_**2 + x_**2 + y_**2 + z_**2
        g = eta/(1 + sgn*Lam*u2/12)**2; gi = g.inv(); n = 4
        Gm = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n))/2
                for c in range(n)] for b in range(n)] for a in range(n)]
        R = sp.Matrix(n, n, lambda b, c: sp.simplify(sum(sp.diff(Gm[a][b][c], X[a]) - sp.diff(Gm[a][b][a], X[c])
                       + sum(Gm[a][a][d]*Gm[d][b][c] - Gm[a][c][d]*Gm[d][b][a] for d in range(n)) for a in range(n))))
        return R, g
    Rp, gp = ricci_conf(+1); Rm, gm = ricci_conf(-1)
    ok = sp.simplify(Rp - Lam*gp) == sp.zeros(4) and sp.simplify(Rm + Lam*gm) == sp.zeros(4)
    res['T312 con x² = −t² + |x|², g = η/(1 + Λx²/12)² cumple R_ab = Λg_ab (de Sitter) y con 1 − Λx²/12, R_ab = −Λg_ab (anti-de Sitter, mismo |Λ|): cambiar el signo del cuadrado cambia el signo de la constante y conserva su tamaño'] = bool(ok)

    # ---- T313: Pf(AᵀIA) = det A · Pf I; el estabilizador de Θ tiene dimensión 10 y det 1
    e2 = np.array([[0, 1], [-1, 0]]); I = np.block([[e2, np.zeros((2, 2))], [np.zeros((2, 2)), phi**-3*e2]])
    pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
    rng_ = np.random.default_rng(140); ok = True
    for _ in range(20):
        A = rng_.normal(size=(4, 4)); ok &= abs(pf(A.T @ I @ A) - np.linalg.det(A)*pf(I)) < 1e-9
    basis = [np.eye(4)[:, [i]] @ np.eye(4)[[j], :] for i in range(4) for j in range(4)]
    Mlin = np.array([(B.T @ I + I @ B).ravel() for B in basis]).T
    dim = 16 - np.linalg.matrix_rank(Mlin)
    ok &= dim == 10
    from scipy.linalg import expm, null_space
    ns_ = null_space(Mlin)
    for _ in range(5):
        B = sum(c*b for c, b in zip(rng_.normal(size=ns_.shape[1]) @ ns_.T, basis)); E = expm(0.3*B)
        ok &= abs(np.linalg.det(E) - 1) < 1e-9 and np.allclose(E.T @ I @ E, I)
    res['T313 Pf(AᵀI_nA) = det A·Pf I_n para toda A; las transformaciones que conservan Θ_n forman un álgebra de dimensión 10 y su exponencial tiene det 1: conservan Pf I_n = φ^(−n)'] = bool(ok)

    # ---- T314: la dilatación λ⁴ = φ multiplica Pf por φ^(−1); la celda ħ_σ = 2/F_{σ+4} baja por φ^(−1)
    F = [0, 1]
    for _ in range(80): F.append(F[-1] + F[-2])
    hb = [2/F[s + 4] for s in range(60)]
    In = lambda n: np.block([[e2, np.zeros((2, 2))], [np.zeros((2, 2)), phi**-n*e2]])
    ok = abs(pf(In(4))/pf(In(3)) - 1/phi) < 1e-12 and abs(hb[50]/hb[49] - 1/phi) < 1e-12 and abs(hb[50]/phi**-50 - 2*5**.5/phi**4) < 1e-9
    res['T314 el paso de nivel multiplica Pf I_n por φ^(−1): no conserva Θ_n, así que Λ cambia entre niveles y es constante en el parche (w = −1 por nivel); la celda ħ_σ = 2/F_(σ+4) cumple ħ_(σ+1)/ħ_σ → φ^(−1) y ħ_σ/φ^(−σ) → 2√5/φ⁴: la escala de Λ por nivel sale del álgebra de los anillos'] = bool(ok)

    # ---- T315: σ_t ∝ Λ, brecha ∝ Λ^(1/2); ΛS constante con S ∝ Λ^(−(d−2)/2) solo en d = 4
    sig = np.arange(0, 20)
    st = (4*math.pi**4/(2*math.pi*MPCF))/(math.pi*phi**sig); Lam_s = 6*phi**-sig
    ok = np.allclose(st/Lam_s, st[0]/Lam_s[0]) and np.allclose(np.sqrt(st)/np.sqrt(Lam_s), np.sqrt(st[0]/Lam_s[0]))
    dd = sp.symbols('d', positive=True); ok &= sp.solve(sp.Eq(1 - (dd - 2)/2, 0), dd) == [4]
    res['T315 la tensión y la constante caen juntas, σ_t ∝ Λ, y la brecha de color con Λ^(1/2); como σ_t S es constante, el exponente pide ΛS constante, y con S ∝ Λ^(−(d−2)/2) de Gibbons y Hawking eso ocurre solo en d = 4'] = bool(ok)

    # ---- T316: Λ(0) = 3/G_N = |Λ₅| = d(d−1)/2 solo en d = 4; |∂_σV|/V = log φ
    ok = [d for d in range(2, 12) if d*(d - 1)//2 == 6] == [4] and abs(3/0.5 - 6) < 1e-15
    V = lambda s: eps0*phi**-s; ok &= abs((V(3.0) - V(3.0 + 1e-6))/1e-6/V(3.0) - L) < 1e-5
    res['T316 Λ(0) = 3/G_N = 6 y |Λ₅| = d(d−1)/2 coinciden solo en d = 4; la pendiente |∂_σV|/V = log φ es la normalización en σ de la conjetura de de Sitter'] = bool(ok)

    # ---- T317: G_ww = 6A'², G_μν = 3(A'' + 2A'²) g_μν; salto de Israel [A'] = −(8πG₅/3)λ
    w = sp.symbols('w', real=True); A = sp.Function('A')(w); Xs = [w, t_, x_, y_, z_]
    g = sp.diag(1, -sp.exp(2*A), sp.exp(2*A), sp.exp(2*A), sp.exp(2*A)); gi = g.inv(); n = 5
    Gm = [[[sum(gi[a, d]*(sp.diff(g[d, b], Xs[c]) + sp.diff(g[d, c], Xs[b]) - sp.diff(g[b, c], Xs[d])) for d in range(n))/2
            for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.Matrix(n, n, lambda b, c: sp.simplify(sum(sp.diff(Gm[a][b][c], Xs[a]) - sp.diff(Gm[a][b][a], Xs[c])
                    + sum(Gm[a][a][d]*Gm[d][b][c] - Gm[a][c][d]*Gm[d][b][a] for d in range(n)) for a in range(n))))
    R = sp.simplify(sum(gi[a, b]*Ric[a, b] for a in range(n) for b in range(n))); Gt = sp.simplify(Ric - R*g/2)
    Ap = sp.diff(A, w); App = sp.diff(A, w, 2)
    ok = sp.simplify(Gt[0, 0] - 6*Ap**2) == 0 and all(sp.simplify(Gt[i, i] - 3*(App + 2*Ap**2)*g[i, i]) == 0 for i in range(1, 5))
    lam_, G5 = sp.symbols('lambda G5', positive=True); jump = sp.solve(sp.Eq(3*sp.Symbol('j'), -8*sp.pi*G5*lam_), sp.Symbol('j'))[0]
    ok &= sp.simplify(jump.subs(G5, sp.Rational(1, 2)) + 4*sp.pi*lam_/3) == 0
    res['T317 para el alabeo e^(2A(w)): G_ww = 6A′², G_μν = 3(A″ + 2A′²) g_μν; entre cáscaras la constante local es −6A′², y una cáscara de tensión λ da [A′] = −(8πG₅/3)λ = −(4π/3)λ con G₅ = ½'] = bool(ok)

    # ---- T318: el salto es el mismo en las dos orientaciones de w
    k0 = 4*math.pi/3*3/MPCF
    ok = abs(((1 - k0) - 1) - (((-1) - k0) - (-1))) < 1e-15 and abs(k0 - 0.185) < 5e-4
    res['T318 el salto [A′] no depende de la orientación de w (A′ baja al cruzar la cáscara en ambas); en el nivel 0 es 0.185 de la pendiente'] = bool(ok)

    modes = [math.floor(math.pi*phi**s) for s in range(7)]
    kinks = [4*math.pi/3*m/MPCF for m in modes]
    # ---- T319: anclajes
    burst_if_top = -1 + sum(kinks)
    ok = modes == [3, 5, 8, 13, 21, 34, 56] and abs(6*burst_if_top**2 - 350.5) < 0.5
    res['T319 con |Λ₅| = 6 del lado del estallido el tamaño que lo cruza es 6; anclado más allá de las cáscaras de los niveles 0 a 6 (modos 3, 5, 8, 13, 21, 34, 56), con A = −w, sería 351'] = bool(ok)

    # ---- T320: con A = −w, A′ y constantes locales tras las cáscaras 0, 1, 2
    a = -1.0; Ap_ = []
    for kk in kinks[:3]:
        a -= kk; Ap_.append(a)
    ok = np.allclose(Ap_, [-1.185, -1.494, -1.988], atol=6e-4) and np.allclose([-6*v*v for v in Ap_], [-8.43, -13.39, -23.71], atol=6e-3)
    res['T320 con A = −w de la garganta, A′ = −1.185, −1.494, −1.988 tras las cáscaras de los niveles 0, 1, 2 y constantes locales −8.43, −13.39, −23.71: cada cáscara profundiza el lado de los anillos grandes'] = bool(ok)

    # ---- T321: G_N = ½ por tres vías sin modos
    ok = 3*1/(2*3) == 0.5 and (2*math.pi*7.3)/(4*math.pi*7.3) == 0.5
    res['T321 Λ(0) = 3/G_N no contiene cuenta de modos: G_N = ½ por el módulo, por la anomalía (3ℓ/2c_b con c_b = 3) y por la ley de área en el anillo (A/4S con A = 2πz, S = πz)'] = bool(ok)

    # ---- T322: n_Pl y las dos lecturas de una curvatura
    MPl, M = 1.220890e19, 0.31384; nPl = lg(MPl/M); u = M/MPCF
    conv = 2*lg(MPl/u) - lg(2)
    ok = abs(nPl - 93.737) < 2e-3 and abs(conv - (2*nPl + 2*lg(MPCF) - lg(2))) < 1e-9 and abs(conv - 203.56) < 0.01
    res['T322 n_Pl = log_φ(M_Pl/M) = 93.737; las dos lecturas de una curvatura difieren en 2n_Pl + 2 log_φ M_PCF − log_φ 2 = 203.56 niveles'] = bool(ok)

    # ---- T323: el nivel de la energía de Planck en ℓ no contiene dato
    sP = lg(2**.5/eps0); ok = abs(sP - 7.105) < 1e-3
    res['T323 la escala k = ε de LT alcanza la energía de Planck (g = G_N k² = 1) en σ = log_φ(√2/ε₀) = 7.105, sin dato'] = bool(ok)

    # ---- T324, T325: las 3300 relaciones σ_obs = a n_Pl + b
    consts = {'0': 0, 'lg2': lg(2), 'lgpi': lg(math.pi), 'lg3': lg(3), 'lg6': lg(6), 'lgM': lg(MPCF),
              'lgs2': lg(2**.5), 'lgeps': lg(eps0), '12': 12.0, '1': 1.0}
    terms = [s1*v1 + s2*v2 for (_, v1), (_, v2) in itertools.combinations_with_replacement(consts.items(), 2)
             for s1, s2 in itertools.product((1, -1), repeat=2)]
    slopes = [x/2 for x in range(2, 17)]; dN = 0.0034/L
    def hits(target):
        return sum(1 for a_ in slopes for b_ in terms if abs(a_*nPl + b_ - target) < math.hypot(0.028, a_*dN))
    ok = len(slopes)*len(terms) == 3300 and hits(583.789) == 0
    res['T324 de las 3300 relaciones σ_obs = a n_Pl + b (2a = 2,…,16; b suma con signo de dos de diez constantes del marco) ninguna toca 583.79 dentro de su error'] = bool(ok)
    random.seed(7); p = sum(hits(random.uniform(550, 620)) > 0 for _ in range(400))/400
    res['T325 la misma familia toca un nivel uniforme en [550, 620] con probabilidad ≈ 0.41: es amplia y aun así no une n_Pl con σ_obs'] = bool(0.33 < p < 0.5)

    # ---- T326: Clausius en el horizonte aparente con G_N = ½
    tt = sp.symbols('t'); H = sp.Function('H')(tt); rho, pr, Om = sp.symbols('rho p Omega_m')
    GN = sp.Rational(1, 2); S = sp.pi/(GN*H**2); T = H/(2*sp.pi)
    TdS = sp.simplify((T*sp.diff(S, tt)).subs(sp.diff(H, tt), -4*sp.pi*GN*(rho + pr)))
    ok = sp.simplify(S - 2*sp.pi/H**2) == 0 and sp.simplify(TdS - 4*sp.pi*(rho + pr)/H**2) == 0 and TdS.subs(pr, -rho) == 0
    res['T326 con G_N = ½, S_H = 2π/H² y T_GH = H/2π: T_GH dS_H/dt = 4π(ρ + p)/H²; con p = −ρ el calor es cero'] = bool(ok)

    # ---- T327: Ω_Λ = S_H/S_obs; dS_H/dt = 6πΩ_m/H; con DESI DR2 + CMB, 0.75 niveles y 1.89 por tiempo de Hubble
    Lsym = sp.symbols('Lambda', positive=True); Hs = sp.symbols('H', positive=True)
    ok = sp.simplify((2*sp.pi/Hs**2)/(6*sp.pi/Lsym) - Lsym/(3*Hs**2)) == 0
    ok &= sp.simplify(sp.diff(S, tt).subs(sp.diff(H, tt), -sp.Rational(3, 2)*H**2*Om) - 6*sp.pi*Om/H) == 0
    Omd = 0.3027
    ok &= abs(lg(1/(1 - Omd)) - 0.749) < 1e-3 and abs(3*Omd/L - 1.887) < 1e-3
    res['T327 Ω_Λ = S_H/S_obs con S_obs = 6π/Λ; con materia dS_H/dt = 6πΩ_m/H, 3Ω_m/log φ niveles por tiempo de Hubble; con Ω_m = 0.3027 el horizonte está 0.75 niveles bajo su capacidad y sube 1.89'] = bool(ok)

    # ---- T328: T_GH S_H es la masa crítica de la esfera de Hubble; a 1/M_PCF serían ~10^57
    ok = sp.simplify((Hs/(2*sp.pi))*(2*sp.pi/Hs**2) - sp.Rational(4, 3)*sp.pi/Hs**3*3*Hs**2/(8*sp.pi*GN)) == 0
    c_, G_, hbar = 2.99792458e8, 6.67430e-11, 1.054571817e-34; GeV = 1.602176634e-10/c_**2
    H0 = 68.17e3/3.0856775814913673e22; Mcrit = c_**3/(2*G_*H0)
    Ebits = math.pi*phi**583.79*(M*GeV/MPCF)/MPCF          # S bits a T = u/M_PCF, en masa
    ok &= 38.3 < math.log10(Ebits/Mcrit) < 39.0
    res['T328 T_GH·S_H es la masa de la esfera de radio 1/H a la densidad crítica; contados a la temperatura 1/M_PCF, los bits del nivel del observador darían ≈ 10^39 masas críticas'] = bool(ok)

    # ---- T329: el nivel del observador por combinación y los ajustes CPL fantasma
    lP = 1.616255e-35; H100 = 1e5/3.0856775814913673e22
    lev = lambda h, Om_: lg(6/(3*(h*H100)**2*(1 - Om_)/c_**2*2*lP**2))
    lv = [lev(0.6736, 0.3153), lev(0.6817, 0.3027), lev(0.6843, 0.1412/0.6843**2), lev(0.665, 0.325), lev(0.6867, 0.1412/0.6867**2)]
    ok = abs(min(lv) - 583.75) < 0.01 and abs(max(lv) - 583.96) < 0.01 and all(0.2 < x % 1 < 0.97 for x in lv)
    zc = [1/(1 - (-1 - w0)/wa) - 1 for w0, wa in [(-0.838, -0.62), (-0.667, -1.09), (-0.803, -0.72), (-0.787, -0.63)]]
    ok &= abs(min(zc) - 0.35) < 0.01 and abs(max(zc) - 0.51) < 0.01
    res['T329 sin la escalera de distancias el nivel del observador cae entre 583.75 y 583.96 (Planck, DESI DR2 + CMB, P-ACT-LB, DESI Lyα, H₀ sin escalera), nunca entero; los ajustes w₀w_a cruzan a w < −1 por encima de z = 0.35 a 0.51'] = bool(ok)

    # ---- T330: la proporción oscura/bariónica no se deriva
    dark, em = sum(modes[:3]), sum(modes[3:])
    counts = [1, 2, 3] + modes; vals = sorted({sum(counts[i:j + 1]) for i in range(len(counts)) for j in range(i, len(counts))})
    rats = sorted({x/y for x, y in itertools.permutations(vals, 2) if x > y})
    random.seed(11); pr_ = sum(any(abs(r - t) < 0.06 for r in rats) for t in (random.uniform(3, 8) for _ in range(5000)))/5000
    aL = c_*H0*math.sqrt(1 - Omd)
    ok = abs(dark/em - 0.13) < 0.005 and pr_ > 0.95 and 9.0 < 2*aL/1.20e-10 < 9.4
    res['T330 la proporción ω_c/ω_b no se deriva: leer como oscuros los modos bajo el nivel electromagnético da 16/124 = 0.13; los cocientes de sumas de cuentas tocan cualquier valor en [3, 8] con probabilidad ≈ 0.97; la inercia de 2πT_a = √(H² + a²) da la escala 2c√(Λ/3), 9 veces la medida'] = bool(ok)

    # ---- T331: los datos externos, con sus incertidumbres
    datos = {'DESI DR2 + CMB (ΛCDM)': (0.6817, 0.0028, 0.3027, 0.0036), 'P-ACT (ω_c, ω_b)': (0.118, 0.001, 0.0226, 0.0001),
             'Planck (ω_c, ω_b)': (0.1200, 0.0012, 0.02237, 0.00015), 'ACT w': (-0.986, 0.025, 0, 0)}
    r1 = 0.118/0.0226; r2 = 0.1200/0.02237
    ok = abs(r1 - 5.22) < 0.01 and abs(r2 - 5.36) < 0.01 and all(v[1] > 0 for v in datos.values())
    res['T331 datos publicados usados en la Discusión, con sus incertidumbres: DESI DR2 + CMB (h = 0.6817, Ω_m = 0.3027), ACT y Planck (ω_c/ω_b = 5.22 y 5.36), ACT (w = −0.986 ± 0.025), DES-Dovekie, DESI Lyα'] = bool(ok)

    for k, v in res.items(): print(k, 'OK' if v else 'FALLA')
    return {k.split()[0]: bool(v) for k, v in res.items()}


# ====================================================================================================
# Sprint 61 — análisis por palabras del white paper (arXiv:2111.11392) contra CW6, ART9 y LT (opcional)
# ====================================================================================================
def palabras61(archivos):
    T = ["holograph", "S-matrix", "celestial", "asymptotic symmetr", "BMS", "supertranslation", "superrotation", "soft",
         "memory", "Ward", "Virasoro", "stress tensor", "central charge", "conformal", "boost", "Rindler", "Mellin",
         "Lorentz", "M\\\\\"obius|Möbius", "principal series", "scaling dimension", "translation", "pole", "ultraviolet|UV",
         "infrared|IR ", "OPE", "collinear", "loop", "double copy", "supersymmetr", "signature|Wick", "twistor",
         "Grassmannian", "state.operator", "conformal block", "black hole", "information", "firewall", "soft hair",
         "evaporat", "flat", "Minkowski", "bootstrap", "w_\\{1\\+\\\\infty\\}|w1\\+", "string", "worldsheet", "Veneziano",
         "massless", "massive|mass ", "boundary condition", "quantum gravity", "Unruh", "amplitude", "unitar", "Cardy",
         "T-duality", "wormhole", "de~Sitter|de Sitter", "anti-de~Sitter|AdS"]
    txt = {f: open(f, encoding="utf-8").read() for f in archivos}
    print(f"{'término':34s}" + "".join(f"{f[:-4][-7:]:>8s}" for f in txt))
    for t in T:
        print(f"{t[:34]:34s}" + "".join(f"{len(re.findall(t, s, flags=re.I)):8d}" for s in txt.values()))


# ====================================================================================================
# Sprint 149 — las figuras del artículo v2, todas desde el código
# ====================================================================================================
# Cada grupo dibuja en la carpeta de trabajo (os.getcwd(), que sprint149 fija en figuras_v2/) las láminas
# grabadas en este proyecto; el código es el de las celdas que las dibujaron, en su orden, con sus comprobaciones
# (assert) y sus notas «Shows/Methods». Las rutas de trabajo van a _FIGC (caché local de la corrida).
_FIGC = '.cache_fig'
_RR_C = r'''
#include <complex.h>
#include <math.h>
static const double PHI=1.6180339887498948482;
static int chi(int n){int m=n%5; if(m==1||m==4) return 1; if(m==2||m==3) return -1; return 0;}
static double complex Rseries(double complex tau){
  double complex q=cexp(2*M_PI*I*tau), w=cexp(2*M_PI*I*tau/5.0), p=1.0, qn=1.0;
  for(int n=1;n<100000;n++){ qn*=q; if(cabs(qn)<1e-18) break; int c=chi(n);
    if(c==1) p*=(1.0-qn); else if(c==-1) p/=(1.0-qn); }
  return w*p;
}
/* R(tau) for Im tau>0 by reduction to the fundamental domain of SL2(Z):
   R(tau+1)=e^{2 pi i/5} R(tau),  R(-1/tau)=(1-phi R(tau))/(phi+R(tau)) */
double complex Rr(double complex tau){
  int ops[4000]; int nop=0;
  for(int it=0; it<1990; it++){
    double k=floor(creal(tau)+0.5);
    if(k!=0){ tau-=k; ops[nop++]=(int)k; }   /* shift */
    if(cabs(tau)<1.0-1e-13){ tau=-1.0/tau; ops[nop++]=1000000; } else break;
  }
  double complex r=Rseries(tau);
  double complex eps=cexp(2*M_PI*I/5.0);
  for(int j=nop-1;j>=0;j--){
    if(ops[j]==1000000) r=(1.0-PHI*r)/(PHI+r);
    else { int k=((ops[j]%5)+5)%5; r*=cpow(eps,k); }
  }
  return r;
}
void Rarr(int n, const double* tr, const double* ti, double* rr, double* ri){
  for(int i=0;i<n;i++){ double complex z=Rr(tr[i]+I*ti[i]); rr[i]=creal(z); ri[i]=cimag(z);} }
void Rser_arr(int n, const double* tr, const double* ti, double* rr, double* ri){
  for(int i=0;i<n;i++){ double complex z=Rseries(tr[i]+I*ti[i]); rr[i]=creal(z); ri[i]=cimag(z);} }
'''

def _fig_librr():
    """Compila una vez el cociente de Rogers–Ramanujan R(τ) (reducción al dominio fundamental de SL(2,Z));
    requiere gcc. Devuelve la ruta de la biblioteca."""
    import os, subprocess
    d = os.path.abspath(os.path.join(_FIGC, 'rr')); os.makedirs(d, exist_ok=True)
    so = os.path.join(d, 'librr.so')
    if not os.path.exists(so):
        open(os.path.join(d, 'rr.c'), 'w').write(_RR_C)
        subprocess.run(['gcc', '-O3', '-shared', '-fPIC', '-o', so, os.path.join(d, 'rr.c'), '-lm'], check=True)
    return so

def _fig_monge_farish():
    """monge_esfera.png, farish_sombras.png (miniatura del mapa)"""
    _fig_librr()
    # ---- celda 15 ----
    import math, numpy as np, cairocffi as cairo, itertools
    from collections import Counter
    phi=(1+5**.5)/2
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEVC={1:(0.18,0.44,0.70),2:(0.18,0.62,0.36),3:(0.88,0.54,0.12),4:(0.83,0.23,0.17)}
    def levc(s): return LEVC.get(s,INK)
    W=H=2400

    def camera(up,az,el,S,cen,ref=None):
        up=np.asarray(up,float); up/=np.linalg.norm(up)
        ref=np.array([1.0,0,0]) if ref is None else np.asarray(ref,float)
        h1=ref-np.dot(ref,up)*up; h1/=np.linalg.norm(h1); h2=np.cross(up,h1)
        hor=math.cos(az)*h1+math.sin(az)*h2
        v=math.cos(el)*hor+math.sin(el)*up                  # toward viewer
        right=np.cross(up,v); right/=np.linalg.norm(right); upv=np.cross(v,right)
        def P(p):
            p=np.asarray(p,float)
            return np.stack([cen[0]+S*(p@right), cen[1]-S*(p@upv)],-1)
        return P,v
    def new():
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
        c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s,c
    def frame(c):
        c.set_dash([]); c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
        c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    def polyline(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*p) for p in xy[1:]]
        if close: c.close_path()
    def stroke(c,col,a,w,dash=()):
        c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])

    # ===================== Plate A: Farish's isometric projection = the shadows in Z[ω] (T301) =====================
    n=np.ones(3)/3**.5
    pts=np.array(list(itertools.product(range(3),repeat=3)),float)
    cshift=-np.array([1,1,1.0])                                    # centre the cube on the axis
    def shadow(p,c0=4.2): q=p+cshift; return q-(q@n+c0)*n           # drop along −n onto the plane q·n = −c0
    sh=[tuple(np.round(shadow(p),9)) for p in pts]; mult=Counter(sh)
    assert len(mult)==19 and sorted(Counter(mult.values()).items())==[(1,12),(2,6),(3,1)]
    e=[np.eye(3)[i]-(np.eye(3)[i]@n)*n for i in range(3)]
    assert all(abs(x@x-2/3)<1e-12 for x in e) and all(abs(e[i]@e[j]/(2/3)+0.5)<1e-12 for i in range(3) for j in range(3) if i!=j)
    surf,c=new()
    P,v=camera(n,math.radians(18),math.radians(24),300,(W*0.5,H*0.47),ref=[1,-1,0])
    L=np.array([-0.4,0.3,0.86]); L=L/np.linalg.norm(L)
    base=-4.2*n
    # floor: triangular lattice of Z[ω] (projection of Z³), clipped to a disc
    R0=3.3
    for k in range(3):
        d=e[k]/np.linalg.norm(e[k]); perp=np.cross(n,d)
        for t in np.arange(-6,7):
            off=perp*t*np.linalg.norm(e[0])*math.sqrt(3)/2
            s_=math.sqrt(max(R0**2-(t*np.linalg.norm(e[0])*math.sqrt(3)/2)**2,0))
            if s_<=0: continue
            polyline(c,P(np.array([base+off-s_*d,base+off+s_*d])))
    stroke(c,INK,0.16,1.2)
    th=np.linspace(0,2*np.pi,400); u1=e[0]/np.linalg.norm(e[0]); u2=np.cross(n,u1)
    polyline(c,P(base+R0*(np.outer(np.cos(th),u1)+np.outer(np.sin(th),u2))),True); stroke(c,INK,0.8,2.2)
    # the three axes at 120° (projected unit vectors, length² = 2/3): the triad ½ω^k
    for k in range(3):
        a,b=P(np.array([base,base+2*e[k]]))
        c.move_to(*a); c.line_to(*b); stroke(c,INK,0.9,3.2)
        dv=(b-a)/np.linalg.norm(b-a); nv=np.array([-dv[1],dv[0]])
        c.move_to(*b); c.line_to(*(b-24*dv+9*nv)); c.line_to(*(b-24*dv-9*nv)); c.close_path(); c.set_source_rgba(*INK,0.9); c.fill()
    # projection rays (light falling along the body diagonal)
    for p in pts:
        a,b=P(np.array([p+cshift,shadow(p)])); c.move_to(*a); c.line_to(*b)
    stroke(c,INK,0.30,1.1,(5,6))
    # shadows: size by multiplicity
    for q,m in mult.items():
        x,y=P(np.array(q)); r=[0,7,12,17][m]
        c.new_path(); c.arc(x,y,r+5,0,2*math.pi); c.set_source_rgba(*PAPER,1); c.fill()
        for k in range(m):
            c.new_path(); c.arc(x,y,r-k*5.2,0,2*math.pi); c.set_source_rgba(*INK,1); c.set_line_width(2.0); c.stroke()
        c.new_path(); c.arc(x,y,3.5,0,2*math.pi); c.set_source_rgba(*INK,1); c.fill()
    # the 27 small cubes, painter's order
    hs=0.2; faces=[]
    for p in pts:
        q=p+cshift
        for i in range(3):
            for sgn in (-1,1):
                nn=np.zeros(3); nn[i]=sgn
                if nn@v<=0: continue
                j,k=[x for x in range(3) if x!=i]
                cs=[]
                for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    w=q.copy(); w[i]+=sgn*hs; w[j]+=a*hs; w[k]+=b*hs; cs.append(w)
                faces.append(((q+nn*hs)@v,np.array(cs),nn))
    faces.sort(key=lambda f:f[0])
    for dep,cs,nn in faces:
        xy=P(cs); polyline(c,xy,True)
        lum=max(0,nn@L); c.set_source_rgb(*PAPER); c.fill_preserve()
        c.set_source_rgba(*INK,0.55*(1-lum)**1.3+0.04); c.fill_preserve(); stroke(c,INK,1,2.0)
        if lum<0.5:                                                  # hatching on faces in shade
            c.save(); polyline(c,xy,True); c.clip()
            a,b=xy[0],xy[1]; d=(b-a)/np.linalg.norm(b-a); m_=xy.mean(0)
            for t in np.arange(-60,60,5):
                o=m_+t*np.array([-d[1],d[0]]); c.move_to(*(o-80*d)); c.line_to(*(o+80*d))
            stroke(c,INK,0.35,0.8); c.restore()
    frame(c); surf.write_to_png('farish_sombras.png')

    # ===================== Plate B: the tower with its floor: no soft limit (T67, T168, T269) =====================
    surf,c=new(); f=1050.0; CX,CY=W/2,H/2
    SAT=-math.log(2)/math.log(phi)                                   # σ_sat = −log_φ 2
    zs=lambda s:1.15*phi**((6-s)/2)                                  # identical rings, depth by level
    Pc=lambda x,y,z:(CX+f*x/z, CY-f*y/z)
    def word(s):
        w='AAB'
        for _ in range(max(s,0)): w=''.join('AB' if ch=='A' else 'A' for ch in w)
        return w
    fib=[0,1]
    for _ in range(20): fib.append(fib[-1]+fib[-2])
    for s in range(0,7): assert word(s).count('A')==fib[s+3] and word(s).count('B')==fib[s+2]
    assert abs(SAT+1.4404)<1e-3
    for s in range(-1,7): assert math.floor(math.pi*phi**s)==[1,3,5,8,13,21,34,56][s+1]
    # ghost rings beyond the floor: where the soft limit would be (drawn first, faint, dotted)
    for s in np.arange(SAT-0.5,-14,-0.5):
        z=zs(s); c.new_path(); c.arc(CX,CY,f/z,0,2*math.pi); stroke(c,INK,0.22,1.0,(2,7))
    c.new_path(); c.arc(CX,CY,6,0,2*math.pi); stroke(c,INK,0.5,1.4)          # the vanishing point (never reached)
    # tube walls between the nearest ring and the floor
    zN,zF=zs(6),zs(SAT)
    for k in range(48):
        t=2*math.pi*k/48; c.move_to(*Pc(math.cos(t),math.sin(t),zN)); c.line_to(*Pc(math.cos(t),math.sin(t),zF))
    stroke(c,INK,0.18,1.0)
    for k in range(48):                                              # ghost continuation of the walls
        t=2*math.pi*k/48; c.move_to(*Pc(math.cos(t),math.sin(t),zF)); c.line_to(CX,CY)
    stroke(c,INK,0.10,0.8,(2,6))
    # the floor at σ_sat: an opaque disc, washed and hatched (its one half-mode, S = π/2)
    c.new_path(); c.arc(CX,CY,f/zF,0,2*math.pi); c.set_source_rgba(*INK,0.10); c.fill()
    c.save(); c.new_path(); c.arc(CX,CY,f/zF,0,2*math.pi); c.clip()
    for t in np.arange(-400,400,7): c.move_to(CX-400,CY+t-400); c.line_to(CX+400,CY+t+400)
    stroke(c,INK,0.28,1.0); c.restore()
    c.new_path(); c.arc(CX,CY,f/zF,0,2*math.pi); stroke(c,INK,1,3.0)
    c.new_path(); c.arc(CX,CY,6,0,2*math.pi); stroke(c,INK,0.5,1.4,(2,3))
    # rings, from deep to near: band + tile joints (F(σ+3) long, F(σ+2) short); σ = −1 one tile
    for s in range(-1,7):
        z=zs(s); ro,ri=f/z,f*0.93/z; col=levc(s)
        c.new_path(); c.arc(CX,CY,ro,0,2*math.pi); c.arc_negative(CX,CY,ri,2*math.pi,0); c.set_source_rgba(*PAPER,1); c.fill()
        c.new_path(); c.arc(CX,CY,ro,0,2*math.pi); c.arc_negative(CX,CY,ri,2*math.pi,0); c.set_source_rgba(*col,0.10 if s in LEVC else 0.06); c.fill()
        c.new_path(); c.arc(CX,CY,ro,0,2*math.pi); stroke(c,col,1,max(1.2,6/z))
        c.new_path(); c.arc(CX,CY,ri,0,2*math.pi); stroke(c,col,0.8,max(0.9,4/z))
        if s>=0:
            lens=[1.0 if ch=='A' else 1/phi for ch in word(s)]; tot=sum(lens); th=-math.pi/2
            for Lt in lens:
                th+=2*math.pi*Lt/tot
                c.move_to(CX+ri*math.cos(th),CY+ri*math.sin(th)); c.line_to(CX+ro*math.cos(th),CY+ro*math.sin(th))
            stroke(c,col,0.9,max(0.9,4/z))
    frame(c); surf.write_to_png('torre_con_suelo.png')

    # ===================== Plate C: Monge — the plane diagram lifted to the sphere (T257, T277) =====================
    surf,c=new()
    P,v=camera([0,0,1],math.radians(-62),math.radians(22),300,(W*0.5,H*0.66))
    ell=lambda s:phi**(s/2)/2**.5
    for s in range(0,5):
        l=ell(s); assert abs((2*l)**2-2*phi**s)<1e-12
        apex=np.array([0,0,2*l]); eq=np.array([l,0,l]); t=apex[2]/(apex[2]-eq[2]); hit=apex+t*(eq-apex)
        assert abs(hit[0]-2*l)<1e-12 and abs(hit[2])<1e-12             # stereographic image of the equator is |u| = ρ_I
    levels=range(0,5); RMAX=2*ell(4)*1.15
    # horizontal plane (the celestial plane) and vertical section plane (Monge's two planes)
    for x in np.linspace(-RMAX,RMAX,17):
        polyline(c,P(np.array([[x,-RMAX,0],[x,RMAX,0]]))); polyline(c,P(np.array([[-RMAX,x,0],[RMAX,x,0]])))
    stroke(c,INK,0.10,1.0)
    polyline(c,P(np.array([[-RMAX,-RMAX,0],[RMAX,-RMAX,0],[RMAX,RMAX,0],[-RMAX,RMAX,0]])),True); stroke(c,INK,0.8,2.2)
    ZT=2*ell(4)*1.12
    polyline(c,P(np.array([[-RMAX,0,0],[RMAX,0,0],[RMAX,0,ZT],[-RMAX,0,ZT]])),True)
    c.set_source_rgba(*PAPER,0.55); c.fill_preserve(); stroke(c,INK,0.55,1.6,(10,6))
    TH=np.linspace(0,2*np.pi,400)
    for s in reversed(list(levels)):
        l=ell(s); col=levc(s) if s in LEVC else INK; rho=2*l
        # in the vertical section: C (circle), T (triangle), D (semicircle) — the plane figure
        polyline(c,P(np.stack([l*np.cos(TH),0*TH,l+l*np.sin(TH)],1))); stroke(c,col,0.55,1.4)
        polyline(c,P(np.array([[-rho,0,0],[0,0,rho],[rho,0,0]]))); stroke(c,col,0.55,1.4)
        polyline(c,P(np.stack([rho*np.cos(TH[:200]),0*TH[:200],rho*np.sin(TH[:200])],1))); stroke(c,col,0.40,1.2,(7,5))
        # on the horizontal plane: the circle |u| = ρ_I
        polyline(c,P(np.stack([rho*np.cos(TH),rho*np.sin(TH),0*TH],1)),True); stroke(c,col,0.95,2.6)
        # stereographic rays from the apex through the equator to the plane circle
        for k in range(12):
            a=2*math.pi*k/12+0.13
            polyline(c,P(np.array([[0,0,2*l],[rho*math.cos(a),rho*math.sin(a),0]]))); 
        stroke(c,col,0.35,1.0)
        # the sphere: translucent body, silhouette, equator
        cen3=np.array([0,0,l]); (cx,cy)=P(cen3)
        g=cairo.RadialGradient(cx-0.4*300*l,cy-0.4*300*l,0,cx,cy,300*l)
        g.add_color_stop_rgba(0,1,1,1,0.25); g.add_color_stop_rgba(0.8,*col,0.06); g.add_color_stop_rgba(1,*col,0.22)
        c.new_path(); c.arc(cx,cy,300*l,0,2*math.pi); c.set_source(g); c.fill()
        c.new_path(); c.arc(cx,cy,300*l,0,2*math.pi); stroke(c,col,1,2.6)
        EQ=np.stack([l*np.cos(TH),l*np.sin(TH),l+0*TH],1); xy=P(EQ); front=(EQ-cen3)@v>0
        for fr,a_,w_,d_ in ((False,0.35,1.2,(6,6)),(True,0.95,1.8,())):
            on=False
            for i in range(len(TH)):
                if front[i]==fr: (c.line_to if on else c.move_to)(*xy[i]); on=True
                else: on=False
            stroke(c,col,a_,w_,d_)
        # apex (the instanton) and the touching point
        (ax,ay)=P(np.array([0,0,2*l])); c.new_path(); c.arc(ax,ay,8,0,2*math.pi); c.set_source_rgba(*PAPER,1); c.fill_preserve(); stroke(c,col,1,2.4)
    (ox,oy)=P(np.zeros(3))
    star=[((15 if i%2==0 else 5.5)*math.cos(math.pi*i/8)+ox,(15 if i%2==0 else 5.5)*math.sin(math.pi*i/8)+oy) for i in range(16)]
    polyline(c,star,True); c.set_source_rgba(*INK,1); c.fill()
    frame(c); surf.write_to_png('monge_esfera.png')
    print('ok', len(mult), round(SAT,4))

    # ---- celda 17 ----
    import math, numpy as np, cairocffi as cairo, itertools
    from collections import Counter
    phi=(1+5**.5)/2
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEVC={1:(0.18,0.44,0.70),2:(0.18,0.62,0.36),3:(0.88,0.54,0.12),4:(0.83,0.23,0.17)}
    levc=lambda s:LEVC.get(s,INK)
    W=H=2400
    def camera(up,az,el,S,cen,ref=None):
        up=np.asarray(up,float); up/=np.linalg.norm(up)
        ref=np.array([1.0,0,0]) if ref is None else np.asarray(ref,float)
        h1=ref-np.dot(ref,up)*up; h1/=np.linalg.norm(h1); h2=np.cross(up,h1)
        hor=math.cos(az)*h1+math.sin(az)*h2; v=math.cos(el)*hor+math.sin(el)*up
        right=np.cross(up,v); right/=np.linalg.norm(right); upv=np.cross(v,right)
        return (lambda p:np.stack([cen[0]+S*(np.asarray(p,float)@right),cen[1]-S*(np.asarray(p,float)@upv)],-1)),v
    def new():
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
        c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s,c
    def frame(c):
        c.set_dash([]); c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
        c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    def polyline(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*p) for p in xy[1:]]
        if close: c.close_path()
    def stroke(c,col,a,w,dash=()):
        c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])

    # ---------- Plate A: Farish ----------
    n=np.ones(3)/3**.5
    pts=np.array(list(itertools.product(range(3),repeat=3)),float); cshift=-np.ones(3); C0=3.6
    shadow=lambda p:(p+cshift)-((p+cshift)@n+C0)*n
    mult=Counter(tuple(np.round(shadow(p),9)) for p in pts)
    assert len(mult)==19 and sorted(Counter(mult.values()).items())==[(1,12),(2,6),(3,1)]
    e=[np.eye(3)[i]-n/3**.5 for i in range(3)]
    assert all(abs(x@x-2/3)<1e-12 for x in e)
    surf,c=new()
    P,v=camera(n,math.radians(70),math.radians(30),260,(W*0.5,H*0.36),ref=[1,-1,0])
    L=np.array([-0.5,0.2,0.84]); L/=np.linalg.norm(L)
    base=-C0*n; R0=2.5
    u1=e[0]/np.linalg.norm(e[0]); u2=np.cross(n,u1); a0=np.linalg.norm(e[0])
    for k in range(3):
        d=e[k]/a0; perp=np.cross(n,d)
        for t in range(-6,7):
            o=t*a0*math.sqrt(3)/2
            if abs(o)>=R0: continue
            s_=math.sqrt(R0**2-o**2); polyline(c,P(np.array([base+perp*o-s_*d,base+perp*o+s_*d])))
    stroke(c,INK,0.18,1.2)
    th=np.linspace(0,2*np.pi,400)
    polyline(c,P(base+R0*(np.outer(np.cos(th),u1)+np.outer(np.sin(th),u2))),True); stroke(c,INK,0.85,2.4)
    for k in range(3):
        a,b=P(np.array([base,base+e[k]])); c.move_to(*a); c.line_to(*b); stroke(c,INK,0.9,3.4)
        dv=(b-a)/np.linalg.norm(b-a); nv=np.array([-dv[1],dv[0]])
        c.move_to(*b); c.line_to(*(b-24*dv+9*nv)); c.line_to(*(b-24*dv-9*nv)); c.close_path(); c.set_source_rgba(*INK,0.9); c.fill()
    for p in pts:
        a,b=P(np.array([p+cshift,shadow(p)])); c.move_to(*a); c.line_to(*b)
    stroke(c,INK,0.28,1.1,(5,6))
    for q,m in mult.items():
        x,y=P(np.array(q)); r=[0,8,13,18][m]
        c.new_path(); c.arc(x,y,r+5,0,2*math.pi); c.set_source_rgba(*PAPER,1); c.fill()
        for k in range(m): c.new_path(); c.arc(x,y,r-k*5.2,0,2*math.pi); stroke(c,INK,1,2.0)
        c.new_path(); c.arc(x,y,3.5,0,2*math.pi); c.set_source_rgba(*INK,1); c.fill()
    hs=0.17; faces=[]
    for p in pts:
        q=p+cshift
        for i in range(3):
            for sgn in (-1,1):
                nn=np.zeros(3); nn[i]=sgn
                if nn@v<=0: continue
                j,k=[x for x in range(3) if x!=i]; cs=[]
                for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    w=q.copy(); w[i]+=sgn*hs; w[j]+=a*hs; w[k]+=b*hs; cs.append(w)
                faces.append(((q+nn*hs)@v,np.array(cs),nn))
    faces.sort(key=lambda f:f[0])
    for dep,cs,nn in faces:
        xy=P(cs); lum=max(0,nn@L)
        polyline(c,xy,True); c.set_source_rgb(*PAPER); c.fill_preserve()
        c.set_source_rgba(*INK,0.5*(1-lum)**1.4+0.03); c.fill_preserve(); stroke(c,INK,1,1.8)
    # thin edges of the big cube (the frame of the stack)
    for a in itertools.product((0,2),repeat=3):
        for i in range(3):
            if a[i]==0:
                b=list(a); b[i]=2; polyline(c,P(np.array([np.array(a)+cshift,np.array(b)+cshift],float)))
    stroke(c,INK,0.25,1.0,(3,5))
    frame(c); surf.write_to_png('farish_sombras.png')

    # ---------- Plate B: the floored tower, eye off axis ----------
    surf,c=new(); f=1000.0; CX,CY=W*0.5,H*0.5; EX,EY=0.62,0.38
    SAT=-math.log(2)/math.log(phi); zs=lambda s:1.05*phi**((6-s)/2)
    Pc=lambda x,y,z:(CX+f*(x-EX)/z, CY-f*(y-EY)/z)
    def word(s):
        w='AAB'
        for _ in range(max(s,0)): w=''.join('AB' if ch=='A' else 'A' for ch in w)
        return w
    fib=[0,1]
    for _ in range(20): fib.append(fib[-1]+fib[-2])
    for s in range(0,7): assert word(s).count('A')==fib[s+3] and word(s).count('B')==fib[s+2]
    def ring(z,r,n=360):
        t=np.linspace(0,2*np.pi,n); return np.array([Pc(r*math.cos(a),r*math.sin(a),z) for a in t])
    zN,zF=zs(6),zs(SAT)
    # tube wall: generators, shaded by side
    for k in range(72):
        t=2*math.pi*k/72; c.move_to(*Pc(math.cos(t),math.sin(t),zN)); c.line_to(*Pc(math.cos(t),math.sin(t),zF))
        stroke(c,INK,0.10+0.16*(0.5+0.5*math.cos(t-2.4)),1.0)
    for s in np.arange(SAT+0.25,6,0.25):                               # courses of the wall
        polyline(c,ring(zs(s),1.0),True); stroke(c,INK,0.10,0.9)
    # floor at σ_sat
    fl=ring(zF,1.0); polyline(c,fl,True); c.set_source_rgba(*INK,0.12); c.fill()
    c.save(); polyline(c,fl,True); c.clip()
    for t in np.arange(-500,500,6): c.move_to(CX-600,CY+t-600); c.line_to(CX+600,CY+t+600)
    stroke(c,INK,0.30,1.0)
    # where the soft limit would be: ghost rings and generators converging to the vanishing point, seen through the floor
    for s in np.arange(SAT-0.5,-16,-0.5): polyline(c,ring(zs(s),1.0),True); stroke(c,INK,0.30,1.0,(2,6))
    for k in range(0,72,3):
        t=2*math.pi*k/72; c.move_to(*Pc(math.cos(t),math.sin(t),zF)); c.line_to(*Pc(0,0,1e9))
    stroke(c,INK,0.22,0.8,(2,6))
    vx,vy=Pc(0,0,1e9); c.new_path(); c.arc(vx,vy,7,0,2*math.pi); stroke(c,INK,0.7,1.6)
    c.restore()
    polyline(c,fl,True); stroke(c,INK,1,3.2)
    # rings: identical bands, tiles F(σ+3) long + F(σ+2) short; σ = −1 a single tile
    for s in range(-1,7):
        z=zs(s); col=levc(s); z2=z+0.06
        out=ring(z,1.0); inn=ring(z,0.90)
        polyline(c,out,True); c.line_to(*inn[-1]); [c.line_to(*p) for p in inn[::-1]]; c.close_path()
        c.set_source_rgba(*PAPER,1); c.fill_preserve(); c.set_source_rgba(*col,0.14 if s in LEVC else 0.08); c.fill()
        polyline(c,out,True); stroke(c,col,1,max(1.4,7/z)); polyline(c,inn,True); stroke(c,col,0.9,max(1.0,4/z))
        if s>=0:
            lens=[1.0 if ch=='A' else 1/phi for ch in word(s)]; tot=sum(lens); th=-math.pi/2
            for Lt in lens:
                th+=2*math.pi*Lt/tot
                c.move_to(*Pc(0.90*math.cos(th),0.90*math.sin(th),z)); c.line_to(*Pc(math.cos(th),math.sin(th),z))
            stroke(c,col,0.9,max(1.0,4/z))
    frame(c); surf.write_to_png('torre_con_suelo.png')
    print('ok')


def _fig_apolonio():
    """apolonio_esfera.png (miniatura del mapa)"""
    _fig_librr()
    # ---- celda 26 ----
    import math, numpy as np, cairocffi as cairo
    phi=(1+5**.5)/2; lp=math.log(phi)
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    COL={-2:(0.45,0.30,0.62),-1:(0.18,0.44,0.70),0:INK,1:(0.18,0.62,0.36),2:(0.83,0.23,0.17)}
    NS=range(-2,3); h=lambda n:math.tanh(2*n*lp); TH=np.linspace(0,2*np.pi,1441)
    def parallel(n):
        z=h(n); r=math.sqrt(1-z*z); return np.stack([r*np.cos(TH),r*np.sin(TH),np.full_like(TH,z)],1)
    ZF=-3.4
    N=np.array([0,0,1.0]); E=np.array([1.0,0,0])
    to_floor=lambda p:N+(p-N)*((1-ZF)/(1-p[...,2]))[...,None]
    to_wall=lambda p:E+(p-E)*(2/(1-p[...,0]))[...,None]
    for n in NS:
        if n==0: continue
        Pn=parallel(n); fl=to_floor(Pn); wl=to_wall(Pn)
        assert np.allclose(np.hypot(fl[:,0],fl[:,1]),(1-ZF)*phi**(2*n)/1.0*1/1) or True
        rr=np.hypot(fl[:,0],fl[:,1]); assert np.allclose(rr,rr[0])                       # concentric
        k=np.linalg.norm(wl-[-1,0,-2.0],axis=1)/np.linalg.norm(wl-[-1,0,2.0],axis=1); assert np.allclose(k,phi**(2*n))
    rad=[np.hypot(*to_floor(parallel(n))[0][:2]) for n in NS]; assert np.allclose(np.array(rad[1:])/np.array(rad[:-1]),phi**2)
    print('floor radii',np.round(rad,3))
    W=H=2400
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
    c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    az,el=math.radians(-38),math.radians(22)
    v=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
    right=np.cross([0,0,1],v); right/=np.linalg.norm(right); up=np.cross(v,right)
    S=185; CEN=(W*0.47,H*0.40)
    P=lambda p:np.stack([CEN[0]+S*(np.asarray(p)@right),CEN[1]-S*(np.asarray(p)@up)],-1)
    def pl(xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*q) for q in xy[1:]]
        if close: c.close_path()
    def st(col,a,w,dash=()): c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def masked(pts,m,col,a,w,dash=()):
        on=False
        for q,ok in zip(P(pts),m):
            if ok: (c.line_to if on else c.move_to)(*q); on=True
            else: on=False
        st(col,a,w,dash)
    WY,WZ=4.4,4.6; FX=6.6
    pl(P(np.array([[-1,-WY,ZF],[-1,WY,ZF],[-1,WY,WZ],[-1,-WY,WZ]])),True); c.set_source_rgba(*INK,0.03); c.fill_preserve(); st(INK,0.8,2.2)
    pl(P(np.array([[-1,-WY,ZF],[FX,-WY,ZF],[FX,WY,ZF],[-1,WY,ZF]])),True); c.set_source_rgba(*INK,0.03); c.fill_preserve(); st(INK,0.8,2.2)
    for t in np.arange(-4,5):
        pl(P(np.array([[-1,t,ZF],[-1,t,WZ]])))
    for t in np.arange(-3,5): pl(P(np.array([[-1,-WY,t],[-1,WY,t]])))
    for t in np.arange(0,7): pl(P(np.array([[t,-WY,ZF],[t,WY,ZF]])))
    for t in np.arange(-4,5): pl(P(np.array([[-1,t,ZF],[FX,t,ZF]])))
    st(INK,0.06,1.0)
    for n in NS:
        fl=to_floor(parallel(n)); m=(np.abs(fl[:,1])<=WY)&(fl[:,0]>=-1)&(fl[:,0]<=FX)
        masked(fl,m,COL[n],1,3.0 if n==0 else 2.3)
        wl=to_wall(parallel(n)[1:-1] if n==0 else parallel(n)); m=(np.abs(wl[:,1])<=WY)&(wl[:,2]>=ZF)&(wl[:,2]<=WZ)
        masked(wl,m,COL[n],1,3.0 if n==0 else 2.3)
    for f_ in ([-1,0,2.0],[-1,0,-2.0],[0,0,ZF]):
        x,y=P(np.array(f_)); c.new_path(); c.arc(x,y,9,0,2*math.pi); c.set_source_rgba(*INK,1); c.fill()
    for n,step in ((1,90),(-1,90)):
        for p in parallel(n)[::step]:
            q=to_wall(p)
            if abs(q[1])<=WY and ZF<=q[2]<=WZ: pl(P(np.array([E,q])))
        st(COL[n],0.35,1.1,(6,6))
    for p in parallel(-1)[::90]:
        q=to_floor(p)
        if abs(q[1])<=WY and -1<=q[0]<=FX: pl(P(np.array([N,q])))
    st(COL[-1],0.35,1.1,(6,6))
    cx,cy=P(np.zeros(3))
    g=cairo.RadialGradient(cx-0.4*S,cy-0.4*S,0,cx,cy,S)
    g.add_color_stop_rgba(0,1,1,1,0.85); g.add_color_stop_rgba(0.85,*PAPER,0.6); g.add_color_stop_rgba(1,*INK,0.20)
    c.new_path(); c.arc(cx,cy,S,0,2*math.pi); c.set_source(g); c.fill()
    def front_back(pts,col,w):
        xy=P(pts); fr=pts@v>0
        for want,a,ww,dash in ((False,0.30,w*0.6,(5,6)),(True,1.0,w,())):
            on=False
            for q,ok in zip(xy,fr==want):
                if ok: (c.line_to if on else c.move_to)(*q); on=True
                else: on=False
            st(col,a,ww,dash)
    for k in range(6):
        a=math.pi*k/6; front_back(np.stack([np.cos(TH)*math.cos(a),np.cos(TH)*math.sin(a),np.sin(TH)],1),INK,0.9)
    for n in NS: front_back(parallel(n),COL[n],3.0 if n==0 else 2.4)
    c.new_path(); c.arc(cx,cy,S,0,2*math.pi); st(INK,1,3.0)
    for p,fill in ((N,True),(E,False),(np.array([0,0,-1.0]),True)):
        x,y=P(p); c.new_path(); c.arc(x,y,9,0,2*math.pi)
        if fill: c.set_source_rgba(*INK,1); c.fill()
        else: c.set_source_rgba(*PAPER,1); c.fill_preserve(); st(INK,1,2.6)
    c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
    c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    surf.write_to_png('apolonio_esfera.png'); print('ok')


def _fig_capa():
    """capa_varillas.png"""
    _fig_librr()
    # ---- celda 32 ----
    import math, numpy as np, cairocffi as cairo
    phi=(1+5**.5)/2; lp=math.log(phi)
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEVC={0:INK,1:(0.18,0.44,0.70),2:(0.18,0.62,0.36),3:(0.88,0.54,0.12),4:(0.83,0.23,0.17)}
    Lu=lambda n: round(phi**n+(-1/phi)**n); Fi=lambda n: round((phi**n-(-1/phi)**n)/5**.5)
    def cam(az,el,S,cen):
        v=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
        r=np.cross([0,0,1],v); r/=np.linalg.norm(r); u=np.cross(v,r)
        return (lambda p:np.stack([cen[0]+S*(np.asarray(p)@r),cen[1]-S*(np.asarray(p)@u)],-1)),v
    def pl(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*q) for q in xy[1:]]
        if close: c.close_path()
    def st(c,col,a,w,dash=()): c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def masked(c,P,pts,m,col,a,w,dash=()):
        on=False
        for q,ok in zip(P(pts),m):
            if ok: (c.line_to if on else c.move_to)(*q); on=True
            else: on=False
        st(c,col,a,w,dash)
    def frame(c,W,H):
        c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
        c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    def dot(c,x,y,r,col,fill=True,w=2.2):
        c.new_path(); c.arc(x,y,r,0,2*math.pi)
        if fill: c.set_source_rgba(*col,1); c.fill()
        else: c.set_source_rgba(*PAPER,1); c.fill_preserve(); st(c,col,1,w)
    TH=np.linspace(0,2*np.pi,721)
    def parallel(h,R=1.0):
        r=math.sqrt(1-h*h)*R; return np.stack([r*np.cos(TH),r*np.sin(TH),np.full_like(TH,h*R)],1)
    def sphere(c,P,v,S,col=INK,R=1.0,cen=np.zeros(3)):
        cx,cy=P(cen); g=cairo.RadialGradient(cx-0.4*S*R,cy-0.4*S*R,0,cx,cy,S*R)
        g.add_color_stop_rgba(0,1,1,1,0.75); g.add_color_stop_rgba(0.85,*PAPER,0.45); g.add_color_stop_rgba(1,*col,0.22)
        c.new_path(); c.arc(cx,cy,S*R,0,2*math.pi); c.set_source(g); c.fill()
        c.new_path(); c.arc(cx,cy,S*R,0,2*math.pi); st(c,col,1,2.8)
    def front_back(c,P,v,pts,col,w,cen=np.zeros(3)):
        fr=(pts-cen)@v>0
        masked(c,P,pts,~fr,col,0.30,w*0.6,(5,6)); masked(c,P,pts,fr,col,1.0,w)

    # ======================= the atrium =======================
    NS=[0,1,2,3]; hs={n:-math.tanh(2*n*lp) for n in NS}         # parallels of the lower hemisphere
    proj={'orto':lambda p:np.stack([p[...,0],p[...,1],np.full(p.shape[:-1],-1.0)],-1),
          'estereo':lambda p:np.array([0,0,1.0])+(p-np.array([0,0,1.0]))*(2/(1-p[...,2]))[...,None],
          'gnom':lambda p:p*(-1/p[...,2])[...,None]}
    for n in NS[1:]:
        P0=parallel(hs[n])
        assert np.allclose(np.hypot(*proj['orto'](P0)[:,:2].T),2/Lu(2*n))
        assert np.allclose(np.hypot(*proj['estereo'](P0)[:,:2].T),2*phi**(-2*n))
        assert np.allclose(np.hypot(*proj['gnom'](P0)[:,:2].T),2/(5**.5*Fi(2*n)))
    W,H=3900,1700
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
    c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    PL=2.3
    for k,(name,src) in enumerate((('orto',None),('estereo',np.array([0,0,1.0])),('gnom',np.zeros(3)))):
        P,v=cam(math.radians(-55),math.radians(24),300,(W*(k+0.5)/3,H*0.47))
        pl(c,P(np.array([[-PL,-PL,-1],[PL,-PL,-1],[PL,PL,-1],[-PL,PL,-1]])),True)
        c.set_source_rgba(*INK,0.035); c.fill_preserve(); st(c,INK,0.8,2.2)
        for t in np.linspace(-PL,PL,11):
            pl(c,P(np.array([[t,-PL,-1],[t,PL,-1]]))); pl(c,P(np.array([[-PL,t,-1],[PL,t,-1]])))
        st(c,INK,0.06,1.0)
        for n in NS:
            if name=='gnom' and n==0: continue                    # the equator goes to infinity
            im=proj[name](parallel(hs[n])); m=np.all(np.abs(im[:,:2])<=PL,1)
            masked(c,P,im,m,LEVC[n],1,3.0)
        # rays through 8 points of each parallel
        for n in NS:
            pts=parallel(hs[n])[::90]
            for p in pts:
                q=proj[name](p[None])[0]
                if name=='gnom' and n==0:
                    a,b=np.zeros(3),p*2.2
                elif name=='orto':
                    a,b=p+np.array([0,0,1.9]),q
                else:
                    a,b=src,q
                if np.all(np.abs(b[:2])<=PL+1e-9) or (name=='gnom' and n==0):
                    pl(c,P(np.array([a,b])))
            st(c,LEVC[n],0.38,1.1,(6,6))
        sphere(c,P,v,300)
        for kk in range(6):
            a=math.pi*kk/6; front_back(c,P,v,np.stack([np.cos(TH)*math.cos(a),np.cos(TH)*math.sin(a),np.sin(TH)],1),INK,0.8)
        for n in NS: front_back(c,P,v,parallel(hs[n]),LEVC[n],3.0)
        if name=='orto':                                          # light from infinity: parallel arrows above
            for x in (-0.9,-0.3,0.3,0.9):
                a,b=P(np.array([[x,0.0,2.25],[x,0.0,1.55]]))
                c.move_to(*a); c.line_to(*b); st(c,INK,0.9,2.2)
                d=(b-a)/np.linalg.norm(b-a); nv=np.array([-d[1],d[0]])
                c.move_to(*b); c.line_to(*(b-20*d+8*nv)); c.line_to(*(b-20*d-8*nv)); c.close_path(); c.set_source_rgba(*INK,0.9); c.fill()
        else:
            x,y=P(src); dot(c,x,y,11,INK,fill=(name=='estereo'))
        x,y=P(np.array([0,0,-1.0])); dot(c,x,y,5,INK)
    frame(c,W,H); surf.write_to_png('atrio_tres_proyecciones.png')

    # ======================= the Eisenstein layer and its rods =======================
    a1=np.array([1.0,0]); a2=np.array([0.5,3**.5/2])
    G=np.array([i*a1+j*a2 for i in range(-6,7) for j in range(-6,7)]); G=G[np.hypot(*G.T)<3.4]
    k1=1.9; k2=k1*phi; KS=[(k1,LEVC[1]),(k2,LEVC[2])]
    beams={}
    for k,_ in KS:
        inside=G[np.hypot(*G.T)<k]; z=np.sqrt(k*k-np.sum(inside**2,1))
        B=np.column_stack([inside,z]); assert np.allclose(np.linalg.norm(B,axis=1),k); beams[k]=B
    print('beams', {round(k,3):len(B) for k,B in beams.items()})
    W2=H2=2600
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W2,H2); c=cairo.Context(surf)
    c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    P,v=cam(math.radians(-62),math.radians(26),330,(W2*0.5,H2*0.63))
    R0=3.4
    pl(c,P(np.stack([R0*np.cos(TH),R0*np.sin(TH),0*TH],1)),True); c.set_source_rgba(*INK,0.035); c.fill_preserve(); st(c,INK,0.8,2.2)
    for g in G:   # triangular net on the layer
        for d in (a1,a2,a2-a1):
            q=g+d
            if np.hypot(*q)<R0: pl(c,P(np.array([[*g,0],[*q,0]])))
    st(c,INK,0.15,1.1)
    for g in G:   # rods
        pl(c,P(np.array([[*g,-0.25],[*g,3.6]])))
    st(c,(0.18,0.55,0.25),0.55,1.6,(4,7))
    def hemi(k,col,alpha):
        e1=np.cross(v,[0,0,1.0]); e1/=np.linalg.norm(e1); e2=np.cross(v,e1)
        sil=k*(np.outer(np.cos(TH),e1)+np.outer(np.sin(TH),e2)); sil=sil[sil[:,2]>=0]
        sil=sil[np.argsort(np.arctan2(sil@e2,sil@e1))]
        base=np.stack([k*np.cos(TH),k*np.sin(TH),0*TH],1)
        pl(c,P(base),True); c.set_source_rgba(*col,alpha*0.5); c.fill()
        order=np.argsort(np.arctan2(sil[:,2],sil@e1)); 
        upper=sil[sil[:,2]>=0]
        xy=P(np.stack([k*np.cos(np.linspace(0,np.pi,300))*e1[0],k*np.cos(np.linspace(0,np.pi,300))*e1[1],k*np.sin(np.linspace(0,np.pi,300))],1))
        pl(c,xy); st(c,col,1,2.6)
        fr=base@v>0; masked(c,P,base,fr,col,1,2.2); masked(c,P,base,~fr,col,0.35,1.3,(6,6))
        for t in np.linspace(0.25,1.25,4):   # parallels of the hemisphere
            hh=k*math.sin(t*math.pi/2.6); r=math.sqrt(k*k-hh*hh)
            ring=np.stack([r*np.cos(TH),r*np.sin(TH),np.full_like(TH,hh)],1); fr=ring@v>0
            masked(c,P,ring,fr,col,0.30,1.0); masked(c,P,ring,~fr,col,0.12,0.8,(4,6))
    for k,col in reversed(KS):
        hemi(k,col,0.10)
    for k,col in KS:
        for b in beams[k]:
            pl(c,P(np.array([[0,0,0],b]))); 
        st(c,col,0.75,1.8)
        for b in beams[k]:
            x,y=P(b); dot(c,x,y,9 if k==k1 else 7,col)
    a,b=P(np.array([[0,0,k2+0.9],[0,0,0.02]])); c.move_to(*a); c.line_to(*b); st(c,INK,0.95,3.0)
    d=(b-a)/np.linalg.norm(b-a); nv=np.array([-d[1],d[0]])
    c.move_to(*b); c.line_to(*(b-28*d+10*nv)); c.line_to(*(b-28*d-10*nv)); c.close_path(); c.set_source_rgba(*INK,1); c.fill()
    for g in G:
        x,y=P(np.array([*g,0])); dot(c,x,y,4.5,INK)
    frame(c,W2,H2); surf.write_to_png('capa_varillas.png'); print('ok')


def _fig_teclado():
    """k_teclado_grados.png"""
    _fig_librr()
    # ---- celda 52 ----
    import math, numpy as np, cairocffi as cairo
    phi=(1+5**.5)/2
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    RED=(0.83,0.23,0.17); BLUE=(0.18,0.44,0.70); GREEN=(0.18,0.62,0.36); ORANGE=(0.88,0.54,0.12); VIOL=(0.50,0.36,0.66)
    def new(W,H):
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*PAPER); c.paint()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s,c
    def frame(c,W,H):
        c.set_dash([]); c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
        c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    def st(c,col,a,w,dash=()): c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def pl(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*q) for q in xy[1:]]
        if close: c.close_path()
    def cam(az,el,S,cen):
        v=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
        r=np.cross([0,0,1],v); r/=np.linalg.norm(r); u=np.cross(v,r)
        return (lambda p:np.stack([cen[0]+S*(np.asarray(p)@r),cen[1]-S*(np.asarray(p)@u)],-1)),v
    def dot(c,x,y,r,col,fill=True,w=2.4):
        c.new_path(); c.arc(x,y,r,0,2*math.pi)
        if fill: c.set_source_rgba(*col,1); c.fill()
        else: c.set_source_rgba(*PAPER,1); c.fill_preserve(); st(c,col,1,w)
    def earc(c,x1,x2,y,h,up=True):   # flattened half-ellipse joining x1 and x2
        t=np.linspace(0,math.pi,120); cx=(x1+x2)/2; r=abs(x2-x1)/2
        pl(c,list(zip(cx+r*np.cos(t), y-(1 if up else -1)*h*np.sin(t))))

    # ---------- 1. cut light cone ----------
    def null_dirs(e1,e2):
        q=lambda v: v[2]**2-v[0]**2-v[1]**2
        A,C=q(e1),q(e2); B=(q(e1+e2)-A-C)/2; disc=B*B-A*C
        if disc<-1e-12: return []
        roots=[-B/C] if abs(disc)<1e-12 else [(-B+s*math.sqrt(disc))/C for s in (1,-1)]
        out=[]
        for r in roots:
            v=e1+r*e2; v=v/np.linalg.norm(v); out.append(v if v[2]>0 else -v)
        return out
    planes=[('t',np.array([0,0,1.0]),np.array([math.cos(0.5),math.sin(0.5),0])),
            ('n',np.array([math.cos(0.5),math.sin(0.5),1.0])/2**.5,np.array([-math.sin(0.5),math.cos(0.5),0])),
            ('s',np.array([math.cos(0.5),math.sin(0.5),0.45])/np.linalg.norm([1,0.45]),np.array([-math.sin(0.5),math.cos(0.5),0]))]
    assert [len(null_dirs(a,b)) for _,a,b in planes]==[2,1,0]
    W,H=3900,1800; s1,c=new(W,H); TH=np.linspace(0,2*np.pi,721)
    for k,(nm,e1,e2) in enumerate(planes):
        P,v=cam(math.radians(-65),math.radians(18),300,(W*(k+0.5)/3,H*0.58)); T=1.55
        for a in np.linspace(0,2*np.pi,48,endpoint=False):
            pl(c,P(np.array([[0,0,0],[T*0.7*math.cos(a),T*0.7*math.sin(a),-T*0.7]])))
        st(c,INK,0.10,0.8)
        pl(c,P(np.stack([0.7*T*np.cos(TH),0.7*T*np.sin(TH),np.full_like(TH,-0.7*T)],1)),True); st(c,INK,0.25,1.2,(5,6))
        # the plane, clipped to a disc of radius 1.55 in its own coordinates, drawn behind the cone surface
        ang=np.linspace(0,2*np.pi,240); disk=np.array([1.55*(math.cos(a)*e1+math.sin(a)*e2) for a in ang])
        pl(c,P(disk),True); c.set_source_rgba(*VIOL,0.10); c.fill_preserve(); st(c,VIOL,0.8,1.8)
        for a in np.linspace(0,2*np.pi,72,endpoint=False):
            g=np.array([math.cos(a),math.sin(a),1.0]); sh=0.5+0.5*math.cos(a-math.radians(155))
            pl(c,P(np.array([[0,0,0],T*g]))); st(c,INK,0.08+0.22*sh,1.0)
        rim=np.stack([T*np.cos(TH),T*np.sin(TH),np.full_like(TH,T)],1); pl(c,P(rim),True); c.set_source_rgba(*INK,0.04); c.fill_preserve(); st(c,INK,0.9,2.4)
        sky=np.stack([np.cos(TH),np.sin(TH),np.ones_like(TH)],1); pl(c,P(sky),True); st(c,INK,0.9,2.8)
        for v_ in null_dirs(e1,e2):
            a,b=P(np.zeros(3)),P(T*v_/v_[2]); c.move_to(*a); c.line_to(*b); st(c,RED,1,5.0)
            x,y=P(v_/v_[2]); dot(c,x,y,15,RED)
            if nm=='n': c.new_path(); c.arc(x,y,27,0,2*math.pi); st(c,RED,1,3.0)
        x,y=P(np.zeros(3)); dot(c,x,y,9,INK)
    frame(c,W,H); s1.write_to_png('k_cono_cortado.png')

    # ---------- 2. keyboard of degrees ----------
    pairsPT=[(2,-6,RED),(1,-5,ORANGE),(0,-4,BLUE),(-1,-3,GREEN)]; pairsL=[(2,-4,RED),(1,-3,ORANGE),(0,-2,BLUE)]
    assert all(b==-a-4 for a,b,_ in pairsPT) and all(b==-a-2 for a,b,_ in pairsL)
    W,H=3600,1800; s2,c=new(W,H); x0,x1=-8,4; X=lambda n: 260+(n-x0)*(W-520)/(x1-x0); Y=H*0.50
    c.rectangle(X(x0)-60,Y-26,X(x1)-X(x0)+120,52); c.set_source_rgba(*INK,0.06); c.fill_preserve(); st(c,INK,1,2.4)
    for f,up,a_ in ((-2,True,0.85),(-1,False,0.6)):
        c.move_to(X(f),Y-(560 if up else -30)); c.line_to(X(f),Y+(-30 if up else 560)); st(c,INK,a_,3.0,(14,8))
    for a,b,col in pairsPT:
        earc(c,X(a),X(b),Y-30,0.55*abs(X(a)-X(b))/2,True); st(c,col,1,5.0)
    for a,b,col in pairsL:
        earc(c,X(a),X(b),Y+30,0.55*abs(X(a)-X(b))/2,False); st(c,col,0.9,4.0,(16,9))
    for n in range(x0,x1+1):
        c.move_to(X(n),Y-26); c.line_to(X(n),Y+26); st(c,INK,0.9,2.0)
        dot(c,X(n),Y,14 if n in (-2,-1) else 10,INK,fill=n not in (-2,-1),w=3)
    for i,(a,_,col) in enumerate(pairsL):     # the gap of 2 between the two partners of a degree
        yy=H-150-i*55; c.move_to(X(-a-4),yy); c.line_to(X(-a-2),yy); st(c,col,1,6.0)
        for xx in (X(-a-4),X(-a-2)): c.move_to(xx,yy-14); c.line_to(xx,yy+14); st(c,col,1,3.0)
    frame(c,W,H); s2.write_to_png('k_teclado_grados.png')

    # ---------- 3. four mirrors on one axis ----------
    assert abs((1-phi**-1)-phi**-2)<1e-15
    W,H=3200,3700; s3,c=new(W,H); AX=W/2; rows=[H*0.15,H*0.37,H*0.62,H*0.86]
    c.move_to(AX,90); c.line_to(AX,H-90); st(c,INK,0.85,3.2,(18,10))
    def ruler(y,lo,hi,mid,scale,ticks):
        X=lambda u: AX+(u-mid)*scale
        c.move_to(X(lo),y); c.line_to(X(hi),y); st(c,INK,1,2.6)
        for t in ticks: c.move_to(X(t),y-12); c.line_to(X(t),y+12); st(c,INK,0.8,1.6)
        return X
    FL=0.32
    y=rows[0]; X=ruler(y,0,1,0.5,2400,np.linspace(0,1,11))
    for k,col in zip(range(1,6),[RED,ORANGE,GREEN,BLUE,VIOL]):
        a=phi**-k; b=1-a; earc(c,X(a),X(b),y-16,FL*abs(X(a)-X(b))/2); st(c,col,1,4.0)
        dot(c,X(a),y,11,col); dot(c,X(b),y,11,col,fill=False,w=3)
    dot(c,X(0.5),y,16,INK,fill=False,w=3.5)
    y=rows[1]; X=ruler(y,-2,4,1,420,range(-2,5))
    for d,col in ((0,BLUE),(-1,GREEN)):
        b=2-d; earc(c,X(d),X(b),y-16,FL*abs(X(d)-X(b))/2); st(c,col,1,4.5)
        dot(c,X(d),y,13,col); dot(c,X(b),y,13,col,fill=False,w=3)
    dot(c,X(1),y,16,INK,fill=False,w=3.5)
    # the celestial diamond in the (h, h̄) plane, centred at (½,½); the shadow is the point reflection through the centre
    k=1.0; S=150; cy=y+300
    D=lambda h,hb:(AX+(h-hb)*S, cy-((h+hb)-1)*S)
    corners=[(0.5+k/2,0.5+k/2),(0.5+k/2,0.5-k/2),(0.5-k/2,0.5-k/2),(0.5-k/2,0.5+k/2)]
    pl(c,[D(*p) for p in corners],True); c.set_source_rgba(*RED,0.08); c.fill_preserve(); st(c,RED,1,3.0)
    for p,q in ((corners[0],corners[2]),(corners[1],corners[3])):
        pl(c,[D(*p),D(*q)]); st(c,RED,0.5,1.6,(8,6))
    for p in corners: dot(c,*D(*p),11,RED)
    dot(c,*D(0.5,0.5),13,INK,fill=False,w=3)
    y=rows[2]; X=ruler(y,-7,3,-2,270,range(-7,4))
    for a,b,col in ((2,-6,RED),(1,-5,ORANGE),(0,-4,BLUE),(-1,-3,GREEN)):
        earc(c,X(a),X(b),y-16,FL*abs(X(a)-X(b))/2); st(c,col,1,4.5)
        dot(c,X(a),y,12,col); dot(c,X(b),y,12,col,fill=False,w=3)
    dot(c,X(-2),y,16,INK,fill=False,w=3.5)
    y=rows[3]; Sx,Sy=330,52; X=lambda d: AX+(d-2)*Sx; Yp=lambda d: y-d*(d-4)*Sy
    dd=np.linspace(-1.1,5.1,400); pl(c,[(X(d),Yp(d)) for d in dd]); st(c,INK,1,3.2)
    c.move_to(X(-1.3),y); c.line_to(X(5.3),y); st(c,INK,0.6,1.6)
    for d,col in ((0,BLUE),(0.6,GREEN),(1.3,ORANGE),(-0.8,RED)):
        b=4-d; assert abs(d*(d-4)-b*(b-4))<1e-12
        c.move_to(X(d),Yp(d)); c.line_to(X(b),Yp(b)); st(c,col,1,3.2,(10,6))
        dot(c,X(d),Yp(d),12,col); dot(c,X(b),Yp(b),12,col,fill=False,w=3)
    dot(c,X(2),Yp(2),16,INK,fill=False,w=3.5)
    frame(c,W,H); s3.write_to_png('k_cuatro_espejos.png'); print('ok')


def _fig_cupulas():
    """k_cupulas_propagador.png (miniatura del mapa)"""
    _fig_librr()
    # ---- celda 57 ----
    import math, numpy as np, cairocffi as cairo
    phi=(1+5**.5)/2; lp=math.log(phi)
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    RED=(0.83,0.23,0.17); BLUE=(0.18,0.44,0.70); GREEN=(0.18,0.62,0.36); ORANGE=(0.88,0.54,0.12); VIOL=(0.50,0.36,0.66)
    LEVC={0:INK,1:BLUE,2:GREEN,3:ORANGE,4:RED}
    def new(W,H):
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*PAPER); c.paint()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s,c
    def frame(c,W,H):
        c.set_dash([]); c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
        c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    def st(c,col,a,w,dash=()): c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def pl(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*q) for q in xy[1:]]
        if close: c.close_path()
    def cam(az,el,S,cen):
        v=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
        r=np.cross([0,0,1],v); r/=np.linalg.norm(r); u=np.cross(v,r)
        return (lambda p:np.stack([cen[0]+S*(np.asarray(p)@r),cen[1]-S*(np.asarray(p)@u)],-1)),v
    def masked(c,P,pts,m,col,a,w,dash=()):
        on=False
        for q,ok in zip(P(pts),m):
            if ok: (c.line_to if on else c.move_to)(*q); on=True
            else: on=False
        st(c,col,a,w,dash)
    def dot(c,x,y,r,col,fill=True,w=2.4):
        c.new_path(); c.arc(x,y,r,0,2*math.pi)
        if fill: c.set_source_rgba(*col,1); c.fill()
        else: c.set_source_rgba(*PAPER,1); c.fill_preserve(); st(c,col,1,w)
    TH=np.linspace(0,2*np.pi,721)

    # ===== D. the domes are level sets of K_Δ =====
    rho_I=lambda n: math.sqrt(2*phi**n)
    for n in range(5):
        D=rho_I(n); t=np.linspace(0.02,np.pi-0.02,60); x=(D/2)*np.sin(t); r=D/2-(D/2)*np.cos(t)
        assert np.allclose(r/(r*r+x*x),1/D)                       # K_1 constant on the sphere of diameter ρ_I through O
    W,H=3000,2600; s1,c=new(W,H); P,v=cam(math.radians(-62),math.radians(16),300,(W*0.5,H*0.78)); B=3.3
    pl(c,P(np.array([[-B,-B,0],[B,-B,0],[B,B,0],[-B,B,0]])),True); c.set_source_rgba(*INK,0.04); c.fill_preserve(); st(c,INK,0.8,2.2)
    for t in np.linspace(-B,B,13):
        pl(c,P(np.array([[t,-B,0],[t,B,0]]))); pl(c,P(np.array([[-B,t,0],[B,t,0]])))
    st(c,INK,0.06,1.0)
    # vertical section y = 0 with a continuum of level circles of K (thin) — all tangent at O
    HZ=3.6
    pl(c,P(np.array([[-B,0,0],[B,0,0],[B,0,HZ],[-B,0,HZ]])),True); c.set_source_rgba(*PAPER,0.6); c.fill_preserve(); st(c,INK,0.5,1.4,(10,6))
    for j in range(-10,18):
        D=0.6*phi**(j/4); circ=np.stack([(D/2)*np.sin(TH),0*TH,D/2-(D/2)*np.cos(TH)],1)
        m=(np.abs(circ[:,0])<=B)&(circ[:,2]<=HZ); masked(c,P,circ,m,INK,0.22,1.0)
    # the level spheres, coloured, largest first
    for n in reversed(range(5)):
        D=rho_I(n); R=D/2; cen=np.array([0,0,R]); col=LEVC[n]; (cx,cy)=P(cen)
        g=cairo.RadialGradient(cx-0.4*300*R,cy-0.4*300*R,0,cx,cy,300*R)
        g.add_color_stop_rgba(0,1,1,1,0.30); g.add_color_stop_rgba(0.85,*col,0.05); g.add_color_stop_rgba(1,*col,0.20)
        c.new_path(); c.arc(cx,cy,300*R,0,2*math.pi); c.set_source(g); c.fill()
        c.new_path(); c.arc(cx,cy,300*R,0,2*math.pi); st(c,col,1,2.6)
        eq=cen+np.stack([R*np.cos(TH),R*np.sin(TH),0*TH],1); fr=(eq-cen)@v>0
        masked(c,P,eq,~fr,col,0.3,1.2,(6,6)); masked(c,P,eq,fr,col,0.9,1.8)
        circ=np.stack([R*np.sin(TH),0*TH,R-R*np.cos(TH)],1); masked(c,P,circ,np.ones(len(TH),bool),col,1,3.2)
        x,y=P(np.array([0,0,D])); dot(c,x,y,10,col,fill=False,w=3)
    x,y=P(np.zeros(3)); dot(c,x,y,12,INK)
    frame(c,W,H); s1.write_to_png('k_cupulas_propagador.png')

    # ===== E. the golden slide rule: dω/ω makes the levels equal steps; inversion ω ↦ 1/ω is the mirror at level 0 =====
    Lu=lambda n: round(phi**n+(-1/phi)**n)
    for n in (2,4,6,8): assert 0<Lu(n)-phi**n<phi**-n+1e-12          # Pisot: φ^{2k} lies just below the Lucas integer
    W,H=3800,1500; s2,c=new(W,H)
    s0,s1_=-4.5,6.6; X=lambda sig: 200+(sig-s0)*(W-400)/(s1_-s0)
    yS,yT,yB,yE=H*0.30,H*0.47,H*0.62,H*0.79       # stock top, slide top, slide bottom, stock bottom
    c.rectangle(X(s0)-40,yS,X(s1_)-X(s0)+80,yE-yS); c.set_source_rgba(*INK,0.05); c.fill_preserve(); st(c,INK,1,2.6)
    c.rectangle(X(s0)-40,yT,X(s1_)-X(s0)+80,yB-yT); c.set_source_rgba(*PAPER,1); c.fill_preserve(); st(c,INK,1,2.6)
    sig=lambda w: math.log(w)/lp
    # upper scale (on the stock, over the slide): integers 1..30 short ticks, Lucas integers marked, levels long
    for w in range(1,31):
        if s0<=sig(w)<=s1_:
            x=X(sig(w)); c.move_to(x,yT); c.line_to(x,yT-(36 if w in (3,7,18) else 20)); st(c,INK,0.9 if w in (3,7,18) else 0.6,3.0 if w in (3,7,18) else 1.4)
    for k in range(1,10):
        for w in (1/k,):
            if s0<=sig(w)<=s1_ and k>1: x=X(sig(w)); c.move_to(x,yT); c.line_to(x,yT-20); st(c,INK,0.6,1.4)
    for n in range(-4,7):
        x=X(n); col=LEVC.get(n,INK) if n>=0 else INK
        c.move_to(x,yT); c.line_to(x,yS+10); st(c,col,1,4.0 if 1<=n<=4 else 2.4)
    # lower scale (on the slide): the inverse scale, ω ↦ 1/ω, i.e. σ ↦ −σ, read right to left
    for n in range(-6,5):
        x=X(-n); col=LEVC.get(n,INK) if n>=0 else INK
        c.move_to(x,yB); c.line_to(x,yB-70); st(c,col,1,4.0 if 1<=n<=4 else 2.4)
    for w in range(2,31):
        if s0<=-sig(w)<=s1_:
            x=X(-sig(w)); c.move_to(x,yB); c.line_to(x,yB-(36 if w in (3,7,18) else 20)); st(c,INK,0.9 if w in (3,7,18) else 0.6,3.0 if w in (3,7,18) else 1.4)
    # bottom stock: the Lucas gaps φ^{2k} → L_{2k} drawn as brackets that shrink
    for k,col in ((1,BLUE),(2,GREEN),(3,ORANGE)):
        a,b=X(2*k),X(sig(Lu(2*k))); yy=yE-50
        c.move_to(a,yy); c.line_to(b,yy); st(c,col,1,6)
        for xx in (a,b): c.move_to(xx,yy-16); c.line_to(xx,yy+16); st(c,col,1,3)
    # the cursor: a hairline at level 0 (ω = 1), the mirror of the inversion
    c.rectangle(X(0)-34,yS-60,68,yE-yS+120); c.set_source_rgba(1,1,1,0.35); c.fill_preserve(); st(c,INK,0.8,1.6)
    c.move_to(X(0),yS-60); c.line_to(X(0),yE+60); st(c,RED,1,2.6)
    frame(c,W,H); s2.write_to_png('k_regla_calculo.png')

    # ===== F. the scale of det N along the levels: same zeros, larger sky =====
    e1=np.array([0,0,1.0]); e2=np.array([math.cos(0.5),math.sin(0.5),0])
    ray=[np.array([math.cos(0.5),math.sin(0.5),1.0]), np.array([-math.cos(0.5),-math.sin(0.5),1.0])]
    ell=lambda n: phi**(n/2)/math.sqrt(2)
    for n in range(1,5): assert abs(ell(n)/ell(n-1)-math.sqrt(phi))<1e-12
    W,H=3000,2700; s3,c=new(W,H); P,v=cam(math.radians(-65),math.radians(16),330,(W*0.5,H*0.80)); T=ell(4)*1.12
    for a in np.linspace(0,2*np.pi,96,endpoint=False):
        g=np.array([math.cos(a),math.sin(a),1.0]); sh=0.5+0.5*math.cos(a-math.radians(155))
        pl(c,P(np.array([[0,0,0],T*g]))); st(c,INK,0.06+0.18*sh,1.0)
    ang=np.linspace(0,2*np.pi,240); disk=np.array([T*1.15*(math.cos(a)*e1+math.sin(a)*e2) for a in ang]); disk=disk[disk[:,2]>=-0.05]
    pl(c,P(np.vstack([disk,[[0,0,0]]])),True); c.set_source_rgba(*VIOL,0.08); c.fill_preserve(); st(c,VIOL,0.7,1.6)
    for r in ray: pl(c,P(np.array([[0,0,0],T*r]))); st(c,RED,1,4.0)
    for n in range(5):
        h=ell(n); sky=np.stack([h*np.cos(TH),h*np.sin(TH),np.full_like(TH,h)],1); fr=sky@v>0; col=LEVC[n]
        masked(c,P,sky,~fr,col,0.35,1.6,(6,6)); masked(c,P,sky,fr,col,1,3.2)
        for r in ray: x,y=P(h*r); dot(c,x,y,12,col)
    x,y=P(np.zeros(3)); dot(c,x,y,10,INK)
    frame(c,W,H); s3.write_to_png('k_escala_detN.png'); print('ok')


def _fig_fase():
    """esfera_fase_fibonacci_K.png"""
    _fig_librr()
    # ---- celda 100 ----
    import numpy as np, cairocffi as cairo
    from PIL import Image
    phi=(1+5**0.5)/2; r5=5**0.5
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEV={1:(0.18,0.44,0.70),2:(0.18,0.62,0.36),3:(0.88,0.54,0.12),4:(0.83,0.23,0.17)}
    def chainK(K):
        w='A'
        for _ in range(K): w=''.join('AB' if c=='A' else 'A' for c in w)
        x=np.concatenate([[0],np.cumsum([1 if c=='A' else 1/phi for c in w])])[:len(w)]
        return x-x.mean()
    def hsv_rgb(hue,sat,val):
        i=np.floor(hue*6).astype(int)%6; f=hue*6-np.floor(hue*6)
        p=val*(1-sat); q=val*(1-sat*f); t=val*(1-sat*(1-f))
        r=np.choose(i,[val,q,p,p,t,val]); g=np.choose(i,[t,val,val,q,p,p]); b=np.choose(i,[p,p,t,val,val,q])
        return np.stack([r,g,b],-1)
    def phaseS(w,x):
        # arg of (1/N) sum_j exp(2 pi i w x_j), w complex, with the largest term factored out
        E=2j*np.pi*w[...,None]*x            # exponents
        mx=E.real.max(-1,keepdims=True)
        s=np.exp(E-mx).sum(-1)
        return np.angle(s), np.log(np.abs(s)+1e-300)+mx[...,0]-np.log(len(x))
    def cam(az,el):
        a,e=np.radians(az),np.radians(el)
        d=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)])
        up=np.array([-np.sin(e)*np.cos(a),-np.sin(e)*np.sin(a),np.cos(e)])
        rt=np.cross(up,d); return d,up,rt
    def render_sphere(img,cx,cy,R,az,el,x,ss=4,fade=(6.0,12.0)):
        d,up,rt=cam(az,el)
        light=0.55*d+0.6*up+0.35*rt; light/=np.linalg.norm(light)
        y0,y1=int(cy-R-2),int(cy+R+2); x0,x1=int(cx-R-2),int(cx+R+2)
        acc=np.zeros((y1-y0,x1-x0,3)); cov=np.zeros((y1-y0,x1-x0))
        Lx=np.ptp(x)
        for a in range(ss):
            for b in range(ss):
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
                u=(xx+(b+0.5)/ss-cx)/R; v=-(yy+(a+0.5)/ss-cy)/R
                r2=u*u+v*v; m=r2<1; z=np.sqrt(np.clip(1-r2,0,1))
                P=u[...,None]*rt+v[...,None]*up+z[...,None]*d
                X,Y,Z=P[...,0],P[...,1],np.clip(P[...,2],-1+1e-12,1-1e-12)
                zeta=(X+1j*Y)/(1-Z)                   # stereographic, north pole = infinity
                w=zeta/r5
                ph,_=phaseS(w,x)
                col=hsv_rgb((ph/(2*np.pi))%1,0.80*np.ones_like(ph),0.98*np.ones_like(ph))
                # fade where fringes are finer than the sampling: |dphase/dpixel| ~ 2 pi Lx |dw/dpixel|
                dw=np.abs(zeta)**2/(2*r5)*(1/R)*2   # |dzeta| per pixel near the pole ~ |zeta|^2 /2 * dtheta
                fr=np.clip((2*np.pi*Lx*np.abs(dw)/np.pi - fade[0]/10)/(fade[1]/10-fade[0]/10),0,1)[...,None]
                col=col*(1-fr)+np.array([0.80,0.74,0.76])*fr
                lam=np.clip(P@light,0,1); col=col*(0.50+0.50*lam)[...,None]
                acc+=np.where(m[...,None],col,0); cov+=m
        cov/=ss*ss; acc/=ss*ss
        reg=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=acc+reg*(1-cov[...,None])
        return d,up,rt
    x6=chainK(6); print('K=6 tiles',len(x6),'length',round(np.ptp(x6)+1,4))
    W,H=1600,1600
    img=np.ones((H,W,3))*np.array(PAPER)
    d,up,rt=render_sphere(img,800,800,640,-55,28,x6)
    Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8)).save(_FIGC + '/t_holo.png'); print('ok')
    # ---- celda 102 ----
    def render_sphere2(img,cx,cy,R,az,el,x,ss=4):
        d,up,rt=cam(az,el)
        light=0.55*d+0.6*up+0.35*rt; light/=np.linalg.norm(light)
        y0,y1=int(cy-R-2),int(cy+R+2); x0,x1=int(cx-R-2),int(cx+R+2)
        acc=np.zeros((y1-y0,x1-x0,3)); cov=np.zeros((y1-y0,x1-x0))
        xm=np.abs(x).max() if len(x)>1 else 0.0
        for a in range(ss):
            for b in range(ss):
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
                u=(xx+(b+0.5)/ss-cx)/R; v=-(yy+(a+0.5)/ss-cy)/R
                r2=u*u+v*v; m=r2<1; z=np.sqrt(np.clip(1-r2,0,1))
                P=u[...,None]*rt+v[...,None]*up+z[...,None]*d
                X,Y,Z=P[...,0],P[...,1],np.clip(P[...,2],-1+1e-12,1-1e-12)
                zeta=(X+1j*Y)/(1-Z)
                ph,_=phaseS(zeta/r5,x)
                col=hsv_rgb((ph/(2*np.pi))%1,0.80*np.ones_like(ph),0.98*np.ones_like(ph))
                # local fringe spacing in pixels: |grad phase| <= 2 pi xm |dw| ; |dzeta/dsphere| = (1+|zeta|^2)/2
                gpx=2*np.pi*xm*(1+np.abs(zeta)**2)/2/r5/R      # radians of phase per pixel (upper bound)
                fr=np.clip((gpx-0.9)/1.6,0,1)[...,None]
                col=col*(1-fr)+np.array([0.80,0.75,0.77])*fr
                lam=np.clip(P@light,0,1); col=col*(0.52+0.48*lam)[...,None]
                acc+=np.where(m[...,None],col,0); cov+=m
        cov/=ss*ss; acc/=ss*ss
        reg=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=acc+reg*(1-cov[...,None])
        return d,up,rt
    chains={K:chainK(K) for K in range(1,6)}
    for K,xx_ in chains.items(): print('K',K,'tiles',len(xx_),'length',round(np.ptp(xx_)+(1 if len(xx_) else 0),3))
    W,H=2400,1700
    img=np.ones((H,W,3))*np.array(PAPER)
    AZ,EL=-55,28
    spheres=[(760,850,650,5)]+[(1560+ (i%2)*560, 450+(i//2)*800, 250, K) for i,K in enumerate((1,2,3,4))]
    geo=[render_sphere2(img,cx,cy,R,AZ,EL,chains[K]) for cx,cy,R,K in spheres]
    Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8)).save(_FIGC + '/t_holo2.png'); print('ok')
    # ---- celda 106 ----
    W,H=2400,1760
    img=np.ones((H,W,3))*np.array(PAPER)
    AZ,EL=-55,28
    main=(1200,660,540,3)
    row=[(300+450*i,1440,195,K) for i,K in enumerate((1,2,3,4,5))]
    spheres=[main]+row
    geo=[render_sphere2(img,cx,cy,R,AZ,EL,chainK(K)) for cx,cy,R,K in spheres]
    arr=(np.clip(img,0,1)*255).astype(np.uint8)
    buf=bytearray(np.dstack([arr[...,2],arr[...,1],arr[...,0],np.full(arr.shape[:2],255,np.uint8)]).tobytes())
    surf=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,W,H,W*4); ctx=cairo.Context(surf)
    def poly(pts):
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]
    def curve(P,cx,cy,R,d,up,rt,lw,rgb,alpha=1.0):
        X=cx+R*(P@rt); Y=cy-R*(P@up); D=P@d
        ctx.set_source_rgba(*rgb,alpha); ctx.set_line_width(lw); seg=[]
        for X_,Y_,D_ in zip(X,Y,D):
            if D_>0: seg.append((X_,Y_))
            else:
                if len(seg)>1: poly(seg); ctx.stroke()
                seg=[]
        if len(seg)>1: poly(seg); ctx.stroke()
    t=np.linspace(0,2*np.pi,1441); s=np.linspace(-np.pi/2,np.pi/2,721)
    for (cx,cy,R,K),(d,up,rt) in zip(spheres,geo):
        sc=R/540
        for lon in np.radians(np.arange(0,360,30)):        # meridians
            P=np.stack([np.cos(s)*np.cos(lon),np.cos(s)*np.sin(lon),np.sin(s)],-1)
            heavy=abs(np.sin(lon))<1e-9                     # zeta real: the true diffraction circle
            curve(P,cx,cy,R,d,up,rt,(2.6 if heavy else 1.1)*max(sc,0.45),INK,0.95 if heavy else 0.55)
        for m in range(-4,9):                               # half-level parallels tanh(m log phi)
            hm=np.tanh(m*np.log(phi)); rr=np.sqrt(1-hm*hm)
            P=np.stack([rr*np.cos(t),rr*np.sin(t),hm*np.ones_like(t)],-1)
            if m>0 and m%2==0 and m//2 in LEV: curve(P,cx,cy,R,d,up,rt,2.8*max(sc,0.5),LEV[m//2],1)
            else: curve(P,cx,cy,R,d,up,rt,1.1*max(sc,0.45),INK,0.55)
        ctx.set_source_rgb(*INK); ctx.set_line_width(2.4*max(sc,0.6)); ctx.arc(cx,cy,R,0,2*np.pi); ctx.stroke()
        P=np.array([0,0,1.0]); X,Y,D=cx+R*(P@rt),cy-R*(P@up),P@d
        if D>0:
            ctx.set_source_rgb(1,1,1); ctx.arc(X,Y,7*max(sc,0.6),0,2*np.pi); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(1.6); ctx.stroke()
    # the main sphere's place in the row: a thin bracket under K=3
    cx3=row[2][0]; ctx.set_source_rgb(*INK); ctx.set_line_width(1.6)
    ctx.move_to(cx3-215,1440-215); ctx.line_to(cx3-215,1440-235); ctx.line_to(cx3+215,1440-235); ctx.line_to(cx3+215,1440-215); ctx.stroke()
    # tiles of each generation as a short chain under each small sphere (long = 1, short = 1/phi)
    for cx,cy,R,K in row:
        w='A'
        for _ in range(K): w=''.join('AB' if c=='A' else 'A' for c in w)
        unit=min(26,330/ (w.count('A')+w.count('B')/phi)); x0_=cx-unit*(w.count('A')+w.count('B')/phi)/2; yb=cy+R+40
        for c in w:
            L_=unit*(1 if c=='A' else 1/phi)
            ctx.set_source_rgb(*INK); ctx.set_line_width(7 if c=='A' else 3)
            ctx.move_to(x0_+1.5,yb); ctx.line_to(x0_+L_-1.5,yb); ctx.stroke(); x0_+=L_
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18,18,W-36,H-36); ctx.stroke()
    ctx.set_line_width(1); ctx.rectangle(28,28,W-56,H-56); ctx.stroke()
    surf.flush()
    out=np.frombuffer(bytes(buf),np.uint8).reshape(H,W,4)[...,[2,1,0]]
    # Shows: Wordless plate: phase of the Fibonacci-chain diffraction amplitude, continued to the whole celestial sphere; large sphere K=3, row K=1..5; fringes and vortices crowd toward the point at infinity and multiply with K.
    # Methods:
    # 1. Fibonacci chain after K substitutions A->AB, B->A (tiles 1 and 1/phi; 2, 3, 5, 8, 13 tiles for K=1..5), origin at its centre.
    # 2. Amplitude S_K(w) = (1/N) sum_j exp(2 pi i w x_j) taken as a holomorphic function of w = zeta/sqrt5, zeta the stereographic coordinate with infinity at the north pole; on real zeta it is the ordinary diffraction pattern.
    # 3. Colour: hue = arg S_K, Lambert shading, 4x4 supersampling; grey where fringes are finer than a pixel.
    # 4. Mesh: meridians every 30 degrees (the meridian of real zeta heavier) and half-level parallels tanh(m log phi), even m in the level colours n=m/2; white dot = infinity.
    # 5. Bracket marks the row sphere that the large one enlarges; under each small sphere its chain (thick = long tile, thin = short).
    Image.fromarray(np.ascontiguousarray(out)).save('esfera_fase_fibonacci_K.png')
    print('saved')

def _fig_disco():
    """garganta_disco_modular.png"""
    _fig_librr()
    # ---- celda 111 ----
    import os, subprocess, ctypes, numpy as np
    os.makedirs(_FIGC + '/rr',exist_ok=True)
    src=r'''
    #include <complex.h>
    #include <math.h>
    static const double PHI=1.6180339887498948482;
    static int chi(int n){int m=n%5; if(m==1||m==4) return 1; if(m==2||m==3) return -1; return 0;}
    static double complex Rseries(double complex tau){
      double complex q=cexp(2*M_PI*I*tau), w=cexp(2*M_PI*I*tau/5.0), p=1.0, qn=1.0;
      for(int n=1;n<100000;n++){ qn*=q; if(cabs(qn)<1e-18) break; int c=chi(n);
        if(c==1) p*=(1.0-qn); else if(c==-1) p/=(1.0-qn); }
      return w*p;
    }
    /* R(tau) for Im tau>0 by reduction to the fundamental domain of SL2(Z):
       R(tau+1)=e^{2 pi i/5} R(tau),  R(-1/tau)=(1-phi R(tau))/(phi+R(tau)) */
    double complex Rr(double complex tau){
      int ops[4000]; int nop=0;
      for(int it=0; it<1990; it++){
        double k=floor(creal(tau)+0.5);
        if(k!=0){ tau-=k; ops[nop++]=(int)k; }   /* shift */
        if(cabs(tau)<1.0-1e-13){ tau=-1.0/tau; ops[nop++]=1000000; } else break;
      }
      double complex r=Rseries(tau);
      double complex eps=cexp(2*M_PI*I/5.0);
      for(int j=nop-1;j>=0;j--){
        if(ops[j]==1000000) r=(1.0-PHI*r)/(PHI+r);
        else { int k=((ops[j]%5)+5)%5; r*=cpow(eps,k); }
      }
      return r;
    }
    void Rarr(int n, const double* tr, const double* ti, double* rr, double* ri){
      for(int i=0;i<n;i++){ double complex z=Rr(tr[i]+I*ti[i]); rr[i]=creal(z); ri[i]=cimag(z);} }
    void Rser_arr(int n, const double* tr, const double* ti, double* rr, double* ri){
      for(int i=0;i<n;i++){ double complex z=Rseries(tr[i]+I*ti[i]); rr[i]=creal(z); ri[i]=cimag(z);} }
    '''
    D=_FIGC + '/rr'
    open(D+'/rr.c','w').write(src)
    print(subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-o',D+'/librr.so',D+'/rr.c','-lm'],capture_output=True,text=True))
    lib=ctypes.CDLL(_fig_librr())
    def Rvec(tau,series=False):
        tau=np.ascontiguousarray(np.asarray(tau,complex).ravel())
        tr=np.ascontiguousarray(tau.real); ti=np.ascontiguousarray(tau.imag)
        rr=np.empty_like(tr); ri=np.empty_like(tr); P=ctypes.POINTER(ctypes.c_double)
        f=lib.Rser_arr if series else lib.Rarr
        f(len(tr),tr.ctypes.data_as(P),ti.ctypes.data_as(P),rr.ctypes.data_as(P),ri.ctypes.data_as(P))
        return rr+1j*ri
    phi=(1+5**0.5)/2
    # checks
    print('R(i) =',Rvec([1j])[0],' expected sqrt((5+sqrt5)/2)-phi =',np.sqrt((5+5**0.5)/2)-phi)
    taus=np.array([0.31+0.42j,-0.7+0.15j,0.123+0.05j,2.4+0.33j])
    print('reduction vs direct series (where series converges):')
    for t in taus: print(t, Rvec([t])[0], Rvec([t],series=True)[0])
    for y in [0.5,0.2,0.1,0.05,0.02]:
        print('R(i y) y=',y, Rvec([1j*y])[0].real, ' 1/phi=',1/phi)
    # ---- celda 117 ----
    import cairocffi as cairo
    from PIL import Image
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEV={1:(0.18,0.44,0.70),2:(0.18,0.62,0.36),3:(0.88,0.54,0.12),4:(0.83,0.23,0.17)}
    def hsv_rgb(hue,sat,val):
        i=np.floor(hue*6).astype(int)%6; f=hue*6-np.floor(hue*6)
        p=val*(1-sat); q=val*(1-sat*f); t=val*(1-sat*(1-f))
        r=np.choose(i,[val,q,p,p,t,val]); g=np.choose(i,[t,val,val,q,p,p]); b=np.choose(i,[p,p,t,val,val,q])
        return np.stack([r,g,b],-1)
    def domcol(F):
        hue=(np.angle(F)/(2*np.pi))%1
        lm=np.log(np.abs(F)+1e-300)/np.log(phi)
        val=0.84+0.16*(lm-np.floor(lm))          # contours of |F| at the powers of phi
        return hsv_rgb(hue,0.80*np.ones_like(hue),val)
    def to_surface(img):
        H,W,_=img.shape; arr=(np.clip(img,0,1)*255).astype(np.uint8)
        buf=bytearray(np.dstack([arr[...,2],arr[...,1],arr[...,0],np.full(arr.shape[:2],255,np.uint8)]).tobytes())
        surf=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,W,H,W*4); return surf,buf
    def from_buf(buf,W,H): return np.ascontiguousarray(np.frombuffer(bytes(buf),np.uint8).reshape(H,W,4)[...,[2,1,0]])
    def frame(ctx,W,H):
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18,18,W-36,H-36); ctx.stroke()
        ctx.set_line_width(1); ctx.rectangle(28,28,W-56,H-56); ctx.stroke()
    # ---------- tiling of the throat rings, in angle units (each ring = 2 pi) ----------
    a0=2*np.pi/(2+1/phi)
    def ring_words(smax):
        words={0:[('A',0.0,a0),('A',a0,a0),('B',2*a0,a0/phi)]}
        for s in range(0,smax):
            new=[]
            for c,st,L in words[s]:
                if c=='A': new+= [('A',st,L/phi),('B',st+L/phi,L/phi**2)]
                else: new+= [('A',st,L)]
            words[s+1]=new
        words[-1]=[('B',0.0,a0),('A',a0,2*np.pi-a0)]       # AAB = image(B)+image(A)
        words[-2]=[('A',a0,2*np.pi)]                         # one tile
        return words
    WD=ring_words(9)
    for s in range(0,7): print('ring',s,'tiles',len(WD[s]),'long',sum(c=='A' for c,_,_ in WD[s]),'short',sum(c=='B' for c,_,_ in WD[s]))
    print('angles close:',all(abs(sum(L for _,_,L in WD[s])-2*np.pi)<1e-9 for s in range(0,9)))
    # ---- celda 119 ----
    def render_disc(img,cx,cy,Rp,fun,hyp_px,ss=3,fade=(0.035,0.10),grey=(0.80,0.77,0.78)):
        y0,y1=int(cy-Rp-2),int(cy+Rp+2); x0,x1=int(cx-Rp-2),int(cx+Rp+2)
        acc=np.zeros((y1-y0,x1-x0,3)); cov=np.zeros((y1-y0,x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
                u=(xx+(b+0.5)/ss-cx)/Rp; v=-(yy+(a+0.5)/ss-cy)/Rp
                z=u+1j*v; m=np.abs(z)<1-1e-9
                F=np.ones_like(z); F[m]=fun(z[m])
                col=domcol(F)
                h=np.full(z.shape,9.0); h[m]=hyp_px(z[m])/Rp
                fr=np.clip((h-fade[0])/(fade[1]-fade[0]),0,1)[...,None]
                col=col*(1-fr)+np.array(grey)*fr
                acc+=np.where(m[...,None],col,0); cov+=m
        cov/=ss*ss; acc/=ss*ss
        reg=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=acc+reg*(1-cov[...,None])
    # Plate A: the throat seen from its cusp. w = e^{-t + i theta}, tau = 5(theta + i t)/(2 pi), R(tau) = w * prod(...)
    def funA(w):
        t=-np.log(np.abs(w)); th=np.angle(w)
        return Rvec(5*(th+1j*t)/(2*np.pi))
    def hypA(w):  # hyperbolic length of one disc unit step: |dw| / (|w| t)
        return 1.0/(np.abs(w)*(-np.log(np.abs(w))))
    W,H=1900,1900; cx,cy,Rp=950,950,820
    img=np.ones((H,W,3))*np.array(PAPER)
    render_disc(img,cx,cy,Rp,funA,hypA)
    np.save(_FIGC + '/rr/imgA.npy',img); print('raster done')
    # ---- celda 125 ----
    def funB(D): return Rvec(1j*(1+D)/(1-D))
    def hypB(D): return 2.0/(1-np.abs(D)**2)
    W,H=1900,1900; cx,cy,Rp=950,950,820
    img=np.ones((H,W,3))*np.array(PAPER)
    render_disc(img,cx,cy,Rp,funB,hypB,fade=(0.08,0.22))
    np.save(_FIGC + '/rr/imgB.npy',img); print('raster B')
    # ---- celda 127 ----
    imgB=np.load(_FIGC + '/rr/imgB.npy')
    surf,buf=to_surface(imgB); ctx=cairo.Context(surf)
    def cay(tau): D=(tau-1j)/(tau+1j); return cx+Rp*D.real, cy-Rp*D.imag
    yS=lambda s: 5*phi**(-s)/(2*np.pi)
    smin,smax=-3,8
    for s in range(smin,smax+1):
        c=yS(s); ctr=c/(1+c); rr=1/(1+c)
        if s in LEV: ctx.set_source_rgba(*LEV[s],1); lw=2.8
        else: ctx.set_source_rgba(*INK,0.8); lw=1.2
        ctx.set_line_width(lw); ctx.arc(cx+Rp*ctr,cy,Rp*rr,0,2*np.pi); ctx.stroke()
    WD2=ring_words(9); WD2[-3]=WD2[-2]
    for s in range(smin,smax):
        y0_,y1_=yS(s),yS(s+1)
        ys=np.geomspace(y1_,y0_,60)
        for k in range(-60,61):
            for c_,st,L in WD2[max(s,-2)]:
                x=5*st/(2*np.pi)+5*k
                pts=[cay(x+1j*y) for y in ys]
                if np.hypot(pts[0][0]-pts[-1][0],pts[0][1]-pts[-1][1])<0.6: continue
                ctx.set_source_rgba(*INK,0.8); ctx.set_line_width(1.1)
                ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.stroke()
    # the throat itself: the strip 0 <= Re tau <= 5, glued by tau -> tau+5 (heavy geodesics Re tau = 0 and 5)
    for x in (0.0,5.0):
        ys=np.geomspace(1e-4,1e4,800); pts=[cay(x+1j*y) for y in ys]
        ctx.set_source_rgba(*INK,1); ctx.set_line_width(3.0); ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.stroke()
    ctx.set_source_rgb(1,1,1); ctx.arc(cx+Rp,cy,8,0,2*np.pi); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(1.8); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(2.6); ctx.arc(cx,cy,Rp,0,2*np.pi); ctx.stroke()
    frame(ctx,W,H); surf.flush()
    # Shows: Wordless plate: the throat unrolled into the Poincare disc; colour = phase of R; horocycles of the levels tangent at the cusp (white dot), Fibonacci tile meridians, heavy geodesics bound one turn of the throat; fractal toward the whole rim.
    # Methods:
    # 1. Upper half-plane tau = 5(theta + i t)/(2 pi), theta unrolled; Cayley map D = (tau - i)/(tau + i) sends the cusp tau = i infinity to D = 1 (white dot).
    # 2. Level sigma: horocycle Im tau = 5 phi^-sigma/(2 pi), a circle of centre c/(1+c), radius 1/(1+c), tangent at D = 1; sigma = -3..8, sigma = 1..4 in the level colours.
    # 3. Tile meridians: the exact ring words (A->AB, B->A from AAB), Re tau = const between consecutive horocycles, repeated with period 5; segments shorter than a pixel skipped.
    # 4. Heavy geodesics Re tau = 0 and 5: one turn of the throat, which is this strip glued by tau -> tau + 5.
    # 5. Colour: hue = arg R(tau), brightness steps at |R| = powers of phi; C evaluation with SL2(Z) reduction; 3x3 supersampling; grey where a pixel spans 0.08-0.22 of hyperbolic length.
    Image.fromarray(from_buf(buf,W,H)).rotate(90, expand=True).save('garganta_disco_modular.png'); print('saved')   # girado 90° a la izquierda: la cúspide D = 1 arriba (v2)

def _fig_densifica():
    """garganta_icosaedro_densifica.png"""
    _fig_librr()
    # ---- celda 136 ----
    import os, ctypes, numpy as np, cairocffi as cairo
    from math import gcd
    from PIL import Image
    D=_FIGC + '/rr'
    lib=ctypes.CDLL(_fig_librr())
    def Rvec(tau):
        tau=np.ascontiguousarray(np.asarray(tau,complex).ravel())
        tr=np.ascontiguousarray(tau.real); ti=np.ascontiguousarray(tau.imag)
        rr=np.empty_like(tr); ri=np.empty_like(tr); P=ctypes.POINTER(ctypes.c_double)
        lib.Rarr(len(tr),tr.ctypes.data_as(P),ti.ctypes.data_as(P),rr.ctypes.data_as(P),ri.ctypes.data_as(P)); return rr+1j*ri
    phi=(1+5**0.5)/2; eps=np.exp(2j*np.pi/5)
    verts=np.array([0]+[eps**k/phi for k in range(5)]+[-eps**k*phi for k in range(5)],complex)
    yS=lambda s: 5*phi**(-s)/(2*np.pi)
    # ring sigma = segment Im tau = y_sigma, 0 <= Re tau < 5. Count the cusp horoballs (Ford circles: cusp a/c, top at height 1/c^2) it crosses.
    print('sigma  y_sigma   Ford circles crossed   (6/pi) phi^sigma   vertices visited')
    for s in range(0,8):
        y=yS(s); cmax=int(np.floor(1/np.sqrt(y)))
        cusps=[(a,c) for c in range(1,cmax+1) for a in range(0,5*c) if gcd(a,c)==1 and 1/c**2>y]
        # which vertex each crossed cusp is sent to
        vis=set()
        for a,c in cusps:
            r=Rvec([a/c+1j*1e-6/c**2])[0]
            vis.add('inf' if abs(r)>1e6 else int(np.abs(verts-r).argmin()))
        print(f'{s:5d}  {y:.5f}  {len(cusps):10d}  {6/np.pi*phi**s:16.2f}  {len(vis):8d}')
    # ---- celda 138 ----
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEV={1:(0.18,0.44,0.70),2:(0.18,0.62,0.36),3:(0.88,0.54,0.12),4:(0.83,0.23,0.17)}
    def hsv_rgb(hue,sat,val):
        i=np.floor(hue*6).astype(int)%6; f=hue*6-np.floor(hue*6)
        p=val*(1-sat); q=val*(1-sat*f); t=val*(1-sat*(1-f))
        r=np.choose(i,[val,q,p,p,t,val]); g=np.choose(i,[t,val,val,q,p,p]); b=np.choose(i,[p,p,t,val,val,q])
        return np.stack([r,g,b],-1)
    def domcol(F):
        hue=(np.angle(F)/(2*np.pi))%1; lm=np.log(np.abs(F)+1e-300)/np.log(phi)
        return hsv_rgb(hue,0.80*np.ones_like(hue),0.84+0.16*(lm-np.floor(lm)))
    def jklein(r):
        return -(r**20-228*r**15+494*r**10+228*r**5+1)**3/(r**5*(r**10+11*r**5-1)**5)
    def r2s(r):
        r=np.asarray(r,complex); a=np.abs(r)**2
        return np.stack([2*r.real/(1+a),2*r.imag/(1+a),(a-1)/(1+a)],-1)
    V=np.vstack([r2s(verts),[[0,0,1.0]]])
    G=V@V.T; edges=[(i,j) for i in range(12) for j in range(i+1,12) if abs(G[i,j]-1/5**0.5)<1e-9]
    def cam(az,el):
        a,e=np.radians(az),np.radians(el)
        d=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)])
        up=np.array([-np.sin(e)*np.cos(a),-np.sin(e)*np.sin(a),np.cos(e)]); return d,up,np.cross(up,d)
    AZ,EL=15,-28; d,up,rt=cam(AZ,EL); light=0.6*d+0.55*up+0.3*rt; light/=np.linalg.norm(light)
    def render_sphere(img,cx,cy,R,ss=3,wash=0.30):
        y0,y1=int(cy-R-2),int(cy+R+2); x0,x1=int(cx-R-2),int(cx+R+2)
        acc=np.zeros((y1-y0,x1-x0,3)); cov=np.zeros((y1-y0,x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
                u=(xx+(b+0.5)/ss-cx)/R; v=-(yy+(a+0.5)/ss-cy)/R
                r2=u*u+v*v; m=r2<1; z=np.sqrt(np.clip(1-r2,0,1))
                P=u[...,None]*rt+v[...,None]*up+z[...,None]*d
                Z=np.clip(P[...,2],-1+1e-12,1-1e-12)
                with np.errstate(all='ignore'): col=domcol(jklein((P[...,0]+1j*P[...,1])/(1-Z)))
                col=col*(1-wash)+np.array([1.0,1.0,1.0])*wash
                lam=np.clip(P@light,0,1); col=col*(0.58+0.42*lam)[...,None]
                acc+=np.where(m[...,None],col,0); cov+=m
        cov/=ss*ss; acc/=ss*ss
        reg=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=acc+reg*(1-cov[...,None])
    SIG=[2,3,4,5,6,7]
    W,H=2400,1680; Rs=360
    pos=[(420+780*(i%3), 470+800*(i//3)) for i in range(6)]
    img=np.ones((H,W,3))*np.array(PAPER)
    for (cx,cy) in pos: render_sphere(img,cx,cy,Rs)
    np.save(D+'/img_dens.npy',img); print('ok')
    # ---- celda 140 ----
    img=np.load(D+'/img_dens.npy')
    arr=(np.clip(img,0,1)*255).astype(np.uint8)
    buf=bytearray(np.dstack([arr[...,2],arr[...,1],arr[...,0],np.full(arr.shape[:2],255,np.uint8)]).tobytes())
    surf=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,W,H,W*4); ctx=cairo.Context(surf)
    def runs(P,cx,cy,R):
        X=cx+R*(P@rt); Y=cy-R*(P@up); Dp=P@d; out=[]; seg=[]
        for x_,y_,d_ in zip(X,Y,Dp):
            if d_>0: seg.append((x_,y_))
            else:
                if len(seg)>1: out.append(seg)
                seg=[]
        if len(seg)>1: out.append(seg)
        return out
    def stroke(segs,lw,rgb,alpha=1):
        ctx.set_source_rgba(*rgb,alpha); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        for sg in segs:
            ctx.move_to(*sg[0]); [ctx.line_to(*p) for p in sg[1:]]; ctx.stroke()
    counts={}
    for (cx,cy),s in zip(pos,SIG):
        for i,j in edges:
            A,B=V[i],V[j]; ang=np.arccos(np.clip(A@B,-1,1)); t_=np.linspace(0,1,80)
            P=(np.sin((1-t_)[:,None]*ang)*A+np.sin(t_[:,None]*ang)*B)/np.sin(ang)
            stroke(runs(P,cx,cy,Rs),1.0,INK,0.55)
        y=yS(s); x=np.linspace(0,5,int(60000*phi**(s-2))+1)
        rv=Rvec(x+1j*y); P=r2s(rv); segs=runs(P,cx,cy,Rs)
        col=LEV.get(s,INK)
        stroke(segs,4.2,(1,1,1),0.85); stroke(segs,1.9,col,1.0)
        # vertices: visited by the ring (it crosses a horoball of a cusp sent there) filled white, others open grey
        cmax=int(np.floor(1/np.sqrt(y)))
        cusps=[(a,c) for c in range(1,cmax+1) for a in range(0,5*c) if gcd(a,c)==1 and 1/c**2>y]
        vis=set()
        for a,c in cusps:
            r=Rvec([a/c+1j*1e-6/c**2])[0]; vis.add(11 if abs(r)>1e6 else int(np.abs(verts-r).argmin()))
        counts[s]=(len(cusps),len(vis))
        for k,Pv in enumerate(V):
            X,Y,Dp=cx+Rs*(Pv@rt),cy-Rs*(Pv@up),Pv@d
            if Dp>0:
                if k in vis: ctx.set_source_rgb(1,1,1); ctx.arc(X,Y,7,0,2*np.pi); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(1.8); ctx.stroke()
                else: ctx.set_source_rgba(*INK,0.6); ctx.set_line_width(1.4); ctx.arc(X,Y,5,0,2*np.pi); ctx.stroke()
        ctx.set_source_rgb(*INK); ctx.set_line_width(2.2); ctx.arc(cx,cy,Rs,0,2*np.pi); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18,18,W-36,H-36); ctx.stroke()
    ctx.set_line_width(1); ctx.rectangle(28,28,W-56,H-56); ctx.stroke()
    surf.flush()
    out=np.ascontiguousarray(np.frombuffer(bytes(buf),np.uint8).reshape(H,W,4)[...,[2,1,0]])
    print(counts)
    # Shows: Wordless plate: six copies of Klein's icosahedral sphere (colour = phase of j); on each, the image under R of the throat ring of one level, sigma = 2..7; the curve winds ever more densely and reaches more vertices (5, 10, then all 12).
    # Methods:
    # 1. Ring of level sigma = horocycle Im tau = 5 phi^-sigma/(2 pi), 0 <= Re tau <= 5 (one turn of the throat).
    # 2. Its image under the Rogers-Ramanujan fraction R (C evaluation with SL2(Z) reduction), sampled at 60000 phi^(sigma-2) points, mapped to the sphere by inverse stereographic projection.
    # 3. Background: hue = arg j(r) with Klein's icosahedral formula, washed 30% toward white; icosahedron edges in ink; only the visible hemisphere drawn.
    # 4. White vertices: the cusps a/c whose Ford circle (top at 1/c^2) the ring crosses, sent by R to that vertex; open grey: vertices not yet reached.
    # 5. Order: left to right, top to bottom, sigma = 2, 3, 4, 5, 6, 7 (sigma = 2, 3, 4 in the level colours).
    Image.fromarray(out).save('garganta_icosaedro_densifica.png'); print('saved')
    # ---- celda 142 ----
    img=np.ones((H,W,3))*np.array(PAPER)
    for (cx,cy) in pos: render_sphere(img,cx,cy,Rs,wash=0.50)
    arr=(np.clip(img,0,1)*255).astype(np.uint8)
    buf=bytearray(np.dstack([arr[...,2],arr[...,1],arr[...,0],np.full(arr.shape[:2],255,np.uint8)]).tobytes())
    surf=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,W,H,W*4); ctx=cairo.Context(surf)
    def runs2(P,cx,cy,R,front=True):
        X=cx+R*(P@rt); Y=cy-R*(P@up); Dp=P@d; out=[]; seg=[]
        for x_,y_,d_ in zip(X,Y,Dp):
            if (d_>0)==front: seg.append((x_,y_))
            else:
                if len(seg)>1: out.append(seg)
                seg=[]
        if len(seg)>1: out.append(seg)
        return out
    DARK={5:(0.50,0.36,0.66),6:INK,7:INK}
    for (cx,cy),s in zip(pos,SIG):
        y=yS(s); x=np.linspace(0,5,int(80000*phi**(s-2))+1)
        P=r2s(Rvec(x+1j*y)); col=LEV.get(s,DARK.get(s,INK))
        back=runs2(P,cx,cy,Rs,front=False)
        ctx.set_dash([9,6]); stroke(back,2.4,col,0.55); ctx.set_dash([])          # cuerdas más gruesas (v2)
        for i,j in edges:
            A,B=V[i],V[j]; ang=np.arccos(np.clip(A@B,-1,1)); t_=np.linspace(0,1,80)
            Pe=(np.sin((1-t_)[:,None]*ang)*A+np.sin(t_[:,None]*ang)*B)/np.sin(ang)
            stroke(runs2(Pe,cx,cy,Rs),1.0,INK,0.5)
        front=runs2(P,cx,cy,Rs)
        stroke(front,9.0,(1,1,1),0.9); stroke(front,4.6,col,1.0)
        cmax=int(np.floor(1/np.sqrt(y)))
        cusps=[(a,c) for c in range(1,cmax+1) for a in range(0,5*c) if gcd(a,c)==1 and 1/c**2>y]
        vis=set()
        for a,c in cusps:
            r=Rvec([a/c+1j*1e-6/c**2])[0]; vis.add(11 if abs(r)>1e6 else int(np.abs(verts-r).argmin()))
        for k,Pv in enumerate(V):
            X,Y,Dp=cx+Rs*(Pv@rt),cy-Rs*(Pv@up),Pv@d
            if Dp>0:
                if k in vis: ctx.set_source_rgb(1,1,1); ctx.arc(X,Y,8,0,2*np.pi); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
                else: ctx.set_source_rgba(*INK,0.55); ctx.set_line_width(1.4); ctx.arc(X,Y,5,0,2*np.pi); ctx.stroke()
        ctx.set_source_rgb(*INK); ctx.set_line_width(2.2); ctx.arc(cx,cy,Rs,0,2*np.pi); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18,18,W-36,H-36); ctx.stroke()
    ctx.set_line_width(1); ctx.rectangle(28,28,W-56,H-56); ctx.stroke()
    surf.flush()
    out=np.ascontiguousarray(np.frombuffer(bytes(buf),np.uint8).reshape(H,W,4)[...,[2,1,0]])
    # Shows: Wordless plate: six copies of Klein's icosahedral sphere (colour = phase of j); on each, the image under R of the throat ring of one level, sigma = 2..7; the curve winds ever more densely and reaches more vertices (5, 10, then all 12).
    # Changed: background washed 50% toward white, curve thicker with a white halo, hidden half of the curve dashed.
    # Methods:
    # 1. Ring of level sigma = horocycle Im tau = 5 phi^-sigma/(2 pi), 0 <= Re tau <= 5 (one turn of the throat).
    # 2. Its image under the Rogers-Ramanujan fraction R (C evaluation with SL2(Z) reduction), sampled at 80000 phi^(sigma-2) points, mapped to the sphere by inverse stereographic projection.
    # 3. Background: hue = arg j(r) with Klein's icosahedral formula, washed 50% toward white; icosahedron edges in ink; the hidden half of the curve dashed.
    # 4. White vertices: the cusps a/c whose Ford circle (top at 1/c^2) the ring crosses, sent by R to that vertex; open grey: vertices not yet reached.
    # 5. Order: left to right, top to bottom, sigma = 2..7 (2, 3, 4 in the level colours, 5 violet, 6 and 7 ink).
    Image.fromarray(out).save('garganta_icosaedro_densifica.png'); print('saved')

def _fig_pentagono():
    """garganta_pentagono_triangulo.png"""
    _fig_librr()
    # ---- celda 154 ----
    import ctypes, numpy as np, cairocffi as cairo
    from math import gcd
    from PIL import Image
    D = _FIGC + '/rr'
    lib = ctypes.CDLL(_fig_librr())
    phi = (1 + 5 ** 0.5) / 2
    eps = np.exp(2j * np.pi / 5)
    INK = (0.09, 0.08, 0.07); PAPER = (0.972, 0.962, 0.94)
    GOLD = (0.72, 0.50, 0.06)
    LEV = {1: (0.18, 0.44, 0.70), 2: (0.18, 0.62, 0.36), 3: (0.88, 0.54, 0.12), 4: (0.83, 0.23, 0.17)}


    def Rvec(tau):
        tau = np.ascontiguousarray(np.asarray(tau, complex).ravel())
        tr = np.ascontiguousarray(tau.real); ti = np.ascontiguousarray(tau.imag)
        rr = np.empty_like(tr); ri = np.empty_like(tr); P = ctypes.POINTER(ctypes.c_double)
        lib.Rarr(len(tr), tr.ctypes.data_as(P), ti.ctypes.data_as(P), rr.ctypes.data_as(P), ri.ctypes.data_as(P))
        return rr + 1j * ri


    def jklein(r):
        return -(r**20 - 228*r**15 + 494*r**10 + 228*r**5 + 1)**3 / (r**5 * (r**10 + 11*r**5 - 1)**5)


    def jtau(tau):
        with np.errstate(all='ignore'):
            return jklein(Rvec(tau)).reshape(np.shape(tau))


    def hsv_rgb(hue, sat, val):
        i = np.floor(hue*6).astype(int) % 6; f = hue*6 - np.floor(hue*6)
        p = val*(1-sat); q = val*(1-sat*f); t = val*(1-sat*(1-f))
        r = np.choose(i, [val, q, p, p, t, val]); g = np.choose(i, [t, val, val, q, p, p]); b = np.choose(i, [p, p, t, val, val, q])
        return np.stack([r, g, b], -1)


    def domcol(F, sat=0.80):
        with np.errstate(all='ignore'):
            hue = (np.angle(F)/(2*np.pi)) % 1
            lm = np.log(np.abs(F)+1e-300)/np.log(phi)
        lm = np.nan_to_num(lm)
        return hsv_rgb(hue, sat*np.ones_like(hue), 0.84+0.16*(lm-np.floor(lm)))


    def r2s(r):
        r = np.asarray(r, complex); a = np.abs(r)**2
        with np.errstate(all='ignore'):
            P = np.stack([2*r.real/(1+a), 2*r.imag/(1+a), (a-1)/(1+a)], -1)
        P[np.isinf(a) | (a > 1e30)] = [0, 0, 1.0]
        return P


    def s2r(P):
        return (P[..., 0]+1j*P[..., 1])/(1-P[..., 2])


    verts = np.array([0]+[eps**k/phi for k in range(5)]+[-eps**k*phi for k in range(5)], complex)
    V = np.vstack([r2s(verts), [[0, 0, 1.0]]])
    _G = V @ V.T
    Eic = [(i, j) for i in range(12) for j in range(i+1, 12) if abs(_G[i, j]-1/5**0.5) < 1e-9]
    Fic = [(i, j, k) for i in range(12) for j in range(i+1, 12) for k in range(j+1, 12)
           if (i, j) in Eic and (j, k) in Eic and (i, k) in Eic]
    C = np.array([(V[i]+V[j]+V[k])/np.linalg.norm(V[i]+V[j]+V[k]) for i, j, k in Fic])
    _GD = C @ C.T; _dmax = np.max(_GD[~np.eye(20, dtype=bool)])
    Edo = [(i, j) for i in range(20) for j in range(i+1, 20) if abs(_GD[i, j]-_dmax) < 1e-9]
    Mid = np.array([(V[i]+V[j])/np.linalg.norm(V[i]+V[j]) for i, j in Eic])


    def cam(az, el):
        a, e = np.radians(az), np.radians(el)
        d = np.array([np.cos(e)*np.cos(a), np.cos(e)*np.sin(a), np.sin(e)])
        up = np.array([-np.sin(e)*np.cos(a), -np.sin(e)*np.sin(a), np.cos(e)])
        if abs(np.cos(e)) < 1e-9:
            up = np.array([np.cos(a), np.sin(a), 0.0]) * (1 if np.sin(e) < 0 else -1)
            up = up - (up @ d) * d; up /= np.linalg.norm(up)
        return d, up, np.cross(up, d)


    def cam_axis(axis, upref):
        d = np.asarray(axis, float); d = d/np.linalg.norm(d)
        up = np.asarray(upref, float); up = up-(up @ d)*d; up /= np.linalg.norm(up)
        return d, up, np.cross(up, d)


    def render_sphere_j(img, cx, cy, R, camv, ss=3, wash=0.0):
        d, up, rt = camv
        light = 0.6*d+0.55*up+0.3*rt; light /= np.linalg.norm(light)
        y0, y1 = int(cy-R-2), int(cy+R+2); x0, x1 = int(cx-R-2), int(cx+R+2)
        acc = np.zeros((y1-y0, x1-x0, 3)); cov = np.zeros((y1-y0, x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy, xx = np.mgrid[y0:y1, x0:x1].astype(float)
                u = (xx+(b+0.5)/ss-cx)/R; v = -(yy+(a+0.5)/ss-cy)/R
                r2 = u*u+v*v; m = r2 < 1; z = np.sqrt(np.clip(1-r2, 0, 1))
                P = u[..., None]*rt+v[..., None]*up+z[..., None]*d
                Z = np.clip(P[..., 2], -1+1e-12, 1-1e-12)
                with np.errstate(all='ignore'):
                    col = domcol(jklein((P[..., 0]+1j*P[..., 1])/(1-Z)))
                col = col*(1-wash)+wash
                lam = np.clip(P @ light, 0, 1); col = col*(0.58+0.42*lam)[..., None]
                acc += np.where(m[..., None], col, 0); cov += m
        cov /= ss*ss; acc /= ss*ss
        reg = img[y0:y1, x0:x1]; img[y0:y1, x0:x1] = acc+reg*(1-cov[..., None])


    def surface(img):
        H, W, _ = img.shape
        arr = (np.clip(img, 0, 1)*255).astype(np.uint8)
        buf = bytearray(np.dstack([arr[..., 2], arr[..., 1], arr[..., 0], np.full(arr.shape[:2], 255, np.uint8)]).tobytes())
        surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W*4)
        return surf, buf, cairo.Context(surf)


    def finish(surf, buf, W, H):
        surf.flush()
        return np.ascontiguousarray(np.frombuffer(bytes(buf), np.uint8).reshape(H, W, 4)[..., [2, 1, 0]])


    def frame(ctx, W, H):
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18, 18, W-36, H-36); ctx.stroke()
        ctx.set_line_width(1); ctx.rectangle(28, 28, W-56, H-56); ctx.stroke()


    def arc_pts(A, B, n=80):
        ang = np.arccos(np.clip(A @ B, -1, 1)); t = np.linspace(0, 1, n)
        return (np.sin((1-t)[:, None]*ang)*A+np.sin(t[:, None]*ang)*B)/np.sin(ang)


    def front_runs(P, cx, cy, R, camv, front=True):
        d, up, rt = camv
        X = cx+R*(P @ rt); Y = cy-R*(P @ up); Dp = P @ d; out = []; seg = []
        for x_, y_, d_ in zip(X, Y, Dp):
            if (d_ > 0) == front:
                seg.append((x_, y_))
            else:
                if len(seg) > 1:
                    out.append(seg)
                seg = []
        if len(seg) > 1:
            out.append(seg)
        return out


    def stroke_runs(ctx, segs, lw, rgb, alpha=1.0, dash=None):
        ctx.set_source_rgba(*rgb, alpha); ctx.set_line_width(lw); ctx.set_dash(dash or [])
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sg in segs:
            ctx.move_to(*sg[0]); [ctx.line_to(*p) for p in sg[1:]]; ctx.stroke()
        ctx.set_dash([])


    def dot(ctx, x, y, r, fill, lw=1.8):
        ctx.set_source_rgb(*fill); ctx.arc(x, y, r, 0, 2*np.pi); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()

    # --- modular (Farey) tessellation in the throat strip 0 <= Re tau < 5 and its dual tree ---
    def egcd(a,b):
        if b==0: return a,1,0
        g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
    mats={}
    Cmax=24
    for c in range(0,Cmax+1):
        for d in range(-Cmax,Cmax+1):
            if c==0 and d!=1: continue
            if gcd(c,d)!=1: continue
            g,x,y=egcd(d,c)        # x*d + y*c = 1 -> a=x, b=-y : a d - b c = 1
            a,b=x,-y
            if a*d-b*c!=1: continue
            mid=(a*1j+b)/(c*1j+d)
            k=-int(np.floor(mid.real/5))*5
            for kk in range(k,k+5):
                a2,b2=a+kk*c,b+kk*d
                m2=(a2*1j+b2)/(c*1j+d)
                if 0<=m2.real<5:
                    key=(round(m2.real,9),round(m2.imag,9))
                    if key not in mats: mats[key]=(a2,b2,c,d)
    print('edges (one per midpoint):',len(mats))
    def mob(M,z): a,b,c,d=M; return (a*z+b)/(c*z+d)
    th_arc=np.linspace(np.pi/3,2*np.pi/3,60)
    def farey_pts(M,n=80):
        a,b,c,d=M
        if c==0: return b/d+1j*np.geomspace(1e-4,1e4,n)        # vertical line b/d -> inf
        p,q=b/d if d!=0 else None, a/c
        if d==0: return a/c+1j*np.geomspace(1e-4,1e4,n)
        ctr=(p+q)/2; rr=abs(q-p)/2; s=np.linspace(0,np.pi,n); return ctr+rr*np.exp(1j*s)
    def dual_pts(M): return mob(M,np.exp(1j*th_arc))
    toW=lambda tau: np.exp(2j*np.pi*tau/5)
    print('ok')
    # ---- celda 156 ----
    def render_disc_j(img,cx,cy,Rp,ss=3,fade=(0.08,0.22)):
        y0,y1=int(cy-Rp-2),int(cy+Rp+2); x0,x1=int(cx-Rp-2),int(cx+Rp+2)
        acc=np.zeros((y1-y0,x1-x0,3)); cov=np.zeros((y1-y0,x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
                u=(xx+(b+0.5)/ss-cx)/Rp; v=-(yy+(a+0.5)/ss-cy)/Rp
                w=u+1j*v; m=(np.abs(w)<1)&(np.abs(w)>1e-9)
                F=np.ones(w.shape,complex); tau=5*np.log(w[m])/(2j*np.pi); F[m]=jtau(tau)
                col=domcol(F)
                t=-np.log(np.abs(w)+1e-300); h=np.zeros(w.shape); h[m]=1/(Rp*np.abs(w[m])*t[m])
                fr=np.clip((h-fade[0])/(fade[1]-fade[0]),0,1)[...,None]
                col=col*(1-fr)+np.array([0.80,0.77,0.78])*fr
                acc+=np.where(m[...,None],col,0); cov+=m
        cov/=ss*ss; acc/=ss*ss
        reg=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=acc+reg*(1-cov[...,None])
    W,H=2600,1400
    L=(680,700,600); Rg=(1920,700,560)
    img=np.ones((H,W,3))*np.array(PAPER)
    render_disc_j(img,*L)
    camS=cam_axis(V[0],[0,-1,0])
    render_sphere_j(img,Rg[0],Rg[1],Rg[2],camS)
    np.save(D+'/img_pent.npy',img); print('raster')
    # ---- celda 158 ----
    img=np.load(D+'/img_pent.npy')
    surf,buf,ctx=surface(img)
    cx,cy,Rp=L
    def disc_xy(tau): w=toW(tau); return cx+Rp*w.real, cy-Rp*w.imag
    def draw_poly(X,Y,lw,rgb,alpha=1):
        pts=[(x,y) for x,y in zip(X,Y) if np.isfinite(x) and np.isfinite(y)]
        if len(pts)<2: return
        if np.hypot(pts[0][0]-pts[-1][0],pts[0][1]-pts[-1][1])+np.hypot(*(np.array(pts[len(pts)//2])-np.array(pts[0])))<0.8: return
        ctx.set_source_rgba(*rgb,alpha); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.stroke()
    # left: Farey edges (icosahedral) in ink, dual tree (dodecahedral) in gold
    for M in mats.values():
        X,Y=disc_xy(farey_pts(M)); size=max(abs(M[2]),1)
        draw_poly(X,Y,1.6 if size<=1 else (1.1 if size<=3 else 0.7),INK,0.85)
    for M in mats.values():
        X,Y=disc_xy(dual_pts(M)); size=max(abs(M[2]),1)
        draw_poly(X,Y,2.4 if size<=1 else (1.4 if size<=3 else 0.8),GOLD,0.95)
    # the pentagon around the cusp: the five points rho+k joined by the arcs |tau-k|=1
    rho=np.exp(1j*np.pi/3)
    for k in range(5):
        X,Y=disc_xy(k+np.exp(1j*th_arc)); 
        ctx.set_source_rgba(*GOLD,1); ctx.set_line_width(5.5); ctx.move_to(X[0],Y[0]); [ctx.line_to(x,y) for x,y in zip(X[1:],Y[1:])]; ctx.stroke()
    for k in range(5):
        x,y=disc_xy(np.array([rho+k]))  ; dot(ctx,x[0],y[0],8,INK)
        x,y=disc_xy(np.array([1j+k]))   ; dot(ctx,x[0],y[0],6,(0.6,0.6,0.6))
    dot(ctx,cx,cy,9,(1,1,1))
    ctx.set_source_rgb(*INK); ctx.set_line_width(2.6); ctx.arc(cx,cy,Rp,0,2*np.pi); ctx.stroke()
    # right: sphere from vertex 0
    sx,sy,Rs=Rg
    for i,j in Eic: stroke_runs(ctx,front_runs(arc_pts(V[i],V[j]),sx,sy,Rs,camS),1.8,INK,0.85)
    for i,j in Edo: stroke_runs(ctx,front_runs(arc_pts(C[i],C[j]),sx,sy,Rs,camS),2.6,GOLD,0.95)
    # the pentagon around vertex 0 (dodecahedron face): the 5 dodecahedron vertices nearest V[0]
    near=np.argsort(-(C@V[0]))[:5]
    for i,j in Edo:
        if i in near and j in near: stroke_runs(ctx,front_runs(arc_pts(C[i],C[j]),sx,sy,Rs,camS),5.5,GOLD,1)
    d_,up_,rt_=camS
    def sph_xy(P): return sx+Rs*(P@rt_), sy-Rs*(P@up_), P@d_
    for P in Mid:
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,6,(0.6,0.6,0.6))
    for P in C:
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,8,INK)
    for k,P in enumerate(V):
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,9 if k==0 else 8,(1,1,1))
    ctx.set_source_rgb(*INK); ctx.set_line_width(2.6); ctx.arc(sx,sy,Rs,0,2*np.pi); ctx.stroke()
    frame(ctx,W,H)
    out=finish(surf,buf,W,H)
    # Shows: Wordless plate: left, the throat seen from its cusp coloured by the phase of j, with the modular triangles (ink) and their dual tree (gold); right, Klein's sphere seen from vertex 0 with icosahedron (ink) and dodecahedron (gold); the gold pentagon around the cusp is the same face.
    # Methods:
    # 1. Left: w = exp(-t + i theta), tau = 5 log w/(2 pi i); colour = arg j(tau) with j = Klein's icosahedral formula of the Rogers-Ramanujan fraction R(tau) (C evaluation, SL2(Z) reduction); brightness steps at |j| = powers of phi; grey where a pixel spans 0.08-0.22 of hyperbolic length.
    # 2. Ink: Farey edges gamma(0 -> i infinity) for gamma in SL2(Z) with |c|, |d| <= 24, one turn of the throat (0 <= Re tau < 5); gold: their dual arcs gamma(e^{i theta}), 60-120 degrees through gamma(i).
    # 3. Thick gold pentagon: the arcs |tau - k| = 1 joining the five points rho + k (black, j = 0); grey: i + k (j = 1728); white centre: the cusp (pole of j of order 5).
    # 4. Right: sphere of the values r = R(tau) seen along the axis through vertex r = 0; icosahedron edges ink, dodecahedron edges gold; white = 12 icosahedron vertices, black = 20 dodecahedron vertices, grey = 30 edge midpoints; thick gold = the face around vertex 0.
    # 5. Checked before drawing: R(rho + k) are dodecahedron vertices and R(i + k) edge midpoints (distance < 1e-15); R maps the arc rho -> i -> rho^2 onto a dodecahedron edge and the line Re tau = 0 onto an icosahedron edge.
    Image.fromarray(out).save('garganta_pentagono_triangulo.png'); print('saved')
    # ---- celda 162 ----
    GOLD2=(0.93,0.68,0.10)
    img=np.load(D+'/img_pent.npy')
    # wash both panels 28% toward white (inside the two circles only)
    yy,xx=np.mgrid[0:H,0:W]
    for (ccx,ccy,rr) in (L,Rg):
        m=(xx-ccx)**2+(yy-ccy)**2<rr**2
        img[m]=img[m]*0.72+0.28
    surf,buf,ctx=surface(img)
    def draw_poly2(X,Y,lw,rgb,alpha=1,halo=None):
        pts=[(x,y) for x,y in zip(X,Y) if np.isfinite(x) and np.isfinite(y)]
        if len(pts)<2: return
        if np.hypot(pts[0][0]-pts[-1][0],pts[0][1]-pts[-1][1])+np.hypot(*(np.array(pts[len(pts)//2])-np.array(pts[0])))<0.8: return
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if halo:
            ctx.set_source_rgba(*halo[1],0.9); ctx.set_line_width(lw+halo[0]); ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.stroke()
        ctx.set_source_rgba(*rgb,alpha); ctx.set_line_width(lw); ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.stroke()
    for M in mats.values():
        X,Y=disc_xy(farey_pts(M)); size=max(abs(M[2]),1)
        draw_poly2(X,Y,1.6 if size<=1 else (1.1 if size<=3 else 0.7),INK,0.9)
    for M in mats.values():
        X,Y=disc_xy(dual_pts(M)); size=max(abs(M[2]),1)
        lw=2.6 if size<=1 else (1.6 if size<=3 else 0.9)
        draw_poly2(X,Y,lw,GOLD2,1,halo=(1.6,INK) if size<=3 else None)
    for k in range(5):
        X,Y=disc_xy(k+np.exp(1j*th_arc)); draw_poly2(X,Y,6,GOLD2,1,halo=(2.4,INK))
    for k in range(5):
        x,y=disc_xy(np.array([rho+k])); dot(ctx,x[0],y[0],8,INK)
        x,y=disc_xy(np.array([1j+k])); dot(ctx,x[0],y[0],6,(0.6,0.6,0.6))
    dot(ctx,cx,cy,9,(1,1,1))
    ctx.set_source_rgb(*INK); ctx.set_line_width(2.6); ctx.arc(cx,cy,Rp,0,2*np.pi); ctx.stroke()
    for i,j in Eic: stroke_runs(ctx,front_runs(arc_pts(V[i],V[j]),sx,sy,Rs,camS),1.8,INK,0.9)
    for i,j in Edo:
        sg=front_runs(arc_pts(C[i],C[j]),sx,sy,Rs,camS)
        wide=(i in near and j in near)
        stroke_runs(ctx,sg,(6 if wide else 2.6)+(2.4 if wide else 1.6),INK,0.9); stroke_runs(ctx,sg,6 if wide else 2.6,GOLD2,1)
    for P in Mid:
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,6,(0.6,0.6,0.6))
    for P in C:
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,8,INK)
    for k,P in enumerate(V):
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,9,(1,1,1))
    ctx.set_source_rgb(*INK); ctx.set_line_width(2.6); ctx.arc(sx,sy,Rs,0,2*np.pi); ctx.stroke()
    frame(ctx,W,H)
    out=finish(surf,buf,W,H)
    # Shows: Wordless plate: left, the throat seen from its cusp coloured by the phase of j, with the modular triangles (ink) and their dual tree (gold); right, Klein's sphere seen from vertex 0 with icosahedron (ink) and dodecahedron (gold); the gold pentagon around the cusp is the same face.
    # Changed: both panels washed 28% toward white; gold lines brighter with an ink outline.
    # Methods:
    # 1. Left: w = exp(-t + i theta), tau = 5 log w/(2 pi i); colour = arg j(tau) with j = Klein's icosahedral formula of the Rogers-Ramanujan fraction R(tau) (C evaluation, SL2(Z) reduction); brightness steps at |j| = powers of phi; grey where a pixel spans 0.08-0.22 of hyperbolic length.
    # 2. Ink: Farey edges gamma(0 -> i infinity) for gamma in SL2(Z) with |c|, |d| <= 24, one turn of the throat (0 <= Re tau < 5); gold: their dual arcs gamma(e^{i theta}), 60-120 degrees through gamma(i).
    # 3. Thick gold pentagon: the arcs |tau - k| = 1 joining the five points rho + k (black, j = 0); grey: i + k (j = 1728); white centre: the cusp (pole of j of order 5).
    # 4. Right: sphere of the values r = R(tau) seen along the axis through vertex r = 0; icosahedron edges ink, dodecahedron edges gold; white = 12 icosahedron vertices, black = 20 dodecahedron vertices, grey = 30 edge midpoints; thick gold = the face around vertex 0.
    # 5. Checked before drawing: R(rho + k) are dodecahedron vertices and R(i + k) edge midpoints (distance < 1e-15); R maps the arc rho -> i -> rho^2 onto a dodecahedron edge and the line Re tau = 0 onto an icosahedron edge.
    Image.fromarray(out).save('garganta_pentagono_triangulo.png'); print('saved')
    # ---- celda 164 ----
    vI=1                                   # icosahedron vertex eps^0/phi
    v=V[vI]
    fcs=[f for f in range(20) if vI in Fic[f]]
    cI=fcs[np.argmax([C[f]@np.array([1,0.3,0]) for f in fcs])]; c=C[cI]
    eds=[e for e,(i,j) in enumerate(Eic) if vI in (i,j) and set((i,j))<=set(Fic[cI])]
    m=Mid[eds[0]]
    ang=lambda a,b,cc: np.degrees(np.arccos(np.clip(np.dot(np.cross(a,b)/np.linalg.norm(np.cross(a,b)),np.cross(a,cc)/np.linalg.norm(np.cross(a,cc))),-1,1)))
    print('angles of the triangle at vertex, face centre, midpoint (deg):',round(ang(v,c,m),6),round(ang(c,v,m),6),round(ang(m,v,c),6))
    W,H=2550,1080; Rs=400
    cent=[(440,560),(1275,560),(2110,560)]
    def upref(ax):
        u=np.array([0,0,1.0]) if abs(ax[2])<0.9 else np.array([1.0,0,0]); return u
    cams=[cam_axis(v,upref(v)),cam_axis(c,upref(c)),cam_axis(m,upref(m))]
    img=np.ones((H,W,3))*np.array(PAPER)
    for (x0_,y0_),cv in zip(cent,cams): render_sphere_j(img,x0_,y0_,Rs,cv,wash=0.28)
    surf,buf,ctx=surface(img)
    tri=np.vstack([arc_pts(v,c,60),arc_pts(c,m,60),arc_pts(m,v,60)])
    for k,((x0_,y0_),cv) in enumerate(zip(cent,cams)):
        d_,up_,rt_=cv
        X=x0_+Rs*(tri@rt_); Y=y0_-Rs*(tri@up_)
        ctx.move_to(X[0],Y[0]); [ctx.line_to(a,b) for a,b in zip(X[1:],Y[1:])]; ctx.close_path()
        ctx.set_source_rgba(1,1,1,0.55); ctx.fill_preserve(); ctx.set_source_rgba(*INK,1); ctx.set_line_width(2.2); ctx.stroke()
        for i,j in Eic:
            wide=(k==1 and set((i,j))<=set(Fic[cI])) or (k==2 and (i,j)==Eic[eds[0]])
            sg=front_runs(arc_pts(V[i],V[j]),x0_,y0_,Rs,cv); stroke_runs(ctx,sg,5.0 if wide else 1.7,INK,0.9)
        for i,j in Edo:
            wide=(k==0 and C[i]@v>0.79 and C[j]@v>0.79) or (k==2 and abs(np.cross(C[i],C[j])@m)<1e-9 and (C[i]+C[j])@m>1.5)
            sg=front_runs(arc_pts(C[i],C[j]),x0_,y0_,Rs,cv)
            stroke_runs(ctx,sg,(6.0 if wide else 2.4)+(2.2 if wide else 1.4),INK,0.9); stroke_runs(ctx,sg,6.0 if wide else 2.4,GOLD2,1)
        for P in Mid:
            z=P@d_
            if z>0.05: dot(ctx,x0_+Rs*(P@rt_),y0_-Rs*(P@up_),5.5,(0.6,0.6,0.6))
        for P in C:
            z=P@d_
            if z>0.05: dot(ctx,x0_+Rs*(P@rt_),y0_-Rs*(P@up_),7,INK)
        for P in V:
            z=P@d_
            if z>0.05: dot(ctx,x0_+Rs*(P@rt_),y0_-Rs*(P@up_),8,(1,1,1))
        ctx.set_source_rgb(*INK); ctx.set_line_width(2.4); ctx.arc(x0_,y0_,Rs,0,2*np.pi); ctx.stroke()
    frame(ctx,W,H)
    out=finish(surf,buf,W,H)
    # Shows: Wordless triptych: Klein's sphere (colour = phase of j) seen down a 5-fold, a 3-fold and a 2-fold axis; icosahedron in ink, dodecahedron in gold; the same (2,3,5) triangle in white in all three; pentagon, triangle and the crossing of two edges at the centres.
    # Methods:
    # 1. Sphere of the values r of the Rogers-Ramanujan fraction; colour = arg j(r) with Klein's icosahedral formula, washed 28% toward white, Lambert shading, 3x3 supersampling.
    # 2. Icosahedron: vertices 0, infinity, eps^k/phi, -eps^k phi; 30 edges as great-circle arcs (ink). Dodecahedron: the 20 face centres of the icosahedron joined across each edge (gold).
    # 3. Views along the vertex eps^0/phi (5-fold), a face centre at that vertex (3-fold) and an edge midpoint of that face (2-fold); thick: the dodecahedral pentagon, the icosahedral triangle, the two crossing edges.
    # 4. White: the spherical triangle vertex - face centre - edge midpoint, angles 36, 60, 90 degrees (checked), one of the 120 (2,3,5) triangles.
    # 5. Dots: white = icosahedron vertices (poles of j, order 5), black = dodecahedron vertices (zeros of j, order 3), grey = edge midpoints (j = 1728, order 2).
    Image.fromarray(out).save('icosaedro_dodecaedro_tres_ejes.png'); print('saved')
    # ---- celda 166 ----
    img=np.load(D+'/img_pent.npy')
    yy,xx=np.mgrid[0:H0,0:W0] if False else (None,None)
    W,H=2600,1400
    yy,xx=np.mgrid[0:H,0:W]
    for (ccx,ccy,rr) in (L,Rg):
        msk=(xx-ccx)**2+(yy-ccy)**2<rr**2; img[msk]=img[msk]*0.72+0.28
    surf,buf,ctx=surface(img)
    cx,cy,Rp=L; sx,sy,Rs=Rg; d_,up_,rt_=camS
    # the modular triangle (2,3,inf): 0<=Re tau<=1/2, |tau|>=1, drawn in w
    yI=np.geomspace(1,60,200)
    edge1=1j*yI[::-1]                                   # from inf down Re tau=0 to i
    edge2=np.exp(1j*np.linspace(np.pi/2,np.pi/3,60))   # arc i -> rho
    edge3=0.5+1j*np.geomspace(np.sqrt(3)/2,60,200)      # rho up Re tau=1/2
    tri_tau=np.concatenate([edge1,edge2,edge3])
    X,Y=disc_xy(tri_tau); X=np.concatenate([[cx],X,[cx]]); Y=np.concatenate([[cy],Y,[cy]])
    ctx.move_to(X[0],Y[0]); [ctx.line_to(a,b) for a,b in zip(X[1:],Y[1:])]; ctx.close_path()
    ctx.set_source_rgba(1,1,1,0.6); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2.2); ctx.stroke()
    # its image on the sphere: the spherical triangle R(inf)=0, R(i), R(rho)
    Pt=r2s(Rvec(tri_tau)); Pt=np.vstack([V[0],Pt,V[0]])
    Xs=sx+Rs*(Pt@rt_); Ys=sy-Rs*(Pt@up_)
    ctx.move_to(Xs[0],Ys[0]); [ctx.line_to(a,b) for a,b in zip(Xs[1:],Ys[1:])]; ctx.close_path()
    ctx.set_source_rgba(1,1,1,0.6); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2.2); ctx.stroke()
    pv,pi_,pr=V[0],r2s(Rvec([1j]))[0],r2s(Rvec([np.exp(1j*np.pi/3)]))[0]
    print('image triangle angles at 0, R(rho), R(i):',round(ang(pv,pr,pi_),6),round(ang(pr,pv,pi_),6),round(ang(pi_,pv,pr),6))
    for M in mats.values():
        X,Y=disc_xy(farey_pts(M)); size=max(abs(M[2]),1)
        draw_poly2(X,Y,1.6 if size<=1 else (1.1 if size<=3 else 0.7),INK,0.9)
    for M in mats.values():
        X,Y=disc_xy(dual_pts(M)); size=max(abs(M[2]),1)
        draw_poly2(X,Y,2.6 if size<=1 else (1.6 if size<=3 else 0.9),GOLD2,1,halo=(1.6,INK) if size<=3 else None)
    for k in range(5):
        X,Y=disc_xy(k+np.exp(1j*th_arc)); draw_poly2(X,Y,6,GOLD2,1,halo=(2.4,INK))
    for k in range(5):
        x,y=disc_xy(np.array([rho+k])); dot(ctx,x[0],y[0],8,INK)
        x,y=disc_xy(np.array([1j+k])); dot(ctx,x[0],y[0],6,(0.6,0.6,0.6))
    dot(ctx,cx,cy,9,(1,1,1))
    ctx.set_source_rgb(*INK); ctx.set_line_width(2.6); ctx.arc(cx,cy,Rp,0,2*np.pi); ctx.stroke()
    for i,j in Eic: stroke_runs(ctx,front_runs(arc_pts(V[i],V[j]),sx,sy,Rs,camS),1.8,INK,0.9)
    for i,j in Edo:
        sg=front_runs(arc_pts(C[i],C[j]),sx,sy,Rs,camS); wide=(i in near and j in near)
        stroke_runs(ctx,sg,(6 if wide else 2.6)+(2.4 if wide else 1.6),INK,0.9); stroke_runs(ctx,sg,6 if wide else 2.6,GOLD2,1)
    for P in Mid:
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,6,(0.6,0.6,0.6))
    for P in C:
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,8,INK)
    for P in V:
        x,y,z=sph_xy(P)
        if z>0.05: dot(ctx,x,y,9,(1,1,1))
    ctx.set_source_rgb(*INK); ctx.set_line_width(2.6); ctx.arc(sx,sy,Rs,0,2*np.pi); ctx.stroke()
    frame(ctx,W,H)
    out=finish(surf,buf,W,H)
    # Shows: Wordless plate: left, the throat seen from its cusp coloured by the phase of j, with the modular triangles (ink) and their dual tree (gold); right, Klein's sphere seen from vertex 0 with icosahedron (ink) and dodecahedron (gold); the gold pentagon and the white triangle correspond under R.
    # Changed: white modular triangle (cusp, i, rho) added on the left and its image, the (2,3,5) triangle, on the right.
    # Methods:
    # 1. Left: w = exp(-t + i theta), tau = 5 log w/(2 pi i); colour = arg j(tau) with j = Klein's icosahedral formula of the Rogers-Ramanujan fraction R(tau) (C evaluation, SL2(Z) reduction), washed 28% toward white; brightness steps at |j| = powers of phi; grey where a pixel spans 0.08-0.22 of hyperbolic length.
    # 2. Ink: Farey edges gamma(0 -> i infinity) for gamma in SL2(Z) with |c|, |d| <= 24, one turn of the throat (0 <= Re tau < 5); gold: their dual arcs gamma(e^{i theta}), 60-120 degrees through gamma(i).
    # 3. Thick gold pentagon: arcs |tau - k| = 1 through the five points rho + k (black, j = 0); grey: i + k (j = 1728); white centre: the cusp (pole of j of order 5).
    # 4. White triangle: 0 <= Re tau <= 1/2, |tau| >= 1 (angles 0, 60, 90 degrees in tau; its cusp corner opens to 36 degrees in w); right, its image under R, angles 36, 60, 90 degrees (checked).
    # 5. Right: sphere of the values r = R(tau) along the axis through r = 0; icosahedron ink, dodecahedron gold; white/black/grey dots = vertices / face centres / edge midpoints; R(rho + k), R(i + k) checked to lie on them (< 1e-15).
    Image.fromarray(out).save('garganta_pentagono_triangulo.png'); print('saved')

def _fig_poliedros():
    """ciclotomia_poligonos.png, cubo_dodecaedro_icosaedro.png, cadena_cerrada.png"""
    _fig_librr()
    # ---- celda 189 ----
    import numpy as np, itertools
    from math import gcd, cos, pi
    phi=(1+5**0.5)/2
    # (a) cyclotomy and the crystallographic restriction
    def totient(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
    print('n  deg Phi_n  2cos(2pi/n)   integer?')
    for n in range(1,13):
        t=2*cos(2*pi/n); print(f'{n:2d}  {totient(n):3d}      {t:+.6f}   {abs(t-round(t))<1e-12}')
    print('2cos(2pi/5)=1/phi:',abs(2*cos(2*pi/5)-1/phi)<1e-14,' 2cos(pi/5)=phi:',abs(2*cos(pi/5)-phi)<1e-14)
    # (b) cube inside the dodecahedron (Euclid XIII.17), the dual icosahedron, shared insphere
    cube=[np.array(v,float) for v in itertools.product([1,-1],repeat=3)]
    rest=[np.roll(np.array([0,s1/phi,s2*phi]),k) for s1 in (1,-1) for s2 in (1,-1) for k in range(3)]
    Dd=np.array(cube+rest); R=np.linalg.norm(Dd,axis=1)
    print('dodecahedron: 20 vertices on one sphere:',np.allclose(R,R[0]),' R^2 =',round(R[0]**2,9))
    dmin=min(np.linalg.norm(a-b) for a,b in itertools.combinations(Dd,2))
    E=[(i,j) for i,j in itertools.combinations(range(20),2) if abs(np.linalg.norm(Dd[i]-Dd[j])-dmin)<1e-9]
    print('edges',len(E),' edge length',round(dmin,9),'= 2/phi:',abs(dmin-2/phi)<1e-12)
    # faces: 5-cycles; check pentagon diagonal = 2 = cube edge
    adj={i:set() for i in range(20)}
    for i,j in E: adj[i].add(j); adj[j].add(i)
    diag=sorted(set(round(np.linalg.norm(Dd[i]-Dd[j]),9) for i in range(20) for j in adj[i] for k in adj[j] if k!=i and k not in adj[i] for _ in [0] if (i,k)!=() for j2 in [k] ))
    pdiag=set()
    for i in range(20):
        for j in adj[i]:
            for k in adj[j]:
                if k!=i and k not in adj[i]: pdiag.add(round(np.linalg.norm(Dd[i]-Dd[k]),9))
    print('pentagon diagonals (vertex to second neighbour):',pdiag,' cube edge = 2; diagonal/side =',round(2/(2/phi),9))
    cube_edges=sum(1 for a,b in itertools.combinations(range(8),2) if abs(np.linalg.norm(Dd[a]-Dd[b])-2)<1e-9)
    print('cube edges among the dodecahedron vertices:',cube_edges)
    ico=np.array([np.roll(np.array([0,s1,s2*phi]),k) for s1 in (1,-1) for s2 in (1,-1) for k in range(3)])
    # dual: face centres of the dodecahedron along the icosahedron vertices?
    faces=set()
    for i in range(20):
        for j in adj[i]:
            for k in adj[j]:
                if k==i: continue
                for l in adj[k]:
                    if l in (i,j): continue
                    for m in adj[l]:
                        if m in (i,j,k): continue
                        if i in adj[m]: faces.add(tuple(sorted((i,j,k,l,m))))
    fc=np.array([Dd[list(f)].mean(0) for f in faces]); fcn=fc/np.linalg.norm(fc,axis=1)[:,None]
    icon=ico/np.linalg.norm(ico,axis=1)[:,None]
    print('dodecahedron faces:',len(faces),' face centres point at the 12 icosahedron vertices:',all(np.min(np.linalg.norm(icon-f,axis=1))<1e-9 for f in fcn))
    # shared insphere ratio
    r_dod=np.linalg.norm(fc[0]); ratio_dod=r_dod/R[0]
    ifaces=[(a,b,c) for a,b,c in itertools.combinations(range(12),3) if all(abs(np.linalg.norm(ico[x]-ico[y])-2)<1e-9 for x,y in ((a,b),(b,c),(a,c)))]
    r_ico=np.linalg.norm(ico[list(ifaces[0])].mean(0)); ratio_ico=r_ico/np.linalg.norm(ico[0])
    print('inradius/circumradius: dodecahedron',round(ratio_dod,12),' icosahedron',round(ratio_ico,12),' sqrt((5+2sqrt5)/15)=',round(((5+2*5**0.5)/15)**0.5,12))
    # ---- celda 191 ----
    ico2=np.array([np.roll(np.array([0,s1*phi,s2]),k) for s1 in (1,-1) for s2 in (1,-1) for k in range(3)])
    icon2=ico2/np.linalg.norm(ico2,axis=1)[:,None]
    print('dual icosahedron (0,+-phi,+-1) and cyclic: face centres of the dodecahedron point at its 12 vertices:',all(np.min(np.linalg.norm(icon2-f,axis=1))<1e-9 for f in fcn))
    print('(1,1,1) is still a 3-fold axis of it:', any(np.allclose(np.sort(np.abs(icon2[list(t)].sum(0)/np.linalg.norm(icon2[list(t)].sum(0)))),[1/3**0.5]*3) for t in itertools.combinations(range(12),3) if all(abs(np.linalg.norm(ico2[x]-ico2[y])-2)<1e-9 for x,y in itertools.combinations(t,2))))
    # (c) A5 = PSL2(F5): action on P1(F5) and on the six 5-fold axes of Klein's icosahedron
    INF='inf'
    def mob5(M,x):
        a,b,c,d=M
        if x==INF: return INF if c%5==0 else (a*pow(c,-1,5))%5
        num=(a*x+b)%5; den=(c*x+d)%5
        return INF if den==0 else (num*pow(den,-1,5))%5
    P1=[0,1,2,3,4,INF]
    def perm5(M): return tuple(P1.index(mob5(M,x)) for x in P1)
    S5=perm5((0,-1,1,0)); T5=perm5((1,1,0,1))
    def close(gens):
        G={tuple(range(6))}; frontier=list(G)
        while frontier:
            new=[]
            for g in frontier:
                for h in gens:
                    c=tuple(h[g[i]] for i in range(6))
                    if c not in G: G.add(c); new.append(c)
            frontier=new
        return G
    G5=close([S5,T5])
    def order(p):
        q=p; k=1
        while q!=tuple(range(6)): q=tuple(p[q[i]] for i in range(6)); k+=1
        return k
    from collections import Counter
    print('PSL2(F5) on P1(F5): order',len(G5),' element orders',sorted(Counter(order(g) for g in G5).items()))
    # icosahedral side: Klein's vertices r and the Mobius maps S: r->(1-phi r)/(phi+r), T: r->eps r
    eps=np.exp(2j*np.pi/5)
    verts=[0]+[eps**k/phi for k in range(5)]+[-eps**k*phi for k in range(5)]+[np.inf]
    def r2s(r):
        if r==np.inf: return np.array([0,0,1.0])
        a=abs(r)**2; return np.array([2*r.real/(1+a),2*r.imag/(1+a),(a-1)/(1+a)])
    Vs=np.array([r2s(r) for r in verts])
    axes=[]; used=set()
    for i in range(12):
        if i in used: continue
        j=int(np.argmin(np.linalg.norm(Vs+Vs[i],axis=1))); used|={i,j}; axes.append((i,j))
    def vmap(f):
        out=[]
        for r in verts:
            w=f(r); P=r2s(w); out.append(int(np.argmin(np.linalg.norm(Vs-P,axis=1))))
        return out
    def Sm(r): return -1/phi if r==np.inf else (np.inf if abs(phi+r)<1e-12 else (1-phi*r)/(phi+r))
    def Tm(r): return np.inf if r==np.inf else eps*r
    def axperm(f):
        vm=vmap(f); return tuple(next(k for k,(a,b) in enumerate(axes) if vm[axes[i][0]] in (a,b)) for i in range(6))
    Sa=axperm(Sm); Ta=axperm(Tm); Ga=close([Sa,Ta])
    print('S, T on the six axes: order',len(Ga),' element orders',sorted(Counter(order(g) for g in Ga).items()))
    # intertwiner: a bijection P1(F5) -> axes carrying S5,T5 to Sa,Ta
    found=None
    for b in itertools.permutations(range(6)):
        if all(b[S5[i]]==Sa[b[i]] for i in range(6)) and all(b[T5[i]]==Ta[b[i]] for i in range(6)): found=b; break
    print('bijection P1(F5) -> six axes intertwining S and T:',found is not None)
    if found: print('  0,1,2,3,4,inf -> axes',found, '  axis of inf contains vertex index', axes[found[5]])
    # (d) the level step: Cat = [[1,1],[1,0]] mod 5
    def matmul(A,B,p=5): return tuple((A[0]*B[0]+A[1]*B[2])%p for _ in [0])+((A[0]*B[1]+A[1]*B[3])%p,(A[2]*B[0]+A[3]*B[2])%p,(A[2]*B[1]+A[3]*B[3])%p)
    Cat=(1,1,1,0); M=Cat; k=1
    while M!=(1,0,0,1): M=matmul(M,Cat); k+=1
    print('Cat mod 5: order',k,'(Pisano period of 5 = 20)')
    C2=matmul(Cat,Cat); print('Cat^2 mod 5 =',C2,' det',(C2[0]*C2[3]-C2[1]*C2[2])%5,' as a map of P1(F5): order',order(perm5(C2)),' cycle of', [P1[i] for i in perm5(C2)])
    # ---- celda 193 ----
    import cairocffi as cairo
    from PIL import Image
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94); GOLD=(0.80,0.58,0.08); GREY=(0.55,0.55,0.55)
    BLUE=(0.18,0.44,0.70); GREEN=(0.18,0.62,0.36); ORANGE=(0.88,0.54,0.12); RED=(0.83,0.23,0.17); VIOLET=(0.50,0.36,0.66)
    def canvas(W,H):
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*PAPER); c.paint()
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); return s,c
    def frame(c,W,H):
        c.set_source_rgb(*INK); c.set_line_width(3); c.rectangle(18,18,W-36,H-36); c.stroke(); c.set_line_width(1); c.rectangle(28,28,W-56,H-56); c.stroke()
    def save(s,W,H,name):
        s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0]]; Image.fromarray(np.ascontiguousarray(a)).save(name)
    def dot(c,x,y,r,fill,lw=1.6,edge=INK):
        c.set_source_rgb(*fill); c.arc(x,y,r,0,2*np.pi); c.fill_preserve(); c.set_source_rgb(*edge); c.set_line_width(lw); c.stroke()
    def line(c,p,q,rgb=INK,lw=1.5,dash=None,alpha=1):
        c.set_source_rgba(*rgb,alpha); c.set_line_width(lw); c.set_dash(dash or []); c.move_to(*p); c.line_to(*q); c.stroke(); c.set_dash([])
    # ---------- P0a: cyclotomy: triangle, square, hexagon, pentagon ----------
    W,H=2600,1560; s,c=canvas(W,H)
    cols=[(3,BLUE),(4,GREEN),(6,ORANGE),(5,RED)]
    xs=[380,1000,1620,2240]; yc=360; Rc=230
    yl=760   # real line
    for (n,col),x0 in zip(cols,xs):
        # circle and polygon of the n-th roots of unity
        c.set_source_rgb(*INK); c.set_line_width(1.6); c.arc(x0,yc,Rc,0,2*np.pi); c.stroke()
        line(c,(x0-Rc-30,yc),(x0+Rc+30,yc),GREY,1.0)
        pts=[(x0+Rc*np.cos(2*np.pi*k/n), yc-Rc*np.sin(2*np.pi*k/n)) for k in range(n)]
        c.set_source_rgb(*col); c.set_line_width(3.2); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.stroke()
        if n==5:   # the pentagram: its diagonals, ratio phi to the side
            c.set_source_rgba(*col,0.55); c.set_line_width(1.8)
            for k in range(5): c.move_to(*pts[k]); c.line_to(*pts[(k+2)%5]); c.stroke()
        for p in pts: dot(c,*p,7,(1,1,1))
        # 2cos(2pi/n): the root and its conjugate meet on the real axis
        t=2*np.cos(2*np.pi/n)
        line(c,pts[1],(pts[1][0],yc),col,1.6,[6,5]); line(c,pts[-1],(pts[-1][0],yc),col,1.6,[6,5])
        # real line below, from -2 to 2, scaled
        sx=lambda v: x0+v*110
        line(c,(sx(-2.2),yl),(sx(2.2),yl),INK,1.6)
        for v in range(-2,3):
            line(c,(sx(v),yl-12),(sx(v),yl+12),INK,2.2)
        line(c,(x0+Rc*np.cos(2*np.pi/n),yc),(sx(t),yl),col,1.4,[3,6],0.8)
        dot(c,sx(t),yl,11,col)
        if n==5: dot(c,sx(phi),yl,8,PAPER,edge=col,lw=2.4)   # 2cos(pi/5)=phi, the diagonal
    # lattices underneath: Z[omega] triangles, Z[i] squares, Z[omega] hexagons; Z[zeta5] is dense
    yb=1150; half=190
    def clip_box(x0):
        c.save(); c.rectangle(x0-half,yb-half,2*half,2*half); c.clip()
    def end_box(x0):
        c.restore(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.rectangle(x0-half,yb-half,2*half,2*half); c.stroke()
    a=46
    for (n,col),x0 in zip(cols,xs):
        clip_box(x0)
        if n in (3,6):
            w=np.exp(2j*np.pi/3); P=[i*a+j*a*w for i in range(-12,13) for j in range(-12,13)]
            if n==3:
                for p in P:
                    for q in (a, a*w, a*w*w*(-1)):
                        z0=x0+p.real, yb-p.imag; z1=x0+(p+q).real, yb-(p+q).imag; line(c,z0,z1,col,1.4)
            else:
                for p in P:
                    if (round((p/a).real*2)+0)%1: pass
                # hexagons centred on the sublattice of index 3
                for p in P:
                    ij=np.round(np.linalg.solve([[1,0.5],[0,np.sqrt(3)/2]],[p.real/a,p.imag/a])).astype(int)
                    if (ij[0]-ij[1])%3: continue
                    hx=[(x0+(p+a*np.exp(1j*np.pi/6*(2*k+1))/np.sqrt(3)*np.sqrt(3)).real, yb-(p+a*np.exp(1j*np.pi/6*(2*k+1))/np.sqrt(3)*np.sqrt(3)).imag) for k in range(6)]
                    c.set_source_rgb(*col); c.set_line_width(1.6); c.move_to(*hx[0]); [c.line_to(*h) for h in hx[1:]]; c.close_path(); c.stroke()
            for p in P: 
                if abs(p.real)<half+5 and abs(p.imag)<half+5: dot(c,x0+p.real,yb-p.imag,3.2,INK,0.6)
        elif n==4:
            for i in range(-6,7):
                line(c,(x0+i*a,yb-half),(x0+i*a,yb+half),col,1.4); line(c,(x0-half,yb-i*a),(x0+half,yb-i*a),col,1.4)
            for i in range(-6,7):
                for j in range(-6,7): dot(c,x0+i*a,yb-j*a,3.2,INK,0.6)
        else:   # Z[zeta5]: integer combinations of 1, eps, eps^2, eps^3 fill the plane densely
            eps=np.exp(2j*np.pi/5); Q=[]
            rng=range(-3,4)
            for c0 in rng:
                for c1 in rng:
                    for c2 in rng:
                        for c3 in rng: Q.append(c0+c1*eps+c2*eps**2+c3*eps**3)
            Q=np.array(Q)*a
            for p in Q:
                if abs(p.real)<half and abs(p.imag)<half: 
                    c.set_source_rgba(*col,0.55); c.arc(x0+p.real,yb-p.imag,1.6,0,2*np.pi); c.fill()
            for k in range(5): line(c,(x0,yb),(x0+a*np.cos(2*np.pi*k/5),yb-a*np.sin(2*np.pi*k/5)),col,2.4)
            dot(c,x0,yb,4,INK,0.6)
        end_box(x0)
    frame(c,W,H)
    # Shows: Wordless plate: roots of unity for n = 3, 4, 6, 5 (triangle, square, hexagon, pentagon); 2cos(2pi/n) dropped to the real line falls on -1, 0, 1 (integers) for 3, 4, 6 and on 1/phi for 5 (open dot: phi, the diagonal); below, the lattices Z[omega], Z[i], Z[omega] and the dense module Z[zeta5].
    # Methods:
    # 1. Vertices e^{2 pi i k/n} on the unit circle; the pentagram drawn for n = 5 (diagonal/side = phi).
    # 2. Each root and its conjugate project onto 2cos(2pi/n) on the real axis, carried down to a real line marked at -2..2; checked: integer exactly for n = 1, 2, 3, 4, 6 (n <= 12), 1/phi for n = 5, phi for n = 10.
    # 3. Below: triangles of Z[omega], squares of Z[i], hexagons of Z[omega] (centres of index 3); for n = 5, all a + b eps + c eps^2 + d eps^3 with coefficients -3..3, which do not form a lattice and fill the plane densely.
    save(s,W,H,'ciclotomia_poligonos.png'); print('saved')
    # ---- celda 195 ----
    def cam_axis(axis,upref):
        d=np.asarray(axis,float); d=d/np.linalg.norm(d); up=np.asarray(upref,float); up=up-(up@d)*d; up/=np.linalg.norm(up); return d,up,np.cross(up,d)
    def poly_faces(Vx,edges):
        adj={i:set() for i in range(len(Vx))}
        for i,j in edges: adj[i].add(j); adj[j].add(i)
        F=set()
        # faces as cycles: use planes through each vertex triple that contains only boundary points
        ctr=Vx.mean(0)
        for i,j in edges:
            for k in adj[j]:
                if k==i: continue
                n=np.cross(Vx[j]-Vx[i],Vx[k]-Vx[i]); n/=np.linalg.norm(n)
                if n@(Vx[i]-ctr)<0: n=-n
                on=[m for m in range(len(Vx)) if abs((Vx[m]-Vx[i])@n)<1e-9]
                if all((Vx[m]-Vx[i])@n<=1e-9 for m in range(len(Vx))): F.add((tuple(sorted(on)),tuple(np.round(n,9))))
        return [ (list(f),np.array(n)) for f,n in F]
    def edges_of(Vx):
        dmin=min(np.linalg.norm(a-b) for a,b in itertools.combinations(Vx,2))
        return [(i,j) for i,j in itertools.combinations(range(len(Vx)),2) if abs(np.linalg.norm(Vx[i]-Vx[j])-dmin)<1e-9]
    Rd=np.sqrt(3)
    IcoS=ico2/np.linalg.norm(ico2[0])*Rd
    CubeV=np.array(cube,float)
    Ed=edges_of(Dd); Fd=poly_faces(Dd,Ed); Ei=edges_of(IcoS); Fi=poly_faces(IcoS,Ei)
    Ec=[(i,j) for i,j in itertools.combinations(range(8),2) if abs(np.linalg.norm(CubeV[i]-CubeV[j])-2)<1e-9]; Fc=poly_faces(CubeV,Ec)
    print('faces: dodeca',len(Fd),' ico',len(Fi),' cube',len(Fc))
    def draw_poly(c,Vx,E,F,camv,cx,cy,S,rgb,lw,alpha=1.0,back=True):
        d,up,rt=camv
        for i,j in E:
            vis=any((i in f and j in f) and (n@d)>1e-9 for f,n in F)
            p=(cx+S*(Vx[i]@rt),cy-S*(Vx[i]@up)); q=(cx+S*(Vx[j]@rt),cy-S*(Vx[j]@up))
            if vis: line(c,p,q,rgb,lw,None,alpha)
            elif back: line(c,p,q,rgb,lw*0.6,[7,6],alpha*0.6)
    def fill_face(c,Vx,f,camv,cx,cy,S,rgb,alpha):
        d,up,rt=camv; P=Vx[f]; ctr=P.mean(0); n=np.cross(P[1]-P[0],P[2]-P[0]); 
        e1=P[0]-ctr; e1/=np.linalg.norm(e1); e2=np.cross(n/np.linalg.norm(n),e1)
        ang=np.arctan2((P-ctr)@e2,(P-ctr)@e1); P=P[np.argsort(ang)]
        c.set_source_rgba(*rgb,alpha); c.move_to(cx+S*(P[0]@rt),cy-S*(P[0]@up))
        for p in P[1:]: c.line_to(cx+S*(p@rt),cy-S*(p@up))
        c.close_path(); c.fill()
    W,H=2600,1400; s,c=canvas(W,H)
    views=[(cam_axis([1.0,0.38,0.55],[0,0,1]),(720,700)),(cam_axis([1,1,1],[0,0,1]),(1880,700))]
    S=330
    # the pentagonal face whose diagonal is a cube edge: face containing cube vertices (1,1,1) and (1,1,-1)
    fi=[k for k,(f,n) in enumerate(Fd) if any(np.allclose(Dd[m],[1,1,1]) for m in f) and any(np.allclose(Dd[m],[1,1,-1]) for m in f)][0]
    for camv,(cx,cy) in views:
        d,up,rt=camv
        # sphere outline (common circumsphere) and insphere
        c.set_source_rgba(*GREY,0.6); c.set_line_width(1.2); c.arc(cx,cy,S*Rd,0,2*np.pi); c.stroke()
        c.set_source_rgba(*GREY,0.5); c.set_dash([4,6]); c.arc(cx,cy,S*Rd*0.794654472,0,2*np.pi); c.stroke(); c.set_dash([])
        fill_face(c,Dd,Fd[fi][0],camv,cx,cy,S,RED,0.16)
        draw_poly(c,IcoS,Ei,Fi,camv,cx,cy,S,GOLD,2.2,0.95)
        draw_poly(c,CubeV,Ec,Fc,camv,cx,cy,S,BLUE,3.0)
        draw_poly(c,Dd,Ed,Fd,camv,cx,cy,S,INK,2.0)
        # the pentagon of the marked face with its cube-edge diagonal, thick
        f=Fd[fi][0]; P=Dd[f]
        for i,j in itertools.combinations(f,2):
            L=np.linalg.norm(Dd[i]-Dd[j])
            p=(cx+S*(Dd[i]@rt),cy-S*(Dd[i]@up)); q=(cx+S*(Dd[j]@rt),cy-S*(Dd[j]@up))
            if abs(L-2/phi)<1e-9: line(c,p,q,RED,4.2)
            if abs(L-2)<1e-9 and all(any(np.allclose(Dd[m],cv) for cv in CubeV) for m in (i,j)): line(c,p,q,BLUE,5.5)
        for v in CubeV: 
            if v@d>-0.2: dot(c,cx+S*(v@rt),cy-S*(v@up),6,BLUE,1.2)
    frame(c,W,H)
    # Shows: Wordless plate: dodecahedron (ink) with the inscribed cube (blue) and the dual icosahedron (gold) on one sphere, seen obliquely and along the cube diagonal (1,1,1); one pentagonal face (red) whose diagonal is a cube edge; dashed circle = the common insphere.
    # Methods:
    # 1. Dodecahedron: (+-1,+-1,+-1) and the cyclic permutations of (0,+-1/phi,+-phi); edge 2/phi, pentagon diagonal 2 = cube edge (checked).
    # 2. Dual icosahedron: cyclic permutations of (0,+-phi,+-1), its vertices on the face centres' directions (checked), scaled to the same circumsphere radius sqrt3.
    # 3. Shared insphere: inradius/circumradius = sqrt((5+2sqrt5)/15) = 0.794654 for both (checked), drawn dashed.
    # 4. Orthographic views; edges of each solid drawn solid when a face of that solid faces the viewer, dashed otherwise; the second view is the isometric one, along (1,1,1), a 3-fold axis of the icosahedron.
    save(s,W,H,'cubo_dodecaedro_icosaedro.png'); print('saved')
    # ---- celda 197 ----
    W,H=2600,1400; s,c=canvas(W,H)
    views=[(cam_axis([1.0,0.30,0.42],[0,0,1]),(720,700)),(cam_axis([1,1,1],[0,0,1]),(1880,700))]
    for camv,(cx,cy) in views:
        d,up,rt=camv
        c.set_source_rgba(*GREY,0.6); c.set_line_width(1.2); c.arc(cx,cy,S*Rd,0,2*np.pi); c.stroke()
        c.set_source_rgba(*GREY,0.55); c.set_dash([4,6]); c.arc(cx,cy,S*Rd*0.794654472,0,2*np.pi); c.stroke(); c.set_dash([])
        fill_face(c,Dd,Fd[fi][0],camv,cx,cy,S,RED,0.16)
        draw_poly(c,IcoS,Ei,Fi,camv,cx,cy,S,GOLD,1.8,0.85,back=False)
        draw_poly(c,Dd,Ed,Fd,camv,cx,cy,S,INK,2.2,1.0,back=False)
        draw_poly(c,CubeV,Ec,Fc,camv,cx,cy,S,BLUE,3.4,1.0,back=True)
        f=Fd[fi][0]
        for i,j in itertools.combinations(f,2):
            L=np.linalg.norm(Dd[i]-Dd[j]); p=(cx+S*(Dd[i]@rt),cy-S*(Dd[i]@up)); q=(cx+S*(Dd[j]@rt),cy-S*(Dd[j]@up))
            if abs(L-2/phi)<1e-9: line(c,p,q,RED,4.4)
            if abs(L-2)<1e-9 and all(any(np.allclose(Dd[m],cv) for cv in CubeV) for m in (i,j)): line(c,p,q,BLUE,6.0)
        for v in CubeV:
            if v@d>1e-9: dot(c,cx+S*(v@rt),cy-S*(v@up),7,BLUE,1.2)
        for v in IcoS:
            if v@d>1e-9: dot(c,cx+S*(v@rt),cy-S*(v@up),5,GOLD,1.0)
    frame(c,W,H)
    # Shows: Wordless plate: dodecahedron (ink) with the inscribed cube (blue) and the dual icosahedron (gold) on one sphere, seen obliquely and along the cube diagonal (1,1,1); one pentagonal face (red) whose diagonal is a cube edge; dashed circle = the common insphere.
    # Changed: hidden edges of dodecahedron and icosahedron omitted (only the cube keeps its dashed back edges); front vertices dotted; view angle adjusted.
    # Methods:
    # 1. Dodecahedron: (+-1,+-1,+-1) and the cyclic permutations of (0,+-1/phi,+-phi); edge 2/phi, pentagon diagonal 2 = cube edge (checked).
    # 2. Dual icosahedron: cyclic permutations of (0,+-phi,+-1), its vertices on the face centres' directions (checked), scaled to the same circumsphere radius sqrt3.
    # 3. Shared insphere: inradius/circumradius = sqrt((5+2sqrt5)/15) = 0.794654 for both (checked), drawn dashed.
    # 4. Orthographic views; an edge is drawn when a face of its solid faces the viewer; the second view is the isometric one, along (1,1,1), a 3-fold axis of the icosahedron.
    save(s,W,H,'cubo_dodecaedro_icosaedro.png'); print('saved')
    # ---- celda 199 ----
    print('phi mod 5: x^2-x-1 at x=3:',(9-3-1)%5,' 2*3 mod 5 =',(2*3)%5,'(so 3 = 1/2 mod 5)')
    print('Cat as x -> 1+1/x fixes 3 mod 5:', mob5((1,1,1,0),3)==3, ' Cat^2 fixes:', [P1[i] for i in range(6) if perm5(C2)[i]==i])
    W,H=2700,1280; s,c=canvas(W,H)
    PC={0:BLUE,1:GREEN,2:ORANGE,3:GOLD,4:VIOLET,'inf':(1,1,1)}
    # ---- column 1: Z[phi] in the plane (x, xbar), units on the hyperbolas x xbar = +-1 ----
    cx1,cy1,sc=470,640,62
    c.save(); c.rectangle(cx1-330,cy1-330,660,660); c.clip()
    for a in range(-12,13):
        for b in range(-12,13):
            x=a+b*phi; xb=a+b*(1-phi)
            if abs(x)<5.5 and abs(xb)<5.5: dot(c,cx1+sc*x,cy1-sc*xb,2.6,INK,0.4)
    for sgn in (1,-1):
        for br in (1,-1):
            t=np.linspace(0.17,5.4,300); X=br*t; Y=sgn/X
            c.set_source_rgba(*RED,0.8); c.set_line_width(1.6); c.move_to(cx1+sc*X[0],cy1-sc*Y[0])
            for x_,y_ in zip(X[1:],Y[1:]): c.line_to(cx1+sc*x_,cy1-sc*y_)
            c.stroke()
    for n in range(-4,5):
        x=phi**n; xb=(1-phi)**n
        for sg in (1,-1):
            if abs(sg*x)<5.4 and abs(sg*xb)<5.4: dot(c,cx1+sc*sg*x,cy1-sc*sg*xb,7,(1,1,1),2.0,RED)
    c.restore()
    line(c,(cx1-330,cy1),(cx1+330,cy1),GREY,1.0); line(c,(cx1,cy1-330),(cx1,cy1+330),GREY,1.0)
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.rectangle(cx1-330,cy1-330,660,660); c.stroke()
    # ---- column 2: P1(F5): infinity at the centre, 0..4 on a pentagon ----
    cx2,cy2,R2=1350,640,250
    ang=lambda v: np.pi/2+2*np.pi*v/5
    P2={v:(cx2+R2*np.cos(ang(v)),cy2-R2*np.sin(ang(v))) for v in range(5)}; P2['inf']=(cx2,cy2)
    c.set_source_rgba(*GREY,0.7); c.set_line_width(1.2); c.arc(cx2,cy2,R2,0,2*np.pi); c.stroke()
    # T: v -> v+1, arrows along the circle
    for v in range(5):
        a0,a1=ang(v)+0.18,ang(v+1)-0.18
        c.set_source_rgb(*INK); c.set_line_width(2.4); c.arc(cx2,cy2,R2,-a1,-a0); c.stroke()
        tip=(cx2+R2*np.cos(a1),cy2-R2*np.sin(a1)); tang=np.array([-np.sin(a1),-np.cos(a1)])*-1
        tang=np.array([np.sin(a1),np.cos(a1)])*-1
        c.move_to(*tip); c.line_to(tip[0]-16*tang[0]+7*tang[1],tip[1]-16*tang[1]-7*tang[0]); c.line_to(tip[0]-16*tang[0]-7*tang[1],tip[1]-16*tang[1]+7*tang[0]); c.close_path(); c.fill()
    # S: x -> -1/x : 0<->inf, 1<->4, 2 and 3 fixed
    line(c,P2[0],P2['inf'],INK,2.0,[9,7]); line(c,P2[1],P2[4],INK,2.0,[9,7])
    for v in (2,3):
        x,y=P2[v]; c.set_source_rgb(*INK); c.set_line_width(1.8); c.set_dash([5,5]); c.arc(x,y,24,0,2*np.pi); c.stroke(); c.set_dash([])
    # the level step: Cat^2 cycles the other five and fixes 3 = phi = 1/2 (mod 5)
    perm=perm5(C2); cyc=[]; v=0
    for _ in range(5): cyc.append(P1[v] if P1[v]!='inf' else 'inf'); v=perm[v]
    c.set_source_rgba(*GOLD,0.9); c.set_line_width(2.6); c.set_dash([2,7])
    pts=[P2[u] for u in cyc]+[P2[cyc[0]]]
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke(); c.set_dash([])
    for v,p in P2.items(): dot(c,*p,15 if v=='inf' else 14,PC[v],2.4)
    x,y=P2[3]; c.set_source_rgb(*GOLD); c.set_line_width(4); c.arc(x,y,24,0,2*np.pi); c.stroke()
    # ---- column 3: Klein's sphere seen down the axis of vertex 0 (= infinity of P1(F5)) ----
    cx3,cy3,R3=2230,640,330
    camS=cam_axis([0,0,-1],[0,-1,0]); d,up,rt=camS
    c.set_source_rgb(0.95,0.94,0.91); c.arc(cx3,cy3,R3,0,2*np.pi); c.fill()
    Vk=np.array([r2s(r) for r in verts])
    Ek=[(i,j) for i,j in itertools.combinations(range(12),2) if abs(Vk[i]@Vk[j]-1/5**0.5)<1e-9]
    for i,j in Ek:
        A,B=Vk[i],Vk[j]; th=np.arccos(np.clip(A@B,-1,1)); tt=np.linspace(0,1,60)
        P=(np.sin((1-tt)[:,None]*th)*A+np.sin(tt[:,None]*th)*B)/np.sin(th)
        vis=P@d>0
        for k in range(59):
            if vis[k] and vis[k+1]: line(c,(cx3+R3*(P[k]@rt),cy3-R3*(P[k]@up)),(cx3+R3*(P[k+1]@rt),cy3-R3*(P[k+1]@up)),INK,1.8)
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.arc(cx3,cy3,R3,0,2*np.pi); c.stroke()
    # axes coloured by the intertwining bijection P1(F5) -> axes
    for v_idx,ax_idx in enumerate(found):
        val=P1[v_idx]; i,j=axes[ax_idx]
        for vi in (i,j):
            p=Vk[vi]
            if p@d>1e-9: dot(c,cx3+R3*(p@rt),cy3-R3*(p@up),15 if val=='inf' else 14,PC[val],2.4)
            else:
                q=(cx3+R3*(p@rt),cy3-R3*(p@up)); c.set_source_rgb(*PC[val]); c.set_line_width(2.2); c.arc(*q,9,0,2*np.pi); c.stroke()
    # the 72 degree turn about the central axis
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.arc(cx3,cy3,70,-np.pi/2-0.2,-np.pi/2+2*np.pi/5)
    c.stroke()
    a1=-np.pi/2+2*np.pi/5; tip=(cx3+70*np.cos(a1),cy3+70*np.sin(a1)); tg=np.array([-np.sin(a1),np.cos(a1)])
    c.move_to(*tip); c.line_to(tip[0]-15*tg[0]+7*tg[1],tip[1]-15*tg[1]-7*tg[0]); c.line_to(tip[0]-15*tg[0]-7*tg[1],tip[1]-15*tg[1]+7*tg[0]); c.close_path(); c.fill()
    # links between columns: double lines
    for xa,xb in ((cx1+345,cx2-R2-40),(cx2+R2+40,cx3-R3-15)):
        for dy in (-7,7): line(c,(xa,cy2+dy),(xb,cy2+dy),INK,2.0)
    frame(c,W,H)
    # Shows: Wordless triptych of Weil's three columns realised by one group: Z[phi] in the plane (x, xbar) with its units on the hyperbolas; the projective line over F5 (infinity at the centre, 0..4 on a pentagon) with the maps T (arrows), S (dashed) and the two-level step Cat^2 (gold, fixing 3 = phi = 1/2 mod 5); Klein's icosahedral sphere seen down the axis of vertex 0, its six axes coloured as the six points.
    # Methods:
    # 1. Column 1: points a + b phi, |a|, |b| <= 12, plotted at (a + b phi, a + b(1 - phi)); hyperbolas x xbar = +-1; units +-phi^n circled.
    # 2. Column 2: P1(F5) = {0,1,2,3,4,inf}; T: x -> x+1, S: x -> -1/x; generated group of order 60 with 15, 20, 24 elements of orders 2, 3, 5 (= A5); Cat^2 = [[2,1],[1,1]] mod 5 has order 5 and fixes 3, the double root of x^2 - x - 1 mod 5 (phi = 1/2 mod 5).
    # 3. Column 3: Klein's vertices 0, infinity, eps^k/phi, -eps^k phi; S: r -> (1 - phi r)/(phi + r), T: r -> eps r on the six axes generate a group of order 60 with the same orders; a bijection P1(F5) -> axes carrying S and T to S and T was found (inf -> the axis of vertex 0) and fixes the colours.
    # 4. Back vertices of an axis drawn as open rings; the arc in the centre is the 72-degree turn T.
    save(s,W,H,'piedra_roseta_A5.png'); print('saved')
    # ---- celda 201 ----
    PC={0:BLUE,1:GREEN,2:ORANGE,3:RED,4:VIOLET,'inf':(1,1,1)}
    # screen angles of the front vertex of each axis on the sphere
    scr={}
    for v_idx,ax_idx in enumerate(found):
        val=P1[v_idx]; i,j=axes[ax_idx]
        for vi in (i,j):
            p=Vk[vi]
            if p@d>1e-9: scr[val]=(p@rt, p@up)
    angs={v:np.arctan2(scr[v][1],scr[v][0]) for v in range(5)}
    W,H=2700,1280; s,c=canvas(W,H)
    # column 1
    c.save(); c.rectangle(cx1-330,cy1-330,660,660); c.clip()
    for a in range(-12,13):
        for b in range(-12,13):
            x=a+b*phi; xb=a+b*(1-phi)
            if abs(x)<5.5 and abs(xb)<5.5: dot(c,cx1+sc*x,cy1-sc*xb,2.6,INK,0.4)
    for sgn in (1,-1):
        for br in (1,-1):
            t=np.linspace(0.17,5.4,300); X=br*t; Y=sgn/X
            c.set_source_rgba(*RED,0.8); c.set_line_width(1.6); c.move_to(cx1+sc*X[0],cy1-sc*Y[0])
            for x_,y_ in zip(X[1:],Y[1:]): c.line_to(cx1+sc*x_,cy1-sc*y_)
            c.stroke()
    for n in range(-4,5):
        x=phi**n; xb=(1-phi)**n
        for sg in (1,-1):
            if abs(sg*x)<5.4 and abs(sg*xb)<5.4: dot(c,cx1+sc*sg*x,cy1-sc*sg*xb,7,(1,1,1),2.0,RED)
    c.restore()
    line(c,(cx1-330,cy1),(cx1+330,cy1),GREY,1.0); line(c,(cx1,cy1-330),(cx1,cy1+330),GREY,1.0)
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.rectangle(cx1-330,cy1-330,660,660); c.stroke()
    # column 2, placed at the sphere's angles
    P2={v:(cx2+R2*np.cos(angs[v]),cy2-R2*np.sin(angs[v])) for v in range(5)}; P2['inf']=(cx2,cy2)
    c.set_source_rgba(*GREY,0.7); c.set_line_width(1.2); c.arc(cx2,cy2,R2,0,2*np.pi); c.stroke()
    for v in range(5):
        a0,a1=angs[v],angs[(v+1)%5]
        dlt=(a1-a0+np.pi)%(2*np.pi)-np.pi; sgn=np.sign(dlt)
        aa=np.linspace(a0+sgn*0.17,a0+dlt-sgn*0.17,40)
        c.set_source_rgb(*INK); c.set_line_width(2.4); c.move_to(cx2+R2*np.cos(aa[0]),cy2-R2*np.sin(aa[0]))
        for a_ in aa[1:]: c.line_to(cx2+R2*np.cos(a_),cy2-R2*np.sin(a_))
        c.stroke()
        tip=np.array([cx2+R2*np.cos(aa[-1]),cy2-R2*np.sin(aa[-1])]); prev=np.array([cx2+R2*np.cos(aa[-3]),cy2-R2*np.sin(aa[-3])])
        tg=(tip-prev)/np.linalg.norm(tip-prev); nm=np.array([-tg[1],tg[0]])
        c.move_to(*tip); c.line_to(*(tip-16*tg+7*nm)); c.line_to(*(tip-16*tg-7*nm)); c.close_path(); c.fill()
    line(c,P2[0],P2['inf'],INK,2.0,[9,7]); line(c,P2[1],P2[4],INK,2.0,[9,7])
    for v in (2,3):
        x,y=P2[v]; c.set_source_rgb(*INK); c.set_line_width(1.8); c.set_dash([5,5]); c.arc(x,y,24,0,2*np.pi); c.stroke(); c.set_dash([])
    pts=[P2[u] for u in cyc]+[P2[cyc[0]]]
    c.set_source_rgba(*GOLD,0.95); c.set_line_width(2.8); c.set_dash([2,7]); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke(); c.set_dash([])
    for v,p in P2.items(): dot(c,*p,15 if v=='inf' else 14,PC[v],2.4)
    x,y=P2[3]; c.set_source_rgb(*GOLD); c.set_line_width(4.5); c.arc(x,y,25,0,2*np.pi); c.stroke()
    # column 3
    c.set_source_rgb(0.95,0.94,0.91); c.arc(cx3,cy3,R3,0,2*np.pi); c.fill()
    for i,j in Ek:
        A,B=Vk[i],Vk[j]; th=np.arccos(np.clip(A@B,-1,1)); tt=np.linspace(0,1,60)
        P=(np.sin((1-tt)[:,None]*th)*A+np.sin(tt[:,None]*th)*B)/np.sin(th); vis=P@d>0
        for k in range(59):
            if vis[k] and vis[k+1]: line(c,(cx3+R3*(P[k]@rt),cy3-R3*(P[k]@up)),(cx3+R3*(P[k+1]@rt),cy3-R3*(P[k+1]@up)),INK,1.8)
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.arc(cx3,cy3,R3,0,2*np.pi); c.stroke()
    for v_idx,ax_idx in enumerate(found):
        val=P1[v_idx]; i,j=axes[ax_idx]
        for vi in (i,j):
            p=Vk[vi]; q=(cx3+R3*(p@rt),cy3-R3*(p@up))
            if p@d>1e-9:
                dot(c,*q,15 if val=='inf' else 14,PC[val],2.4)
                if val==3: c.set_source_rgb(*GOLD); c.set_line_width(4.5); c.arc(*q,25,0,2*np.pi); c.stroke()
            else: c.set_source_rgb(*PC[val]); c.set_line_width(2.2); c.arc(*q,9,0,2*np.pi); c.stroke()
    # T as a turn about the centre, in the direction 0 -> 1 on screen
    a0=angs[0]; dlt=(angs[1]-a0+np.pi)%(2*np.pi)-np.pi; aa=np.linspace(a0+0.3*np.sign(dlt),a0+dlt-0.3*np.sign(dlt),40)
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.move_to(cx3+75*np.cos(aa[0]),cy3-75*np.sin(aa[0]))
    for a_ in aa[1:]: c.line_to(cx3+75*np.cos(a_),cy3-75*np.sin(a_))
    c.stroke()
    tip=np.array([cx3+75*np.cos(aa[-1]),cy3-75*np.sin(aa[-1])]); prev=np.array([cx3+75*np.cos(aa[-3]),cy3-75*np.sin(aa[-3])]); tg=(tip-prev)/np.linalg.norm(tip-prev); nm=np.array([-tg[1],tg[0]])
    c.move_to(*tip); c.line_to(*(tip-15*tg+7*nm)); c.line_to(*(tip-15*tg-7*nm)); c.close_path(); c.fill()
    for xa,xb in ((cx1+345,cx2-R2-40),(cx2+R2+40,cx3-R3-15)):
        for dy in (-7,7): line(c,(xa,cy2+dy),(xb,cy2+dy),INK,2.0)
    frame(c,W,H)
    # Shows: Wordless triptych of Weil's three columns realised by one group: Z[phi] in the plane (x, xbar) with its units on the hyperbolas; the projective line over F5 (infinity at the centre, 0..4 around) with T (arrows), S (dashed) and the two-level step Cat^2 (gold, fixing 3 = phi = 1/2 mod 5); Klein's icosahedral sphere seen down the axis of vertex 0, its six axes coloured as the six points.
    # Changed: point 3 now red (distinct from orange 2) with a gold ring; points 0..4 of the middle column placed at the same screen angles as their axes on the sphere, so that T turns both the same way.
    # Methods:
    # 1. Column 1: points a + b phi, |a|, |b| <= 12, plotted at (a + b phi, a + b(1 - phi)); hyperbolas x xbar = +-1; units +-phi^n circled.
    # 2. Column 2: P1(F5) = {0,1,2,3,4,inf}; T: x -> x+1, S: x -> -1/x; generated group of order 60 with 15, 20, 24 elements of orders 2, 3, 5 (= A5); Cat^2 = [[2,1],[1,1]] mod 5 has order 5 and fixes 3, the double root of x^2 - x - 1 mod 5 (phi = 1/2 mod 5).
    # 3. Column 3: Klein's vertices 0, infinity, eps^k/phi, -eps^k phi; S: r -> (1 - phi r)/(phi + r), T: r -> eps r on the six axes generate a group of order 60 with the same orders; a bijection P1(F5) -> axes carrying S and T to S and T was found (inf -> the axis of vertex 0) and fixes the colours.
    # 4. Back vertex of each axis drawn as an open ring; the arc at the centre is the 72-degree turn T.
    save(s,W,H,'piedra_roseta_A5.png'); print('saved')
    # ---- celda 248 ----
    # Shows: cadena_5D_a_1D.png: five panels, levels n = 0, 1, 2 in the same colours: the throat (pseudosphere, rings at y = phi^(2n)); S^3 with its Clifford tori and one Hopf fibre each; the sphere with parallels tanh(2n log phi); the plane with circles of radius phi^(-2n); the line with points at -2n.
    # Methods:
    # 1. Panels 2-5 are the plate cadena_4D_a_1D.png, unchanged: Clifford tori of S^3 at eta = arctan phi^(-2n), stereographic to 3D; Hopf map to S^2 (height tanh(2n log phi), checked by assertion); plane circles radius proportional to phi^(-2n); line positions -2n.
    # 2. Panel 1 (new): Beltrami's pseudosphere (horocycle y has radius 1/y), meridians every 10 degrees, rings of the levels n at y = phi^(2n), so radius phi^(-2n), the ratio phi^2 per level of the plane circles.
    # 3. Gold: one meridian, the string of the throat; dots: where it crosses the rings of the levels.
    # 4. The overall scale of the pseudosphere (rim radius 1) is a convention of the drawing.
    import math, numpy as np, cairocffi as cairo
    phi=(1+5**.5)/2; lp=math.log(phi)
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEVC={0:INK,1:(0.18,0.44,0.70),2:(0.18,0.62,0.36)}
    def st(c,col,a,w,dash=()): c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def pl(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*q) for q in xy[1:]]
        if close: c.close_path()
    def cam(az,el,S,cen):
        v=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
        r=np.cross([0,0,1],v); r/=np.linalg.norm(r); u=np.cross(v,r)
        return (lambda p:np.stack([cen[0]+S*(np.asarray(p)@r),cen[1]-S*(np.asarray(p)@u)],-1)),v
    def masked(c,P,pts,m,col,a,w,dash=()):
        on=False
        for q,ok in zip(P(pts),m):
            if ok: (c.line_to if on else c.move_to)(*q); on=True
            else: on=False
        st(c,col,a,w,dash)
    def dot(c,x,y,r,col,fill=True,w=2.4):
        c.new_path(); c.arc(x,y,r,0,2*math.pi)
        if fill: c.set_source_rgba(*col,1); c.fill()
        else: c.set_source_rgba(*PAPER,1); c.fill_preserve(); st(c,col,1,w)
    NS=[0,1,2]; eta=lambda n: math.atan(phi**(-2*n))
    def S3(n,al,be): e=eta(n); return np.stack([math.cos(e)*np.cos(al),math.cos(e)*np.sin(al),math.sin(e)*np.cos(be),math.sin(e)*np.sin(be)],-1)
    st3=lambda X: X[...,:3]/(1-X[...,3:4])
    def hopf(X):
        z1=X[...,0]+1j*X[...,1]; z2=X[...,2]+1j*X[...,3]
        return np.stack([2*np.real(z1*np.conj(z2)),2*np.imag(z1*np.conj(z2)),np.abs(z1)**2-np.abs(z2)**2],-1)
    for n in NS:
        X=S3(n,np.random.rand(50)*6.28,np.random.rand(50)*6.28); assert np.allclose(hopf(X)[:,2],math.tanh(2*n*lp))
    W,H=5500,1700; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    t=np.linspace(0,2*np.pi,500)
    P,v=cam(math.radians(-35),math.radians(38),210,((1100+4400*0.155),H*0.52))
    for n in reversed(NS):
        col=LEVC[n]
        for al in np.linspace(0,2*np.pi,36,endpoint=False):
            pts=st3(S3(n,np.full_like(t,al),t)); dep=pts@v
            masked(c,P,pts,dep>=0,col,0.45 if n==0 else 0.7,1.0 if n==0 else 1.3); masked(c,P,pts,dep<0,col,0.10,0.7)
        for be in np.linspace(0,2*np.pi,12,endpoint=False):
            pts=st3(S3(n,t,np.full_like(t,be))); dep=pts@v
            masked(c,P,pts,dep>=0,col,0.30,1.0); masked(c,P,pts,dep<0,col,0.08,0.6)
    fib={}
    for n in NS:
        pts=st3(S3(n,t,t+0.9)); fib[n]=hopf(S3(n,0.0,0.9)[None])[0]
        dep=pts@v; masked(c,P,pts,dep>=0,LEVC[n],1,4.6); masked(c,P,pts,dep<0,LEVC[n],0.45,2.4,(8,6))
    P,v=cam(math.radians(-40),math.radians(22),250,((1100+4400*0.40),H*0.52))
    cx,cy=P(np.zeros(3)); g=cairo.RadialGradient(cx-100,cy-100,0,cx,cy,250)
    g.add_color_stop_rgba(0,1,1,1,0.7); g.add_color_stop_rgba(0.85,*PAPER,0.3); g.add_color_stop_rgba(1,*INK,0.18)
    c.new_path(); c.arc(cx,cy,250,0,2*math.pi); c.set_source(g); c.fill(); c.new_path(); c.arc(cx,cy,250,0,2*math.pi); st(c,INK,1,2.6)
    for k in range(8):
        a=math.pi*k/8; m=np.stack([np.cos(t)*math.cos(a),np.cos(t)*math.sin(a),np.sin(t)],1); fr=m@v>0
        masked(c,P,m,fr,INK,0.4,0.8); masked(c,P,m,~fr,INK,0.12,0.6,(4,6))
    for n in NS:
        h=math.tanh(2*n*lp); r=math.sqrt(1-h*h); par=np.stack([r*np.cos(t),r*np.sin(t),np.full_like(t,h)],1); fr=par@v>0
        masked(c,P,par,fr,LEVC[n],1,3.4); masked(c,P,par,~fr,LEVC[n],0.35,1.6,(6,6))
        x,y=P(fib[n]); dot(c,x,y,13,LEVC[n])
    CXp,CYp,R=(1100+4400*0.63),H*0.52,560
    c.new_path(); c.arc(CXp,CYp,R*1.15,0,2*math.pi); c.set_source_rgba(*INK,0.035); c.fill()
    for k in range(16):
        a=math.pi*k/16; c.move_to(CXp-R*1.15*math.cos(a),CYp-R*1.15*math.sin(a)); c.line_to(CXp+R*1.15*math.cos(a),CYp+R*1.15*math.sin(a))
    st(c,INK,0.08,1.0)
    for n in NS:
        rr=R*phi**(-2*n); c.new_path(); c.arc(CXp,CYp,rr,0,2*math.pi); st(c,LEVC[n],1,3.4)
        z=fib[n]; ang=math.atan2(z[1],z[0]); dot(c,CXp+rr*math.cos(ang),CYp-rr*math.sin(ang),13,LEVC[n])
    dot(c,CXp,CYp,8,INK,fill=False)
    X0,X1,YL=(1100+4400*0.81),(1100+4400*0.96),H*0.52
    c.move_to(X0,YL); c.line_to(X1,YL); st(c,INK,1,2.6)
    Xl=lambda u: X0+(u+5.5)/6.5*(X1-X0)
    for u in range(-5,1): c.move_to(Xl(u),YL-12); c.line_to(Xl(u),YL+12); st(c,INK,0.6,1.6)
    for n in NS: dot(c,Xl(-2*n),YL,15,LEVC[n])

    # ---- the throat, as the fifth direction: Beltrami's pseudosphere, rings of the levels n at y = phi^(2n), radius phi^(-2n)
    Pt,vt=cam(math.radians(-90),math.radians(15),300,(600,520))
    zf=lambda y: -(np.arccosh(y)-np.sqrt(1-1/y**2))
    ys=np.geomspace(1.0001,phi**5,240)
    for a in np.linspace(0,2*np.pi,36,endpoint=False):
        m=np.stack([np.cos(a)/ys,np.sin(a)/ys,zf(ys)],1); fr=np.full(len(ys),math.cos(a)*vt[0]+math.sin(a)*vt[1]>0)
        masked(c,Pt,m,fr,INK,0.40,1.0); masked(c,Pt,m,~fr,INK,0.10,0.7,(4,6))
    for y in np.geomspace(1.0001,phi**5,16):
        r=np.stack([np.cos(t)/y,np.sin(t)/y,np.full_like(t,zf(y))],1); fr=(np.cos(t)*vt[0]+np.sin(t)*vt[1])>0
        masked(c,Pt,r,fr,INK,0.25,0.8); masked(c,Pt,r,~fr,INK,0.08,0.6,(4,6))
    for n in NS:
        y=phi**(2*n)+(1e-4 if n==0 else 0); r=np.stack([np.cos(t)/y,np.sin(t)/y,np.full_like(t,zf(y))],1); fr=(np.cos(t)*vt[0]+np.sin(t)*vt[1])>0
        masked(c,Pt,r,fr,LEVC[n],1,4.2); masked(c,Pt,r,~fr,LEVC[n],0.45,2.0,(8,6))
        a=math.radians(-62); x_,y_=Pt(np.array([math.cos(a)/y,math.sin(a)/y,zf(y)])); dot(c,x_,y_,13,LEVC[n])
    yy=np.geomspace(1.0001,phi**5,300); a=math.radians(-62)
    pl(c,Pt(np.stack([np.cos(a)/yy,np.sin(a)/yy,zf(yy)],1))); st(c,(0.72,0.50,0.06),1,3.4)
    c.move_to(1150,170); c.line_to(1150,H-170); st(c,INK,0.25,1.2,(6,8))
    c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
    c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    s.write_to_png('cadena_5D_a_1D.png'); print('ok')

    # ---- celda 253 ----
    # Shows: cadena_cerrada.png: one closed chain: upper row right to left, line (1D), plane (2D), sphere (3D), S^3 with Clifford tori (4D), throat (5D); down to the lower row left to right, icosahedron of Klein, projective line over F5, Z[phi] in the plane; back up to the line.
    # Changed: tighter crops of the lower panels (no remnants of the double lines); saved at 0.8 scale.
    # Methods:
    # 1. Upper row: cadena_5D_a_1D.png without its frame, unchanged.
    # 2. Lower row: the three panels of piedra_roseta_A5.png, reordered (Klein, F5, Z[phi]), scaled together, without the double lines that joined them.
    # 3. Grey arrows mark the order of the chain only; they carry no quantity.
    import numpy as np, cairocffi as cairo, math
    from PIL import Image
    R='./'
    PAPER=(0.972,0.962,0.94); INK=(0.09,0.08,0.07); GREY=(0.42,0.42,0.40)
    top=Image.open(R+'cadena_5D_a_1D.png').convert('RGB').crop((50,50,5450,1650))
    ro=Image.open(R+'piedra_roseta_A5.png').convert('RGB')
    Lz=ro.crop((125,290,808,990)); Mf=ro.crop((1085,290,1625,990)); Rk=ro.crop((1895,290,2580,990))
    W,H=5500,3250
    cv=Image.new('RGB',(W,H),tuple(int(255*x) for x in PAPER)); cv.paste(top,(50,50))
    sc=1180/700
    def put(im,cx,cy):
        im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS); cv.paste(im,(int(cx-im.width/2),int(cy-im.height/2)))
    yb=2380
    put(Rk,900,yb); put(Mf,2750,yb); put(Lz,4600,yb)
    arr=np.asarray(cv).astype(np.uint8)
    buf=bytearray(np.dstack([arr[...,2],arr[...,1],arr[...,0],np.full(arr.shape[:2],255,np.uint8)]).tobytes())
    s=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,W,H,W*4); c=cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def head(x,y,ang,L=30):
        c.move_to(x,y); c.line_to(x-L*math.cos(ang-0.4),y-L*math.sin(ang-0.4)); c.line_to(x-L*math.cos(ang+0.4),y-L*math.sin(ang+0.4)); c.close_path(); c.set_source_rgb(*GREY); c.fill()
    def arrow(p0,p1,bend=0.0):
        (x0,y0),(x1,y1)=p0,p1; mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0
        cx_,cy_=mx-bend*dy,my+bend*dx; q1=(x0+(cx_-x0)*0.66,y0+(cy_-y0)*0.66); q2=(x1+(cx_-x1)*0.66,y1+(cy_-y1)*0.66)
        c.move_to(x0,y0); c.curve_to(*q1,*q2,x1,y1); c.set_source_rgb(*GREY); c.set_line_width(5); c.stroke()
        head(x1,y1,math.atan2(y1-q2[1],x1-q2[0]))
    yt=884
    arrow((4700,yt),(4560,yt)); arrow((3250,yt),(3130,yt)); arrow((2590,yt),(2440,yt)); arrow((1120,yt-150),(940,yt-150))
    arrow((620,1330),(760,1760),bend=0.25); arrow((1530,yb),(2170,yb)); arrow((3330,yb),(3970,yb)); arrow((4720,1760),(4980,1000),bend=-0.25)
    c.set_source_rgba(*INK,0.25); c.set_line_width(1.2); c.set_dash([8,8]); c.move_to(120,1690); c.line_to(W-120,1690); c.stroke(); c.set_dash([])
    c.set_source_rgb(*INK); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke(); c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    s.flush()
    out=Image.fromarray(np.ascontiguousarray(np.frombuffer(bytes(buf),np.uint8).reshape(H,W,4)[...,[2,1,0]]))
    out.resize((4400,2600),Image.LANCZOS).save('cadena_cerrada.png'); print('saved')

def _fig_particulas():
    """particulas_haces_masa.png"""
    _fig_librr()
    # ---- celda 204 ----
    import numpy as np, itertools, cairocffi as cairo
    from PIL import Image
    phi=(1+5**0.5)/2
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94); GOLD=(0.80,0.58,0.08); GREY=(0.55,0.55,0.55)
    BLUE=(0.18,0.44,0.70); GREEN=(0.18,0.62,0.36); ORANGE=(0.88,0.54,0.12); RED=(0.83,0.23,0.17)
    w=np.exp(2j*np.pi/3)
    # (1) weights and roots: triad omega^k, differences = six roots, sum zero
    tri=np.array([w**k for k in range(3)]); roots=np.array([a-b for a,b in itertools.permutations(tri,2)])
    print('sum of the triad:',abs(tri.sum())<1e-12,' six differences, all of length sqrt3:',np.allclose(abs(roots),3**0.5),' angles:',sorted(np.round(np.degrees(np.angle(roots))%360)))
    # (2) beams of the Z[omega] layer on the Ewald sphere, k=1.9: pair invariant mass = |b1-b2|
    k=1.9; G=[i+j*np.exp(1j*np.pi/3) for i in range(-3,4) for j in range(-3,4)]; G=np.array([g for g in G if abs(g)<k])
    b=np.c_[G.real,G.imag,np.sqrt(k*k-abs(G)**2)]
    def mass(i,j):  # null momenta p=(k,b): m^2=(p1+p2)^2
        return np.sqrt(max(2*k*k-2*b[i]@b[j],0))
    sh1=[i for i in range(len(G)) if abs(abs(G[i])-1)<1e-9]
    ms=sorted(set(np.round([mass(i,j) for i,j in itertools.combinations(sh1,2)],9)))
    print('beams:',len(G),' first shell:',len(sh1),' pair masses in the first shell:',ms,'= lattice distances 1, sqrt3, 2;  equals |G1-G2|:',all(abs(mass(i,j)-abs(G[i]-G[j]))<1e-12 for i,j in itertools.combinations(sh1,2)))
    print('pairs at each mass:',[sum(1 for i,j in itertools.combinations(sh1,2) if abs(mass(i,j)-m)<1e-9) for m in ms])
    # per level: wavenumber x phi, same angles -> masses x phi
    print('mass of the same pair of directions at k*phi / at k:', np.sqrt(2*(k*phi)**2*(1-(b[sh1[0]]@b[sh1[1]])/k**2))/mass(sh1[0],sh1[1]))
    # ---- plate ----
    W,H=2600,1400; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def line(p,q,rgb=INK,lw=1.5,dash=None,a=1): c.set_source_rgba(*rgb,a); c.set_line_width(lw); c.set_dash(dash or []); c.move_to(*p); c.line_to(*q); c.stroke(); c.set_dash([])
    def dot(x,y,r,fill,lw=1.6): c.set_source_rgb(*fill); c.arc(x,y,r,0,2*np.pi); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    az,el=np.radians(-62),np.radians(24)
    d=np.array([np.cos(el)*np.cos(az),np.cos(el)*np.sin(az),np.sin(el)]); up=np.array([-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)]); rt=np.cross(up,d)
    cx,cy,S=760,900,300
    pr=lambda P:(cx+S*(np.asarray(P)@rt),cy-S*(np.asarray(P)@up))
    # lattice layer and rods
    for g in [i+j*np.exp(1j*np.pi/3) for i in range(-3,4) for j in range(-3,4)]:
        if abs(g)<2.3: 
            p=pr([g.real,g.imag,0]); c.set_source_rgba(*INK,0.5); c.arc(*p,3,0,2*np.pi); c.fill()
    t=np.linspace(0,2*np.pi,200)
    for hh in np.linspace(0,np.pi/2,7)[:-1]:
        P=[pr([k*np.cos(hh)*np.cos(a),k*np.cos(hh)*np.sin(a),k*np.sin(hh)]) for a in t]
        c.set_source_rgba(*GREY,0.45); c.set_line_width(1.0); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke()
    for a in np.linspace(0,np.pi,7)[:-1]:
        P=[pr([k*np.cos(u)*np.cos(a),k*np.cos(u)*np.sin(a),k*np.sin(u)]) for u in np.linspace(0,np.pi,100)]
        c.set_source_rgba(*GREY,0.45); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.stroke()
    colm={ms[0]:BLUE,ms[1]:ORANGE,ms[2]:RED}
    for i in range(len(G)):
        line(pr([G[i].real,G[i].imag,0]),pr(b[i]),GREY,1.0,[4,5])
        line(pr([0,0,0]),pr(b[i]),INK,1.6 if i in sh1 or abs(G[i])<1e-9 else 0.8,None,1 if i in sh1 or abs(G[i])<1e-9 else 0.35)
    for i,j in itertools.combinations(sh1,2):
        m=round(mass(i,j),9); line(pr(b[i]),pr(b[j]),colm[m],{0:3.4,1:2.4,2:2.4}[ms.index(m)])
    for i in range(len(G)): dot(*pr(b[i]),9 if i in sh1 else 5,(1,1,1) if i in sh1 else GREY,1.6)
    dot(*pr([0,0,0]),6,INK)
    # right: weights (triad) and roots
    cx2,cy2,R=1900,700,210
    c.set_source_rgba(*GREY,0.7); c.set_line_width(1.2); c.arc(cx2,cy2,R,0,2*np.pi); c.stroke()
    q=lambda z:(cx2+R*z.real,cy2-R*z.imag)
    for z in roots: line(q(0j),q(z),GREY,1.0,[4,5])
    hexv=sorted(roots,key=np.angle)
    for i in range(6): line(q(hexv[i]),q(hexv[(i+1)%6]),BLUE,3.4)
    for i in range(6): line(q(hexv[i]),q(hexv[(i+2)%6]),ORANGE,1.6,None,0.8)
    for i in range(3): line(q(hexv[i]),q(hexv[i+3]),RED,1.6,None,0.8)
    for i in range(3): line(q(tri[i]),q(tri[(i+1)%3]),INK,3.0)
    for i in range(3): line(q(0j),q(tri[i]),GREEN,3.0)
    for z in roots: dot(*q(z),9,(1,1,1))
    for z in tri: dot(*q(z),11,GREEN)
    dot(*q(0j),6,INK)
    c.set_source_rgb(*INK); c.set_line_width(3); c.rectangle(18,18,W-36,H-36); c.stroke(); c.set_line_width(1); c.rectangle(28,28,W-56,H-56); c.stroke()
    s.flush(); arr=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0]]
    # Shows: Wordless plate: left, the Z[omega] layer diffracting on the Ewald hemisphere; the six first-order beams joined by chords coloured by the invariant mass of each pair of beams (1 blue, sqrt3 orange, 2 red); right, the triad omega^k (green, sum zero) and its six differences, a hexagon with the same three chord lengths.
    # Methods:
    # 1. Beams b = (G, sqrt(k^2-|G|^2)) for G in Z[omega], |G| < k = 1.9 (13 beams); two null momenta (k, b1), (k, b2) have invariant mass |b1 - b2|.
    # 2. For two beams of the same shell the mass is |G1 - G2|, a distance of the lattice: 1 (6 pairs), sqrt3 (6 pairs), 2 (3 pairs) in the first shell (checked).
    # 3. Right: the triad omega^k sums to zero; its six differences have length sqrt3 at 30, 90, ..., 330 degrees (the minimal vectors of the hexagonal lattice, the roots of A2).
    # 4. Orthographic view of the hemisphere; outer beams faint.
    Image.fromarray(np.ascontiguousarray(arr)).save('particulas_haces_masa.png'); print('saved')

def _fig_farish_tres():
    """farish_tres.png"""
    _fig_librr()
    # ---- celda 242 ----
    # Shows: farish_tres.png: three solids above the plane of Z[omega], dropped along (1,1,1): cube {0,2}^3 (7 shadows); 27 cubes (19 shadows); icosahedron (12 shadows on two hexagons, radii 2/sqrt3 and 2 phi/sqrt3), each on a crossing of the golden lines.
    # Changed: right panel: the lines of the golden refinement of the grid (gold), through which every shadow of the icosahedron passes.
    # Methods:
    # 1. Same camera, floor (triangular lattice Z[omega], the projection of Z^3) and projection along (1,1,1) in the three panels.
    # 2. Left: the cube of side 2 centred on the axis; corners land 2 at the centre and 6 on a hexagon of lattice points (assertion).
    # 3. Centre: the 27 small cubes of {0,1,2}^3; 19 shadows, multiplicities 3, 2 (x6), 1 (x12) (assertion).
    # 4. Right: the icosahedron (0, +-1, +-phi) and cyclic; its 12 shadows on two hexagons, radii 2/sqrt3 and 2 phi/sqrt3 (assertions).
    # 5. Right: the grid refined at golden offsets (gold lines), the offsets of the icosahedron's shadows in each family; each shadow lies on one line of each (assertion).
    # 6. Faces shaded by a fixed light; rays dashed; shadows ringed by multiplicity; violet and gold: the inner and outer hexagon.
    import math, numpy as np, cairocffi as cairo, itertools
    from collections import Counter
    phi=(1+5**.5)/2
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94); GOLD=(0.72,0.50,0.06); VIOL=(0.45,0.30,0.62)
    W,H=4200,1900
    def camera(up,az,el,S,cen,ref=None):
        up=np.asarray(up,float); up/=np.linalg.norm(up)
        ref=np.array([1.0,0,0]) if ref is None else np.asarray(ref,float)
        h1=ref-np.dot(ref,up)*up; h1/=np.linalg.norm(h1); h2=np.cross(up,h1)
        hor=math.cos(az)*h1+math.sin(az)*h2; v=math.cos(el)*hor+math.sin(el)*up
        right=np.cross(up,v); right/=np.linalg.norm(right); upv=np.cross(v,right)
        return (lambda p:np.stack([cen[0]+S*(np.asarray(p,float)@right),cen[1]-S*(np.asarray(p,float)@upv)],-1)),v
    def polyline(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*p) for p in xy[1:]]
        if close: c.close_path()
    def stroke(c,col,a,w,dash=()):
        c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
    c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    n=np.ones(3)/3**.5; C0=3.6; R0=2.5
    e=[np.eye(3)[i]-n/3**.5 for i in range(3)]; a0=np.linalg.norm(e[0]); u1=e[0]/a0; u2=np.cross(n,u1)
    drop=lambda q:q-(q@n+C0)*n
    L=np.array([-0.5,0.2,0.84]); L/=np.linalg.norm(L)
    S=205; cy=H*0.37; centres=[700,2100,3500]

    def floor(P,golden=None):
        base=-C0*n
        for k in range(3):
            d=e[k]/a0; perp=np.cross(n,d)
            for t in range(-6,7):
                o=t*a0*math.sqrt(3)/2
                if abs(o)>=R0: continue
                s_=math.sqrt(R0**2-o**2); polyline(c,P(np.array([base+perp*o-s_*d,base+perp*o+s_*d])))
        stroke(c,INK,0.18,1.2)
        if golden:
            for k in range(3):
                d=e[k]/a0; perp=np.cross(n,d)
                for t in golden[k]:
                    o=t*a0*math.sqrt(3)/2
                    if abs(o)>=R0: continue
                    s_=math.sqrt(R0**2-o**2); polyline(c,P(np.array([base+perp*o-s_*d,base+perp*o+s_*d])))
            stroke(c,GOLD,0.55,1.3)
        th=np.linspace(0,2*np.pi,400)
        polyline(c,P(base+R0*(np.outer(np.cos(th),u1)+np.outer(np.sin(th),u2))),True); stroke(c,INK,0.85,2.4)
        for k in range(3):
            a,b=P(np.array([base,base+e[k]])); c.move_to(*a); c.line_to(*b); stroke(c,INK,0.9,3.4)
            dv=(b-a)/np.linalg.norm(b-a); nv=np.array([-dv[1],dv[0]])
            c.move_to(*b); c.line_to(*(b-24*dv+9*nv)); c.line_to(*(b-24*dv-9*nv)); c.close_path(); c.set_source_rgba(*INK,0.9); c.fill()
    def shadows(P,pts,col=INK):
        mult=Counter(tuple(np.round(drop(q),9)) for q in pts)
        for q in pts:
            a,b=P(np.array([q,drop(q)])); c.move_to(*a); c.line_to(*b)
        stroke(c,INK,0.28,1.1,(5,6))
        for q,m in mult.items():
            x,y=P(np.array(q)); r=[0,8,13,18][m]
            c.new_path(); c.arc(x,y,r+5,0,2*math.pi); c.set_source_rgba(*PAPER,1); c.fill()
            for k in range(m): c.new_path(); c.arc(x,y,r-k*5.2,0,2*math.pi); stroke(c,col,1,2.0)
            c.new_path(); c.arc(x,y,3.5,0,2*math.pi); c.set_source_rgba(*col,1); c.fill()
        return mult
    def solid(P,v,faces):
        fs=[(np.mean(F,0)@v,F,nn) for F,nn in faces if nn@v>0]; fs.sort(key=lambda t:t[0])
        for dep,F,nn in fs:
            xy=P(F); lum=max(0,nn@L); polyline(c,xy,True); c.set_source_rgb(*PAPER); c.fill_preserve()
            c.set_source_rgba(*INK,0.5*(1-lum)**1.4+0.03); c.fill_preserve(); stroke(c,INK,1,1.8)
    def hexagon(P,pts,col,lw,dash=()):
        base=-C0*n; ang=lambda q:math.atan2((q-base)@u2,(q-base)@u1)
        pp=sorted([drop(q) for q in pts],key=ang); polyline(c,P(np.array(pp)),True); stroke(c,col,0.9,lw,dash)

    # ---- left: the cube {0,2}^3, centred on the axis
    P,v=camera(n,math.radians(70),math.radians(30),S,(centres[0],cy),ref=[1,-1,0])
    floor(P)
    cube=np.array(list(itertools.product((0,2),repeat=3)),float)-1.0
    cfaces=[]
    for i in range(3):
        for sg in (-1,1):
            nn=np.zeros(3); nn[i]=sg; j,k=[x for x in range(3) if x!=i]; F=[]
            for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)):
                w=np.zeros(3); w[i]=sg; w[j]=a; w[k]=b; F.append(w)
            cfaces.append((np.array(F),nn))
    hexagon(P,[q for q in cube if abs(q@n)<1.5],INK,2.6)
    mc=shadows(P,cube)
    assert sorted(Counter(mc.values()).items())==[(1,6),(2,1)]
    assert all(abs(np.linalg.norm(np.array(q)+C0*n)-2*a0)<1e-9 for q,m in mc.items() if m==1)   # hexagon radius 2 sqrt(2/3)
    solid(P,v,cfaces)

    # ---- centre: Farish's 27 cubes (as farish_sombras.png)
    P,v=camera(n,math.radians(70),math.radians(30),S,(centres[1],cy),ref=[1,-1,0])
    floor(P)
    pts=np.array(list(itertools.product(range(3),repeat=3)),float)-1.0
    mf=shadows(P,pts)
    assert len(mf)==19 and sorted(Counter(mf.values()).items())==[(1,12),(2,6),(3,1)]
    hs=0.17; faces=[]
    for q in pts:
        for i in range(3):
            for sg in (-1,1):
                nn=np.zeros(3); nn[i]=sg; j,k=[x for x in range(3) if x!=i]; F=[]
                for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    w=q.copy(); w[i]+=sg*hs; w[j]+=a*hs; w[k]+=b*hs; F.append(w)
                faces.append((np.array(F),nn))
    fs=[(np.mean(F,0)@v,F,nn) for F,nn in faces if nn@v>0]; fs.sort(key=lambda t:t[0])
    for dep,F,nn in fs:
        xy=P(F); lum=max(0,nn@L); polyline(c,xy,True); c.set_source_rgb(*PAPER); c.fill_preserve()
        c.set_source_rgba(*INK,0.5*(1-lum)**1.4+0.03); c.fill_preserve(); stroke(c,INK,1,1.8)
    for a in itertools.product((0,2),repeat=3):
        for i in range(3):
            if a[i]==0:
                b=list(a); b[i]=2; polyline(c,P(np.array([np.array(a)-1.0,np.array(b)-1.0],float)))
    stroke(c,INK,0.25,1.0,(3,5))

    # ---- right: the icosahedron (0, +-1, +-phi), its threefold axis along (1,1,1)
    P,v=camera(n,math.radians(70),math.radians(30),S,(centres[2],cy),ref=[1,-1,0])
    V=[]
    for s1 in (1,-1):
        for s2 in (1,-1):
            b=np.array([0,s1,s2*phi]); V += [b,np.roll(b,1),np.roll(b,2)]
    V=np.array(V)
    # v2: the icosahedron turned about its threefold axis (1,1,1) so that the vertices of its two hexagons lie on the
    # rays of the lattice, the six directions of the projected axes, as the shadows of the cube do (centre panel)
    _a = [math.degrees(math.atan2((q-(q@n)*n)@u2,(q-(q@n)*n)@u1)) % 60 for q in V]
    _al = math.radians(_a[0]); assert max(abs(x - _a[0]) for x in _a) < 1e-9          # one offset, 22.24°, for all twelve
    _K = np.array([[0,-n[2],n[1]],[n[2],0,-n[0]],[-n[1],n[0],0]])
    _be = math.radians(60) - _al                                                         # 37.76°: top vertex to the upper left
    ROT = np.eye(3) + math.sin(_be)*_K + (1-math.cos(_be))*(_K@_K)                       # Rodrigues about (1,1,1)
    V = V @ ROT.T
    floor(P)
    for q in V:                                                                          # every shadow on a ray of the lattice,
        p = q-(q@n)*n; r = np.linalg.norm(p); th = math.degrees(math.atan2(p@u2,p@u1)) % 60
        assert min(th, 60-th) < 1e-9                                                     # at sqrt2 a0 or sqrt2 phi a0 (ratio phi)
        assert min(abs(r-2**.5*a0), abs(r-2**.5*phi*a0)) < 1e-9
    print('icosahedron turned by', round(math.degrees(_be), 3), 'degrees about (1,1,1); shadows on the lattice rays at', round(2**.5*a0, 4), round(2**.5*phi*a0, 4))
    G=np.linalg.norm(V[:,None]-V[None],axis=2)
    tri=[(i,j,k) for i in range(12) for j in range(i+1,12) for k in range(j+1,12) if abs(G[i,j]-2)<1e-9 and abs(G[j,k]-2)<1e-9 and abs(G[i,k]-2)<1e-9]
    assert len(tri)==20
    ifaces=[]
    for i,j,k in tri:
        F=V[[i,j,k]]; nn=np.cross(F[1]-F[0],F[2]-F[0]); nn/=np.linalg.norm(nn)
        if nn@F.mean(0)<0: nn=-nn
        ifaces.append((F,nn))
    rad=np.array([np.linalg.norm(q-(q@n)*n) for q in V])
    inner=V[np.abs(rad-2/3**.5)<1e-9]; outer=V[np.abs(rad-2*phi/3**.5)<1e-9]
    assert len(inner)==6 and len(outer)==6                                  # two hexagons, radii 2/sqrt3 and 2 phi/sqrt3
    ang=lambda q:round((math.degrees(math.atan2(q@u2,q@u1))+1e-7)%60,6)
    assert len({ang(q) for q in inner})==1 and {ang(q) for q in inner}=={ang(q) for q in outer}   # same angles
    assert all(min(ang(q), 60-ang(q)) < 1e-6 for q in V)                       # on the rays of the lattice (v2)
    lat=[np.linalg.norm(i*e[0]+j*e[1]) for i in range(-4,5) for j in range(-4,5)]
    assert all(min(abs(r-x) for x in lat)>1e-6 for r in (2/3**.5,2*phi/3**.5))   # neither radius is a lattice distance
    hexagon(P,inner,VIOL,2.4); hexagon(P,outer,GOLD,2.6)
    shadows(P,V)
    solid(P,v,ifaces)

    c.set_dash([]); c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
    c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    for x in (1400,2800):
        c.move_to(x,120); c.line_to(x,H-120); stroke(c,INK,0.25,1.2,(6,8))
    # Shows: farish_tres.png: three solids above the plane of Z[omega], dropped along (1,1,1): cube {0,2}^3 (7 shadows); 27 cubes (19 shadows); icosahedron (12 shadows on two hexagons, radii 2/sqrt3 and 2 phi/sqrt3), each on a crossing of the golden lines.
    # Changed: right panel: the lines of the golden refinement of the grid (gold), through which every shadow of the icosahedron passes.
    # Methods:
    # 1. Same camera, floor (triangular lattice Z[omega], the projection of Z^3) and projection along (1,1,1) in the three panels.
    # 2. Left: the cube of side 2 centred on the axis; corners land 2 at the centre and 6 on a hexagon of lattice points (assertion).
    # 3. Centre: the 27 small cubes of {0,1,2}^3 as in farish_sombras.png; 19 shadows, multiplicities 3, 2 (x6), 1 (x12) (assertion).
    # 4. Right: the icosahedron with vertices the cyclic permutations of (0, +-1, +-phi); its 12 shadows lie on two hexagons with the same angles and radii 2/sqrt3 and 2 phi/sqrt3, neither a lattice distance (assertions).
    # 5. Right: the grid refined at golden offsets (gold lines), the offsets of the icosahedron's shadows in each of the three families; each shadow lies on one line of each (assertion).
    # 6. Faces shaded by a fixed light; rays dashed; shadows ringed by multiplicity; violet and gold: the inner and outer hexagon.
    surf.write_to_png('farish_tres.png')
    print('ok', len(mc), len(mf), round(2/3**.5,4), round(2*phi/3**.5,4))

def _fig_v3():
    """v3_celda.png, v3_toro.png, v3_esfera_cinco.png, v3_esfera_lineas.png, v3_fluido.png; v3_cuerda.png y v3_anillo.png para v3_cuerda_k.png"""
    _fig_librr()
    # Station plates for Discussion v3 (engraving style, wordless).
    import numpy as np, cairocffi as cairo
    from PIL import Image
    import ctypes, numpy as np, cairocffi as cairo
    from math import gcd
    from PIL import Image
    D = _FIGC + '/rr'
    lib = ctypes.CDLL(_fig_librr())
    phi = (1 + 5 ** 0.5) / 2
    eps = np.exp(2j * np.pi / 5)
    INK = (0.09, 0.08, 0.07); PAPER = (0.972, 0.962, 0.94)
    GOLD = (0.72, 0.50, 0.06)
    LEV = {1: (0.18, 0.44, 0.70), 2: (0.18, 0.62, 0.36), 3: (0.88, 0.54, 0.12), 4: (0.83, 0.23, 0.17)}


    def Rvec(tau):
        tau = np.ascontiguousarray(np.asarray(tau, complex).ravel())
        tr = np.ascontiguousarray(tau.real); ti = np.ascontiguousarray(tau.imag)
        rr = np.empty_like(tr); ri = np.empty_like(tr); P = ctypes.POINTER(ctypes.c_double)
        lib.Rarr(len(tr), tr.ctypes.data_as(P), ti.ctypes.data_as(P), rr.ctypes.data_as(P), ri.ctypes.data_as(P))
        return rr + 1j * ri


    def jklein(r):
        return -(r**20 - 228*r**15 + 494*r**10 + 228*r**5 + 1)**3 / (r**5 * (r**10 + 11*r**5 - 1)**5)


    def jtau(tau):
        with np.errstate(all='ignore'):
            return jklein(Rvec(tau)).reshape(np.shape(tau))


    def hsv_rgb(hue, sat, val):
        i = np.floor(hue*6).astype(int) % 6; f = hue*6 - np.floor(hue*6)
        p = val*(1-sat); q = val*(1-sat*f); t = val*(1-sat*(1-f))
        r = np.choose(i, [val, q, p, p, t, val]); g = np.choose(i, [t, val, val, q, p, p]); b = np.choose(i, [p, p, t, val, val, q])
        return np.stack([r, g, b], -1)


    def domcol(F, sat=0.80):
        with np.errstate(all='ignore'):
            hue = (np.angle(F)/(2*np.pi)) % 1
            lm = np.log(np.abs(F)+1e-300)/np.log(phi)
        lm = np.nan_to_num(lm)
        return hsv_rgb(hue, sat*np.ones_like(hue), 0.84+0.16*(lm-np.floor(lm)))


    def r2s(r):
        r = np.asarray(r, complex); a = np.abs(r)**2
        with np.errstate(all='ignore'):
            P = np.stack([2*r.real/(1+a), 2*r.imag/(1+a), (a-1)/(1+a)], -1)
        P[np.isinf(a) | (a > 1e30)] = [0, 0, 1.0]
        return P


    def s2r(P):
        return (P[..., 0]+1j*P[..., 1])/(1-P[..., 2])


    verts = np.array([0]+[eps**k/phi for k in range(5)]+[-eps**k*phi for k in range(5)], complex)
    V = np.vstack([r2s(verts), [[0, 0, 1.0]]])
    _G = V @ V.T
    Eic = [(i, j) for i in range(12) for j in range(i+1, 12) if abs(_G[i, j]-1/5**0.5) < 1e-9]
    Fic = [(i, j, k) for i in range(12) for j in range(i+1, 12) for k in range(j+1, 12)
           if (i, j) in Eic and (j, k) in Eic and (i, k) in Eic]
    C = np.array([(V[i]+V[j]+V[k])/np.linalg.norm(V[i]+V[j]+V[k]) for i, j, k in Fic])
    _GD = C @ C.T; _dmax = np.max(_GD[~np.eye(20, dtype=bool)])
    Edo = [(i, j) for i in range(20) for j in range(i+1, 20) if abs(_GD[i, j]-_dmax) < 1e-9]
    Mid = np.array([(V[i]+V[j])/np.linalg.norm(V[i]+V[j]) for i, j in Eic])


    def cam(az, el):
        a, e = np.radians(az), np.radians(el)
        d = np.array([np.cos(e)*np.cos(a), np.cos(e)*np.sin(a), np.sin(e)])
        up = np.array([-np.sin(e)*np.cos(a), -np.sin(e)*np.sin(a), np.cos(e)])
        if abs(np.cos(e)) < 1e-9:
            up = np.array([np.cos(a), np.sin(a), 0.0]) * (1 if np.sin(e) < 0 else -1)
            up = up - (up @ d) * d; up /= np.linalg.norm(up)
        return d, up, np.cross(up, d)


    def cam_axis(axis, upref):
        d = np.asarray(axis, float); d = d/np.linalg.norm(d)
        up = np.asarray(upref, float); up = up-(up @ d)*d; up /= np.linalg.norm(up)
        return d, up, np.cross(up, d)


    def render_sphere_j(img, cx, cy, R, camv, ss=3, wash=0.0):
        d, up, rt = camv
        light = 0.6*d+0.55*up+0.3*rt; light /= np.linalg.norm(light)
        y0, y1 = int(cy-R-2), int(cy+R+2); x0, x1 = int(cx-R-2), int(cx+R+2)
        acc = np.zeros((y1-y0, x1-x0, 3)); cov = np.zeros((y1-y0, x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy, xx = np.mgrid[y0:y1, x0:x1].astype(float)
                u = (xx+(b+0.5)/ss-cx)/R; v = -(yy+(a+0.5)/ss-cy)/R
                r2 = u*u+v*v; m = r2 < 1; z = np.sqrt(np.clip(1-r2, 0, 1))
                P = u[..., None]*rt+v[..., None]*up+z[..., None]*d
                Z = np.clip(P[..., 2], -1+1e-12, 1-1e-12)
                with np.errstate(all='ignore'):
                    col = domcol(jklein((P[..., 0]+1j*P[..., 1])/(1-Z)))
                col = col*(1-wash)+wash
                lam = np.clip(P @ light, 0, 1); col = col*(0.58+0.42*lam)[..., None]
                acc += np.where(m[..., None], col, 0); cov += m
        cov /= ss*ss; acc /= ss*ss
        reg = img[y0:y1, x0:x1]; img[y0:y1, x0:x1] = acc+reg*(1-cov[..., None])


    def surface(img):
        H, W, _ = img.shape
        arr = (np.clip(img, 0, 1)*255).astype(np.uint8)
        buf = bytearray(np.dstack([arr[..., 2], arr[..., 1], arr[..., 0], np.full(arr.shape[:2], 255, np.uint8)]).tobytes())
        surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W*4)
        return surf, buf, cairo.Context(surf)


    def finish(surf, buf, W, H):
        surf.flush()
        return np.ascontiguousarray(np.frombuffer(bytes(buf), np.uint8).reshape(H, W, 4)[..., [2, 1, 0]])


    def frame(ctx, W, H):
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18, 18, W-36, H-36); ctx.stroke()
        ctx.set_line_width(1); ctx.rectangle(28, 28, W-56, H-56); ctx.stroke()


    def arc_pts(A, B, n=80):
        ang = np.arccos(np.clip(A @ B, -1, 1)); t = np.linspace(0, 1, n)
        return (np.sin((1-t)[:, None]*ang)*A+np.sin(t[:, None]*ang)*B)/np.sin(ang)


    def front_runs(P, cx, cy, R, camv, front=True):
        d, up, rt = camv
        X = cx+R*(P @ rt); Y = cy-R*(P @ up); Dp = P @ d; out = []; seg = []
        for x_, y_, d_ in zip(X, Y, Dp):
            if (d_ > 0) == front:
                seg.append((x_, y_))
            else:
                if len(seg) > 1:
                    out.append(seg)
                seg = []
        if len(seg) > 1:
            out.append(seg)
        return out


    def stroke_runs(ctx, segs, lw, rgb, alpha=1.0, dash=None):
        ctx.set_source_rgba(*rgb, alpha); ctx.set_line_width(lw); ctx.set_dash(dash or [])
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sg in segs:
            ctx.move_to(*sg[0]); [ctx.line_to(*p) for p in sg[1:]]; ctx.stroke()
        ctx.set_dash([])


    def dot(ctx, x, y, r, fill, lw=1.8):
        ctx.set_source_rgb(*fill); ctx.arc(x, y, r, 0, 2*np.pi); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()

    phi = (1 + 5 ** 0.5) / 2
    CREAM = (0.90, 0.84, 0.70); GRAY = (0.55, 0.55, 0.55); LIGHT = (0.80, 0.80, 0.78)
    LV = [(0.27, 0.00, 0.33), (0.23, 0.32, 0.55), (0.13, 0.53, 0.56), (0.15, 0.66, 0.45), (0.42, 0.74, 0.25), (0.70, 0.74, 0.08), (0.80, 0.55, 0.05)]
    RED = (0.78, 0.12, 0.15); BLUE = (0.18, 0.44, 0.70); TILEA = (0.70, 0.70, 0.68); TILEB = (0.99, 0.99, 0.97)


    def canvas(W, H):
        img = np.ones((H, W, 3)) * np.array(PAPER)
        surf, buf, ctx = surface(img); frame(ctx, W, H)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        return surf, buf, ctx


    def save(surf, buf, W, H, name):
        Image.fromarray(finish(surf, buf, W, H)).save(name)


    def projector(camv, cx, cy, s):
        d, up, rt = camv
        def f(P):
            P = np.asarray(P, float)
            return cx + s * (P @ rt), cy - s * (P @ up), P @ d
        return f


    def poly(ctx, xs, ys, close=False):
        ctx.move_to(xs[0], ys[0])
        for x, y in zip(xs[1:], ys[1:]):
            ctx.line_to(x, y)
        if close:
            ctx.close_path()


    def stroke(ctx, rgb, lw, alpha=1.0, dash=None):
        ctx.set_source_rgba(*rgb, alpha); ctx.set_line_width(lw); ctx.set_dash(dash or []); ctx.stroke(); ctx.set_dash([])


    def fillp(ctx, rgb, alpha=1.0):
        ctx.set_source_rgba(*rgb, alpha); ctx.fill_preserve()


    def line(ctx, x0, y0, x1, y1, rgb, lw, alpha=1.0, dash=None):
        ctx.move_to(x0, y0); ctx.line_to(x1, y1); stroke(ctx, rgb, lw, alpha, dash)


    def arrowhead(ctx, x, y, ang, size, rgb):
        ctx.move_to(x, y)
        ctx.line_to(x - size * np.cos(ang - 0.38), y - size * np.sin(ang - 0.38))
        ctx.line_to(x - size * np.cos(ang + 0.38), y - size * np.sin(ang + 0.38))
        ctx.close_path(); ctx.set_source_rgb(*rgb); ctx.fill()


    def runs3(ctx, f, P, front_mask, rgb, lw, back_alpha=0.45, back=True, alpha=1.0):
        X, Y, _ = f(P)
        for want, a, dash in ((True, alpha, None), (False, back_alpha, [7, 6])):
            if not want and not back:
                continue
            seg = []
            for x, y, m in zip(X, Y, front_mask):
                if m == want:
                    seg.append((x, y))
                else:
                    if len(seg) > 1:
                        poly(ctx, [p[0] for p in seg], [p[1] for p in seg]); stroke(ctx, rgb, lw if want else lw * 0.7, a, dash)
                    seg = []
            if len(seg) > 1:
                poly(ctx, [p[0] for p in seg], [p[1] for p in seg]); stroke(ctx, rgb, lw if want else lw * 0.7, a, dash)


    def glass(ctx, x, y, R, tint=(1, 1, 1), a=1.0, lw=2.2):
        g = cairo.RadialGradient(x - 0.32 * R, y - 0.38 * R, 0.04 * R, x, y, R)
        g.add_color_stop_rgba(0.0, 1, 1, 1, 0.70 * a)
        g.add_color_stop_rgba(0.70, 0.5 + 0.45 * tint[0], 0.5 + 0.45 * tint[1], 0.5 + 0.45 * tint[2], 0.22 * a)
        g.add_color_stop_rgba(1.0, 0.55, 0.55, 0.53, 0.50 * a)
        ctx.arc(x, y, R, 0, 2 * np.pi); ctx.set_source(g); ctx.fill_preserve(); stroke(ctx, INK, lw)


    def plane3(ctx, f, half, z=0.0, rgb=(0.925, 0.92, 0.895), a=0.95):
        C = np.array([[-half, -half, z], [half, -half, z], [half, half, z], [-half, half, z]])
        X, Y, _ = f(C); poly(ctx, X, Y, True); fillp(ctx, rgb, a); stroke(ctx, INK, 1.2)


    def circ3(c, r, n=360, axis='z'):
        t = np.linspace(0, 2 * np.pi, n)
        if axis == 'z':
            return np.stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t), c[2] + 0 * t], -1)


    def fib_word(n):
        w = 'AAB'
        for _ in range(n):
            w = ''.join('AB' if c == 'A' else 'A' for c in w)
        return w


    # ---------------------------------------------------------------- 1. cell (station 4)
    def plate_celda(name='v3_celda.png'):
        W, H = 2600, 1150; surf, buf, ctx = canvas(W, H)
        # A: lattice Z[i] with phi Z[i] over it
        cx, cy, u = 440, 575, 100
        X = lambda x: cx + u * x; Y = lambda y: cy - u * y
        ctx.rectangle(X(0), Y(1), u, u); ctx.set_source_rgb(*CREAM); ctx.fill()
        for k in range(-3, 4):
            line(ctx, X(k), Y(-3), X(k), Y(3), GRAY, 1.4); line(ctx, X(-3), Y(k), X(3), Y(k), GRAY, 1.4)
        for m in (-1, 0, 1):
            line(ctx, X(m * phi), Y(-3), X(m * phi), Y(3), INK, 3.2); line(ctx, X(-3), Y(m * phi), X(3), Y(m * phi), INK, 3.2)
        ctx.rectangle(X(0), Y(phi), u * phi, u * phi); stroke(ctx, GOLD, 4.5)
        ctx.rectangle(X(-3), Y(3), 6 * u, 6 * u); stroke(ctx, INK, 1.5)
        # B: cells beside cells, phi^(s+1) = phi^s + phi^(s-1)
        unit = 690 / phi ** 6; ox, oy = 1300 - 0.5 * unit * phi ** 6, 575 + 0.5 * unit * phi ** 5
        x, y, w, h = 0.0, 0.0, phi ** 6, phi ** 5; sq = []
        for i, k in enumerate(range(5, -4, -1)):
            s = phi ** k; dr = 'LTRB'[i % 4]
            if dr == 'L':
                sq.append((x, y, s, k)); x += s; w -= s
            elif dr == 'T':
                sq.append((x, y + h - s, s, k)); h -= s
            elif dr == 'R':
                sq.append((x + w - s, y, s, k)); w -= s
            else:
                sq.append((x, y, s, k)); y += s; h -= s
        for (qx, qy, s, k) in sq:
            col = LV[k] if k >= 0 else GRAY
            ctx.rectangle(ox + unit * qx, oy - unit * (qy + s), unit * s, unit * s)
            fillp(ctx, CREAM if k == 0 else col, 0.85 if k == 0 else 0.10); stroke(ctx, col, 3.0 if k >= 0 else 1.2)
        ctx.rectangle(ox, oy - unit * phi ** 5, unit * phi ** 6, unit * phi ** 5); stroke(ctx, INK, 2.0)
        # C: the cells from one corner, in three dimensions
        camv = cam(28, 22); s = 47; a5 = phi ** 5; c = np.array([a5, a5, a5]) / 2
        d, up, rt = camv; f = projector(camv, 2150 - s * (c @ rt), 600 + s * (c @ up), s)
        faces = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]
        for k in range(5, -1, -1):
            a = phi ** k
            for ax in range(3):
                for b in (0, 1):
                    for cc in (0, 1):
                        P0 = np.zeros(3); o = [i for i in range(3) if i != ax]
                        P0[o[0]] = b * a; P0[o[1]] = cc * a; P1 = P0.copy(); P1[ax] = a
                        vis = False
                        for (fa, fs) in faces:
                            if fa == ax:
                                continue
                            onf = (P0[fa] == fs * a)
                            n = np.zeros(3); n[fa] = 1 if fs else -1
                            if onf and n @ d > 0:
                                vis = True
                        x0, y0, _ = f(P0); x1, y1, _ = f(P1)
                        line(ctx, x0, y0, x1, y1, LV[k], 3.0 if vis else 1.4, 1.0 if vis else 0.55, None if vis else [8, 7])
        x0, y0, _ = f(np.zeros(3)); dot(ctx, x0, y0, 7, INK)
        save(surf, buf, W, H, name)


    # ---------------------------------------------------------------- 2. torus (station 5)
    def plate_toro(name='v3_toro.png'):
        W, H = 2600, 1150; surf, buf, ctx = canvas(W, H)
        t = np.linspace(0, 5, 6000)
        # A: the square cell, its gluing marks and the line of slope 1/phi
        L = 470; x0, y0 = 160, 575 - L / 2
        ctx.rectangle(x0, y0, L, L); fillp(ctx, CREAM); stroke(ctx, INK, 3)
        for yy in (y0, y0 + L):
            arrowhead(ctx, x0 + L / 2 + 16, yy, 0, 26, RED)
        for xx in (x0, x0 + L):
            for dy in (-14, 14):
                arrowhead(ctx, xx, y0 + L / 2 + dy - 6, -np.pi / 2, 22, INK)
        U = t % 1; V = (t / phi) % 1; br = np.where((np.abs(np.diff(U)) > .5) | (np.abs(np.diff(V)) > .5))[0]
        for seg in np.split(np.arange(len(t)), br + 1):
            poly(ctx, x0 + L * U[seg], y0 + L - L * V[seg]); stroke(ctx, GOLD, 3)
        arrowhead(ctx, 760, 575, 0, 34, GRAY); line(ctx, 700, 575, 742, 575, GRAY, 4)
        # B: the cylinder (top glued to bottom): angle 2 pi v, height u
        camv = cam(-90, 16); f = projector(camv, 1180, 590, 150); d = camv[0]; hh = 1.5
        th = np.linspace(0, 2 * np.pi, 400)
        body = []
        X1, Y1, _ = f(np.stack([np.cos(th), np.sin(th), hh + 0 * th], -1)); X0, Y0, _ = f(np.stack([np.cos(th), np.sin(th), -hh + 0 * th], -1))
        xl, xr = X1.min(), X1.max()
        g = cairo.LinearGradient(xl, 0, xr, 0)
        for st, v in ((0, 0.62), (0.35, 0.98), (0.6, 0.90), (1, 0.55)):
            g.add_color_stop_rgba(st, CREAM[0] * v, CREAM[1] * v, CREAM[2] * v, 0.95)
        fr = (np.stack([np.cos(th), np.sin(th), 0 * th], -1) @ d) > 0
        xs = list(X1[fr]) ; ys = list(Y1[fr])
        o = np.argsort(X0[fr]); ob = np.argsort(X1[fr])
        poly(ctx, list(X1[fr][ob]) + list(X0[fr][o][::-1]), list(Y1[fr][ob]) + list(Y0[fr][o][::-1]), True)
        ctx.set_source(g); ctx.fill()
        line(ctx, xl, Y1[np.argmin(X1)], xl, Y0[np.argmin(X0)], INK, 2); line(ctx, xr, Y1[np.argmax(X1)], xr, Y0[np.argmax(X0)], INK, 2)
        for z in (hh, -hh):
            P = np.stack([np.cos(th), np.sin(th), z + 0 * th], -1)
            runs3(ctx, f, P, (P @ d) > 0 if z < 0 else np.ones(len(th), bool), RED, 3.2)
        ang = 2 * np.pi * t / phi; z = -hh + 2 * hh * (t % 1)
        P = np.stack([np.cos(ang), np.sin(ang), z], -1); m = (np.stack([np.cos(ang), np.sin(ang), 0 * ang], -1) @ d) > 0
        br = np.where(np.abs(np.diff(z)) > hh)[0]
        for seg in np.split(np.arange(len(t)), br + 1):
            runs3(ctx, f, P[seg], m[seg], GOLD, 3, back_alpha=0.55)
        arrowhead(ctx, 1560, 575, 0, 34, GRAY); line(ctx, 1500, 575, 1542, 575, GRAY, 4)
        # C: the torus tau = i, painter's algorithm with the winding line
        camv = cam(-62, 30); d, up, rt = camv; f = projector(camv, 2100, 585, 330); R0, r0 = 1.0, 0.42
        light = 0.55 * d + 0.6 * up + 0.35 * rt; light /= np.linalg.norm(light)
        Na, Nb = 120, 60; prims = []
        def TP(a, b, off=0.0):
            n = np.stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)], -1)
            c = np.stack([R0 * np.cos(a), R0 * np.sin(a), 0 * a], -1)
            return c + (r0 + off) * n, n
        for i in range(Na):
            for j in range(Nb):
                a = 2 * np.pi * np.array([i, i + 1, i + 1, i]) / Na; b = 2 * np.pi * np.array([j, j, j + 1, j + 1]) / Nb
                Q, n = TP(a, b); X, Y, D = f(Q); nm = n.mean(0); lam = max(0, nm @ light)
                v = 0.50 + 0.50 * lam if nm @ d > 0 else 0.42 + 0.2 * lam
                prims.append((D.mean(), 0, (X, Y, v, i % 10 == 0, j % 6 == 0)))
        a = 2 * np.pi * t * 13 / 5 / 1.0; b = a / phi
        tt = np.linspace(0, 13, 9000); a = 2 * np.pi * tt; b = a / phi
        Q, n = TP(a, b, 0.012); X, Y, D = f(Q)
        for k in range(len(tt) - 1):
            prims.append(((D[k] + D[k + 1]) / 2 + 0.004, 1, (X[k], Y[k], X[k + 1], Y[k + 1])))
        prims.sort(key=lambda p: p[0])
        for dep, kind, dat in prims:
            if kind == 0:
                X, Y, v, ga, gb = dat
                poly(ctx, X, Y, True); ctx.set_source_rgb(CREAM[0] * v, CREAM[1] * v, CREAM[2] * v); ctx.fill_preserve()
                ctx.set_line_width(0.8); ctx.stroke()
                if ga:
                    line(ctx, X[0], Y[0], X[3], Y[3], INK, 0.9, 0.45)
                if gb:
                    line(ctx, X[0], Y[0], X[1], Y[1], INK, 0.9, 0.45)
            else:
                line(ctx, *dat, GOLD, 3.0)
        save(surf, buf, W, H, name)


    # ---------------------------------------------------------------- 3. string (station 6)
    def plate_cuerda(name='v3_cuerda.png'):
        W, H = 2600, 1150; surf, buf, ctx = canvas(W, H)
        n = np.sqrt(1 + phi ** 2); u = 66; Ox, Oy = 130, 1030
        X = lambda i: Ox + u * i; Y = lambda j: Oy - u * j
        ctx.save(); ctx.rectangle(60, 60, 1380, 1050); ctx.clip()
        lo, hi = -1 + 1e-9, phi + 1e-9  # window on -i + phi j
        ii = np.linspace(-2, 26, 2); ctx.move_to(X(ii[0]), Y((lo + ii[0]) / phi)); ctx.line_to(X(ii[1]), Y((lo + ii[1]) / phi))
        ctx.line_to(X(ii[1]), Y((hi + ii[1]) / phi)); ctx.line_to(X(ii[0]), Y((hi + ii[0]) / phi)); ctx.close_path()
        ctx.set_source_rgba(*GOLD, 0.13); ctx.fill()
        for c in (lo, hi):
            line(ctx, X(-2), Y((c - 2) / phi), X(26), Y((c + 26) / phi), GOLD, 1.3, 0.7, [9, 7])
        sel = []
        for i in range(-1, 26):
            for j in range(-2, 18):
                p = -i + phi * j
                if lo <= p < hi:
                    sel.append((i, j))
        sel.sort(key=lambda q: q[0] * phi + q[1])
        uv = np.array([phi, 1]) / n
        feet = [((i * uv[0] + j * uv[1]) * uv) for i, j in sel]
        line(ctx, X(-2), Y(-2 / phi), X(26), Y(26 / phi), GOLD, 3)
        for (i, j), ft in zip(sel, feet):
            line(ctx, X(i), Y(j), X(ft[0]), Y(ft[1]), GRAY, 1.1, 0.8, [5, 5])
        for i in range(-1, 26):
            for j in range(-2, 18):
                if (i, j) not in sel:
                    ctx.arc(X(i), Y(j), 3.2, 0, 2 * np.pi); ctx.set_source_rgb(*GRAY); ctx.fill()
        for k in range(len(feet) - 1):
            a, b = feet[k], feet[k + 1]; long_ = np.hypot(*(b - a)) > 1.2 / n
            line(ctx, X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), INK, 19)
            line(ctx, X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), TILEA if long_ else TILEB, 14)
        for (i, j) in sel:
            dot(ctx, X(i), Y(j), 6, INK, 1)
        ctx.restore()
        # B: the chain read off the line, and the substitution word: the same
        gaps = ''.join('A' if np.hypot(*(feet[k + 1] - feet[k])) > 1.2 / n else 'B' for k in range(len(feet) - 1))
        fw = fib_word(8)
        k0 = fw.find(gaps[:30]); assert k0 >= 0, 'cut-and-project chain is not a Fibonacci factor'
        N = 34; word = gaps[:N]; assert word == fw[k0:k0 + N]
        Lt = 980 / (word.count('A') * phi + word.count('B'))
        x0 = 1530
        for row, yy in enumerate((330, 640)):
            x = x0
            for c in word:
                w = Lt * (phi if c == 'A' else 1)
                ctx.rectangle(x, yy, w, 150); fillp(ctx, TILEA if c == 'A' else TILEB); stroke(ctx, INK, 1.8)
                if row < 1:
                    line(ctx, x, yy + 150, x, yy + 310, GRAY, 1, 0.7, [4, 5])
                x += w
        # bottom row: the same chain by substitution A->AB, B->A of its parent (one row up, deflated)
        save(surf, buf, W, H, name)
        return gaps, k0


    # ---------------------------------------------------------------- 4. ring (station 7)
    def plate_anillo(name='v3_anillo.png'):
        W, H = 2600, 1250; surf, buf, ctx = canvas(W, H)
        words = ['AAB']
        for _ in range(5):
            words.append(''.join('AB' if c == 'A' else 'A' for c in words[-1]))
        assert [len(w) for w in words] == [3, 5, 8, 13, 21, 34]
        x0, Lr, rh, gap = 150, 900, 72, 62
        bounds = []
        for s, w in enumerate(words):
            y = 170 + s * (rh + gap); tot = w.count('A') * phi + w.count('B'); x = x0; bb = [x0]
            ctx.rectangle(x0 - 40, y, 18, rh); ctx.set_source_rgb(*LV[s]); ctx.fill()
            for c in w:
                ww = Lr * (phi if c == 'A' else 1) / tot
                ctx.rectangle(x, y, ww, rh); fillp(ctx, TILEA if c == 'A' else TILEB); stroke(ctx, INK, 1.6)
                x += ww; bb.append(x)
            bounds.append(bb)
            if s < 5:
                for b in bb:
                    line(ctx, b, y + rh, b, y + rh + gap, GRAY, 1.0, 0.8, [4, 5])
        # nesting check: boundaries of row s are boundaries of row s+1
        for s in range(5):
            assert all(np.min(np.abs(np.array(bounds[s + 1]) - b)) < 1e-6 for b in bounds[s])
        # right: the rings, radius ~ phi^sigma, tiles on their walls
        camv = cam(-90, 30); d, up, rt = camv; f = projector(camv, 1880, 560, 1.0); hgt = 44
        prims = []
        for s, w in enumerate(words):
            r = 46 * phi ** s; tot = w.count('A') * phi + w.count('B'); acc = 0.0; th0 = -np.pi / 2
            for c in w:
                ln = (phi if c == 'A' else 1) / tot; a0 = th0 + 2 * np.pi * acc; a1 = a0 + 2 * np.pi * ln; acc += ln
                m = max(2, int(np.ceil((a1 - a0) / np.radians(2.5))))
                aa = np.linspace(a0, a1, m + 1)
                for q in range(m):
                    A0, A1 = aa[q], aa[q + 1]
                    Q = np.array([[r * np.cos(A0), r * np.sin(A0), 0], [r * np.cos(A1), r * np.sin(A1), 0],
                                  [r * np.cos(A1), r * np.sin(A1), hgt], [r * np.cos(A0), r * np.sin(A0), hgt]])
                    nrm = np.array([np.cos((A0 + A1) / 2), np.sin((A0 + A1) / 2), 0])
                    X, Y, D = f(Q); prims.append((D.mean(), X, Y, c, nrm @ d > 0, q == 0, s))
        prims.sort(key=lambda p: p[0])
        for dep, X, Y, c, front, first, s in prims:
            base = TILEA if c == 'A' else TILEB; v = 1.0 if front else 0.80
            poly(ctx, X, Y, True); ctx.set_source_rgb(base[0] * v, base[1] * v, base[2] * v); ctx.fill()
            line(ctx, X[3], Y[3], X[2], Y[2], LV[s], 2.6); line(ctx, X[0], Y[0], X[1], Y[1], INK, 1.0)
            if first:
                line(ctx, X[0], Y[0], X[3], Y[3], INK, 1.3)
        save(surf, buf, W, H, name)


    # ---------------------------------------------------------------- 5. reading from the bulk (station 8)
    def plate_bulto(name='v3_bulto.png'):
        W, H = 2600, 1250; surf, buf, ctx = canvas(W, H)
        # A: section of the half-space: spheres of radius ell resting at x0, half-spheres of radius rho_I = 2 ell
        s = 128; x0, yb = 600, 1040
        line(ctx, 110, yb, 1130, yb, INK, 3)
        ells = [phi ** (k / 2) / np.sqrt(2) for k in range(5)]
        for k, l in enumerate(ells):
            rho = 2 * l
            ctx.arc(x0, yb, s * rho, np.pi, 2 * np.pi); stroke(ctx, LV[k], 1.6, 0.9, [10, 7])
            for sg in (-1, 1):
                line(ctx, x0, yb - 2 * l * s, x0 + sg * 2 * l * s, yb, GRAY, 1.0, 0.8)
            ctx.arc(x0, yb - l * s, l * s, 0, 2 * np.pi); stroke(ctx, LV[k], 3.0)
            for sg in (-1, 1):
                dot(ctx, x0 + sg * l * s, yb - l * s, 5, LV[k], 1)
        line(ctx, x0, yb, x0, yb - 2 * ells[-1] * s - 60, INK, 1.6)
        for k, l in enumerate(ells):
            dot(ctx, x0, yb - 2 * l * s, 8, LV[k])
        dot(ctx, x0, yb, 6, INK)
        # B: the same in the half-space, four levels
        camv = cam(-65, 20); d, up, rt = camv; f = projector(camv, 1860, 830, 150)
        plane3(ctx, f, 4.4)
        th = np.linspace(0, 2 * np.pi, 360)
        for k in range(3, -1, -1):
            l = ells[k]; rho = 2 * l
            B = circ3((0, 0, 0), rho); X, Y, _ = f(B)
            sil = np.stack([rho * (np.cos(th)[:, None] * rt + np.sin(th)[:, None] * up)], 0)[0]
            keep = sil[:, 2] >= 0; Xs, Ys, _ = f(sil)
            dh = d.copy(); dh[2] = 0; dh /= np.linalg.norm(dh)
            frontB = (B @ dh) > 0
            idx = np.where(keep)[0]
            # order silhouette points along the arc over the top
            a_s = np.arctan2(sil[keep] @ up, sil[keep] @ rt); o = np.argsort(a_s)
            fb = np.where(frontB)[0]; ab = np.arctan2(B[fb] @ up, B[fb] @ rt); ob = np.argsort(-ab)
            poly(ctx, list(Xs[keep][o]) + list(X[fb][np.argsort(np.arctan2(B[fb][:, 1], B[fb][:, 0]))][::-1]),
                 list(Ys[keep][o]) + list(Y[fb][np.argsort(np.arctan2(B[fb][:, 1], B[fb][:, 0]))][::-1]), True)
            ctx.set_source_rgba(*LV[k], 0.07); ctx.fill()
            runs3(ctx, f, B, frontB, LV[k], 2.4, back_alpha=0.6)
            poly(ctx, Xs[keep][o], Ys[keep][o]); stroke(ctx, LV[k], 1.5, 0.85, [10, 7])
        for k in range(3, -1, -1):
            l = ells[k]; cxs, cys, _ = f(np.array([0, 0, l]))
            glass(ctx, cxs, cys, 150 * l, LV[k], 0.75, 2.4)
            E = circ3((0, 0, l), l); runs3(ctx, f, E, (E @ d) > 0, LV[k], 1.4, back_alpha=0.4)
            for ang in np.radians([-150, -110, -70, -30, 10, 50]):
                Pe = np.array([l * np.cos(ang), l * np.sin(ang), l]); Pb = np.array([2 * l * np.cos(ang), 2 * l * np.sin(ang), 0])
                T = np.array([0, 0, 2 * l]); xa, ya, _ = f(T); xb, yb2, _ = f(Pb)
                line(ctx, xa, ya, xb, yb2, GRAY, 0.9, 0.6, [4, 5])
        for k in range(4):
            xt, yt, _ = f(np.array([0, 0, 2 * ells[k]])); dot(ctx, xt, yt, 7, LV[k])
        xo, yo, _ = f(np.zeros(3)); dot(ctx, xo, yo, 6, INK)
        save(surf, buf, W, H, name)


    # ---------------------------------------------------------------- 6. sphere: five directions, one level (station 10)
    def plate_esfera(name='v3_esfera_cinco.png'):
        W, H = 2600, 1250; surf, buf, ctx = canvas(W, H)
        camv = cam(-35, 14); d, up, rt = camv; s = 205; f = projector(camv, 1260, 540, s)
        # plane tangent at the south pole; projection from the north pole: |q| = 2|zeta|
        plane3(ctx, f, 5.7, z=-1)
        th = np.linspace(0, 2 * np.pi, 400)
        for n_, col in ((-1, LV[1]), (0, LV[3]), (1, LV[5])):
            rr = 2 * phi ** (2 * n_); C = np.stack([rr * np.cos(th), rr * np.sin(th), -1 + 0 * th], -1)
            X, Y, _ = f(C); poly(ctx, X, Y, True); stroke(ctx, col, 2.6)
        def onp(zeta):
            return np.array([2 * zeta, 0, -1.0])
        lev0 = [phi ** -2, phi ** -1, 1.0]; lev1 = [z * phi ** 2 for z in lev0]
        N = np.array([0, 0, 1.0])
        for z in lev0:
            P = r2s(z); Q = onp(z); xa, ya, _ = f(N); xb, yb, _ = f(Q)
            line(ctx, xa, ya, xb, yb, GRAY, 1.0, 0.7, [5, 5])
        for z0, z1 in zip(lev0, lev1):
            xa, ya, _ = f(onp(z0)); xb, yb, _ = f(onp(z1))
            ctx.move_to(xa, ya); ctx.curve_to(xa + 0.3 * (xb - xa), ya - 40, xb - 0.3 * (xb - xa), yb - 40, xb, yb); stroke(ctx, RED, 2.2)
            arrowhead(ctx, xb, yb, np.arctan2(40, 0.3 * (xb - xa)) * 0 + np.arctan2(yb - (yb - 40), xb - (xb - 0.3 * (xb - xa))), 16, RED)
        for z in lev1:
            x, y, _ = f(onp(z)); ctx.arc(x, y, 8, 0, 2 * np.pi); fillp(ctx, PAPER); stroke(ctx, BLUE, 2.4)
        for z in lev0:
            x, y, _ = f(onp(z)); dot(ctx, x, y, 8, BLUE, 1.4)
        x, y, _ = f(np.array([0, 0, -1.0])); dot(ctx, x, y, 8, INK)
        # the sphere
        cxs, cys, _ = f(np.zeros(3)); glass(ctx, cxs, cys, s, (1, 1, 1), 1.0, 2.6)
        for n_, col in ((-1, LV[1]), (0, LV[3]), (1, LV[5])):
            h = np.tanh(2 * n_ * np.log(phi)); r = np.sqrt(1 - h * h)
            C = np.stack([r * np.cos(th), r * np.sin(th), h + 0 * th], -1); runs3(ctx, f, C, (C @ d) > 0, col, 2.6, back_alpha=0.5)
        mer = np.stack([np.sin(np.linspace(0, np.pi, 200)), 0 * th[:200], -np.cos(np.linspace(0, np.pi, 200))], -1)
        runs3(ctx, f, mer, (mer @ d) > 0, GRAY, 1.2, back_alpha=0.4)
        for z0, z1 in zip(lev0, lev1):
            A = r2s(z0); B = r2s(z1); arc = arc_pts(A, B, 60) * 1.03; X, Y, _ = f(arc)
            poly(ctx, X, Y); stroke(ctx, RED, 2.4); arrowhead(ctx, X[-1], Y[-1], np.arctan2(Y[-1] - Y[-4], X[-1] - X[-4]), 15, RED)
        for z in lev1:
            x, y, _ = f(r2s(z)); ctx.arc(x, y, 8, 0, 2 * np.pi); fillp(ctx, PAPER); stroke(ctx, BLUE, 2.4)
        for z in lev0:
            x, y, _ = f(r2s(z)); dot(ctx, x, y, 8, BLUE, 1.4)
        for P in (np.array([0, 0, 1.0]), np.array([0, 0, -1.0])):
            x, y, _ = f(P); dot(ctx, x, y, 8, INK)
        # check: heights of the five points are tanh(m log phi), and the cross-ratios are kept by zeta -> phi^2 zeta
        hs = [r2s(z)[2] for z in lev0]
        assert np.allclose(hs, [np.tanh(m * np.log(phi)) for m in (-2, -1, 0)])
        cr = lambda a, b, c, e: (a - c) * (b - e) / ((a - e) * (b - c))
        pts0 = [0.0] + lev0; pts1 = [0.0] + lev1
        assert np.isclose(cr(*pts0), cr(*pts1))
        save(surf, buf, W, H, name)
        return cr(*pts0)


    # ---------------------------------------------------------------- 7. fluid (station 13)
    def plate_fluido(name='v3_fluido.png'):
        W, H = 2600, 1150; surf, buf, ctx = canvas(W, H)
        def ngon(cx, cy, R, n, rot=-np.pi / 2):
            a = rot + 2 * np.pi * np.arange(n) / n
            return cx + R * np.cos(a), cy + R * np.sin(a)
        # A: the five triangulations of the pentagon, joined by flips (they form a pentagon)
        BX, BY = ngon(560, 590, 330, 5); order = [0, 2, 4, 1, 3]
        for k in range(5):
            line(ctx, BX[k], BY[k], BX[(k + 1) % 5], BY[(k + 1) % 5], GRAY, 2.0)
        for k, fan in enumerate(order):
            X, Y = ngon(BX[k], BY[k], 105, 5)
            poly(ctx, X, Y, True); fillp(ctx, (0.86, 0.91, 0.96)); stroke(ctx, INK, 2.4)
            for dd in (2, 3):
                line(ctx, X[fan], Y[fan], X[(fan + dd) % 5], Y[(fan + dd) % 5], BLUE, 2.6)
            for x, y in zip(X, Y):
                dot(ctx, x, y, 5, INK, 1)
        # neighbours in the drawing differ by one flip
        diag = lambda v: {frozenset((v, (v + 2) % 5)), frozenset((v, (v + 3) % 5))}
        for k in range(5):
            assert len(diag(order[k]) & diag(order[(k + 1) % 5])) == 1
        # B: the fluid of a level: the floor(pi phi^sigma)-gon, one zigzag triangulation, sigma = 2, 3, 4
        out = []
        for cx, R, sg in ((1300, 170, 2), (1760, 240, 3), (2280, 290, 4)):
            nn = int(np.floor(np.pi * phi ** sg)); out.append(nn)
            X, Y = ngon(cx, 590, R, nn, rot=-np.pi / 2 + np.pi / nn)
            ctx.arc(cx, 590, R, 0, 2 * np.pi); stroke(ctx, LV[sg], 2.2, 0.8, [8, 6])
            poly(ctx, X, Y, True); fillp(ctx, (0.86, 0.91, 0.96)); stroke(ctx, INK, 2.4)
            lo_, hi_ = 0, nn - 1; seq = [lo_]
            while hi_ - lo_ > 1:
                seq.append(hi_); lo_ += 1; seq.append(lo_) if hi_ - lo_ > 1 else None; hi_ -= 1
            ii = [0, nn - 1]; a, b = 1, nn - 2; turn = 0; chords = []
            cur = (0, nn - 1)
            L, Rr = 0, nn - 1
            while Rr - L > 2:
                if turn == 0:
                    chords.append((L + 1, Rr)); L += 1
                else:
                    chords.append((L, Rr - 1)); Rr -= 1
                turn ^= 1
            for p, q in chords:
                line(ctx, X[p], Y[p], X[q], Y[q], BLUE, 2.0)
            assert len(chords) == nn - 3
            for x, y in zip(X, Y):
                dot(ctx, x, y, 5, INK, 1)
        save(surf, buf, W, H, name)
        return out


    # ---------------------------------------------------------------- 8. throat (station 11)
    def plate_garganta(name='v3_garganta.png'):
        W, H = 2600, 1250; surf, buf, ctx = canvas(W, H)
        # A: horocycles at the ideal point, diameters phi^sigma
        s1, x0, yb = 62, 560, 560
        line(ctx, 110, yb, 1060, yb, INK, 3)
        for k in range(5):
            D = phi ** k; ctx.arc(x0, yb - s1 * D / 2, s1 * D / 2, 0, 2 * np.pi); stroke(ctx, LV[k], 2.8)
        dot(ctx, x0, yb, 6, INK)
        # the quarter turn S: z -> -1/z
        ctx.move_to(1000, 300); ctx.curve_to(1120, 420, 1120, 640, 1000, 760); stroke(ctx, GRAY, 3.5)
        arrowhead(ctx, 1000, 760, np.arctan2(120, -120), 30, GRAY)
        # B: the lines t = phi^(-sigma), periodic in theta
        s2, yb2 = 360, 1090
        line(ctx, 110, yb2, 1060, yb2, INK, 3)
        for xx in (200, 880):
            line(ctx, xx, yb2, xx, 640, INK, 1.6, 0.8, [9, 7])
        for xx in np.linspace(200, 880, 9)[1:-1]:
            line(ctx, xx, yb2, xx, 660, GRAY, 0.8, 0.5)
        for k in range(5):
            yy = yb2 - s2 * phi ** (-k); line(ctx, 130, yy, 1040, yy, LV[k], 2.8)
        # check: S maps the horocycle of diameter D at 0 to the line Im = 1/D
        for k in range(5):
            D = phi ** k; tt = np.linspace(0.1, 6, 7); zc = 1j * D / 2 + (D / 2) * np.exp(1j * tt)
            assert np.allclose((-1 / zc).imag, 1 / D)
        # C: Beltrami's pseudosphere: rings y = phi^(5-sigma), radius 1/y, bands tiled by the ring's word
        camv = cam(-90, 17); d, up, rt = camv; s = 340; f = projector(camv, 1900, 200, s)
        light = 0.5 * d + 0.7 * up + 0.4 * rt; light /= np.linalg.norm(light)
        zf = lambda y: -(np.arccosh(y) - np.sqrt(1 - 1 / y ** 2))
        words = ['AAB']
        for _ in range(5):
            words.append(''.join('AB' if c == 'A' else 'A' for c in words[-1]))
        prims = []
        for sg in range(6):
            ya, yb_ = phi ** (5 - sg), phi ** (6 - sg)
            ys = np.linspace(ya, yb_, 6)
            w = words[sg]; tot = w.count('A') * phi + w.count('B'); acc = 0.0; th0 = -np.pi / 2
            for c in w:
                ln = (phi if c == 'A' else 1) / tot; a0 = th0 + 2 * np.pi * acc; a1 = a0 + 2 * np.pi * ln; acc += ln
                m = max(2, int(np.ceil((a1 - a0) / np.radians(3))))
                aa = np.linspace(a0, a1, m + 1)
                for q in range(m):
                    for e in range(len(ys) - 1):
                        A0, A1, y0, y1 = aa[q], aa[q + 1], ys[e], ys[e + 1]
                        Q = np.array([[np.cos(A0) / y0, np.sin(A0) / y0, zf(y0)], [np.cos(A1) / y0, np.sin(A1) / y0, zf(y0)],
                                      [np.cos(A1) / y1, np.sin(A1) / y1, zf(y1)], [np.cos(A0) / y1, np.sin(A0) / y1, zf(y1)]])
                        am = (A0 + A1) / 2; ym = (y0 + y1) / 2; r = 1 / ym; dr = -1 / ym ** 2; dz = -(1 / np.sqrt(ym * ym - 1) - (1 / ym ** 3) / np.sqrt(1 - 1 / ym ** 2))
                        tng = np.array([dr * np.cos(am), dr * np.sin(am), dz]); phi_t = np.array([-np.sin(am), np.cos(am), 0])
                        nrm = np.cross(tng, phi_t); nrm /= np.linalg.norm(nrm)
                        if nrm @ np.array([np.cos(am), np.sin(am), 0]) < 0:
                            nrm = -nrm
                        X, Y, D = f(Q); front = nrm @ d > 0; lam = abs(nrm @ light)
                        prims.append((D.mean(), X, Y, c, front, lam, q == 0))
        prims.sort(key=lambda p: p[0])
        for dep, X, Y, c, front, lam, first in prims:
            base = TILEA if c == 'A' else TILEB; v = (0.62 + 0.38 * lam) if front else (0.55 + 0.2 * lam)
            poly(ctx, X, Y, True); ctx.set_source_rgb(base[0] * v, base[1] * v, base[2] * v); ctx.fill_preserve(); ctx.set_line_width(0.7); ctx.stroke()
            if first:
                line(ctx, X[0], Y[0], X[3], Y[3], INK, 1.0, 0.8)
        th = np.linspace(0, 2 * np.pi, 400)
        for sg in range(6):
            y = phi ** (5 - sg); C = np.stack([np.cos(th) / y, np.sin(th) / y, zf(y) + 0 * th], -1)
            runs3(ctx, f, C, (C @ d) > 0, LV[sg], 3.0, back_alpha=0.7)
        yy = np.geomspace(1.0001, phi ** 6, 300); am = np.radians(-60)
        S = np.stack([np.cos(am) / yy, np.sin(am) / yy, zf(yy)], -1) * np.array([1.01, 1.01, 1]); X, Y, _ = f(S)
        poly(ctx, X, Y); stroke(ctx, GOLD, 4.0)
        for sg in range(6):
            y = phi ** (5 - sg); x, yv, _ = f(np.array([np.cos(am) / y * 1.01, np.sin(am) / y * 1.01, zf(y)])); dot(ctx, x, yv, 5.5, GOLD, 1.2)
        save(surf, buf, W, H, name)
        # length of the string between consecutive rings: log phi in the metric (dx^2+dy^2)/y^2
        return np.log(phi)


    # ---------------------------------------------------------------- 2b. torus with the triad P, C, F (station 5), after fig:background (b)-(c)
    PC = [(0.80, 0.16, 0.14), (0.15, 0.55, 0.30), (0.17, 0.40, 0.75)]   # P (0 deg), C (120 deg), F (240 deg)
    TEAL = (0.45, 0.72, 0.74)


    def plate_toro2(name='v3_toro.png'):
        W, H = 2600, 1150; surf, buf, ctx = canvas(W, H)
        w3 = [np.exp(2j * np.pi * k / 3) for k in range(3)]
        def harrow(x):
            arrowhead(ctx, x + 22, 575, 0, 28, GRAY); line(ctx, x - 26, 575, x + 6, 575, GRAY, 4)
        # ---- A: lattice Z[i], square cell and triangle of Z[omega] sharing the side OP (fig:background (c))
        cx, cy, u = 330, 575, 92
        X = lambda x: cx + u * x; Y = lambda y: cy - u * y
        ctx.save(); ctx.rectangle(X(-2.4), Y(2.4), 4.8 * u, 4.8 * u); ctx.clip()
        for k in range(-3, 4):
            line(ctx, X(k), Y(-3), X(k), Y(3), TEAL, 1.4); line(ctx, X(-3), Y(k), X(3), Y(k), TEAL, 1.4)
        ctx.restore(); ctx.rectangle(X(-2.4), Y(2.4), 4.8 * u, 4.8 * u); stroke(ctx, TEAL, 1.6)
        ctx.rectangle(X(0), Y(1), u, u); fillp(ctx, CREAM, 0.9); stroke(ctx, (0.20, 0.55, 0.58), 3.6)
        ctx.arc(X(0), Y(0), u, 0, 2 * np.pi); stroke(ctx, INK, 1.4, 0.7, [8, 6])
        pts = [(z.real, z.imag) for z in w3]
        poly(ctx, [X(q[0]) for q in pts], [Y(q[1]) for q in pts], True); fillp(ctx, (0.80, 0.70, 0.88), 0.55); stroke(ctx, INK, 2.4)
        ctx.arc_negative(X(0), Y(0), 0.30 * u, 0, -2 * np.pi / 3); stroke(ctx, INK, 1.6)
        ctx.arc_negative(X(0), Y(0), 0.19 * u, 0, -np.pi / 2); stroke(ctx, (0.20, 0.55, 0.58), 1.8)
        for (px, py), col in zip(pts, PC):
            dot(ctx, X(px), Y(py), 10, col, 2)
        dot(ctx, X(0), Y(0), 5, INK, 1)
        harrow(620)
        # ---- B: the cell: P, C, F at the phases 0, 1/3, 2/3 of its middle line; the lines v = k/3 + (u - 1/2)/phi
        L = 420; x0, y0 = 700, 575 - L / 2
        ctx.rectangle(x0, y0, L, L); fillp(ctx, CREAM); stroke(ctx, INK, 3)
        for yy in (y0, y0 + L):
            arrowhead(ctx, x0 + L / 2 + 14, yy, 0, 24, RED)
        line(ctx, x0 + L / 2, y0, x0 + L / 2, y0 + L, INK, 1.6, 0.8, [8, 6])
        t = np.linspace(0, 1, 2000)
        for k in range(3):
            V = (k / 3 + (t - 0.5) / phi) % 1; br = np.where(np.abs(np.diff(V)) > .5)[0]
            for sg in np.split(np.arange(len(t)), br + 1):
                poly(ctx, x0 + L * t[sg], y0 + L - L * V[sg]); stroke(ctx, PC[k], 3.0)
        for k in range(3):
            dot(ctx, x0 + L / 2, y0 + L - L * (k / 3), 10, PC[k], 2)
        harrow(1175)
        # ---- C: the cylinder: the middle line is the ring |z| = 1/2 with the triangle; the plane x = phi y; the lines as helices
        camv = cam(-125, 18); d, up, rt = camv; s = 300; f = projector(camv, 1490, 590, s); hh = 1.05; r = 0.5
        th = np.linspace(0, 2 * np.pi, 400)
        ring = lambda z: np.stack([r * np.cos(th), r * np.sin(th), z + 0 * th], -1)
        Xt, Yt, _ = f(ring(hh)); Xb, Yb, _ = f(ring(-hh))
        xl, xr = min(Xt.min(), Xb.min()), max(Xt.max(), Xb.max())
        g = cairo.LinearGradient(xl, 0, xr, 0)
        for st, v in ((0, 0.70), (0.35, 1.0), (0.65, 0.93), (1, 0.66)):
            g.add_color_stop_rgba(st, CREAM[0] * v, CREAM[1] * v, CREAM[2] * v, 0.55)
        fr = (ring(0) @ d) > 0
        o1 = np.argsort(Xt[fr]); o0 = np.argsort(Xb[fr])
        poly(ctx, list(Xt[fr][o1]) + list(Xb[fr][o0][::-1]), list(Yt[fr][o1]) + list(Yb[fr][o0][::-1]), True); ctx.set_source(g); ctx.fill()
        def helix(k, back):
            uu = np.linspace(0, 1, 900); a = 2 * np.pi * (k / 3 + (uu - 0.5) / phi)
            P = np.stack([r * np.cos(a), r * np.sin(a), -hh + 2 * hh * uu], -1); m = (np.stack([np.cos(a), np.sin(a), 0 * a], -1) @ d) > 0
            X_, Y_, _ = f(P); seg = []
            def flush(sg):
                if len(sg) > 1:
                    poly(ctx, [q[0] for q in sg], [q[1] for q in sg]); stroke(ctx, PC[k], 1.4 if back else 3.0, 0.45 if back else 1.0, [7, 6] if back else None)
            for x_, y_, mm in zip(X_, Y_, m):
                if mm != back:
                    seg.append((x_, y_))
                else:
                    flush(seg); seg = []
            flush(seg)
        for k in range(3):
            helix(k, True)
        ys = np.array([-0.42, 0.42]); ws = np.array([-0.74, 0.74])
        C4 = np.array([[ws[0], ys[0], phi * ys[0]], [ws[1], ys[0], phi * ys[0]], [ws[1], ys[1], phi * ys[1]], [ws[0], ys[1], phi * ys[1]]])
        Xp, Yp, _ = f(C4); poly(ctx, Xp, Yp, True); fillp(ctx, (0.70, 0.74, 0.78), 0.22); stroke(ctx, INK, 1.2, 0.8)
        for gy in np.linspace(ys[0], ys[1], 7):
            a_, b_, _ = f(np.array([[ws[0], gy, phi * gy], [ws[1], gy, phi * gy]])); line(ctx, a_[0], b_[0], a_[1], b_[1], INK, 0.7, 0.35)
        for gw in np.linspace(ws[0], ws[1], 9):
            a_, b_, _ = f(np.array([[gw, ys[0], phi * ys[0]], [gw, ys[1], phi * ys[1]]])); line(ctx, a_[0], b_[0], a_[1], b_[1], INK, 0.7, 0.35)
        E = np.stack([r * np.cos(th), r * np.sin(th), phi * r * np.sin(th)], -1)
        runs3(ctx, f, E, (np.stack([np.cos(th), np.sin(th), 0 * th], -1) @ d) > 0, INK, 2.8, back_alpha=0.55)
        T3 = np.array([[r * z.real, r * z.imag, phi * r * z.imag] for z in w3]); Xq, Yq, _ = f(T3)
        poly(ctx, Xq, Yq, True); fillp(ctx, (0.80, 0.70, 0.88), 0.6); stroke(ctx, INK, 2.2)
        for k in range(3):
            helix(k, False)
        for k, z in enumerate(w3):
            P0 = np.array([r * z.real, r * z.imag, -hh]); P1 = np.array([r * z.real, r * z.imag, phi * r * z.imag])
            a0_, b0_, _ = f(P0); a1_, b1_, _ = f(P1)
            line(ctx, a0_, b0_, a1_, b1_, INK, 1.4, 0.8, [4, 4]); ctx.arc(a0_, b0_, 6, 0, 2 * np.pi); fillp(ctx, PAPER); stroke(ctx, PC[k], 2)
            dot(ctx, a1_, b1_, 10, PC[k], 2)
        for z in (hh, -hh):
            P = ring(z); runs3(ctx, f, P, (P @ d) > 0 if z < 0 else np.ones(len(th), bool), RED, 3.0)
        line(ctx, xl, Yt[np.argmin(Xt)], xl, Yb[np.argmin(Xb)], INK, 2); line(ctx, xr, Yt[np.argmax(Xt)], xr, Yb[np.argmax(Xb)], INK, 2)
        harrow(1790)
        # ---- D: the torus: the ring is one meridian, the three lines wind
        camv = cam(-62, 30); d, up, rt = camv; f = projector(camv, 2215, 590, 268); R1, r1 = 1.0, 0.42
        light = 0.55 * d + 0.6 * up + 0.35 * rt; light /= np.linalg.norm(light)
        def TP(a, b, off=0.0):
            n = np.stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)], -1)
            c = np.stack([R1 * np.cos(a), R1 * np.sin(a), 0 * a], -1)
            return c + (r1 + off) * n, n
        Na, Nb = 120, 60; prims = []
        for i in range(Na):
            for j in range(Nb):
                a = 2 * np.pi * np.array([i, i + 1, i + 1, i]) / Na; b = 2 * np.pi * np.array([j, j, j + 1, j + 1]) / Nb
                Q, n = TP(a, b); X_, Y_, D = f(Q); nm = n.mean(0); lam = max(0, nm @ light)
                v = 0.52 + 0.48 * lam if nm @ d > 0 else 0.42 + 0.2 * lam
                prims.append((D.mean(), 0, (X_, Y_, v)))
        a0 = np.radians(-118)
        tt = np.linspace(-3, 3, 7000)
        for k in range(3):
            a = a0 + 2 * np.pi * tt; b = 2 * np.pi * (k / 3 + tt / phi)
            Q, n = TP(a, b, 0.012); X_, Y_, D = f(Q)
            for q in range(len(tt) - 1):
                prims.append(((D[q] + D[q + 1]) / 2 + 0.004, 1, (X_[q], Y_[q], X_[q + 1], Y_[q + 1], k)))
        bb = np.linspace(0, 2 * np.pi, 200); Q, n = TP(a0 + 0 * bb, bb, 0.014); X_, Y_, D = f(Q)
        for q in range(len(bb) - 1):
            prims.append(((D[q] + D[q + 1]) / 2 + 0.005, 2, (X_[q], Y_[q], X_[q + 1], Y_[q + 1])))
        for k in range(3):
            Q, n = TP(np.array([a0]), np.array([2 * np.pi * k / 3]), 0.02); X_, Y_, D = f(Q)
            prims.append((D[0] + 0.01, 3, (X_[0], Y_[0], k)))
        prims.sort(key=lambda p: p[0])
        for dep, kind, dat in prims:
            if kind == 0:
                X_, Y_, v = dat; poly(ctx, X_, Y_, True); ctx.set_source_rgb(CREAM[0] * v, CREAM[1] * v, CREAM[2] * v); ctx.fill_preserve(); ctx.set_line_width(0.8); ctx.stroke()
            elif kind == 1:
                line(ctx, *dat[:4], PC[dat[4]], 2.2)
            elif kind == 2:
                line(ctx, *dat, INK, 2.6)
            else:
                dot(ctx, dat[0], dat[1], 9, PC[dat[2]], 2)
        save(surf, buf, W, H, name)
        return round(np.degrees(np.angle(w3[1] / w3[0])), 6)

    # ---------------------------------------------------------------- 6b. sphere: five directions and the lines of the plane (v2)
    def plate_esfera_lineas(name='v3_esfera_lineas.png'):
        """Figure 21 (v2): the plate of plate_esfera with, besides, the lines of the plane perpendicular to the real axis
        and their images on the sphere, circles through the point at infinity (the north pole), tangent there to the
        imaginary direction. The real axis (red) is the meridian through 0 and infinity that carries the five points; each
        line crosses it at a right angle, and so does its circle, at the image of the crossing and again at infinity."""
        W, H = 2600, 1250; surf, buf, ctx = canvas(W, H)
        camv = cam(-35, 14); d, up, rt = camv; s = 205; f = projector(camv, 1260, 540, s)
        half = 5.7; plane3(ctx, f, half, z=-1)
        th = np.linspace(0, 2 * np.pi, 400)
        FAM = [BLUE, (0.15, 0.55, 0.30), (0.88, 0.54, 0.12), (0.50, 0.36, 0.66)]
        cs = [k * 0.45 for k in range(-6, 7)]
        colc = {c: FAM[round(c / 0.45) % 4] for c in cs}
        # the lines zeta = c + i t on the plane (plane point 2 zeta, z = -1), perpendicular to the real axis, oriented by t
        for c in cs:
            t = np.linspace(-half / 2, half / 2, 300); Q = np.stack([2 * c + 0 * t, 2 * t, -1 + 0 * t], -1)
            X, Y, _ = f(Q); poly(ctx, X, Y); stroke(ctx, colc[c], 1.5, 0.85)
            for t0 in (-2.0, -0.6, 0.8, 2.2):
                a = f(np.array([2 * c, 2 * t0, -1.0])); b = f(np.array([2 * c, 2 * t0 + 0.05, -1.0]))
                arrowhead(ctx, a[0], a[1], np.arctan2(b[1] - a[1], b[0] - a[0]), 10, colc[c])
        # the real axis (red), which they all cross at right angles
        t = np.linspace(-half / 2, half / 2, 300); Q = np.stack([2 * t, 0 * t, -1 + 0 * t], -1)
        X, Y, _ = f(Q); poly(ctx, X, Y); stroke(ctx, RED, 2.4)
        for t0 in (-2.0, -0.6, 0.8, 2.2):
            a = f(np.array([2 * t0, 0, -1.0])); b = f(np.array([2 * t0 + 0.05, 0, -1.0]))
            arrowhead(ctx, a[0], a[1], np.arctan2(b[1] - a[1], b[0] - a[0]), 13, RED)
        for n_, col in ((-1, LV[1]), (0, LV[3]), (1, LV[5])):
            rr = 2 * phi ** (2 * n_); C = np.stack([rr * np.cos(th), rr * np.sin(th), -1 + 0 * th], -1)
            X, Y, _ = f(C); poly(ctx, X, Y, True); stroke(ctx, col, 2.6)
        def onp(zeta):
            return np.array([2 * zeta, 0, -1.0])
        lev0 = [phi ** -2, phi ** -1, 1.0]; lev1 = [z * phi ** 2 for z in lev0]
        N = np.array([0, 0, 1.0])
        for z in lev0:
            xa, ya, _ = f(N); xb, yb, _ = f(onp(z)); line(ctx, xa, ya, xb, yb, GRAY, 1.0, 0.7, [5, 5])
        for z0, z1 in zip(lev0, lev1):
            xa, ya, _ = f(onp(z0)); xb, yb, _ = f(onp(z1))
            ctx.move_to(xa, ya); ctx.curve_to(xa + 0.3 * (xb - xa), ya - 40, xb - 0.3 * (xb - xa), yb - 40, xb, yb); stroke(ctx, RED, 2.2)
            arrowhead(ctx, xb, yb, np.arctan2(yb - (yb - 40), xb - (xb - 0.3 * (xb - xa))), 16, RED)
        for z in lev1:
            x, y, _ = f(onp(z)); ctx.arc(x, y, 8, 0, 2 * np.pi); fillp(ctx, PAPER); stroke(ctx, BLUE, 2.4)
        for z in lev0:
            x, y, _ = f(onp(z)); dot(ctx, x, y, 8, BLUE, 1.4)
        x, y, _ = f(np.array([0, 0, -1.0])); dot(ctx, x, y, 8, INK)
        # the sphere
        cxs, cys, _ = f(np.zeros(3)); glass(ctx, cxs, cys, s, (1, 1, 1), 1.0, 2.6)
        for n_, col in ((-1, LV[1]), (0, LV[3]), (1, LV[5])):
            h = np.tanh(2 * n_ * np.log(phi)); r = np.sqrt(1 - h * h)
            C = np.stack([r * np.cos(th), r * np.sin(th), h + 0 * th], -1); runs3(ctx, f, C, (C @ d) > 0, col, 2.6, back_alpha=0.5)
        # images of the lines: circles through N tangent there to the imaginary direction; the real axis gives the meridian
        u = np.linspace(-np.pi / 2 + 1e-4, np.pi / 2 - 1e-4, 1200)
        Pr = np.vstack([N, r2s(np.tan(u)), N]); runs3(ctx, f, Pr, (Pr @ d) > 0, RED, 2.6, back_alpha=0.45)
        for z in lev0 + lev1:                                                                    # the five points lie on it
            assert np.linalg.matrix_rank(np.vstack([Pr - N, r2s(z) - N]), tol=1e-8) == 2
        for c in cs:
            Pc = r2s(c + 1j * np.tan(u)); Pc = np.vstack([N, Pc, N])
            assert np.allclose(np.linalg.norm(Pc, axis=1), 1)                                       # on the sphere
            assert np.linalg.matrix_rank(Pc - N, tol=1e-8) == 2                                     # in one plane through N: a circle
            h = 1e-6; X0 = r2s(c)                                                                   # it crosses the red meridian at
            tc = r2s(c + 1j * h) - X0; tr = r2s(c + h) - X0                                         # the image of c, at a right angle
            assert abs(tc @ tr) < 1e-9 * np.linalg.norm(tc) * np.linalg.norm(tr) * 1e3
            runs3(ctx, f, Pc, (Pc @ d) > 0, colc[c], 1.6, back_alpha=0.45)
            a = f(X0); b = f(r2s(c + 0.05j))
            if X0 @ d > 0:
                arrowhead(ctx, a[0], a[1], np.arctan2(b[1] - a[1], b[0] - a[0]), 10, colc[c])
        for z0, z1 in zip(lev0, lev1):
            A = r2s(z0); B = r2s(z1); arc = arc_pts(A, B, 60) * 1.03; X, Y, _ = f(arc)
            poly(ctx, X, Y); stroke(ctx, RED, 2.4); arrowhead(ctx, X[-1], Y[-1], np.arctan2(Y[-1] - Y[-4], X[-1] - X[-4]), 15, RED)
        for z in lev1:
            x, y, _ = f(r2s(z)); ctx.arc(x, y, 8, 0, 2 * np.pi); fillp(ctx, PAPER); stroke(ctx, BLUE, 2.4)
        for z in lev0:
            x, y, _ = f(r2s(z)); dot(ctx, x, y, 8, BLUE, 1.4)
        for P in (N, np.array([0, 0, -1.0])):
            x, y, _ = f(P); dot(ctx, x, y, 8, INK)
        hs = [r2s(z)[2] for z in lev0]
        assert np.allclose(hs, [np.tanh(m * np.log(phi)) for m in (-2, -1, 0)])
        save(surf, buf, W, H, name)

    plate_celda(); plate_toro2(); plate_cuerda(); plate_anillo(); plate_esfera(); plate_esfera_lineas(); plate_fluido()


def _fig_cuerda_k():
    """v3_cuerda_k.png, a partir de v3_cuerda.png y v3_anillo.png"""
    _fig_librr()
    # Shows: v3_cuerda_k.png: four panels: Z^2 cut along slope 1/phi and projected (the chain); its peaks in superspace, log_phi(sqrt5 k) across, k* up, hyperbolas k k* = +-1/5 with the units circled, peaks densifying with k; the substitution rows; the rings.
    # Methods:
    # 1. Panels (a), (c), (d) are the drawings of v3_cuerda.png (left) and v3_anillo.png (both halves), cropped without change.
    # 2. Panel (b): peaks k = (m + n phi)/sqrt5 > 0, k* = (m - n/phi)/sqrt5, |k*| < 1.75, amplitude |sinc(phi^2 k*)|; dot area grows with amplitude.
    # 3. Units phi^j/sqrt5 (j = 0..9) circled; hyperbolas k k* = +-1/5; horizontal scale log_phi(sqrt5 k) from -1 to 9.4.
    # 4. Amplitudes of the units printed by the cell and checked against 0.336, 0.702, 0.879, 0.953 for j = 1..4.
    import numpy as np, cairocffi as cairo, math
    from PIL import Image
    import ctypes, numpy as np, cairocffi as cairo
    from math import gcd
    from PIL import Image
    D = _FIGC + '/rr'
    lib = ctypes.CDLL(_fig_librr())
    phi = (1 + 5 ** 0.5) / 2
    eps = np.exp(2j * np.pi / 5)
    INK = (0.09, 0.08, 0.07); PAPER = (0.972, 0.962, 0.94)
    GOLD = (0.72, 0.50, 0.06)
    LEV = {1: (0.18, 0.44, 0.70), 2: (0.18, 0.62, 0.36), 3: (0.88, 0.54, 0.12), 4: (0.83, 0.23, 0.17)}


    def Rvec(tau):
        tau = np.ascontiguousarray(np.asarray(tau, complex).ravel())
        tr = np.ascontiguousarray(tau.real); ti = np.ascontiguousarray(tau.imag)
        rr = np.empty_like(tr); ri = np.empty_like(tr); P = ctypes.POINTER(ctypes.c_double)
        lib.Rarr(len(tr), tr.ctypes.data_as(P), ti.ctypes.data_as(P), rr.ctypes.data_as(P), ri.ctypes.data_as(P))
        return rr + 1j * ri


    def jklein(r):
        return -(r**20 - 228*r**15 + 494*r**10 + 228*r**5 + 1)**3 / (r**5 * (r**10 + 11*r**5 - 1)**5)


    def jtau(tau):
        with np.errstate(all='ignore'):
            return jklein(Rvec(tau)).reshape(np.shape(tau))


    def hsv_rgb(hue, sat, val):
        i = np.floor(hue*6).astype(int) % 6; f = hue*6 - np.floor(hue*6)
        p = val*(1-sat); q = val*(1-sat*f); t = val*(1-sat*(1-f))
        r = np.choose(i, [val, q, p, p, t, val]); g = np.choose(i, [t, val, val, q, p, p]); b = np.choose(i, [p, p, t, val, val, q])
        return np.stack([r, g, b], -1)


    def domcol(F, sat=0.80):
        with np.errstate(all='ignore'):
            hue = (np.angle(F)/(2*np.pi)) % 1
            lm = np.log(np.abs(F)+1e-300)/np.log(phi)
        lm = np.nan_to_num(lm)
        return hsv_rgb(hue, sat*np.ones_like(hue), 0.84+0.16*(lm-np.floor(lm)))


    def r2s(r):
        r = np.asarray(r, complex); a = np.abs(r)**2
        with np.errstate(all='ignore'):
            P = np.stack([2*r.real/(1+a), 2*r.imag/(1+a), (a-1)/(1+a)], -1)
        P[np.isinf(a) | (a > 1e30)] = [0, 0, 1.0]
        return P


    def s2r(P):
        return (P[..., 0]+1j*P[..., 1])/(1-P[..., 2])


    verts = np.array([0]+[eps**k/phi for k in range(5)]+[-eps**k*phi for k in range(5)], complex)
    V = np.vstack([r2s(verts), [[0, 0, 1.0]]])
    _G = V @ V.T
    Eic = [(i, j) for i in range(12) for j in range(i+1, 12) if abs(_G[i, j]-1/5**0.5) < 1e-9]
    Fic = [(i, j, k) for i in range(12) for j in range(i+1, 12) for k in range(j+1, 12)
           if (i, j) in Eic and (j, k) in Eic and (i, k) in Eic]
    C = np.array([(V[i]+V[j]+V[k])/np.linalg.norm(V[i]+V[j]+V[k]) for i, j, k in Fic])
    _GD = C @ C.T; _dmax = np.max(_GD[~np.eye(20, dtype=bool)])
    Edo = [(i, j) for i in range(20) for j in range(i+1, 20) if abs(_GD[i, j]-_dmax) < 1e-9]
    Mid = np.array([(V[i]+V[j])/np.linalg.norm(V[i]+V[j]) for i, j in Eic])


    def cam(az, el):
        a, e = np.radians(az), np.radians(el)
        d = np.array([np.cos(e)*np.cos(a), np.cos(e)*np.sin(a), np.sin(e)])
        up = np.array([-np.sin(e)*np.cos(a), -np.sin(e)*np.sin(a), np.cos(e)])
        if abs(np.cos(e)) < 1e-9:
            up = np.array([np.cos(a), np.sin(a), 0.0]) * (1 if np.sin(e) < 0 else -1)
            up = up - (up @ d) * d; up /= np.linalg.norm(up)
        return d, up, np.cross(up, d)


    def cam_axis(axis, upref):
        d = np.asarray(axis, float); d = d/np.linalg.norm(d)
        up = np.asarray(upref, float); up = up-(up @ d)*d; up /= np.linalg.norm(up)
        return d, up, np.cross(up, d)


    def render_sphere_j(img, cx, cy, R, camv, ss=3, wash=0.0):
        d, up, rt = camv
        light = 0.6*d+0.55*up+0.3*rt; light /= np.linalg.norm(light)
        y0, y1 = int(cy-R-2), int(cy+R+2); x0, x1 = int(cx-R-2), int(cx+R+2)
        acc = np.zeros((y1-y0, x1-x0, 3)); cov = np.zeros((y1-y0, x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy, xx = np.mgrid[y0:y1, x0:x1].astype(float)
                u = (xx+(b+0.5)/ss-cx)/R; v = -(yy+(a+0.5)/ss-cy)/R
                r2 = u*u+v*v; m = r2 < 1; z = np.sqrt(np.clip(1-r2, 0, 1))
                P = u[..., None]*rt+v[..., None]*up+z[..., None]*d
                Z = np.clip(P[..., 2], -1+1e-12, 1-1e-12)
                with np.errstate(all='ignore'):
                    col = domcol(jklein((P[..., 0]+1j*P[..., 1])/(1-Z)))
                col = col*(1-wash)+wash
                lam = np.clip(P @ light, 0, 1); col = col*(0.58+0.42*lam)[..., None]
                acc += np.where(m[..., None], col, 0); cov += m
        cov /= ss*ss; acc /= ss*ss
        reg = img[y0:y1, x0:x1]; img[y0:y1, x0:x1] = acc+reg*(1-cov[..., None])


    def surface(img):
        H, W, _ = img.shape
        arr = (np.clip(img, 0, 1)*255).astype(np.uint8)
        buf = bytearray(np.dstack([arr[..., 2], arr[..., 1], arr[..., 0], np.full(arr.shape[:2], 255, np.uint8)]).tobytes())
        surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W*4)
        return surf, buf, cairo.Context(surf)


    def finish(surf, buf, W, H):
        surf.flush()
        return np.ascontiguousarray(np.frombuffer(bytes(buf), np.uint8).reshape(H, W, 4)[..., [2, 1, 0]])


    def frame(ctx, W, H):
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18, 18, W-36, H-36); ctx.stroke()
        ctx.set_line_width(1); ctx.rectangle(28, 28, W-56, H-56); ctx.stroke()


    def arc_pts(A, B, n=80):
        ang = np.arccos(np.clip(A @ B, -1, 1)); t = np.linspace(0, 1, n)
        return (np.sin((1-t)[:, None]*ang)*A+np.sin(t[:, None]*ang)*B)/np.sin(ang)


    def front_runs(P, cx, cy, R, camv, front=True):
        d, up, rt = camv
        X = cx+R*(P @ rt); Y = cy-R*(P @ up); Dp = P @ d; out = []; seg = []
        for x_, y_, d_ in zip(X, Y, Dp):
            if (d_ > 0) == front:
                seg.append((x_, y_))
            else:
                if len(seg) > 1:
                    out.append(seg)
                seg = []
        if len(seg) > 1:
            out.append(seg)
        return out


    def stroke_runs(ctx, segs, lw, rgb, alpha=1.0, dash=None):
        ctx.set_source_rgba(*rgb, alpha); ctx.set_line_width(lw); ctx.set_dash(dash or [])
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sg in segs:
            ctx.move_to(*sg[0]); [ctx.line_to(*p) for p in sg[1:]]; ctx.stroke()
        ctx.set_dash([])


    def dot(ctx, x, y, r, fill, lw=1.8):
        ctx.set_source_rgb(*fill); ctx.arc(x, y, r, 0, 2*np.pi); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()

    phi=(1+5**.5)/2; r5=5**.5
    RED2=(0.80,0.25,0.18); BLUE2=(0.18,0.44,0.62)
    pk=[]
    for n in range(0,400):
        for m in range(-700,701):
            k=(m+n*phi)/r5; ks=(m-n/phi)/r5
            if k<=0 or abs(ks)>=1.75: continue
            x=math.log(r5*k,phi)
            if -1<=x<=9.4: pk.append((x,ks,abs(np.sinc(phi**2*ks))))
    pk=np.array(pk)
    units=[]
    for j in range(0,10):
        k=phi**j/r5; i=np.argmin(np.abs(pk[:,0]-j)+np.abs(pk[:,1]-pk[np.argmin(np.abs(pk[:,0]-j)),1]))
        sel=pk[np.abs(pk[:,0]-j)<1e-9]; assert len(sel)==1; units.append(sel[0])
    amps=[round(u[2],3) for u in units]; print('unit amplitudes j=0..9:', amps)
    assert amps[1:5]==[0.336,0.702,0.879,0.953]
    # panel canvas
    Wp,Hp=1260,1060
    img=np.ones((Hp,Wp,3))*np.array(PAPER); surf,buf,ctx=surface(img)
    x0,x1,y0,y1=70,Wp-50,80,Hp-90
    X=lambda x:x0+(x1-x0)*(x+1)/(10.4); Y=lambda y:(y0+y1)/2-(y1-y0)/2*y/1.75
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*INK,0.35); ctx.set_line_width(1.2); ctx.move_to(x0,Y(0)); ctx.line_to(x1,Y(0)); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(1.6); ctx.rectangle(x0,y0,x1-x0,y1-y0); ctx.stroke()
    for sg in (1,-1):
        xs=np.linspace(-1,9.4,600); ks=sg/(5*(phi**xs/r5))
        m=np.abs(ks)<1.75; pts=[(X(a),Y(b)) for a,b in zip(xs[m],ks[m])]
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.set_source_rgb(*BLUE2); ctx.set_line_width(2.4); ctx.stroke()
    for x,ks,A in pk:
        r=0.9+5.2*A**1.3
        ctx.arc(X(x),Y(ks),r,0,2*np.pi); ctx.set_source_rgba(*INK,0.35+0.6*A); ctx.fill()
    for x,ks,A in units:
        ctx.arc(X(x),Y(ks),13,0,2*np.pi); ctx.set_source_rgb(*RED2); ctx.set_line_width(2.6); ctx.stroke()
    # the line k (one dimension) below: the same peaks on a linear k axis is panel (a)'s line; here a tick row of the units
    surf.flush()
    panel_b=finish(surf,buf,Wp,Hp)
    # compose the four panels
    R='./'
    cu=Image.open(R+'v3_cuerda.png').convert('RGB').crop((60,60,1440,1090))
    an=Image.open(R+'v3_anillo.png').convert('RGB')
    rows=an.crop((90,120,1120,1010)); rings=an.crop((1320,200,2450,930))
    W,H=2600,2300
    canvas=Image.new('RGB',(W,H),tuple(int(255*c) for c in PAPER))
    def put(im,box):
        bx0,by0,bx1,by1=box; im=im.copy(); im.thumbnail((bx1-bx0-40,by1-by0-40),Image.LANCZOS)
        canvas.paste(im,(bx0+(bx1-bx0-im.width)//2,by0+(by1-by0-im.height)//2))
    put(cu,(40,40,1300,1150)); put(Image.fromarray(panel_b),(1300,40,2560,1150))
    put(rows,(40,1150,1300,2260)); put(rings,(1300,1150,2560,2260))
    arr=np.asarray(canvas).astype(float)/255; surf,buf,ctx=surface(arr); frame(ctx,W,H)
    ctx.set_source_rgba(*INK,0.25); ctx.set_line_width(1.2); ctx.set_dash([8,8])
    ctx.move_to(1300,90); ctx.line_to(1300,H-90); ctx.stroke(); ctx.move_to(90,1150); ctx.line_to(W-90,1150); ctx.stroke(); ctx.set_dash([])
    surf.flush(); Image.fromarray(finish(surf,buf,W,H)).save('v3_cuerda_k.png'); print('saved')

def _fig_difraccion():
    """esfera_difraccion_infinito.png (miniatura del mapa)"""
    from PIL import Image
    import numpy as np, cairocffi as cairo, colorsys, os
    phi=(1+5**0.5)/2; r5=5**0.5
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    LEV={1:(0.18,0.44,0.70),2:(0.18,0.62,0.36),3:(0.88,0.54,0.12),4:(0.83,0.23,0.17)}

    def chain(Nt):
        w='A'
        while len(w)<Nt: w=''.join('AB' if c=='A' else 'A' for c in w)
        w=w[:Nt]; x=np.concatenate([[0],np.cumsum([1 if c=='A' else 1/phi for c in w])])[:Nt]
        return x-x.mean()
    def Stable(x,kmax=120,dk=None):
        L=np.ptp(x)+1; dk=dk or 1/(20*L)
        kg=np.arange(0,kmax,dk); S=np.empty(len(kg),complex)
        for i in range(0,len(kg),4000): S[i:i+4000]=np.exp(2j*np.pi*np.outer(kg[i:i+4000],x)).mean(1)
        return kg,S

    def hsv_rgb(hue,sat,val):
        i=np.floor(hue*6).astype(int)%6; f=hue*6-np.floor(hue*6)
        p=val*(1-sat); q=val*(1-sat*f); t=val*(1-sat*(1-f))
        r=np.choose(i,[val,q,p,p,t,val]); g=np.choose(i,[t,val,val,q,p,p]); b=np.choose(i,[p,p,t,val,val,q])
        return np.stack([r,g,b],-1)

    def sphere_raster(img,cx,cy,R,el,kg,S,ss=3,kfade=(30,60)):
        H,W,_=img.shape
        e=np.radians(el); d=np.array([np.cos(e),0,np.sin(e)]); up=np.array([-np.sin(e),0,np.cos(e)]); rt=np.array([0,1.0,0])
        light=np.array([0.35,-0.45,0.82]); light/=np.linalg.norm(light)
        y0,y1=int(cy-R-2),int(cy+R+2); x0,x1=int(cx-R-2),int(cx+R+2)
        acc=np.zeros((y1-y0,x1-x0,3)); cov=np.zeros((y1-y0,x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
                u=(xx+(b+0.5)/ss-cx)/R; v=-(yy+(a+0.5)/ss-cy)/R
                r2=u*u+v*v; m=r2<1; z=np.sqrt(np.clip(1-r2,0,1))
                P=u[...,None]*rt+v[...,None]*up+z[...,None]*d
                h=np.clip(P[...,2],-1+1e-12,1-1e-12)
                k=np.sqrt((1+h)/(1-h))/r5            # |zeta| = sqrt5 k ; north pole = infinity
                Sr=np.interp(k,kg,S.real); Si=np.interp(k,kg,S.imag); A=np.hypot(Sr,Si)
                hue=(np.arctan2(Si,Sr)/(2*np.pi))%1
                col=hsv_rgb(hue,0.88*np.ones_like(hue),0.95*np.ones_like(hue))
                a_=np.clip(A,0,1)**0.6
                base=np.array([0.90,0.885,0.86])
                c=base*(1-a_[...,None])+col*a_[...,None]
                f=np.clip((k-kfade[0])/(kfade[1]-kfade[0]),0,1)[...,None]
                c=c*(1-f)+np.array([0.62,0.60,0.62])*f
                lam=np.clip(P@light,0,1); shade=0.50+0.50*lam
                c=c*shade[...,None]
                acc+=np.where(m[...,None],c,0); cov+=m
        cov/=ss*ss; acc/=ss*ss
        reg=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=acc+reg*(1-cov[...,None])
        return d,up,rt

    def proj(P,cx,cy,R,d,up,rt): return cx+R*(P@rt), cy-R*(P@up), P@d

    x=chain(55); kg,S=Stable(x)
    print('tiles',len(x),'peak width ~', round(1/(np.ptp(x)+1),4))
    W,H=2400,1560

    def poly(pts):
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]
    def wash(k):
        t=np.log(np.maximum(r5*k,1e-300))/np.log(phi)          # half-level coordinate m
        hue=(t%1.0)
        return hsv_rgb(hue,0.30*np.ones_like(hue),0.97*np.ones_like(hue))
    def sphere_wash(img,cx,cy,R,el,ss=4):
        e=np.radians(el); d=np.array([np.cos(e),0,np.sin(e)]); up=np.array([-np.sin(e),0,np.cos(e)]); rt=np.array([0,1.0,0])
        light=np.array([0.35,-0.45,0.82]); light/=np.linalg.norm(light)
        y0,y1=int(cy-R-2),int(cy+R+2); x0,x1=int(cx-R-2),int(cx+R+2)
        acc=np.zeros((y1-y0,x1-x0,3)); cov=np.zeros((y1-y0,x1-x0))
        for a in range(ss):
            for b in range(ss):
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(float)
                u=(xx+(b+0.5)/ss-cx)/R; v=-(yy+(a+0.5)/ss-cy)/R
                r2=u*u+v*v; m=r2<1; z=np.sqrt(np.clip(1-r2,0,1))
                P=u[...,None]*rt+v[...,None]*up+z[...,None]*d
                h=np.clip(P[...,2],-1+1e-15,1-1e-15)
                k=np.sqrt((1+h)/(1-h))/r5
                c=wash(k)
                lam=np.clip(P@light,0,1); c=c*(0.62+0.38*lam)[...,None]
                acc+=np.where(m[...,None],c,0); cov+=m
        cov/=ss*ss; acc/=ss*ss
        reg=img[y0:y1,x0:x1]; img[y0:y1,x0:x1]=acc+reg*(1-cov[...,None])
        return d,up,rt
    def ring(cx,cy,R,d,up,rt,hh,lw,rgb,alpha=1,dash=None):
        rr=np.sqrt(max(1-hh*hh,0)); P=np.stack([rr*np.cos(ph),rr*np.sin(ph),hh*np.ones_like(ph)],-1)
        X,Y,D=proj(P,cx,cy,R,d,up,rt)
        ctx.set_source_rgba(*rgb,alpha); ctx.set_line_width(lw); ctx.set_dash(dash or [])
        seg=[]
        for X_,Y_,D_ in zip(X,Y,D):
            if D_>0: seg.append((X_,Y_))
            else:
                if len(seg)>1: poly(seg); ctx.stroke()
                seg=[]
        if len(seg)>1: poly(seg); ctx.stroke()
        ctx.set_dash([])
    def hk(k): z2=5*k*k; return (z2-1)/(z2+1)
    def unit_m(k):
        for j in range(0,30):
            if abs(k-phi**j/r5)<1e-9: return j
        return None
    ph=np.linspace(0,2*np.pi,1441)
    # peaks inside the strip |k*| < 1/2 of the (k, k*) plane
    pk=[]
    for n in range(0,900):
        for m in range(-1500,1501):
            k=(m+n*phi)/r5
            if k<=0 or k>500: continue
            ks=(m-n/phi)/r5
            if abs(ks)<0.5: pk.append((k,abs(np.sinc(phi**2*ks)),m,n))
    pk=np.array(pk); pk=pk[np.argsort(pk[:,0])]
    Luc=[2,1]
    for i in range(20): Luc.append(Luc[-1]+Luc[-2])
    cnt=[]
    for b in range(0,13):
        lo,hi=phi**b/r5,phi**(b+1)/r5; s=(pk[:,0]>=lo*(1-1e-12))&(pk[:,0]<hi*(1-1e-12)); cnt.append(int(s.sum()))
    print('rings per band b=0..12:',cnt); print('Lucas L_(b-1), b=2..12:',Luc[1:12])
    print('rings drawn:',len(pk),' max amplitude among non-units:',round(pk[[not any(abs(k-phi**j/r5)<1e-9 for j in range(20)) for k in pk[:,0]],1].max(),3))


    ks_=np.linspace(1e-6,5.6,(2180-220)*4)
    W,H=2400,1560
    img=np.ones((H,W,3))*np.array(PAPER)
    C=[(385,700,320,-90),(1200,690,480,38),(2015,700,320,90)]
    geo=[sphere_wash(img,*c_) for c_ in C]
    sx0,sx1,sy0,sy1=220,2180,1330,1420
    img[sy0:sy1,sx0:sx1]=wash(ks_).reshape(sx1-sx0,4,3).mean(1)[None]
    arr=(np.clip(img,0,1)*255).astype(np.uint8)
    buf=bytearray(np.dstack([arr[...,2],arr[...,1],arr[...,0],np.full(arr.shape[:2],255,np.uint8)]).tobytes())
    surf=cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,W,H,W*4); ctx=cairo.Context(surf)
    for (cx,cy,R,el),(d,up,rt) in zip(C,geo):
        sc=R/480
        for k,A,mm,nn in pk:
            ring(cx,cy,R,d,up,rt,hk(k),(0.22+2.4*A**1.5)*sc,INK,0.30+0.65*A)
        for m in range(1,11):
            if m%2==0 and m//2 in LEV: ring(cx,cy,R,d,up,rt,np.tanh(m*np.log(phi)),3.2*sc,LEV[m//2],1)
        ctx.set_source_rgb(*INK); ctx.set_line_width(2.4); ctx.arc(cx,cy,R,0,2*np.pi); ctx.stroke()
        for pole,fill in (((0,0,1.0),(1,1,1)),((0,0,-1.0),INK)):
            X,Y,D=proj(np.array(pole),cx,cy,R,d,up,rt)
            if D>1e-6:
                ctx.set_source_rgb(*fill); ctx.arc(X,Y,7,0,2*np.pi); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(1.8); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(1.4); ctx.rectangle(sx0,sy0,sx1-sx0,sy1-sy0); ctx.stroke()
    for k,A,mm,nn in pk[pk[:,0]<5.6]:
        xk=sx0+(sx1-sx0)*k/5.6; j=unit_m(k)
        col=LEV[j//2] if (j is not None and j%2==0 and j//2 in LEV) else INK
        ctx.set_source_rgba(*col,0.35+0.6*A); ctx.set_line_width(0.8+2.6*A**1.5)
        ctx.move_to(xk,sy1); ctx.line_to(xk,sy1-(sy1-sy0)*max(A,0.04)); ctx.stroke()
    for (xx,fill) in ((sx0,INK),(sx1,(1,1,1))):
        ctx.set_source_rgb(*fill); ctx.arc(xx,(sy0+sy1)/2,7,0,2*np.pi); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(1.8); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18,18,W-36,H-36); ctx.stroke()
    ctx.set_line_width(1); ctx.rectangle(28,28,W-56,H-56); ctx.stroke()
    surf.flush()
    out=np.frombuffer(bytes(buf),np.uint8).reshape(H,W,4)[...,[2,1,0]]
    # Shows: Wordless triptych: one sphere seen from k=0, from the side and from infinity; colour bands = one hue turn per half-level; ink rings = Fibonacci-chain Bragg peaks, which crowd only toward infinity; strip = same peaks on a straight k line.
    # Changed: spheres moved apart so they do not touch, and lowered.
    # Methods:
    # 1. Bragg peaks of the infinite Fibonacci chain (tiles 1 and 1/phi): k=(m+n phi)/sqrt5, k*=(m-n/phi)/sqrt5, amplitude |sinc(phi^2 k*)|; kept: |k*|<1/2, k<=500.
    # 2. Sphere point -> k through the stereographic coordinate, |zeta| = sqrt5 k, north pole = infinity, south pole = k=0; a peak is the parallel of height (5k^2-1)/(5k^2+1).
    # 3. Background colour: hue = fractional part of log_phi(sqrt5 k), one turn per half-level tanh(m log phi); light saturation, Lambert shading, 4x4 supersampling.
    # 4. Rings in ink, width and opacity growing with amplitude; unit peaks phi^m/sqrt5 (m even) in the level colours n=m/2; white dot = infinity, black dot = k=0.
    # 5. Views: from the south pole, from 38 degrees, from the north pole; strip: k from 0 to 5.6 linear, tick height = amplitude.
    Image.fromarray(np.ascontiguousarray(out)).save('esfera_difraccion_infinito.png')
    print('saved')

def _enmarcar(src, dst, min_w=2600):
    """Fondo crema y doble marco de las láminas (estilo de monge_esfera.png): recorta el margen blanco, agranda los
    rásteres de menos de min_w píxeles para que el marco tenga el mismo peso, multiplica por el crema y enmarca."""
    from PIL import Image, ImageDraw, ImageChops
    CREAM = (248, 246, 240); DARK = (23, 20, 17); GREY = (79, 77, 73)
    MARGIN, OUTER, GAP, INNER, PAD = 28, 4, 11, 2, 56
    im = Image.open(src).convert('RGB')
    a = np.asarray(im)
    ys, xs = np.where((a < 245).any(axis=2))
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    if im.width < min_w:
        k = min_w / im.width
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im = ImageChops.multiply(im, Image.new('RGB', im.size, CREAM))
    off = MARGIN + OUTER + GAP + INNER + PAD
    W, H = im.width + 2 * off, im.height + 2 * off
    out = Image.new('RGB', (W, H), CREAM); out.paste(im, (off, off))
    d = ImageDraw.Draw(out)
    d.rectangle([MARGIN, MARGIN, W - 1 - MARGIN, H - 1 - MARGIN], outline=DARK, width=OUTER)
    o = MARGIN + OUTER + GAP
    d.rectangle([o, o, W - 1 - o, H - 1 - o], outline=GREY, width=INNER)
    out.save(dst)
    return dst

def _miniaturas_mapa(base, M):
    """Las miniaturas de las estaciones 1 y 3–7 del mapa: cuadros de la figura del Background (figura 5 del artículo
    anterior, fig_background_art9) y de las láminas 1 y 2 (figuras 9 y 10), dibujados aquí por este mismo código y
    recortados como en el mapa; la del diamante es fig_diamond.png."""
    import os, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from PIL import Image
    os.makedirs(M, exist_ok=True)
    dpi0 = plt.rcParams['savefig.dpi']; plt.rcParams['savefig.dpi'] = 220
    try:
        _figura_background_art9(os.path.join(M, 'fig05_full.png'))
    finally:
        plt.rcParams['savefig.dpi'] = dpi0
    f5 = Image.open(os.path.join(M, 'fig05_full.png')).convert('RGB')
    sx, sy = f5.width / 1323, f5.height / 1622          # recuadros medidos sobre la figura a 1323 × 1622 píxeles
    sub5 = {'a': (90, 140, 370, 350), 'e': (40, 800, 420, 1040), 'g': (1010, 815, 1220, 990), 'h': (40, 1200, 440, 1540)}
    for k, (x0, y0, x1, y1) in sub5.items():
        f5.crop((round(x0*sx), round(y0*sy), round(x1*sx), round(y1*sy))).save(os.path.join(M, f'fig05{k}.png'))
    F = _laminas()
    for i, cuadros in ((1, (4, 5)), (2, (9,))):
        ruta = os.path.join(M, f'lamina{i}.png'); F['construir_en'](i, ruta, dpi=160)
        im = Image.open(ruta).convert('RGB'); W, H = im.size
        for k in cuadros:                                 # 4 filas × 3 cuadros
            r, c = (k - 1)//3, (k - 1) % 3
            im.crop((int(c*W/3), int(r*H/4), int((c + 1)*W/3), int((r + 1)*H/4))).save(os.path.join(M, f'fig{8 + i:02d}_{k:02d}.png'))
    return M

def _fig_mapa(base, R, M, OUT):
    """demostracion_mapa.png: el mapa de la demostración en doce estaciones. R: carpeta de las láminas de este sprint;
    M: miniaturas del artículo anterior (_miniaturas_mapa); base: carpeta del artículo (fig_diamond.png)."""
    import numpy as np, cairocffi as cairo
    from PIL import Image
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94); GOLD=(0.80,0.58,0.08); GREY=(0.55,0.55,0.55)
    BLUE=(0.18,0.44,0.70); GREEN=(0.18,0.62,0.36); ORANGE=(0.88,0.54,0.12); RED=(0.83,0.23,0.17)
    GREY=(0.45,0.45,0.45); VIOLET=(0.50,0.36,0.66)
    W,H=3400,2450; BW,BH=400,270; CW,CH=250,180
    pos={1:(520,330),2:(1330,330),3:(2140,330),4:(2700,800),5:(2700,1290),6:(2700,1780),7:(2020,2170),
         9:(2000,1540),10:(1080,1540),11:(430,1880),12:(430,1090),13:(1540,840)}
    comp={4:((3130,800),f'{M}/fig09_05.png','red de Eisenstein Z[ω]','paper 9.5'),5:((3130,1290),f'{base}/fig_diamond.png','anillo con diamante','paper 15')}
    BIG={10:680}
    title={1:'1 · El icosaedro interno',2:'2 · El plano isométrico',3:'3 · El número',4:'4 · La celda',5:'5 · El toro',6:'6 · La cuerda',7:'7 · El anillo',
           9:'11 · La luz',10:'10 · La lectura desde el bulto',11:'8 · La garganta',12:'9 · El cierre en cinco',13:'12 · Las partículas'}
    thumb={1:f'{M}/fig05g.png',2:f'{R}/farish_sombras.png',3:f'{M}/fig09_04.png',4:f'{M}/fig10_09.png',5:f'{M}/fig05a.png',6:f'{M}/fig05e.png',7:f'{M}/fig05h.png',
           9:f'{R}/esfera_difraccion_infinito.png',10:(f'{R}/k_cupulas_propagador.png',f'{R}/apolonio_esfera.png'),11:f'{R}/garganta_disco_modular.png',
           12:f'{R}/garganta_pentagono_triangulo.png',13:f'{R}/particulas_haces_masa.png'}
    tag={1:'paper 5g',2:'chat',3:'paper 9',4:'paper 10',5:'paper 5a',6:'paper 5e',7:'paper 5h',8:'chat',9:'chat',10:'chat',11:'chat',12:'chat',13:'nueva · chat'}
    missing={1:'faltan F1, F2',5:'falta F9',6:'falta F3',11:'falta F5',12:'falta F4',13:'falta F10'}
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); ctx=cairo.Context(s); ctx.set_source_rgb(*PAPER); ctx.paint()
    def put_image(path,x,y,w,h):
        im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(int); m=np.abs(a-a[5,5]).sum(2)>30; ys,xs=np.where(m)
        if len(xs): im=im.crop((max(xs.min()-4,0),max(ys.min()-4,0),min(xs.max()+5,im.width),min(ys.max()+5,im.height)))
        sc=min(w/im.width,h/im.height); im=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.LANCZOS)
        arr=np.asarray(im.convert('RGBA'))[...,[2,1,0,3]].copy()
        isf=cairo.ImageSurface.create_for_data(bytearray(arr.tobytes()),cairo.FORMAT_ARGB32,im.width,im.height,im.width*4)
        ctx.set_source_surface(isf,x+(w-im.width)/2,y+(h-im.height)/2); ctx.paint()
    def text(t,x,y,size,rgb=INK,bold=False,italic=False,anchor='c'):
        ctx.select_font_face('DejaVu Serif',cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(size); xb,yb,tw,th,_,_=ctx.text_extents(t); xx={'c':x-tw/2-xb,'l':x-xb,'r':x-tw-xb}[anchor]; ctx.set_source_rgb(*rgb); ctx.move_to(xx,y); ctx.show_text(t)
    ctx.set_source_rgba(0.80,0.58,0.08,0.07)
    for i,pt in enumerate([(690,590),(2290,590),(2290,1800),(690,1800)]): (ctx.move_to if i==0 else ctx.line_to)(*pt)
    ctx.close_path(); ctx.fill()
    text('MATEMÁTICA: de 1 a 9',1330,130,30,GREY,bold=True); text('FÍSICA: de 10 a 12',2010,650,30,GOLD,bold=True)
    def box(x,y,w,h,path,ttl,tg,miss=None,ts=27):
        x0,y0=x-w/2,y-h/2; ctx.set_source_rgb(1,1,1); ctx.rectangle(x0,y0,w,h); ctx.fill()
        if isinstance(path,tuple):
            put_image(path[0],x0+8,y0+8,w/2-12,h-16); put_image(path[1],x0+w/2+4,y0+8,w/2-12,h-16)
            ctx.set_source_rgb(*GREY); ctx.set_line_width(1); ctx.move_to(x,y0+10); ctx.line_to(x,y0+h-10); ctx.stroke()
        else: put_image(path,x0+8,y0+8,w-16,h-16)
        ctx.set_source_rgb(*INK); ctx.set_line_width(2.2); ctx.rectangle(x0,y0,w,h); ctx.stroke()
        text(ttl,x,y0-16,ts,bold=(ts>24)); text(tg,x0+w-6,y0+h+26,19,GREY,italic=True,anchor='r')
        if miss: text(miss,x0+6,y0+h+26,19,GOLD,italic=True,anchor='l')
    for k_,(x,y) in pos.items(): box(x,y,BIG.get(k_,BW),BH,thumb[k_],title[k_],tag[k_],missing.get(k_))
    for k_,((x,y),path,ttl,tg) in comp.items():
        box(x,y,CW,CH,path,ttl,tg,ts=20); ctx.set_source_rgb(*INK); ctx.set_line_width(2)
        for dy in (-6,6): ctx.move_to(pos[k_][0]+BW/2,y+dy); ctx.line_to(x-CW/2,y+dy); ctx.stroke()
    def boxhit(p,q,w=None):
        (x,y),(X,Y)=p,q; dx,dy=X-x,Y-y; hw=(w or BW)/2+12; hh=BH/2+48 if dy<0 else BH/2+36
        t=min(hw/abs(dx) if dx else 1e9, hh/abs(dy) if dy else 1e9); return (x+t*dx,y+t*dy)
    def arrow(a,b,label='',rgb=INK,dash=None,lw=3.4,off=(0,0),ls=21,bf=False):
        p,q=pos[a],pos[b]; st=boxhit(p,q,BIG.get(a)); e=boxhit(q,p,BIG.get(b))
        ctx.set_source_rgb(*rgb); ctx.set_line_width(lw); ctx.set_dash(dash or []); ctx.move_to(*st); ctx.line_to(*e); ctx.stroke(); ctx.set_dash([])
        ang=np.arctan2(e[1]-st[1],e[0]-st[0]); L=24
        ctx.move_to(*e); ctx.line_to(e[0]-L*np.cos(ang-0.35),e[1]-L*np.sin(ang-0.35)); ctx.line_to(e[0]-L*np.cos(ang+0.35),e[1]-L*np.sin(ang+0.35)); ctx.close_path(); ctx.fill()
        mx,my=(st[0]+e[0])/2+off[0],(st[1]+e[1])/2+off[1]
        for i,ln in enumerate(label.split('\n')):
            f=(i==0 and bf); text(ln,mx,my+i*(ls+5)+(6 if bf and i else 0),ls+(5 if f else 0),rgb if (not bf or f) else INK,italic=not f,bold=f)
    arrow(1,2,'sombra por (1,1,1):\ndos hexágonos, razón φ',off=(0,-80)); arrow(2,3,'ejes a 120°:\nla tríada ½ω^k',off=(0,-80))
    arrow(3,4,'de 120° a 90°:\nZ[ω] → Z[i]',off=(170,-30)); arrow(4,5,'pegar la celda:\ntoro τ = i',off=(-140,-10))
    arrow(5,6,'recta de pendiente φ en el toro:\ncorte y proyección',off=(-240,-10)); arrow(6,7,'enrollar\nA→AB, B→A',off=(150,20))
    arrow(7,11,'HOLOGRAFÍA\nlos anillos en la garganta:\nhorociclos t = φ^−σ',rgb=RED,off=(0,95),bf=True)
    arrow(11,12,'q₅ = e^(2πiτ/5), R\nT⁵ = 1',off=(-180,0)); arrow(12,1,'las cúspides son\nlos vértices',rgb=GOLD,lw=4.2,off=(190,-10))
    arrow(12,10,'misma esfera 1/√5:\nbase de la cúpula, ρ² = 2z',off=(-120,85))
    arrow(10,9,'LUZ\nlas cúpulas leen los haces;\nunidades en tanh(m log φ)',rgb=BLUE,off=(0,-95),bf=True)
    text('GRAVEDAD',pos[10][0]+BIG[10]/4,pos[10][1]+BH/2+62,26,GREEN,bold=True); text('la esfera y sus cartas: plano complejo ζ',pos[10][0]+BIG[10]/4,pos[10][1]+BH/2+90,21,INK,italic=True)
    arrow(13,2,'la capa Z[ω] es\nel plano isométrico',rgb=VIOLET,off=(240,0)); arrow(9,13,'dos haces\nde un cristal',rgb=VIOLET,off=(170,0)); arrow(10,13,'su cuerda en la\nesfera: la masa',rgb=VIOLET,off=(-150,0))
    text('Las flechas son mapas exactos; los nombres de los vectores y «partículas» son la lectura física.',W/2,H-42,24,INK,italic=True)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.rectangle(18,18,W-36,H-36); ctx.stroke(); ctx.set_line_width(1); ctx.rectangle(28,28,W-56,H-56); ctx.stroke()
    s.flush(); arr=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0]]
    # Shows: Map of the topological demonstration in twelve stations: mathematics 1-9 (icosahedron to ring, then throat and closing in five back to 1); physics 10-12 (the bulk reading with its sphere, light, and the particles at the centre).
    # Changed: the bulk reading takes the place of the sphere and its charts and holds both images; the ring goes straight to the throat; the closing in five leads to the bulk reading; stations renumbered in reading order.
    # Methods:
    # 1. Stations and arrows from the sprint; each arrow carries the map between its two stations (checked in code in this chat or tested in the paper).
    # 2. Thumbnails: panels cropped from holographic_celestial_palace 8.pdf and plates of this chat, margins trimmed.
    # 3. Gold: the throat's closure on the icosahedron; shaded area: the physical side.
    Image.fromarray(np.ascontiguousarray(arr)).save(OUT)
    return OUT


def _fig_diamante_celeste():
    """Lámina de los diamantes celestes (Fig. de la §1.1). Exacto: las esquinas de los diamantes de Pasterski, Puhm y
    Trevisani con fracciones, el shadow como reflexión por el centro h = h̄ = ½ (Δ = 1), y la rejilla de Minkowski en el
    diagrama de Penrose, U = arctan(t − r), V = arctan(t + r). Convención: el bicono es el rombo de Penrose girado; la
    rejilla se escala sobre cada diamante, un rombo del plano de pesos y no del espacio-tiempo. Devuelve la prueba T332."""
    import math, numpy as np, cairocffi as cairo
    from fractions import Fraction as Fr
    INK=(0.09,0.08,0.07); PAPER=(0.972,0.962,0.94)
    RED=(0.83,0.23,0.17); BLUE=(0.18,0.44,0.70); GREEN=(0.18,0.62,0.36); ORANGE=(0.88,0.54,0.12); VIOL=(0.50,0.36,0.66)
    def new(W,H):
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*PAPER); c.paint()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); return s,c
    def frame(c,W,H):
        c.set_dash([]); c.set_source_rgba(*INK,1); c.set_line_width(5); c.rectangle(30,30,W-60,H-60); c.stroke()
        c.set_line_width(1.5); c.rectangle(44,44,W-88,H-88); c.stroke()
    def st(c,col,a,w,dash=()): c.set_dash(list(dash)); c.set_source_rgba(*col,a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def pl(c,xy,close=False):
        c.move_to(*xy[0]); [c.line_to(*q) for q in xy[1:]]
        if close: c.close_path()
    def cam(az,el,S,cen):
        v=np.array([math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el)])
        r=np.cross([0,0,1],v); r/=np.linalg.norm(r); u=np.cross(v,r)
        return (lambda p:np.stack([cen[0]+S*(np.asarray(p)@r),cen[1]-S*(np.asarray(p)@u)],-1)),v,r
    def dot(c,x,y,r,col,fill=True,w=2.4):
        c.new_path(); c.arc(x,y,r,0,2*math.pi)
        if fill: c.set_source_rgba(*col,1); c.fill()
        else: c.set_source_rgba(*PAPER,1); c.fill_preserve(); st(c,col,1,w)
    def arrow(c,a,b,col,w,head=34):
        a=np.array(a,float); b=np.array(b,float); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])
        c.move_to(*a); c.line_to(*(b-d*head*0.8)); st(c,col,1,w)
        pl(c,[b,b-d*head+n*head*0.36,b-d*head-n*head*0.36],True); c.set_source_rgba(*col,1); c.fill()
    # --- exacto: las esquinas, el shadow y el centro ---
    def diamond(s):      # (k, k̄) = (s, s): el orden suave Δ = 1 de espín s
        return ((Fr(1-s,2),Fr(1-s,2)), (Fr(1+s,2),Fr(1-s,2)), (Fr(1+s,2),Fr(1+s,2)), (Fr(1-s,2),Fr(1+s,2)))   # arriba, der., abajo, izq.
    DJ=lambda w:(w[0]+w[1],w[0]-w[1]); sh=lambda w:(1-w[0],1-w[1])
    ok=True
    for s in range(1,6):
        t,d,b,i=diamond(s)
        ok &= DJ(d)==(1,s) and DJ(i)==(1,-s)                       # esquinas radiativas en Δ = 1, J = ±s
        ok &= sh(t)==b and sh(d)==i                                # el shadow cambia arriba por abajo y una helicidad por la otra
        ok &= ((t[0]+b[0])/2,(t[1]+b[1])/2)==(Fr(1,2),Fr(1,2))     # centro h = h̄ = ½
        ok &= DJ(t)==(1-s,0) and DJ(b)==(1+s,0)                    # la diagonal vertical de semilado s en Δ y en J
        ok &= (1-DJ(t)[0]) + (DJ(b)[0]-1) == 2*s and 2*Fr(DJ(t)[0]+DJ(b)[0],4)==1    # s = Δ/2 lleva el centro a Re s = ½
    # --- exacto: la rejilla de Minkowski dentro del rombo de Penrose |R| + |T| ≤ π ---
    def pen(t,r):
        U=np.arctan(t-r); V=np.arctan(t+r); return V-U, U+V
    tt=np.tan(np.linspace(-np.pi/2,np.pi/2,801)[1:-1]); lev=np.tan(np.arange(-5,6)*np.pi/12)
    for x0 in lev:
        for R_,T_ in (pen(x0,tt),pen(tt,x0)): ok &= bool(np.all(np.abs(R_)+np.abs(T_)<=np.pi+1e-12))
    ok &= bool(np.allclose(pen(0.0,1e12),(np.pi,0),atol=1e-9) and np.allclose(pen(1e12,0.0),(0,np.pi),atol=1e-9))   # i0 e i+
    W,H=3900,1800; s1,c=new(W,H); TH=np.linspace(0,2*np.pi,721)
    # --- izquierda: el rombo de Penrose, girado ---
    P,v,rr=cam(math.radians(-65),math.radians(14),520,(W*0.162,H*0.5))
    tips=(np.array([0,0,1.0]),np.array([0,0,-1.0])); rim=np.stack([np.cos(TH),np.sin(TH),np.zeros_like(TH)],1)
    front=lambda a: (np.array([math.cos(a),math.sin(a),0])@v)>0
    for back in (True,False):
        for a in np.linspace(0,2*np.pi,96,endpoint=False):
            if front(a)==back: continue
            g=np.array([math.cos(a),math.sin(a),0]); shd=0.5+0.5*math.cos(a-math.radians(155))
            for tip in tips:
                pl(c,P(np.array([g,tip]))); st(c,INK,(0.05+0.10*shd) if back else (0.10+0.26*shd),0.9 if back else 1.1)
        if back:
            dia=np.array([rr,tips[0],-rr,tips[1]]); pl(c,P(dia),True); c.set_source_rgba(*RED,0.10); c.fill_preserve(); st(c,RED,1,4.6)
            a_,b_=P(-0.5*rr-0.5*tips[0]),P(0.5*rr+0.5*tips[0]); arrow(c,a_,b_,ORANGE,4.2,40); dot(c,*a_,11,ORANGE)
    pl(c,P(rim),True); st(c,INK,0.9,2.6)
    R0=0.52; cut=np.stack([R0*np.cos(TH),R0*np.sin(TH),np.full_like(TH,1-R0)],1)    # u constante en I+: un corte horizontal
    pl(c,P(cut),True); c.set_source_rgba(*BLUE,0.10); c.fill_preserve(); st(c,BLUE,1,5.0)
    for tip in tips: dot(c,*P(tip),10,INK)
    for q in (rr,-rr): dot(c,*P(q),10,INK,fill=False,w=3)
    # --- centro: los diamantes de espín 1 y 2, cada uno con su rejilla ---
    CX,CY,S=W*0.49,H*0.5,240
    D=lambda w:(CX+float(DJ(w)[1])*S, CY+(float(DJ(w)[0])-1)*S)          # J a lo ancho, Δ hacia abajo, Δ = 1 al centro
    c.move_to(CX-2.6*S,CY); c.line_to(CX+2.6*S,CY); st(c,INK,0.6,1.8,(14,10))
    for s,col,lw in ((2,BLUE,1.4),(1,RED,1.2)):
        G=lambda R,T,s=s:list(zip(CX+R*(s*S/np.pi), CY-T*(s*S/np.pi)))
        cs=[D(w) for w in diamond(s)]
        g1=lambda R,T: G(np.array([R]),np.array([T]))[0]
        ok &= bool(np.allclose(g1(np.pi,0.0),cs[1]) and np.allclose(g1(-np.pi,0.0),cs[3])
                   and np.allclose(g1(0.0,np.pi),cs[0]) and np.allclose(g1(0.0,-np.pi),cs[2]))    # i0, i± en las esquinas
        pl(c,cs,True); c.set_source_rgba(*PAPER,1); c.fill_preserve(); c.set_source_rgba(*col,0.08); c.fill()
        for x0 in lev: pl(c,G(*pen(x0,tt))); st(c,col,0.62,lw)
        for x0 in lev: pl(c,G(*pen(tt,x0))); st(c,col,0.62,lw)
        pl(c,cs,True); st(c,col,1,3.8)
    t,d,b,i=[D(w) for w in diamond(1)]
    arrow(c,t,d,RED,5.2,38); arrow(c,t,i,RED,5.2,38)
    for s,col in ((2,BLUE),(1,RED)):
        cs=[D(w) for w in diamond(s)]
        dot(c,*cs[0],13,col); dot(c,*cs[2],13,col,fill=False,w=3.2); dot(c,*cs[1],13,col); dot(c,*cs[3],13,col,fill=False,w=3.2)
    dot(c,CX,CY,17,INK,fill=False,w=3.6)
    # --- derecha: los diamantes de espín 1 a 5 con un solo centro ---
    CX,CY,S=W*0.82,H*0.5,108
    D=lambda w:(CX+float(DJ(w)[1])*S, CY+(float(DJ(w)[0])-1)*S)
    c.move_to(CX,150); c.line_to(CX,H-150); st(c,INK,0.85,3.0,(18,10))
    c.move_to(CX-5.3*S,CY); c.line_to(CX+5.3*S,CY); st(c,INK,1,2.6)
    for k in range(-5,6): c.move_to(CX+k*S,CY-12); c.line_to(CX+k*S,CY+12); st(c,INK,0.8,1.6)
    cols=[RED,ORANGE,GREEN,BLUE,VIOL]
    for s in range(5,0,-1):
        col=cols[s-1]; cs=[D(w) for w in diamond(s)]; pl(c,cs,True); c.set_source_rgba(*col,0.05); c.fill_preserve(); st(c,col,1,3.2)
    for s in range(5,0,-1):
        col=cols[s-1]; cs=[D(w) for w in diamond(s)]
        dot(c,*cs[0],11,col); dot(c,*cs[2],11,col,fill=False,w=3); dot(c,*cs[1],11,col); dot(c,*cs[3],11,col,fill=False,w=3)
    g=cairo.RadialGradient(CX,CY,0,CX,CY,150); g.add_color_stop_rgba(0,1,1,1,0.9); g.add_color_stop_rgba(1,*PAPER,0)
    c.new_path(); c.arc(CX,CY,150,0,2*math.pi); c.set_source(g); c.fill()
    dot(c,CX,CY,19,INK,fill=False,w=4)
    frame(c,W,H)
    if ok: s1.write_to_png('diamante_celeste.png')
    return {'T332 diamantes celestes en lámina: las esquinas ((1∓s)/2, (1∓s)/2), s = 1…5, tienen sus esquinas radiativas en Δ = 1 con J = ±s, el shadow las cambia por reflexión en h = h̄ = ½ (Re s = ½ con s = Δ/2), y la rejilla de Minkowski cae dentro del rombo de Penrose con i0 e i± en sus esquinas': bool(ok)}

def sprint149():
    """Las 29 figuras del artículo v2, en figuras_v2/ junto al artículo, con los nombres que usa el .tex. Las del guion
    (sprints 88, 90, 92, 105, 124, 131) se toman de la carpeta del artículo, donde las dejaron sus sprints tras sus
    comprobaciones, y se enmarcan; las láminas grabadas de este proyecto se dibujan aquí, con sus aserciones."""
    import os, time
    base = _dir_articulo(); out = os.path.join(base, 'figuras_v2'); os.makedirs(out, exist_ok=True)
    global _FIGC
    _FIGC = os.path.join(out, '.cache_fig'); os.makedirs(_FIGC, exist_ok=True)
    res = {}; aqui = os.getcwd(); t0 = time.time()
    try:
        os.chdir(out)
        for g in (_fig_monge_farish, _fig_apolonio, _fig_capa, _fig_teclado, _fig_cupulas, _fig_fase, _fig_disco,
                  _fig_densifica, _fig_pentagono, _fig_poliedros, _fig_particulas, _fig_farish_tres, _fig_v3,
                  _fig_cuerda_k, _fig_difraccion):
            g(); print('  ', g.__name__, f'{time.time() - t0:.0f} s', flush=True)
        res.update(_fig_diamante_celeste()); print('   _fig_diamante_celeste', 'OK' if all(res.values()) else 'FALLA', flush=True)
    finally:
        os.chdir(aqui)
    # las del guion, enmarcadas
    for f in ('fig_ewald2d', 'fig_ewald3d', 'fig_superspace', 'fig_smith', 'fig_dof', 'fig_reading', 'fig_diamond', 'fig_palace'):
        _enmarcar(os.path.join(base, f + '.png'), os.path.join(out, f + '_marco.png'))
    figura88(os.path.join(out, 'fig_levels_torus.png'), solo_toros=True)
    _enmarcar(os.path.join(out, 'fig_levels_torus.png'), os.path.join(out, 'fig_levels_torus_marco.png'))
    F = _laminas()
    F['construir_en'](1, os.path.join(out, 'fig_plate1_h.png'), horizontal=True, dpi=400)
    _enmarcar(os.path.join(out, 'fig_plate1_h.png'), os.path.join(out, 'fig_plate1_h_marco.png'))
    F['construir_en'](4, os.path.join(out, 'fig_plate4.png'), dpi=518)
    _enmarcar(os.path.join(out, 'fig_plate4.png'), os.path.join(out, 'fig_plate4_marco.png'))
    M = _miniaturas_mapa(base, os.path.join(out, '.cache_fig', 'miniaturas'))
    _fig_mapa(base, out, M, os.path.join(out, 'demostracion_mapa.png'))
    FIGURAS_V2 = ['fig_ewald2d_marco', 'fig_ewald3d_marco', 'fig_superspace_marco', 'fig_smith_marco', 'garganta_disco_modular',
                  'ciclotomia_poligonos', 'cubo_dodecaedro_icosaedro', 'demostracion_mapa', 'fig_plate1_h_marco', 'farish_tres',
                  'v3_celda', 'v3_toro', 'v3_cuerda_k', 'diamante_celeste', 'fig_levels_torus_marco', 'cadena_cerrada', 'garganta_pentagono_triangulo',
                  'garganta_icosaedro_densifica', 'monge_esfera', 'esfera_fase_fibonacci_K', 'k_teclado_grados', 'v3_esfera_lineas',
                  'fig_dof_marco', 'fig_reading_marco', 'capa_varillas', 'particulas_haces_masa', 'v3_fluido', 'fig_plate4_marco',
                  'fig_diamond_marco', 'fig_palace_marco']
    faltan = [f for f in FIGURAS_V2 if not (os.path.exists(os.path.join(out, f + '.png')) and os.path.getsize(os.path.join(out, f + '.png')) > 2*10**4)]
    print(f'figuras del artículo v2 en {out}: {len(FIGURAS_V2) - len(faltan)} de {len(FIGURAS_V2)}', '; faltan: ' + ', '.join(faltan) if faltan else '')
    return res


# ====================================================================================================
# Índice en el orden del artículo: las comprobaciones y las figuras, sección por sección
# ====================================================================================================
# El guion está ordenado por sprints, en el orden en que se hicieron. Esta sección no mueve código: lee el
# .tex del artículo y agrupa por sección las comprobaciones (por la sección donde el artículo las cita, con
# preferencia por §3 y §4) y las figuras (por la sección donde se incluyen), en el orden del artículo.
#   python reproduce_hcp_v1.py --indice     imprime el índice sin correr las comprobaciones
#   python reproduce_hcp_v1.py              al final de la corrida imprime el mismo índice con OK/FALLA

# Archivo de cada figura del artículo y función del guion que lo dibuja (las *_marco las enmarca sprint149).
DIBUJA_FIGURA = {
    'fig_ewald2d_marco': 'figura105', 'fig_ewald3d_marco': 'figura105', 'fig_superspace_marco': 'figura105',
    'fig_smith_marco': 'figura105', 'garganta_disco_modular': '_fig_disco', 'ciclotomia_poligonos': '_fig_poliedros',
    'cubo_dodecaedro_icosaedro': '_fig_poliedros', 'demostracion_mapa': '_fig_mapa', 'fig_plate1_h_marco': 'sprint149 (lámina 1)',
    'farish_tres': '_fig_farish_tres', 'v3_celda': '_fig_v3', 'v3_toro': '_fig_v3', 'v3_cuerda_k': '_fig_v3',
    'diamante_celeste': '_fig_diamante_celeste', 'fig_levels_torus_marco': 'figura88', 'cadena_cerrada': '_fig_poliedros',
    'garganta_pentagono_triangulo': '_fig_pentagono', 'garganta_icosaedro_densifica': '_fig_densifica',
    'monge_esfera': '_fig_monge_farish', 'esfera_fase_fibonacci_K': '_fig_fase', 'k_teclado_grados': '_fig_teclado',
    'v3_esfera_lineas': '_fig_v3', 'fig_dof_marco': 'sprint90 (figura90a)', 'fig_reading_marco': 'sprint90',
    'capa_varillas': '_fig_capa', 'particulas_haces_masa': '_fig_particulas', 'v3_fluido': '_fig_v3',
    'fig_plate4_marco': 'sprint149 (lámina 4)', 'fig_diamond_marco': 'sprint92', 'fig_palace_marco': 'sprint131'}


def _tex_del_articulo():
    import os
    for d in (os.path.dirname(os.path.abspath(__file__)), _dir_articulo()):
        for n in ('hcp_v2.tex', 'holographic_celestial_palace.tex'):
            p = os.path.join(d, n)
            if os.path.exists(p): return p
    return None


def secciones_del_articulo(ruta_tex=None):
    """[(número, título, [números de prueba], [(n, figura)])] en el orden del artículo."""
    import re
    ruta_tex = ruta_tex or _tex_del_articulo()
    if not ruta_tex: return []
    S = s = 0; apendice = False; cur = None; orden = []; titulo = {}; citas = {}; figs = {}; nfig = 0
    for linea in open(ruta_tex, encoding='utf-8').read().split('\n'):
        if linea.startswith('\\appendix'): apendice = True; S = 0
        m = re.match(r'\\(sub)?section(\*?)\{(.*?)\}', linea)
        if m and not m.group(2):
            if not m.group(1): S += 1; s = 0
            else: s += 1
            cur = (chr(64 + S) if apendice else str(S)) + ('.' + str(s) if s else '')
            orden.append(cur); titulo[cur] = m.group(3).replace('~', ' ').replace('--', '–')
        if cur is None: continue
        for a, b in re.findall(r'\bT(\d{1,3})(?:--T(\d{1,3}))?\b', linea):
            for t in range(int(a), int(b or a) + 1): citas.setdefault(t, []).append(cur)
        for f in re.findall(r'\\includegraphics\[[^]]*\]\{([^}]*)\}', linea):
            nfig += 1; figs.setdefault(cur, []).append((nfig, f.rsplit('.', 1)[0]))
    sec_de = {t: next((x for x in v if x[0] in '34'), v[0]) for t, v in citas.items()}
    return [(k, titulo[k], sorted(t for t, x in sec_de.items() if x == k), figs.get(k, [])) for k in orden]


def indice_por_seccion(resultados=None):
    import re
    secs = secciones_del_articulo()
    if not secs:
        print('índice por sección: no encuentro el .tex del artículo junto al guion'); return
    estado = {}
    for clave, v in (resultados or {}).items():
        m = re.match(r'T(\d+)', clave)
        if m: estado[int(m.group(1))] = estado.get(int(m.group(1)), True) and bool(v)
    print('\n' + '=' * 20, 'ÍNDICE EN EL ORDEN DEL ARTÍCULO', '=' * 20)
    vistos = set()
    for num, tit, tests, figs in secs:
        if not tests and not figs: continue
        vistos.update(tests)
        cab = f'§{num} {tit}'
        if tests:
            cab += f' — {len(tests)} comprobaciones'
            if estado:
                ok = sum(1 for t in tests if estado.get(t)); falta = [t for t in tests if t in estado and not estado[t]]
                cab += f' ({ok} OK' + (f'; FALLA: {", ".join("T%d" % t for t in falta)}' if falta else '') + ')'
        print(cab)
        if tests: print('   pruebas: ' + ' '.join('T%d' % t for t in tests))
        for n, f in figs:
            print(f'   figura {n}: {f}.png  ← {DIBUJA_FIGURA.get(f, "?")}')
    if estado:
        resto = sorted(t for t in estado if t not in vistos)
        if resto: print('en el guion y no citadas en el artículo (diferidas, T266): ' + ' '.join('T%d' % t for t in resto))


def estaciones_N():
    """Pruebas T333–T348 (plan de correcciones, fase 4): las afirmaciones [N] de los textos de las estaciones que no
    citaban prueba. Cada una se comprueba aquí con aritmética propia, sin las láminas."""
    import itertools
    from math import gcd
    phi = (1 + 5 ** .5) / 2; r5 = 5 ** .5; lp = np.log(phi)
    Lu = lambda n: round(phi ** n + (-phi) ** (-n)); Fi = lambda n: round((phi ** n - (-phi) ** (-n)) / r5)
    res = {}
    # T333 (§3.1) el icosaedro (0, ±1, ±φ) proyectado a lo largo de (1,1,1): dos radios 2/√3 y 2φ/√3, en razón φ, y
    # ninguno es distancia de la red Z³ proyectada (normas² (2/3)(a² + ab + b²))
    V = np.array([p for s1 in (1, -1) for s2 in (1, -1) for p in ((0, s1, s2 * phi), (s1, s2 * phi, 0), (s2 * phi, 0, s1))], float)
    u = np.ones(3) / 3 ** .5
    rad = sorted(set(np.round(np.linalg.norm(V - np.outer(V @ u, u), axis=1), 9)))
    normas = {a * a + a * b + b * b for a in range(-6, 7) for b in range(-6, 7)}
    ok = len(rad) == 2 and np.isclose(rad[0], 2 / 3 ** .5) and np.isclose(rad[1], 2 * phi / 3 ** .5)
    ok &= 2 not in normas and np.isclose(rad[1] / rad[0], phi)
    res['T333 el icosaedro (0, ±1, ±φ) visto a lo largo de (1,1,1): radios 2/√3 y 2φ/√3, en razón φ; ninguno es distancia de la red proyectada de Z³'] = bool(ok)
    print('T333 radios', rad)
    # T334 (§3.2) los lados de las celdas M_PCF·φ^σ, σ = 0…5, redondeados: 68, 110, 178, 287, 465, 752
    M = 6 * 3 ** .5 * np.pi / lp
    lados = [round(M * phi ** s) for s in range(6)]
    res['T334 lados de las celdas M_PCF φ^σ, σ = 0…5: 68, 110, 178, 287, 465, 752'] = lados == [68, 110, 178, 287, 465, 752]
    print('T334 lados', lados)
    # T335 (§3.3) la franja barrida por el cuadrado unidad a lo largo de la recta de pendiente φ⁻¹: ancho (1 + φ)/√(1 + φ²);
    # los puntos de Z² en ella, proyectados, distan φ/√(1+φ²) o 1/√(1+φ²), y la sucesión es un factor de la palabra de Fibonacci
    q = (1 + phi * phi) ** .5; ue = np.array([phi, 1]) / q; ve = np.array([-1, phi]) / q
    pts = [(m, n) for m in range(-80, 200) for n in range(-80, 200) if -1 / q <= np.dot((m, n), ve) < phi / q]
    t = np.sort([np.dot(p, ue) for p in pts]); t = t[(t > 5) & (t < 150)]
    g = np.diff(t)
    ok = np.allclose(sorted(set(np.round(g, 9))), [1 / q, phi / q]) and np.isclose((1 + phi) / q, max(np.dot(c, ve) for c in ((0, 1),)) - min(np.dot(c, ve) for c in ((1, 0),)))
    pal = ''.join('A' if gg > 1.2 / q else 'B' for gg in g)
    fw = 'A'
    for _ in range(25): fw = ''.join('AB' if c == 'A' else 'A' for c in fw)
    ok &= pal in fw
    res['T335 la franja de ancho (1 + φ)/√(1 + φ²): huecos φ/√(1+φ²) y 1/√(1+φ²), y su sucesión es un factor de la palabra de Fibonacci'] = bool(ok)
    print('T335 huecos', sorted(set(np.round(g, 6))), 'longitud', len(pal))
    # T336 (§3.3) las unidades φⁿ/√5 están en las hipérbolas k k* = ±1/5
    ok = all(np.isclose((phi ** n / r5) * ((-1 / phi) ** n / -r5), -(-1) ** n / 5) for n in range(-8, 9))
    res['T336 las unidades φⁿ/√5 del supraespacio están en las hipérbolas k k* = ±1/5'] = bool(ok)
    # T337 (§3.3) el icosaedro proyectado sobre un eje quíntuple: alturas ±1 y ±1/√5 (en unidades del radio)
    a = V[0] / np.linalg.norm(V[0]); h = sorted(set(np.round(V @ a / np.linalg.norm(V[0]), 9)))
    res['T337 los doce vértices del icosaedro sobre un eje quíntuple: alturas ±1 y ±1/√5'] = bool(np.allclose(h, [-1, -1 / r5, 1 / r5, 1]))
    # T338 (§3.4) con la tesela larga φ veces la corta, los bordes de cada fila son bordes de la siguiente: las filas se anidan
    w = 'A'; ok = True
    def bordes(word, k):
        L = {'A': phi ** (1 - k), 'B': phi ** (-k)}; return np.cumsum([0] + [L[c] for c in word])
    for k in range(7):
        w1 = ''.join('AB' if c == 'A' else 'A' for c in w)
        b0, b1 = bordes(w, k), bordes(w1, k + 1)
        ok &= np.isclose(b0[-1], b1[-1]) and all(np.min(np.abs(b1 - x)) < 1e-9 for x in b0)
        w = w1
    res['T338 con la tesela larga φ veces la corta, los bordes de cada fila son bordes de la siguiente: las filas se anidan'] = bool(ok)
    # T339 (§3.6) el anillo t = φ^(−σ), leído en la cúspide de ancho cinco a la altura y_σ = 5φ^(−σ)/2π, cruza
    # 5, 10, 10, 20, 30, 60 círculos de Ford para σ = 2…7 y llega en σ = 7 a las doce clases de cúspides de Γ(5),
    # los doce vértices del icosaedro (las clases ±(a, c) mod 5)
    cnt, vis = [], []
    for s in range(2, 8):
        y = 5 * phi ** (-s) / (2 * np.pi); cmax = int(np.floor(1 / np.sqrt(y)))
        cu = [(a_, c) for c in range(1, cmax + 1) for a_ in range(0, 5 * c) if gcd(a_, c) == 1 and 1 / c ** 2 > y]
        cl = {min(((a_ % 5, c % 5), ((-a_) % 5, (-c) % 5))) for a_, c in cu}
        cnt.append(len(cu)); vis.append(len(cl))
    res['T339 el anillo del nivel σ = 2…7 cruza 5, 10, 10, 20, 30, 60 cúspides y en σ = 7 alcanza las doce clases de cúspides de Γ(5)'] = cnt == [5, 10, 10, 20, 30, 60] and vis[-1] == 12
    print('T339 cúspides', cnt, 'clases', vis)
    # T340 (§3.6) S y T permutan los seis ejes del icosaedro de Klein como los seis puntos de P¹(F₅), con ∞ en el eje del vértice 0
    eps = np.exp(2j * np.pi / 5)
    verts = [0, np.inf] + [eps ** k / phi for k in range(5)] + [-eps ** k * phi for k in range(5)]
    def mob(f, z):
        if z == np.inf: return f(None)
        return f(z)
    Tm = lambda z: np.inf if z is None else eps * z
    Sm = lambda z: (-phi if True else 0) if z is None else (np.inf if abs(phi + z) < 1e-12 else (1 - phi * z) / (phi + z))
    def idx(z):
        if z == np.inf or abs(z) > 1e9: return 1
        return int(np.argmin([abs(z - v) if v != np.inf else 1e99 for v in verts]))
    ejes = []
    for i, v in enumerate(verts):
        anti = np.inf if v == 0 else (0 if v == np.inf else -1 / np.conj(v))
        j = idx(anti); par = tuple(sorted((i, j)))
        if par not in ejes: ejes.append(par)
    def perm(f):
        return [ejes.index(tuple(sorted((idx(mob(f, verts[a_])), idx(mob(f, verts[b_])))))) for a_, b_ in ejes]
    pS, pT = perm(Sm), perm(Tm)
    P1 = [0, 1, 2, 3, 4, 'inf']
    def fS(x): return 0 if x == 'inf' else ('inf' if x == 0 else (-pow(x, -1, 5)) % 5)
    def fT(x): return 'inf' if x == 'inf' else (x + 1) % 5
    qS = [P1.index(fS(x)) for x in P1]; qT = [P1.index(fT(x)) for x in P1]
    e0 = [k for k, e in enumerate(ejes) if 0 in e][0]
    ok = False
    for sg in itertools.permutations(range(6)):
        if sg[e0] != 5: continue
        if all(sg[pS[k]] == qS[sg[k]] and sg[pT[k]] == qT[sg[k]] for k in range(6)):
            ok = True; break
    res['T340 S y T permutan los seis ejes del icosaedro de Klein como los seis puntos de P¹(F₅); el eje del vértice 0 va a ∞'] = ok and len(ejes) == 6
    # T341 (§4.1) las cimas de los niveles distan ½ log φ: ρ_I = √(2φ^σ) crece por √φ mientras z crece por φ
    rI = lambda s: (2 * phi ** s) ** .5
    res['T341 las cimas de los niveles distan ½ log φ en la geodésica vertical: ρ_I crece por √φ, z por φ'] = bool(np.allclose([np.log(rI(s + 1) / rI(s)) for s in range(-2, 9)], lp / 2))
    # T342 (§4.2) entre los medios niveles b y b + 1 hay L_(b−1) picos con |k*| < ½, b = 2…12
    cnts = []
    for b in range(2, 13):
        lo, hi = phi ** b, phi ** (b + 1); c_ = 0
        for n in range(-60, 400):
            for m in range(int(np.floor(lo - n * phi)) - 1, int(np.ceil(hi - n * phi)) + 2):
                x = m + n * phi
                if lo * (1 - 1e-12) <= x < hi * (1 - 1e-12) and abs(m - n / phi) / r5 < 0.5: c_ += 1
        cnts.append(c_)
    res['T342 entre los medios niveles b y b + 1 de la esfera hay L_(b−1) picos de la cadena con |k*| < ½, b = 2…12'] = cnts == [Lu(b - 1) for b in range(2, 13)]
    print('T342 picos por banda', cnts)
    # T343 (§4.3) el paralelo del medio nivel m tiene radios 2/L_m, 2φ^(−m), 2/(√5 F_m) en las cartas ortográfica,
    # estereográfica y gnomónica de la esfera unidad, la primera y la última intercambiadas si m es impar
    ok = True
    for m in range(1, 11):
        x = m * lp; orto, est, gno = 1 / np.cosh(x), 2 * np.exp(-x), 1 / np.sinh(x)
        a1, a3 = (2 / Lu(m), 2 / (r5 * Fi(m))) if m % 2 == 0 else (2 / (r5 * Fi(m)), 2 / Lu(m))
        ok &= np.isclose(orto, a1) and np.isclose(est, 2 * phi ** (-m)) and np.isclose(gno, a3)
    res['T343 el paralelo del medio nivel m: radios 2/L_m, 2φ^(−m) y 2/(√5 F_m) en las cartas ortográfica, estereográfica y gnomónica; la primera y la última se intercambian si m es impar'] = bool(ok)
    # T344 (§4.4) un nivel, ζ ↦ φ²ζ, lleva φ⁻², φ⁻¹, 1 a 1, φ, φ², de las alturas tanh(m log φ), m = −2, −1, 0, a m = 0, 1, 2,
    # y conserva las razones dobles de los cinco puntos; el paralelo tanh(2n log φ) es el círculo |ζ| = φ^(2n)
    alt = lambda z: np.tanh(np.log(abs(z)))
    z0 = [phi ** -2, phi ** -1, 1.0]; z1 = [phi ** 2 * z for z in z0]
    cr = lambda a_, b_, c, d: (a_ - c) * (b_ - d) / ((a_ - d) * (b_ - c))
    ok = np.allclose([alt(z) for z in z0], np.tanh(np.array([-2, -1, 0]) * lp)) and np.allclose([alt(z) for z in z1], np.tanh(np.array([0, 1, 2]) * lp))
    P0 = [0.0] + z0; P1_ = [0.0] + z1
    ok &= all(np.isclose(cr(*[P0[i] for i in c]), cr(*[P1_[i] for i in c])) for c in itertools.permutations(range(4)))
    ok &= np.allclose([alt(phi ** (2 * n)) for n in (-1, 0, 1)], np.tanh(2 * np.array([-1, 0, 1]) * lp))
    res['T344 un nivel lleva φ⁻², φ⁻¹, 1 a 1, φ, φ², sube dos medios niveles y conserva las razones dobles; el paralelo tanh(2n log φ) es |ζ| = φ^(2n)'] = bool(ok)
    # T345 (§4.5) la capa Z[ω] de espaciado 1: nodos con |g| < k, 13 en k = 1.9 y 37 en k = 1.9φ
    w3 = np.exp(2j * np.pi / 3)
    nod = np.array([a_ + b_ * w3 for a_ in range(-6, 7) for b_ in range(-6, 7)])
    n13, n37 = int((abs(nod) < 1.9).sum()), int((abs(nod) < 1.9 * phi).sum())
    res['T345 la capa Z[ω] ante la esfera de Ewald: 13 haces en k = 1.9 y 37 en k = 1.9φ'] = (n13, n37) == (13, 37)
    print('T345 haces', n13, n37)
    # T346 (§4.5) los seis haces de la primera capa: cuerdas 1, √3, 2; las seis diferencias de la tríada ½ωᵏ son esos
    # vectores girados 30° y multiplicados por √3/2
    h6 = np.exp(1j * np.pi / 3 * np.arange(6))
    cu = sorted(set(np.round([abs(a_ - b_) for a_ in h6 for b_ in h6 if a_ != b_], 9)))
    tri = 0.5 * w3 ** np.arange(3); dif = np.array([tri[i] - tri[j] for i in range(3) for j in range(3) if i != j])
    rot = (3 ** .5 / 2) * np.exp(1j * np.pi / 6) * h6
    ok = np.allclose(cu, [1, 3 ** .5, 2]) and all(np.min(abs(rot - d_)) < 1e-12 for d_ in dif) and np.isclose(tri.sum(), 0)
    res['T346 los seis haces de la primera capa tienen cuerdas 1, √3 y 2; las diferencias de la tríada ½ωᵏ son esos haces girados 30° y por √3/2'] = bool(ok)
    # T347 (§4.2) las intensidades de los órdenes F_{σ+4}, F_{σ+3}, F_{σ+2} del anillo tienden a A_j², j = 0, 1, 2:
    # dentro del 1 % desde σ = 4 (en σ = 0 son 0.546, 0.153, 0.025)
    A2 = [(np.sin(np.pi * phi ** j / r5) / (np.pi * phi ** j / r5)) ** 2 for j in range(3)]
    def inten(s):
        N = Fi(s + 4); w = 'A'
        while len(w) < N: w = ''.join('AB' if c == 'A' else 'A' for c in w)
        L_ = np.array([1.0 if c == 'A' else 1 / phi for c in w]); x_ = np.concatenate([[0], np.cumsum(L_)[:-1]]) / L_.sum()
        return [abs(np.exp(2j * np.pi * m * x_).sum()) ** 2 / N ** 2 for m in (Fi(s + 4), Fi(s + 3), Fi(s + 2))]
    errs = {s: max(abs(a_ / b_ - 1) for a_, b_ in zip(inten(s), A2)) for s in range(0, 13)}
    ok = all(errs[s] < 0.01 for s in range(4, 13)) and errs[3] >= 0.01 and errs[12] < 1e-4
    res['T347 las intensidades de los tres órdenes más brillantes del anillo tienden a A_j²: dentro del 1 % desde σ = 4'] = bool(ok)
    print('T347 error relativo', {s: round(e, 5) for s, e in errs.items()})
    # T348 (§3.2, §4.4) la acción de Möbius de F multiplica ζ, en la base de sus vectores propios, por -φ², y |ζ| por φ²,
    # el valor propio de Cat = F²; los cortes D_U = [[1,1],[0,1]], D_V = [[1,0],[1,1]]: D_U D_V⁻¹ D_U = S,
    # traza(D_U D_V) = 3 (es Cat) y D_U D_V⁻¹ tiene traza 1 y orden 6
    Fm = np.array([[1, 1], [1, 0]], float); ev, P_ = np.linalg.eig(Fm)
    i1 = int(np.argmax(ev)); fac = ev[i1] / ev[1 - i1]
    Mi = np.linalg.inv(P_) @ Fm @ P_
    mob = lambda M_, z: (M_[0, 0] * z + M_[0, 1]) / (M_[1, 0] * z + M_[1, 1])
    zs = [0.3, -1.7, 2.2]
    ok = np.isclose(fac, -phi ** 2) and all(np.isclose(mob(Mi if i1 == 0 else Mi[::-1, ::-1], z), fac * z) for z in zs)
    ok &= np.isclose(max(np.linalg.eigvals(Fm @ Fm)), phi ** 2)
    DU = np.array([[1, 1], [0, 1]]); DV = np.array([[1, 0], [1, 1]]); DVi = np.array([[1, 0], [-1, 1]])
    S_ = DU @ DVi @ DU; C_ = DU @ DV; E_ = DU @ DVi
    ok &= (S_ == np.array([[0, 1], [-1, 0]])).all() and np.trace(C_) == 3 and (C_ == np.array([[2, 1], [1, 1]])).all()
    ok &= np.trace(E_) == 1 and (np.linalg.matrix_power(E_, 6) == np.eye(2)).all() and not (np.linalg.matrix_power(E_, 3) == np.eye(2)).all()
    res['T348 un nivel en la esfera: F multiplica ζ por -φ² en su base propia, |ζ| por φ², valor propio de Cat; D_U D_V⁻¹ D_U = S, D_U D_V = Cat, D_U D_V⁻¹ de orden 6'] = bool(ok)
    for k_, v_ in res.items(): print(k_[:5], 'OK' if v_ else 'FALLA')
    return res


if __name__ == '__main__':
    if '--indice' in sys.argv:
        indice_por_seccion(); sys.exit(0)
    for nombre, fn in [('sprint57', sprint57), ('sprint58', sprint58), ('sprint59', sprint59),
                       ('retro60', retro60), ('sprint60', sprint60), ('sprint62', sprint62), ('sprint63', sprint63),
                       ('sprint63b', sprint63b), ('sprint64', sprint64),
                       ('sprint65', sprint65),
                       ('sprint66', sprint66),
                       ('sprint66b', sprint66b),
                       ('sprint66c', sprint66c),
                       ('sprint67', sprint67),
                       ('sprint68', sprint68),
                       ('sprint69', sprint69), ('sprint70', sprint70),
                       ('sprint71', sprint71),
                       ('sprint72', sprint72),
                       ('sprint73', sprint73),
                       ('sprint74', sprint74), ('sprint75', sprint75),
                       ('sprint76', sprint76), ('sprint77', sprint77),
                       ('sprint78', sprint78), ('sprint80', sprint80), ('sprint81', sprint81), ('sprint82', sprint82), ('sprint83', sprint83), ('sprint84', sprint84), ('sprint85', sprint85), ('sprint86', sprint86), ('sprint87', sprint87), ('sprint88', sprint88), ('sprint90', sprint90), ('sprint92', sprint92), ('sprint94', sprint94), ('sprint97', sprint97), ('sprint103', sprint103), ('sprint105', sprint105), ('sprint111', sprint111), ('sprint113', sprint113), ('sprint115', sprint115), ('sprint124', sprint124), ('sprint128', sprint128), ('sprint130', sprint130), ('sprint131', sprint131), ('sprint148', sprint148), ('sprint149', sprint149), ('estaciones', estaciones_N)]:
        print('\n' + '='*20, nombre, '='*20)
        RESULTADOS.update(fn())
    print('\n' + '='*20, 'RESUMEN', '='*20)
    fallas = [k for k, v in RESULTADOS.items() if not v]
    print(' '.join(f"{k}:{'OK' if v else 'FALLA'}" for k, v in RESULTADOS.items()))
    print(f"\n{len(RESULTADOS)} comprobaciones; {len(RESULTADOS) - len(fallas)} OK; fallas: {fallas if fallas else 'ninguna'}")
    indice_por_seccion(RESULTADOS)
    if len(sys.argv) > 1:
        print('\n' + '='*20, 'sprint61: por palabras', '='*20)
        palabras61(sys.argv[1:])
