"""Figuras de 'La geometria del puente'. Cada funcion dibuja solo lo que el articulo enuncia
en la proposicion que cita. Uso: python figuras_puente.py  (guarda figNN_*.png en la carpeta actual)."""
from collections import Counter
import itertools, math
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle
import os as _os
_PALACIO_DEFAULT = next((p for p in (_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "palacio", "reproduce_hcp_v1.py"),
                                  "/home/claude/z2/laminas_code/reproduce_hcp_v1.py") if _os.path.exists(p)),
                        "palacio/reproduce_hcp_v1.py")

phi = (1 + 5 ** 0.5) / 2
LOGPHI = math.log(phi)
# Estilo de las láminas de Palacio: tinta, papel crema, la paleta de los niveles, Latin Modern como el texto del artículo,
# líneas de extremo redondo, y cada figura con fondo crema y doble marco (el _enmarcar de Palacio).
INK, GREY = "#171412", "#8c8a86"
LC = [INK, "#2e70b3", "#2e9e5c", "#e08a1f", "#d43b2b", "#734d9e"]   # niveles 0..5: tinta, azul, verde, naranja, rojo, violeta
GOLD = "#b8800f"
PAPER = (248, 246, 240)
W = 7.2
try:
    from matplotlib import font_manager as _fm
    for _f in ("lmroman10-regular.otf", "lmroman10-italic.otf", "lmroman10-bold.otf"):
        _fm.fontManager.addfont("/usr/share/texmf/fonts/opentype/public/lm/" + _f)
    _FONT = "Latin Modern Roman"
except Exception:
    _FONT = "DejaVu Serif"
matplotlib.rcParams.update({
    "font.family": _FONT, "mathtext.fontset": "cm", "font.size": 7.5, "text.color": INK,
    "axes.edgecolor": INK, "axes.labelcolor": INK, "axes.linewidth": .6, "axes.titlesize": 7.5, "axes.titlepad": 4,
    "xtick.color": INK, "ytick.color": INK, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "xtick.direction": "in", "ytick.direction": "in",
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.major.width": .5, "ytick.major.width": .5,
    "lines.linewidth": 1.1, "lines.solid_capstyle": "round", "lines.dash_capstyle": "round", "lines.markersize": 4,
    "lines.markeredgewidth": .6, "patch.linewidth": .7, "legend.frameon": False, "legend.fontsize": 6.5,
    "axes.prop_cycle": matplotlib.cycler(color=LC[1:] + [INK]), "figure.facecolor": "white", "savefig.facecolor": "white"})
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
def luc(n): return 2 if n == 0 else fib(n - 1) + fib(n + 1)
def clean(ax, eq=True):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    if eq: ax.set_aspect("equal")
def esfera(ax, x0, y0, r, z=0, alpha=1.0):
    """Esfera sombreada como en las láminas: brillo arriba a la izquierda, borde en tinta tenue."""
    from matplotlib.colors import LinearSegmentedColormap
    n_ = 300; xx, yy = np.meshgrid(np.linspace(-1, 1, n_), np.linspace(-1, 1, n_))
    d = np.hypot(xx + .4, yy - .4) / 1.4
    cm = LinearSegmentedColormap.from_list("esf", [(1, 1, 1, .9), (PAPER[0] / 255, PAPER[1] / 255, PAPER[2] / 255, .5), (0.09, 0.08, 0.07, .22)])
    im = ax.imshow(np.clip(d, 0, 1), extent=(x0 - r, x0 + r, y0 - r, y0 + r), origin="lower", cmap=cm, zorder=z, alpha=alpha, interpolation="bilinear")
    cp = Circle((x0, y0), r, transform=ax.transData); im.set_clip_path(cp)
    ax.add_patch(Circle((x0, y0), r, fill=False, ec=INK, lw=.9, zorder=z + .1))
def _enmarcar(src, dst, min_w=2600):
    """Fondo crema y doble marco de las láminas (el de Palacio): recorta el margen blanco, agranda a min_w, multiplica por el crema."""
    from PIL import Image, ImageDraw, ImageChops
    DARK = (23, 20, 17); GREYF = (79, 77, 73); MARGIN, OUTER, GAP, INNER, PAD = 28, 4, 11, 2, 56
    im = Image.open(src).convert("RGB"); a = np.asarray(im); ys, xs = np.where((a < 245).any(axis=2))
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    if im.width < min_w:
        k = min_w / im.width; im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im = ImageChops.multiply(im, Image.new("RGB", im.size, PAPER))
    off = MARGIN + OUTER + GAP + INNER + PAD; Wd, Hd = im.width + 2 * off, im.height + 2 * off
    out = Image.new("RGB", (Wd, Hd), PAPER); out.paste(im, (off, off)); d = ImageDraw.Draw(out)
    d.rectangle([MARGIN, MARGIN, Wd - 1 - MARGIN, Hd - 1 - MARGIN], outline=DARK, width=OUTER)
    o = MARGIN + OUTER + GAP; d.rectangle([o, o, Wd - 1 - o, Hd - 1 - o], outline=GREYF, width=INNER)
    out.save(dst); return dst
def save(fig, name):
    for t in fig.findobj(matplotlib.text.Text):                     # tipografía de las láminas: tinta, cuerpo contenido
        if t.get_text():
            t.set_fontsize(min(t.get_fontsize(), 8.5))
            if matplotlib.colors.to_hex(t.get_color()) in ("#000000",): t.set_color(INK)
    import os, tempfile
    tmp = os.path.join(tempfile.gettempdir(), "_crudo_" + name)
    fig.savefig(tmp, dpi=300, bbox_inches="tight"); plt.close(fig); _enmarcar(tmp, name); print("guardada", name)


# ==================================================================================================================
# Láminas: el método de las láminas de Palacio (cairo). Proyecciones ortográficas y axonométricas de arquitecto, caras
# sombreadas por una luz fija, esferas con degradado radial, líneas ocultas punteadas y tenues, puntos llenos o huecos,
# papel crema y doble marco; sin texto: lo que dice cada lámina está en su pie de figura.
# ==================================================================================================================
P_INK = (0.09, 0.08, 0.07); P_PAPER = (0.972, 0.962, 0.94); P_GOLD = (0.72, 0.50, 0.06); P_GREY = (0.55, 0.55, 0.55)
P_BLUE = (0.18, 0.44, 0.70); P_GREEN = (0.18, 0.62, 0.36); P_ORANGE = (0.88, 0.54, 0.12); P_RED = (0.83, 0.23, 0.17)
P_VIOL = (0.45, 0.30, 0.62)
P_LEV = [P_INK, P_BLUE, P_GREEN, P_ORANGE, P_RED, P_VIOL]
P_LIGHT = np.array([-0.5, 0.2, 0.84]) / np.linalg.norm([-0.5, 0.2, 0.84])
class Lamina:
    def __init__(self, W_, H_):
        import cairocffi as cairo
        self.cairo = cairo; self.W, self.H = W_, H_
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); self.c = c = cairo.Context(self.s)
        c.set_source_rgb(*P_PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def pl(self, xy, close=False):
        xy = np.asarray(xy, float); self.c.new_path(); self.c.move_to(*xy[0]); [self.c.line_to(*q) for q in xy[1:]]
        if close: self.c.close_path()
    def st(self, col=P_INK, a=1.0, w=2.0, dash=()):
        c = self.c; c.set_dash(list(dash)); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def fill(self, col, a=1.0, keep=False):
        self.c.set_source_rgba(*col, a); (self.c.fill_preserve if keep else self.c.fill)()
    def line(self, p, q, col=P_INK, a=1.0, w=2.0, dash=()): self.pl([p, q]); self.st(col, a, w, dash)
    def poly(self, xy, col=P_INK, a=1.0, w=2.0, fillcol=None, fa=0.1, dash=(), close=True):
        self.pl(xy, close)
        if fillcol is not None: self.fill(fillcol, fa, keep=True)
        self.st(col, a, w, dash)
    def dot(self, x, y, r, col=P_INK, fill=True, w=2.6):
        c = self.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        if fill: c.set_source_rgba(*col, 1); c.fill()
        else: c.set_source_rgba(*P_PAPER, 1); c.fill_preserve(); self.st(col, 1, w)
    def circle(self, x, y, r, col=P_INK, a=1.0, w=2.0, dash=(), fillcol=None, fa=0.1):
        c = self.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        if fillcol is not None: self.fill(fillcol, fa, keep=True)
        self.st(col, a, w, dash)
    def masked(self, P, pts, m, col, a, w, dash=()):
        c = self.c; on = False; c.new_path()
        for q, ok in zip(P(pts), m):
            if ok: (c.line_to if on else c.move_to)(*q); on = True
            else: on = False
        self.st(col, a, w, dash)
    def front_back(self, P, v, pts, col, w, cen=np.zeros(3), a=1.0):
        fr = (np.asarray(pts) - cen) @ v > 0
        self.masked(P, pts, ~fr, col, 0.30 * a, w * 0.6, (5, 6)); self.masked(P, pts, fr, col, a, w)
    @staticmethod
    def cam(az, el, S, cen, up=(0, 0, 1.0), ref=(1, 0, 0)):
        """Cámara ortográfica: azimut y elevación alrededor de 'up'; devuelve la proyección P y la dirección v hacia el ojo."""
        up = np.asarray(up, float); up = up / np.linalg.norm(up); ref = np.asarray(ref, float)
        h1 = ref - (ref @ up) * up; h1 /= np.linalg.norm(h1); h2 = np.cross(up, h1)
        v = math.cos(el) * (math.cos(az) * h1 + math.sin(az) * h2) + math.sin(el) * up
        rt = np.cross(up, v); rt /= np.linalg.norm(rt); uv = np.cross(v, rt)
        return (lambda p: np.stack([cen[0] + S * (np.asarray(p, float) @ rt), cen[1] - S * (np.asarray(p, float) @ uv)], -1)), v
    def sphere(self, cx, cy, R, rim=P_INK, a=1.0, w=2.6, tint=None, ta=0.0):
        """Esfera con el degradado de las láminas: brillo arriba a la izquierda, borde en tinta."""
        g = self.cairo.RadialGradient(cx - 0.4 * R, cy - 0.4 * R, 0, cx, cy, R)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.75 * a); g.add_color_stop_rgba(0.85, *P_PAPER, 0.45 * a); g.add_color_stop_rgba(1, *(tint or P_INK), 0.22 * a)
        c = self.c; c.new_path(); c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source(g); c.fill()
        if tint is not None and ta > 0: c.new_path(); c.arc(cx, cy, R, 0, 2 * math.pi); self.fill(tint, ta)
        self.circle(cx, cy, R, rim, 1, w)
    def face(self, xy, normal, col=P_INK, w=1.8, base=0.42, tint=None, ta=0.0):
        """Cara plana sombreada por la luz fija (como los cubos de Farish)."""
        lum = max(0.0, float(np.asarray(normal) @ P_LIGHT)); self.pl(xy, True); self.fill(P_PAPER, 1, keep=True)
        self.fill(P_INK, base * (1 - lum) ** 1.4 + 0.03, keep=True)
        if tint is not None: self.fill(tint, ta, keep=True)
        self.st(col, 1, w)
    def arrow(self, a_, b_, col=P_GREY, w=5.0, head=34, a=0.9):
        a_ = np.array(a_, float); b_ = np.array(b_, float); d = (b_ - a_) / np.linalg.norm(b_ - a_); nv = np.array([-d[1], d[0]])
        self.line(a_, b_ - d * head * 0.8, col, a, w)
        self.pl([b_, b_ - d * head + nv * head * 0.42, b_ - d * head - nv * head * 0.42], True); self.fill(col, a)
    def darrow(self, a_, b_, col=P_INK, w=2.0, head=20):
        a_ = np.array(a_, float); b_ = np.array(b_, float); d = (b_ - a_) / np.linalg.norm(b_ - a_); nv = np.array([-d[1], d[0]])
        self.line(a_ + d * head * 0.8, b_ - d * head * 0.8, col, 1, w)
        for tip, dd in ((b_, d), (a_, -d)):
            self.pl([tip, tip - dd * head + nv * head * 0.38, tip - dd * head - nv * head * 0.38], True); self.fill(col, 1)
    def sep(self, x=None, y=None):
        if x is not None: self.line((x, 120), (x, self.H - 120), P_INK, 0.25, 1.2, (6, 8))
        if y is not None: self.line((120, y), (self.W - 120, y), P_INK, 0.25, 1.2, (6, 8))
    def save(self, name):
        c = self.c; c.set_dash([]); c.set_source_rgba(*P_INK, 1); c.set_line_width(5); c.rectangle(30, 30, self.W - 60, self.H - 60); c.stroke()
        c.set_line_width(1.5); c.rectangle(44, 44, self.W - 88, self.H - 88); c.stroke()
        from PIL import Image
        self.s.flush(); arr = np.frombuffer(self.s.get_data(), np.uint8).reshape(self.H, self.W, 4)[..., [2, 1, 0]]
        Image.fromarray(np.ascontiguousarray(arr)).save(name); print("guardada", name)

# ---------------------------------------------------------------- fig01: (D5) la cadena de lecturas
# ---------------------------------------------------------------- fig02: Def. esquinas, n = 2
def fig02():
    """Lámina: Def. esquinas y Lema en n = 3, vistos como se usan: el cubo [-1,1]^3 de pie sobre su diagonal (1,1,1), con sus 8 esferas
    de esquina, la central de radio r_in y el alcance r_out sobre la diagonal; por la diagonal, las esquinas caen en el hexágono de Z[ω]."""
    L = Lamina(5000, 2700); n3 = np.ones(3) / 3 ** .5
    e_ = [np.eye(3)[i] - n3 / 3 ** .5 for i in range(3)]; a0 = np.linalg.norm(e_[0]); w1 = e_[0] / a0; w2 = np.cross(n3, w1)
    rin, rout = (3 ** .5 - 1) / 2, (3 ** .5 + 1) / 2
    # izquierda: el mismo cubo visto de frente por su diagonal: el hexágono con sus seis esferas
    Sf = 640; Q = lambda q: np.array([1250 + Sf * (np.asarray(q) @ w1h), 1350 - Sf * (np.asarray(q) @ w2h)])
    w1h = np.array([1, -1, 0]) / 2 ** .5; w2h = np.cross(n3, w1h)
    cubeF = np.array(list(itertools.product((-1., 1.), repeat=3)))
    for k in range(3):                                               # las tres caras que miran al ojo, sombreadas
        F = [w for w in cubeF if w[k] == 1]; F = [F[0], F[1], F[3], F[2]]
        L.face([Q(w) for w in F], np.eye(3)[k], P_INK, 2.4, base=0.10)
    EF = [(i, j) for i, j in itertools.combinations(range(8), 2) if np.sum(cubeF[i] != cubeF[j]) == 1]
    for i, j in EF:
        if not any(cubeF[i][k] == cubeF[j][k] == 1 for k in range(3)): L.line(Q(cubeF[i]), Q(cubeF[j]), P_INK, 0.35, 1.4, (10, 9))
    Cf = np.array(list(itertools.product((-.5, .5), repeat=3)))
    ballsF = [(q, .5, P_BLUE, None) for q in Cf] + [(np.zeros(3), rin, P_RED, P_RED)]
    for q, r, col, tint in sorted(ballsF, key=lambda b: np.asarray(b[0]) @ n3):
        L.sphere(*Q(q), Sf * r, rim=col, w=2.6, tint=tint, ta=0.18 if tint else 0)
    sixF = sorted([Q(q) for q in Cf if abs(q @ n3) < .5], key=lambda h: math.atan2(h[1] - 1350, h[0] - 1250))
    assert np.allclose([np.hypot(h[0] - 1250, h[1] - 1350) for h in sixF], Sf * math.sqrt(2 / 3))
    L.pl(sixF, True); L.st(P_INK, 0.8, 2.0)
    for h in sixF: L.dot(*h, 8, P_BLUE)
    L.dot(1250, 1350, 8, P_INK)
    L.sep(x=2450)
    P, v = Lamina.cam(math.radians(70), math.radians(24), 430, (3650, 1180), up=n3, ref=(1, -1, 0))
    C = np.array(list(itertools.product((-.5, .5), repeat=3)))
    assert np.allclose(np.linalg.norm(C, axis=1), rin + .5) and abs(np.linalg.norm(C[0]) + .5 - rout) < 1e-12
    H0 = 2.35; flat = lambda q: np.asarray(q) - (np.asarray(q) @ n3 + H0) * n3   # el suelo Z[ω], perpendicular a la diagonal
    R0 = 2.0; th = np.linspace(0, 2 * np.pi, 400); base = -H0 * n3
    for k in range(3):
        d = e_[k] / a0; perp = np.cross(n3, d)
        for t in range(-6, 7):
            o = t * a0 * math.sqrt(3) / 4
            if abs(o) >= R0: continue
            s_ = math.sqrt(R0 ** 2 - o ** 2); L.line(P(base + perp * o - s_ * d), P(base + perp * o + s_ * d), P_INK, 0.16, 1.1)
    L.pl(P(base + R0 * (np.outer(np.cos(th), w1) + np.outer(np.sin(th), w2))), True); L.st(P_INK, 0.85, 2.4)
    # sombras por la diagonal: las 6 esquinas laterales en el hexágono, las 2 del eje y la central en el centro
    six = [q for q in C if abs(q @ n3) < .5]
    hexc = sorted([flat(q) for q in six], key=lambda h: math.atan2((h - base) @ w2, (h - base) @ w1))
    assert np.allclose([np.linalg.norm(h - base) for h in hexc], math.sqrt(2 / 3))
    disc = lambda cen, r: cen + r * (np.outer(np.cos(th), w1) + np.outer(np.sin(th), w2))
    for h in hexc: L.pl(P(disc(h, .5)), True); L.fill(P_BLUE, 0.06, keep=True); L.st(P_BLUE, 0.9, 2.0)
    L.pl(P(disc(base, .5)), True); L.st(P_BLUE, 0.9, 2.0, (8, 6))
    L.pl(P(disc(base, rin)), True); L.fill(P_RED, 0.15, keep=True); L.st(P_RED, 1, 2.4)
    L.pl(P(hexc), True); L.st(P_INK, 0.7, 1.8)
    for q in list(C) + [np.zeros(3)]: L.line(P(q), P(flat(q)), P_INK, 0.25, 1.1, (5, 6))
    # el cubo y sus esferas, en profundidad
    cube = np.array(list(itertools.product((-1., 1.), repeat=3)))
    E = [(i, j) for i, j in itertools.combinations(range(8), 2) if np.sum(cube[i] != cube[j]) == 1]
    vis = lambda i, j: any(np.sign(cube[i][k]) * v[k] > 0 for k in range(3) if cube[i][k] == cube[j][k])
    for i, j in E:
        if not vis(i, j): L.line(P(cube[i]), P(cube[j]), P_INK, 0.35, 1.4, (10, 9))
    L.line(P(-1.25 * n3 * 3 ** .5 / 3 ** .5 * 1.4), P(1.25 * n3 * 1.4), P_INK, 0.5, 1.6, (6, 6))   # la diagonal
    balls = [(q, .5, P_BLUE, None) for q in C] + [(np.zeros(3), rin, P_RED, P_RED)]
    for q, r, col, tint in sorted(balls, key=lambda b: np.asarray(b[0]) @ v):
        L.sphere(*P(np.asarray(q, float)), 430 * r, rim=col, w=2.6, tint=tint, ta=0.18 if tint else 0)
    for i, j in E:
        if vis(i, j): L.line(P(cube[i]), P(cube[j]), P_INK, 1, 3.0)
    L.line(P(np.zeros(3)), P(rout * n3), P_INK, 1, 2.8)
    L.dot(*P(rin * n3), 11, P_RED); L.dot(*P(rout * n3), 11, P_INK, fill=False, w=3); L.dot(*P(np.zeros(3)), 7, P_INK)
    L.save("fig02_esquinas.png")

# ---------------------------------------------------------------- fig03: 1D (Props. cuerda de rango 1, dos lugares; Lema nivel)
def fig03():
    """Lámina: Props. cuerda de rango 1 y dos lugares; Lema nivel. Izquierda: Z[phi] en el plano de sus dos lugares, retículo de
    covolumen sqrt5, con las unidades sobre las hipérbolas de norma +-1, la celda (oro) y, debajo, su imagen densa en un solo lugar.
    Derecha: los niveles z(s) = phi^s en escala logarítmica, a pasos iguales log phi; los términos k en s = -k (azul)."""
    L = Lamina(4600, 2000); S = 230; cx, cy = 1050, 900; X = lambda x, y: (cx + S * x, cy - S * y)
    pts = [(i + j * phi, i - j / phi) for i in range(-12, 13) for j in range(-12, 13)]
    pts = [q for q in pts if abs(q[0]) < 3.4 and abs(q[1]) < 3.4]
    assert abs(abs(np.linalg.det(np.array([[1, 1], [phi, -1 / phi]]))) - 5 ** .5) < 1e-12
    L.poly([X(-3.5, -3.5), X(3.5, -3.5), X(3.5, 3.5), X(-3.5, 3.5)], P_INK, 0.8, 2.2, fillcol=P_INK, fa=0.02)
    L.line(X(-3.5, 0), X(3.5, 0), P_INK, 0.25, 1.2); L.line(X(0, -3.5), X(0, 3.5), P_INK, 0.25, 1.2)
    for sg in (1, -1):                                               # hipérbolas x xbar = +-1
        for br in (1, -1):
            xs = np.linspace(1 / 3.45, 3.45, 300) * br; L.pl([X(x, sg / x) for x in xs]); L.st(P_RED, 0.45, 1.6)
    L.poly([X(0, 0), X(1, 1), X(1 + phi, 1 - 1 / phi), X(phi, -1 / phi)], P_GOLD, 1, 2.4, fillcol=P_GOLD, fa=0.25)
    for q in pts: L.dot(*X(*q), 6, P_INK)
    for k in range(-3, 4):
        for sg in (1, -1):
            u = (sg * phi ** k, sg * (-1 / phi) ** k)
            if abs(u[0]) < 3.4 and abs(u[1]) < 3.4: assert abs(abs(u[0] * u[1]) - 1) < 1e-12; L.circle(*X(*u), 15, P_RED, 1, 2.6)
    yb = cy + S * 3.5 + 120                                           # un solo lugar: las abscisas, densas
    L.line((cx - S * 3.5, yb), (cx + S * 3.5, yb), P_INK, 1, 2.2)
    for q in pts: L.line((cx + S * q[0], yb - 14), (cx + S * q[0], yb + 14), P_BLUE, 0.55, 1.4)
    # la regla dorada: z(s) = phi^s en escala logarítmica
    x0, y0, step = 2450, 900, 230; sig = range(-6, 3)
    L.poly([(x0 - 60, y0 - 70), (x0 + step * 8 + 60, y0 - 70), (x0 + step * 8 + 60, y0 + 70), (x0 - 60, y0 + 70)], P_INK, 1, 2.4, fillcol=P_GOLD, fa=0.10)
    for i, s_ in enumerate(sig):
        x = x0 + step * i; L.line((x, y0 - 70), (x, y0 - 20), P_INK, 1, 2.2); L.line((x, y0 + 20), (x, y0 + 70), P_INK, 1, 2.2)
        L.dot(x, y0, 13, P_BLUE if s_ < 0 else P_INK, fill=s_ != 0, w=3)
    L.darrow((x0 + step * 5, y0 - 150), (x0 + step * 6, y0 - 150), P_INK, 2.0, 18)
    L.darrow((x0 + step * 3, y0 + 150), (x0 + step * 6, y0 + 150), P_BLUE, 2.0, 18)
    L.sep(x=2200); L.save("fig03_recta.png")

# ---------------------------------------------------------------- fig05: Prop. anillos (1),(3): cierra / no cierra
def fig05():
    """Lámina: Prop. anillos (1) y (3): la rotación por theta_s = F_{s+3}/F_{s+4} cierra tras F_{s+4} pasos; por phi^-1 no cierra."""
    L = Lamina(5400, 1200); R = 330; cy = 600
    for i in range(6):
        cx = 470 + i * 892; L.circle(cx, cy, R, P_INK, 0.55, 1.6)
        for k in range(12): a = 2 * math.pi * k / 12; L.line((cx + .96 * R * math.cos(a), cy - .96 * R * math.sin(a)), (cx + R * math.cos(a), cy - R * math.sin(a)), P_INK, 0.4, 1.2)
        if i < 5:
            p_, q_ = fib(i + 3), fib(i + 4); j = np.arange(q_ + 1); ang = 2 * np.pi * j * p_ / q_
            assert abs((q_ * p_ / q_) - round(q_ * p_ / q_)) < 1e-12                     # cierra tras q pasos
            pts = np.stack([cx + R * np.cos(ang), cy - R * np.sin(ang)], 1); L.pl(pts); L.st(P_LEV[i], 1, 2.6)
            for q in pts[:-1]: L.dot(*q, 7, P_LEV[i])
        else:
            j = np.arange(56); ang = 2 * np.pi * j / phi; pts = np.stack([cx + R * np.cos(ang), cy - R * np.sin(ang)], 1)
            L.pl(pts); L.st(P_INK, 0.9, 1.4)
            L.dot(*pts[0], 11, P_RED); L.dot(*pts[-1], 11, P_RED, fill=False, w=3)
    L.save("fig05_cierres.png")

# ---------------------------------------------------------------- fig06: Prop. anillos (2): anidamiento (D3)
# ---------------------------------------------------------------- fig07: Props. un solo cierre y orbitas periodicas
def fig07():
    """Lámina: Props. anillos en T^2 y órbitas periódicas. El toro como cuadrado de lados identificados (flechas): las curvas cerradas
    F^3 v0 = (3,2) y F^5 v0 = (8,5); la hoja de dirección (phi,1), que no cierra; los puntos fijos de F^4, F^5, F^6 (5, 11, 16)."""
    L = Lamina(5600, 1200); S = 640; cy = 600
    def square(cx):
        X = lambda x, y: (cx - S / 2 + S * x, cy + S / 2 - S * y)
        L.poly([X(0, 0), X(1, 0), X(1, 1), X(0, 1)], P_INK, 1, 2.4, fillcol=P_INK, fa=0.02)
        for t in np.linspace(0, 1, 9)[1:-1]: L.line(X(t, 0), X(t, 1), P_INK, 0.07, 1.0); L.line(X(0, t), X(1, t), P_INK, 0.07, 1.0)
        for (a_, b_) in ((X(.42, 0), X(.58, 0)), (X(.42, 1), X(.58, 1))): L.arrow(a_, b_, P_INK, 2.4, 20, 1)
        for (a_, b_) in ((X(0, .38), X(0, .5)), (X(1, .38), X(1, .5))): L.arrow(a_, b_, P_INK, 2.4, 20, 1)
        for (a_, b_) in ((X(0, .5), X(0, .62)), (X(1, .5), X(1, .62))): L.arrow(a_, b_, P_INK, 2.4, 20, 1)
        return X
    def wrap(X, vx, vy, T, col, w, a=1.0):
        t = np.linspace(0, T, 60000); x, y = (vx * t) % 1, (vy * t) % 1
        brk = np.where((abs(np.diff(x)) > .5) | (abs(np.diff(y)) > .5))[0]
        for seg in np.split(np.arange(len(t)), brk + 1):
            if len(seg) > 1: L.pl([X(x[i], y[i]) for i in seg[::20]] + [X(x[seg[-1]], y[seg[-1]])]); L.st(col, a, w)
    for i, s_ in enumerate((3, 5)):
        X = square(520 + i * 920); wrap(X, fib(s_ + 1), fib(s_), 1, P_LEV[i + 1], 3.0); L.dot(*X(0, 0), 10, P_LEV[i + 1])
    X = square(520 + 2 * 920); wrap(X, phi, 1, 14, P_INK, 1.4, 0.85); L.dot(*X(0, 0), 10, P_RED)
    F = np.array([[1, 1], [1, 0]])
    for i, p_ in enumerate((4, 5, 6)):
        X = square(520 + (3 + i) * 920); M = np.linalg.matrix_power(F, p_) - np.eye(2); Mi = np.linalg.inv(M); Sx = set()
        for m in itertools.product(range(-40, 41), repeat=2):
            x = (Mi @ np.array(m)) % 1; Sx.add((round(x[0], 6) % 1, round(x[1], 6) % 1))
        assert len(Sx) == abs(round(np.linalg.det(M))) == luc(p_) - 1 - (-1) ** p_
        assert len(Sx) == {4: 5, 5: 11, 6: 16}[p_]
        for q in Sx: L.dot(*X(*q), 12, P_RED, fill=False, w=3)
    L.save("fig07_paso_toro.png")

# ---------------------------------------------------------------- fig08: Prop. log k! (Sym^k, haz de Morton)
def fig08():
    """Lámina: Prop. Sym^k como cámara. Sym^2[0,z] en el cuadrado; Sym^3[0,z] en el cubo visto por su diagonal (las tres caras
    visibles sombreadas, las seis cámaras); Sym^2(S^1): el triángulo con dos lados identificados y la banda de Möbius."""
    L = Lamina(4600, 1500); cy = 760
    # (a) el cuadrado y su cámara x1 <= x2
    S = 560; X = lambda x, y: (380 + S * x, cy + S / 2 - S * y)
    L.poly([X(0, 0), X(1, 0), X(1, 1), X(0, 1)], P_INK, 1, 3.0)
    L.poly([X(0, 0), X(1, 1), X(0, 1)], P_BLUE, 1, 3.0, fillcol=P_BLUE, fa=0.22)
    for q in ((0, 0), (1, 0), (1, 1), (0, 1)): L.dot(*X(*q), 9, P_INK)
    # (b) el cubo [0,1]^3 visto a lo largo de (1,1,1): seis cámaras; la de x1 <= x2 <= x3 en verde
    n = np.ones(3) / 3 ** .5; e1 = np.array([1, -1, 0]) / 2 ** .5; e2 = np.cross(n, e1); S = 560
    P = lambda q: np.array([2160 + S * (np.asarray(q) @ e1), cy - S * (np.asarray(q) @ e2)])
    for k in range(3):                                              # las tres caras x_k = 1, que miran hacia el ojo
        F = [w for w in itertools.product((0, 1), repeat=3) if w[k] == 1]
        F = [F[0], F[1], F[3], F[2]]; L.face([P(w) for w in F], np.eye(3)[k], P_INK, 2.4, base=0.30)
    O = P((0, 0, 0)); assert np.allclose(O, P((1, 1, 1)))
    chambers = []
    for perm in itertools.permutations(range(3)):
        vs = [np.zeros(3)]
        for i in perm[::-1]: w = vs[-1].copy(); w[i] = 1; vs.append(w)
        chambers.append((perm, [O, P(vs[1]), P(vs[2])]))
    assert len(chambers) == 6
    for perm, tri in chambers:
        if perm == (0, 1, 2): L.poly(tri, P_GREEN, 1, 3.4, fillcol=P_GREEN, fa=0.35)
        else: L.poly(tri, P_INK, 0.8, 1.6)
    for w in itertools.product((0, 1), repeat=3): L.dot(*P(w), 9, P_INK)
    # (c) Sym^2(S^1): el triángulo, con los lados x1 = 0 y x2 = 1 identificados, y la banda de Möbius
    S = 520; X = lambda x, y: (3260 + S * x - S / 2, cy + S / 2 - S * y)
    L.poly([X(0, 0), X(1, 1), X(0, 1)], P_BLUE, 1, 3.0, fillcol=P_BLUE, fa=0.18)
    for a_, b_ in ((X(0, .3), X(0, .7)), (X(.3, 1), X(.7, 1))): L.arrow(a_, b_, P_RED, 5.0, 30, 1)
    for t in np.linspace(.15, .85, 6): L.line(X(0, t), X(t, t), P_BLUE, 0.6, 1.4)          # fibras Delta^1 sobre la diagonal
    P3, v = Lamina.cam(math.radians(-70), math.radians(28), 300, (4020, cy))
    R0, w0 = 1.0, 0.38; th = np.linspace(0, 2 * np.pi, 400)
    band = lambda t_, s_: np.stack([(R0 + s_ * np.cos(t_ / 2)) * np.cos(t_), (R0 + s_ * np.cos(t_ / 2)) * np.sin(t_), s_ * np.sin(t_ / 2)], -1)
    for t_ in np.linspace(0, 2 * np.pi, 40, endpoint=False):
        seg = band(np.full(30, t_), np.linspace(-w0, w0, 30)); fr = (seg @ v).mean() > -0.15
        L.pl(P3(seg)); L.st(P_BLUE, 0.85 if fr else 0.25, 2.0 if fr else 1.2)
    edge = band(np.linspace(0, 4 * np.pi, 800), w0)                    # el borde de la banda es una sola curva
    L.front_back(P3, v, edge, P_INK, 3.0)
    L.arrow((3640, cy), (3740, cy), P_GREY, 5.0, 30)
    L.sep(x=1300); L.sep(x=2920); L.save("fig08_sym.png")

# ---------------------------------------------------------------- fig09: Prop. bolas (terminos, K_k, k*)
def fig09():
    """Lámina: Prop. términos y bolas. Izquierda: los términos V_2k = phi^-k / k! en s = -1, como columnas en axonometría (su suma es
    e^{1/phi}). Derecha: K_k - kappa_0 = -log V_2k por nivel s = 1..5, con el mínimo (hueco) en k* = floor(phi^s)."""
    L = Lamina(4600, 1800); base = 1500
    term = [phi ** (-i) / math.factorial(i) for i in range(9)]
    assert abs(sum(phi ** (-i) / math.factorial(i) for i in range(60)) - math.exp(1 / phi)) < 1e-12
    W0, H0, dx, dy = 150, 1100, 50, 34
    L.line((240, base), (1900, base), P_INK, 1, 2.4)
    for k, t in enumerate(term):
        x = 300 + k * 190; h = H0 * t
        front = [(x, base), (x + W0 * .6, base), (x + W0 * .6, base - h), (x, base - h)]
        side = [(x + W0 * .6, base), (x + W0 * .6 + dx, base - dy), (x + W0 * .6 + dx, base - h - dy), (x + W0 * .6, base - h)]
        top = [(x, base - h), (x + W0 * .6, base - h), (x + W0 * .6 + dx, base - h - dy), (x + dx, base - h - dy)]
        L.face(front, np.array([0, -1, 0.2]), P_BLUE, 2.0, base=0.10, tint=P_BLUE, ta=0.45)
        L.face(side, np.array([1, 0, 0.2]), P_BLUE, 2.0, base=0.30, tint=P_BLUE, ta=0.35)
        if h > 2: L.face(top, np.array([0, 0, 1.0]), P_BLUE, 2.0, base=0.02, tint=P_BLUE, ta=0.2)
    # derecha: las curvas K
    x0, y0, sx, sy = 2350, 1050, 75, 26
    X = lambda k, K: (x0 + sx * k, y0 - sy * K)
    L.line(X(0, 0), X(26, 0), P_INK, 0.6, 1.6, (6, 6)); L.line(X(0, -12), X(0, 30), P_INK, 1, 2.2)
    for k in range(0, 26, 5): L.line((x0 + sx * k, y0 - 12), (x0 + sx * k, y0 + 12), P_INK, 0.6, 1.6)
    for s_ in (1, 2, 3, 4, 5):
        ks_ = np.arange(0, 25); K = np.array([-i * s_ * LOGPHI + math.lgamma(i + 1) for i in ks_]); kstar = int(phi ** s_)
        assert int(np.argmin(K)) == kstar
        m = K < 30; L.pl([X(k, v) for k, v in zip(ks_[m], K[m])]); L.st(P_LEV[s_], 1, 2.8)
        for k, v in zip(ks_[m], K[m]): L.dot(*X(k, v), 5, P_LEV[s_])
        L.dot(*X(kstar, K[kstar]), 14, P_LEV[s_], fill=False, w=3.4)
    L.sep(x=2100); L.save("fig09_K.png")

# ---------------------------------------------------------------- fig10: Props. semiplano y Busemann
def fig10():
    """Lámina: Props. semiplano y horociclos: los horociclos tangentes en 0 de diámetro phi^s y sus imágenes por S, las rectas
    t = phi^-s, a distancia log phi una de otra."""
    L = Lamina(3600, 1600); ss = [-2, -1, 0, 1, 2]; S = 470; base = 1400
    for s_ in ss:                                                     # S: z -> -1/z lleva el horociclo de diámetro D a Im = 1/D
        D = phi ** s_; z = 1j * D / 2 + D / 2 * np.exp(1j * np.linspace(0.1, 6.1, 40)); w = -1 / z
        assert np.allclose(w.imag, 1 / D)
    X = lambda x, y: (900 + S * x, base - S * y)
    for k in range(-8, 9): L.line(X(k * .25, 0), X(k * .25, 2.75), P_INK, 0.06, 1.0)
    L.line(X(-1.75, 0), X(1.75, 0), P_INK, 1, 3.2)
    for i, s_ in sorted(enumerate(ss), key=lambda t: -phi ** t[1]):
        D = phi ** s_; L.circle(*X(0, D / 2), S * D / 2, P_LEV[i], 1, 3.2, fillcol=P_LEV[i], fa=0.05)
        L.dot(*X(0, D), 10, P_LEV[i])
    L.line(X(0, 0), X(0, 2.7), P_INK, 0.35, 1.4, (6, 6)); L.dot(*X(0, 0), 10, P_INK)
    X2 = lambda x, y: (2700 + S * x, base - S * y)
    for k in range(-8, 9): L.line(X2(k * .25, 0), X2(k * .25, 2.75), P_INK, 0.06, 1.0)
    L.line(X2(-1.5, 0), X2(1.5, 0), P_INK, 1, 3.2)
    for i, s_ in enumerate(ss): L.line(X2(-1.5, phi ** (-s_)), X2(1.5, phi ** (-s_)), P_LEV[i], 1, 3.2)
    for i in range(4):                                                # los saltos de b = -log t son todos log phi
        t1, t2 = phi ** (-ss[i]), phi ** (-ss[i + 1]); assert abs(math.log(t1 / t2) - LOGPHI) < 1e-12
        L.darrow(X2(-1.2 + .3 * i, t2), X2(-1.2 + .3 * i, t1), P_INK, 2.0, 18)
    L.arrow((1780, 760), (1950, 760), P_GREY, 5.0, 34)
    L.sep(x=1860); L.save("fig10_horociclos.png")

# ---------------------------------------------------------------- fig11: Props. orbifold y elipticos
def fig11():
    """Lámina: Props. orbifold y puntos elípticos. Izquierda: el semiplano con la teselación de PSL(2,Z) (tenue), el dominio fundamental
    (azul), la cúspide y los puntos fijos de z -> t - 1/z: i (t = 0, orden 2), omega (t = 1, orden 3) y e^{i pi/5} (t = phi, orden 5).
    Derecha: la recta de la traza: elíptico |t| < 2 (azul), parabólico t = 2, hiperbólico (rojo), con t = 0, 1, phi, 2, 3 (Cat)."""
    L = Lamina(4400, 1900); S = 620; cx, base = 1150, 1600; X = lambda z: (cx + S * z.real, base - S * z.imag)
    th = np.linspace(0, np.pi, 300)
    xs = np.linspace(-.5, .5, 120); dom = [X(complex(x, math.sqrt(1 - x * x))) for x in xs] + [X(complex(.5, 2.2)), X(complex(-.5, 2.2))]
    L.poly(dom, P_BLUE, 0.9, 2.0, fillcol=P_BLUE, fa=0.13)
    arcs = set()                                                      # la teselación: imágenes de los lados por T^k y S
    for k in range(-3, 4):
        for (c0, r0) in ((k, 1.0), (k + .5, .5), (k - .5, .5), (k + 1 / 3, 1 / 3), (k - 1 / 3, 1 / 3), (k + 2 / 3, 1 / 3), (k + .25, .25), (k + .75, .25)):
            arcs.add((round(c0, 6), round(r0, 6)))
    for c0, r0 in arcs:
        z = c0 + r0 * np.exp(1j * th); m = abs(z.real) < 1.75
        if m.sum() > 1: L.pl([X(w) for w in z[m]]); L.st(P_INK, 0.18 if r0 < 1 else 0.35, 1.2)
    for x in np.arange(-1.5, 1.6, 1.0): L.line(X(complex(x, math.sqrt(3) / 2)), X(complex(x, 2.2)), P_INK, 0.35 if abs(x) > .6 else 0.9, 1.4)
    L.line(X(complex(-1.8, 0)), X(complex(1.8, 0)), P_INK, 1, 3.0)
    for t, col in ((0, P_BLUE), (1, P_GREEN), (phi, P_GOLD)):
        z = (t + np.sqrt(complex(t * t - 4))) / 2; assert abs(z - (t - 1 / z)) < 1e-12 and abs(abs(z) - 1) < 1e-12
        L.dot(*X(z), 15, col)
    L.dot(*X(complex(0, 2.2)), 13, P_INK, fill=False, w=3)
    # la traza
    x0, y0, st_ = 2550, 950, 450; T_ = lambda t: x0 + st_ * (t + .3)
    L.poly([(T_(-.3), y0 - 160), (T_(2), y0 - 160), (T_(2), y0 + 160), (T_(-.3), y0 + 160)], P_BLUE, 0.6, 1.4, fillcol=P_BLUE, fa=0.10)
    L.poly([(T_(2), y0 - 160), (T_(3.6), y0 - 160), (T_(3.6), y0 + 160), (T_(2), y0 + 160)], P_RED, 0.6, 1.4, fillcol=P_RED, fa=0.09)
    L.line((T_(-.3), y0), (T_(3.6), y0), P_INK, 1, 2.6); L.line((T_(2), y0 - 200), (T_(2), y0 + 200), P_INK, 0.8, 2.2, (8, 6))
    for t, col in ((0, P_BLUE), (1, P_GREEN), (phi, P_GOLD), (2, P_INK), (3, P_RED)): L.dot(T_(t), y0, 15, col)
    L.sep(x=2350); L.save("fig11_orbifold.png")

# ---------------------------------------------------------------- fig12: Lema plano, Props. pentagono y bit cristalografico (1)-(3)
# ---------------------------------------------------------------- fig13: Prop. bit cristalografico (4)
def fig13():
    """Lámina: Prop. cristal (4): la capa Z[ω] vista desde arriba, con las huellas de las esferas de Ewald de radios k = 1.9 (azul,
    13 varillas) y phi k (verde, 37), como en la lámina 8 de Palacio."""
    L = Lamina(2600, 2600); cx, cy, S = 1300, 1300, 330; k1 = 1.9; k2 = k1 * phi; w = complex(.5, 3 ** .5 / 2)
    g = np.array([i + j * w for i in range(-8, 9) for j in range(-8, 9)]); r = abs(g); g = g[r < 3.6]; r = abs(g)
    assert (r < k1).sum() == 13 and (r < k2).sum() == 37
    X = lambda z: (cx + S * z.real, cy - S * z.imag)
    L.circle(cx, cy, S * 3.6, P_INK, 0.85, 2.4, fillcol=P_INK, fa=0.02)
    for z in g:
        for d in (1, w, w - 1):
            if abs(z + d) < 3.6: L.line(X(z), X(z + d), P_INK, 0.15, 1.1)
    L.circle(cx, cy, S * k2, P_GREEN, 1, 3.0, fillcol=P_GREEN, fa=0.06)
    L.circle(cx, cy, S * k1, P_BLUE, 1, 3.0, fillcol=P_BLUE, fa=0.08)
    for z, rr in zip(g, r):
        if rr < k1: L.dot(*X(z), 13, P_BLUE)
        elif rr < k2: L.dot(*X(z), 11, P_GREEN)
        else: L.dot(*X(z), 5, P_GREY)
    L.dot(cx, cy, 15, P_INK, fill=False, w=3.4)
    L.save("fig13_capa.png")

# ---------------------------------------------------------------- fig14: Prop. 6 sqrt 3
def fig14():
    """Lámina: Prop. seis raíz de tres: el hexágono de lado 2 de Z[ω], de área 6 sqrt3 = 12 celdas, con la tríada 1/2 omega^k."""
    L = Lamina(2600, 2400); cx, cy, S = 1300, 1220, 470; w = complex(.5, 3 ** .5 / 2)
    X = lambda z: (cx + S * z.real, cy - S * z.imag)
    inh = lambda i, j: max(abs(i), abs(j), abs(i + j)) <= 2
    for i in range(-5, 6):                                            # la red Z[ω], tenue fuera del hexágono
        for j in range(-5, 6):
            z = i + j * w
            if abs(z) > 2.45: continue
            for d in (1, w, w - 1):
                if abs(z + d) <= 2.45: L.line(X(z), X(z + d), P_INK, 0.12, 1.0)
    hexv = [2 * w ** j for j in range(6)]; L.poly([X(z) for z in hexv], P_GREEN, 1, 3.4, fillcol=P_GREEN, fa=0.10)
    tris = 0
    for i in range(-2, 3):
        for j in range(-2, 3):
            if not inh(i, j): continue
            for di, dj in ((1, 0), (0, 1), (-1, 1)):
                if inh(i + di, j + dj): L.line(X(i + j * w), X(i + di + (j + dj) * w), P_GREEN, 0.7, 1.6)
            if inh(i + 1, j) and inh(i, j + 1): tris += 1
            if inh(i + 1, j) and inh(i + 1, j - 1): tris += 1
    area = 1.5 * 3 ** .5 * 4; assert abs(area - 6 * 3 ** .5) < 1e-12 and tris == 24 and abs(area / (3 ** .5 / 2) - 12) < 1e-12
    for i in range(-2, 3):
        for j in range(-2, 3):
            if inh(i, j): L.dot(*X(i + j * w), 8, P_INK)
    tri = [.5 * np.exp(2j * np.pi * j / 3) for j in range(3)]; assert abs(abs(tri[0] - tri[1]) - 3 ** .5 / 2) < 1e-12
    L.poly([X(z) for z in tri], P_RED, 1, 3.2, fillcol=P_RED, fa=0.35)
    for z in tri: L.dot(*X(z), 11, P_RED)
    L.dot(cx, cy, 9, P_INK, fill=False, w=3)
    L.save("fig14_seis_raiz_tres.png")

# ---------------------------------------------------------------- fig15: Prop. cuerda de rango 3 (H3 -> D6)
def h3_roots():
    R = set()
    for i in range(3):
        for s in (1, -1): v = [0, 0, 0]; v[i] = s; R.add(tuple(v))
    base = (1, phi, 1 / phi)
    for sh in range(3):
        for sg in itertools.product((1, -1), repeat=3):
            R.add(tuple(round(.5 * sg[i] * base[(i - sh) % 3], 12) for i in range(3)))
    return np.array(sorted(R))
def fig15():
    """Lámina: Prop. cuerda de rango 3: las 30 raíces de H3 sobre la esfera (llenas delante, huecas detrás) y sus múltiplos por
    phi^-1 en la esfera interior, vistas por un eje de orden 5 y por uno de orden 3."""
    R = h3_roots(); assert len(R) == 30 and np.allclose((R ** 2).sum(1), 1)
    L = Lamina(4000, 2000); Sx = 760
    def gira(ax_, ang):
        a_ = ax_ / np.linalg.norm(ax_); K = np.array([[0, -a_[2], a_[1]], [a_[2], 0, -a_[0]], [-a_[1], a_[0], 0]])
        return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K
    tup = lambda A: {tuple(np.round(x, 6)) for x in A}
    for ax_, n_ in ((np.array([0, phi, 1]), 5), (np.array([1, 1, 1.]), 3)): assert tup(R @ gira(ax_, 2 * math.pi / n_).T) == tup(R)
    for k, axis in enumerate((np.array([0, phi, 1]), np.array([1, 1, 1.]))):
        nn = axis / np.linalg.norm(axis); u = np.cross(nn, [1, 0, 0]); u /= np.linalg.norm(u); vv = np.cross(nn, u)
        cx, cy = 1000 + 2000 * k, 1000
        L.sphere(cx, cy, Sx, rim=P_INK, w=2.6)
        th = np.linspace(0, 2 * np.pi, 300)
        for a in range(6):                                           # meridianos por el eje de la vista, tenues
            m = np.cos(a * np.pi / 6) * u + np.sin(a * np.pi / 6) * vv
            circ = np.outer(np.cos(th), m) + np.outer(np.sin(th), nn)
            fr = circ @ nn > 0; pts = np.stack([cx + Sx * (circ @ u), cy - Sx * (circ @ vv)], 1)
            on = False; L.c.new_path()
            for q, ok in zip(pts, fr):
                if ok: (L.c.line_to if on else L.c.move_to)(*q); on = True
                else: on = False
            L.st(P_INK, 0.22, 1.0)
        L.circle(cx, cy, Sx / phi, P_INK, 0.45, 1.4, (6, 6))
        for rad, big in ((1 / phi, False), (1.0, True)):
            P_ = rad * R; d = P_ @ nn
            for q, dd in sorted(zip(P_, d), key=lambda t: t[1]):
                x, y = cx + Sx * (q @ u), cy - Sx * (q @ vv)
                if dd >= -1e-9: L.dot(x, y, 15 if big else 10, P_ORANGE, fill=big, w=3)
                else: L.dot(x, y, 9 if big else 6, P_ORANGE, fill=False, w=1.6)
    L.sep(x=2000); L.save("fig15_icosaedro.png")

# ---------------------------------------------------------------- fig16: Props. toro de Hopf y nudo torico
def fig16():
    """Lámina: Props. toro de Hopf y nudo tórico: el toro T_1 (a/b = phi^2) en proyección estereográfica, sombreado, y la curva
    (a e^{2 pi i q t}, b e^{2 pi i p t}) para s = 0, 1, 2: T(3,2), T(5,3), T(8,5); tramos ocultos punteados."""
    n_ = 1; a2 = phi ** (2 * n_) / luc(2 * n_); a, b = a2 ** .5, (1 - a2) ** .5
    assert abs(a / b - phi ** 2) < 1e-12 and abs(4 * np.pi ** 2 * a * b - 4 * np.pi ** 2 / 3) < 1e-9
    def stp(al, be):
        d = 1 - b * np.sin(be); return np.stack([a * np.cos(al) / d, a * np.sin(al) / d, b * np.cos(be) / d], -1)
    L = Lamina(5400, 1700)
    for i, s_ in enumerate((0, 1, 2)):
        P, v = Lamina.cam(math.radians(-60), math.radians(30), 330, (900 + 1800 * i, 860))
        A, B = np.meshgrid(np.linspace(0, 2 * np.pi, 97), np.linspace(0, 2 * np.pi, 49))
        Q = stp(A, B); quads = []
        for r in range(Q.shape[0] - 1):
            for c_ in range(Q.shape[1] - 1):
                F = np.array([Q[r, c_], Q[r, c_ + 1], Q[r + 1, c_ + 1], Q[r + 1, c_]])
                nn = np.cross(F[1] - F[0], F[3] - F[0]); nn = nn / (np.linalg.norm(nn) + 1e-15)
                quads.append((F.mean(0) @ v, F, nn))
        quads.sort(key=lambda t: t[0])
        for dep, F, nn in quads:
            if nn @ v < 0: nn = -nn
            lum = max(0.0, nn @ P_LIGHT); L.pl(P(F), True); L.fill(P_PAPER, 1, keep=True)
            L.fill(P_INK, 0.36 * (1 - lum) ** 1.3 + 0.03, keep=True); L.st(P_INK, 0.05, 0.6)
        q, p_ = fib(s_ + 4), fib(s_ + 3); t = np.linspace(0, 2 * np.pi, 6000); cur = stp(q * t, p_ * t)
        # visibilidad exacta por un tampón de profundidad: cada cara pinta su índice, de atrás hacia delante
        from PIL import Image as _I, ImageDraw as _D
        ids = _I.new("I", (L.W, L.H), -1); dr = _D.Draw(ids); dep_ = []
        for k_, (dep, F, nn) in enumerate(quads): dr.polygon([tuple(map(float, q_)) for q_ in P(F)], fill=k_); dep_.append(dep)
        ids = np.array(ids); dep_ = np.array(dep_); tol = 0.06
        qq = np.rint(P(cur)).astype(int); kk = ids[qq[:, 1], qq[:, 0]]
        fr = (kk < 0) | (cur @ v >= dep_[np.maximum(kk, 0)] - tol)
        L.masked(P, cur, ~fr, P_LEV[s_ + 1], 0.40, 1.5, (6, 6)); L.masked(P, cur, fr, P_LEV[s_ + 1], 1, 3.4)
    L.sep(x=1800); L.sep(x=3600); L.save("fig16_hopf_nudo.png")

# ---------------------------------------------------------------- fig17: Props. E8 e isometrias ciclotomicas
def unit_icosians():
    U = set(); H = .5
    for i in range(4):
        for s in (1, -1): v = [0.] * 4; v[i] = s; U.add(tuple(v))
    for sg in itertools.product((1, -1), repeat=4): U.add(tuple(H * s for s in sg))
    base = [0, 1, -1 / phi, phi]     # (0, 1, sigma(phi)=1-phi, phi)/2 en el lugar iota_1
    for p in itertools.permutations(range(4)):
        if sum(1 for i in range(4) for j in range(i) if p[j] > p[i]) % 2 == 0:
            for sg in itertools.product((1, -1), repeat=4): U.add(tuple(round(H * sg[k] * base[p[k]], 12) for k in range(4)))
    return np.array(sorted(U))
def qm(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return np.array([a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2])
def fig17():
    """Lámina: Props. E8 y E8-ciclo: las 240 raíces en un plano propio de x -> uxv para los tres pares (u, v): la 600-celdas de
    radio 1 (llenas) y la de radio phi^-1 (huecas)."""
    U = unit_icosians(); byre = lambda c: U[np.argmin(abs(U[:, 0] - c) + 1e-3 * np.arange(len(U)) / len(U))]
    u10, u5, v4, v3 = byre(phi / 2), byre(1 / (2 * phi)), byre(0), byre(-.5)
    L = Lamina(5400, 1900); Sx = 760
    for i, (u, v, N) in enumerate([(u10, v4, 20), (u5, v3, 15), (u10, v3, 30)]):
        M = np.array([qm(qm(u, e), v) for e in np.eye(4)]).T; ev, V = np.linalg.eig(M)
        k = np.angle(ev) * N / (2 * np.pi); assert np.allclose(k, np.round(k), atol=1e-6) and all(math.gcd(int(round(x)), N) == 1 for x in k)
        best = max(range(4), key=lambda j: (round(np.abs(U @ V[:, j].conj()).max(), 6), -j)); f = U @ V[:, best].conj(); f = f / np.abs(f).max()
        cx, cy = 900 + 1800 * i, 950
        for rr in sorted(set(np.round(np.abs(f), 6))): L.circle(cx, cy, Sx * rr, P_INK, 0.12, 1.0); L.circle(cx, cy, Sx * rr / phi, P_INK, 0.08, 1.0)
        for th_ in range(N):                                         # la isometría gira 2 pi / N: los N radios, tenues
            a = 2 * math.pi * th_ / N; L.line((cx, cy), (cx + Sx * 1.04 * math.cos(a), cy - Sx * 1.04 * math.sin(a)), P_INK, 0.05, 1.0)
        for z in f: L.dot(cx + Sx * z.real / phi, cy - Sx * z.imag / phi, 7, P_RED, fill=False, w=2.0)
        for z in f: L.dot(cx + Sx * z.real, cy - Sx * z.imag, 9, P_BLUE)
    L.sep(x=1800); L.sep(x=3600); L.save("fig17_E8.png")

# ---------------------------------------------------------------- fig18: Prop. garganta de Palacio; Prop. rango m (7)
def fig18():
    """Lámina: Prop. garganta de Palacio: las horosferas de los niveles 0..4, esferas tangentes al borde en O, con sus cimas en
    rho_I = sqrt(2 phi^s), y un plano vertical que las corta en los horociclos."""
    L = Lamina(2800, 2400); P, v = Lamina.cam(math.radians(-58), math.radians(16), 430, (1400, 1900))
    Ds = [(2 * phi ** s_) ** .5 for s_ in range(5)]
    assert all(abs(.5 * math.log(Ds[k + 1] ** 2) - .5 * math.log(Ds[k] ** 2) - LOGPHI / 2) < 1e-12 for k in range(4))
    R0 = 2.6; th = np.linspace(0, 2 * np.pi, 400)                     # el borde: el plano z = 0
    for t in np.arange(-2.5, 2.51, .5):
        s_ = math.sqrt(max(R0 ** 2 - t ** 2, 0)); L.line(P([t, -s_, 0]), P([t, s_, 0]), P_INK, 0.10, 1.0); L.line(P([-s_, t, 0]), P([s_, t, 0]), P_INK, 0.10, 1.0)
    L.pl(P(np.stack([R0 * np.cos(th), R0 * np.sin(th), 0 * th], 1)), True); L.fill(P_INK, 0.03, keep=True); L.st(P_INK, 0.85, 2.4)
    for s_ in range(4, -1, -1):                                       # las horosferas, de la mayor a la menor
        D = Ds[s_]; cx, cy = P([0, 0, D / 2]); L.sphere(cx, cy, 430 * D / 2, rim=P_LEV[s_], w=2.8, a=0.55)
    pv = np.array([[-R0, 0, 0], [R0, 0, 0], [R0, 0, 4.0], [-R0, 0, 4.0]])  # el plano vertical H^2 por el eje
    L.pl(P(pv), True); L.fill(P_GOLD, 0.07, keep=True); L.st(P_GOLD, 0.6, 1.6)
    for s_ in range(5):
        D = Ds[s_]; hc = np.stack([D / 2 * np.cos(th), 0 * th, D / 2 + D / 2 * np.sin(th)], 1)
        L.pl(P(hc), True); L.st(P_LEV[s_], 1, 3.4)
        L.dot(*P([0, 0, D]), 11, P_LEV[s_])
    L.line(P([0, 0, 0]), P([0, 0, 4.0]), P_INK, 0.6, 1.6, (6, 6)); L.dot(*P([0, 0, 0]), 11, P_INK)
    L.save("fig18_garganta.png")

# ---------------------------------------------------------------- fig19: Props. autodualidad y cierre aritmetico
def fig19():
    """Lámina: Props. autodualidad y cierre aritmético: el corte por la diagonal en n = 1..5: la esfera central, de radio r_in (roja), y
    la de esquina, de radio 1/2, tangentes sobre la diagonal, con el alcance r_out; en n = 5 (oro), r_in = phi^-1 y r_out = phi."""
    L = Lamina(1850, 2700); S = 440; x0 = 520
    for t in (0, 1, 2): L.line((x0 + S * t, 150), (x0 + S * t, 2560), P_INK, 0.12, 1.2, (4, 8))          # marcas 0, 1, 2 del radio
    L.line((x0 + S * phi, 150), (x0 + S * phi, 2560), P_GOLD, 0.35, 1.4, (4, 8)); L.line((x0 + S / phi, 150), (x0 + S / phi, 2560), P_GOLD, 0.35, 1.4, (4, 8))
    for n in range(1, 6):
        ri, ro = (n ** .5 - 1) / 2, (n ** .5 + 1) / 2; y = 360 + (n - 1) * 490; col = P_GOLD if n == 5 else P_BLUE
        assert abs(ro - ri - 1) < 1e-12
        if n == 5: assert abs(ri - 1 / phi) < 1e-12 and abs(ro - phi) < 1e-12
        L.line((x0 - 80, y), (x0 + S * 2.15, y), P_INK, 0.45, 1.4, (6, 6))                         # la diagonal
        if ri > 0: L.sphere(x0, y, S * ri, rim=P_RED, w=2.6, tint=P_RED, ta=0.15)
        L.sphere(x0 + S * (n ** .5 / 2), y, S * .5, rim=col, w=2.8, tint=col if n == 5 else None, ta=0.12)
        L.dot(x0, y, 8, P_INK); L.dot(x0 + S * ri, y, 11, P_RED); L.dot(x0 + S * ro, y, 11, col, fill=False, w=3)
    L.save("fig19_cierre_en_5.png")

# ---------------------------------------------------------------- fig20: Props. esquinas en toda dimension y primos 2,3,5
def fig20():
    """Lámina: Props. esquinas en toda dimensión y primos de E8: tr lambda_n = 2 + 4/(n-1) para n = 2..26, sobre la recta parabólica
    tr = 2 (discontinua): rojo, unidad (toro, n = 2, 3, 5); azul, d_n sólo con 2, 3, 5; cuadro gris, otro primo; hueco, n cuadrado."""
    def pf(m):
        out = []; d = 2
        while m > 1:
            if m % d == 0:
                out.append(d)
                while m % d == 0: m //= d
            d += 1
        return out
    L = Lamina(5000, 1700); x0, y0, sx, sy = 300, 1450, 175, 260; X = lambda n, t: (x0 + sx * n, y0 - sy * (t - 1.5))
    for t in (2, 3, 4, 5, 6): L.line(X(1.5, t), X(26.5, t), P_INK, 0.08 if t != 2 else 1, 1.0 if t != 2 else 2.4, () if t != 2 else (10, 8))
    for n in range(2, 27): L.line((x0 + sx * n, y0 + 30), (x0 + sx * n, y0 + 60 + (25 if n % 5 == 0 else 0)), P_INK, 0.7, 1.6)
    smooth = []; pts = []
    for n in range(2, 27):
        tr = 2 + 4 / (n - 1); sq = int(round(n ** .5)) ** 2 == n
        if sq: pts.append((n, tr, "sq")); continue
        d = (n - 1) // math.gcd(4, n - 1); ok = all(q in (2, 3, 5) for q in pf(d))
        if ok: smooth.append(n)
        pts.append((n, tr, "toro" if d == 1 else ("liso" if ok else "otro")))
    assert smooth == [2, 3, 5, 6, 7, 10, 11, 13, 17, 19, 21, 26]
    xs = np.linspace(2, 26, 400); L.pl([X(n, 2 + 4 / (n - 1)) for n in xs]); L.st(P_INK, 0.25, 1.4)
    for n, tr, kind in pts:
        x, y = X(n, tr)
        if kind == "sq": L.dot(x, y, 13, P_GREY, fill=False, w=3)
        elif kind == "toro": L.dot(x, y, 18, P_RED)
        elif kind == "liso": L.dot(x, y, 14, P_BLUE)
        else: L.poly([(x - 12, y - 12), (x + 12, y - 12), (x + 12, y + 12), (x - 12, y + 12)], P_GREY, 1, 1, fillcol=P_GREY, fa=1)
    L.save("fig20_mas_alla.png")

# ---------------------------------------------------------------- geometria comun del icosaedro (unidades icosianas en el lugar iota_1)
def _conj(p): return np.array([p[0], -p[1], -p[2], -p[3]])
def _rot(u): return np.array([qm(qm(u, np.array([0, *e])), _conj(u))[1:] for e in np.eye(3)]).T
def _base(U, re):
    g = U[np.argmin(abs(U[:, 0] - re) + 1e-3 * np.arange(len(U)) / len(U))]; n = g[1:] / np.linalg.norm(g[1:])
    P = {tuple(np.round(qm(qm(_conj(x), np.array([0, *n])), x)[1:], 6) + 0.0) for x in U}
    return np.array(sorted(P))
_VIEW = np.array([[.86, -.5, .1], [.2, .5, .84]])        # proyeccion ortogonal fija
def _edges(ax, P, dot, depth=np.array([.47, .7, -.53]), **kw):
    for i in range(len(P)):
        for j in range(i):
            if abs(P[i] @ P[j] / (np.linalg.norm(P[i]) * np.linalg.norm(P[j])) - dot) < 1e-3:
                a, b = _VIEW @ P[i], _VIEW @ P[j]; front = (P[i] + P[j]) @ depth > -1e-9
                ax.plot([a[0], b[0]], [a[1], b[1]], alpha=1 if front else .3, **kw)


def _caras(V):
    """Caras de un poliedro convexo: triángulos del casco agrupados por normal, cada cara con sus vértices en orden."""
    from scipy.spatial import ConvexHull
    V = np.asarray(V, float); h = ConvexHull(V); grupos = {}
    for sim, eq in zip(h.simplices, h.equations):
        k = tuple(np.round(eq[:3], 5)); grupos.setdefault(k, set()).update(sim)
    caras = []
    for k, idx in grupos.items():
        idx = list(idx); n = np.array(k); c0 = V[idx].mean(0); a = V[idx[0]] - c0; a /= np.linalg.norm(a); b = np.cross(n, a)
        idx.sort(key=lambda i: math.atan2((V[i] - c0) @ b, (V[i] - c0) @ a)); caras.append((idx, n))
    return caras
def _solido(L, P, v, V, col=P_INK, w=2.2, tint=None, ta=0.0, base=0.30, ocultas=True):
    """Poliedro convexo al modo de las láminas: aristas ocultas punteadas y tenues, caras visibles sombreadas por la luz."""
    V = np.asarray(V, float); caras = _caras(V); Q = P(V)
    if ocultas:
        for idx, n in caras:
            if n @ v < 0:
                for i in range(len(idx)): L.line(Q[idx[i]], Q[idx[(i + 1) % len(idx)]], col, 0.30, w * 0.55, (5, 6))
    for idx, n in sorted(caras, key=lambda t: V[t[0]].mean(0) @ v):
        if n @ v >= 0: L.face(Q[idx], n, col, w, base=base, tint=tint, ta=ta)
    return caras

# ---------------------------------------------------------------- fig00: Introduccion, el recorrido
def fig00(lang="es"):
    """Figura 1: el mapa del recorrido (con rótulos: es el índice de lectura del artículo). Por dimensión, el objeto, la cuerda
    nueva y la lectura del nivel; el cierre en 5 de la garganta a la recta; más allá de 5, los rangos 5 a 11, Leech y el monstruo
    [L]. Acabado de las láminas: papel crema, línea fina, colores de los niveles y doble marco."""
    from matplotlib.patches import FancyArrowPatch
    fig, ax = plt.subplots(figsize=(W, 2.55)); clean(ax, False)
    en = lang == "en"; T = (lambda es, en_: en_ if en else es)
    st = [("1D", T("recta", "line"), "$A_1^2$", T("punto", "point")), ("2D", T("pent\u00e1gono;\nbits $i$, $\\omega$", "pentagon;\nbits $i$, $\\omega$"), "$A_4$", T("c\u00edrculo", "circle")),
          ("3D", T("icosaedro", "icosahedron"), "$D_6$", T("paralelo", "parallel")), ("4D", T("600-celdas", "600-cell"), "$E_8$", T("toro de Hopf", "Hopf torus")),
          ("5D", T("garganta\n$H^5$", "throat\n$H^5$"), T("de $E_8$", "of $E_8$"), T("horociclo", "horocycle"))]
    bw, gap = 1.34, 0.34
    for i, (d, ob, cu, niv) in enumerate(st):
        x = i * (bw + gap); col = LC[i] if i else INK
        ax.add_patch(Rectangle((x, 0), bw, 1.55, fc=col, alpha=.07 if i else .05, lw=0))
        ax.add_patch(Rectangle((x, 0), bw, 1.55, fill=False, ec=col, lw=.6))
        ax.text(x + bw / 2, 1.33, d, ha="center", va="center", fontsize=8.5, color=col)
        ax.text(x + bw / 2, .86, ob, ha="center", va="center", fontsize=6.4 if en else 7.2, linespacing=1.15)
        ax.text(x + bw / 2, .3, cu, ha="center", va="center", fontsize=8)
        ax.text(x + bw / 2, -.32, niv, ha="center", va="center", fontsize=7, color=GREY)
        if i < 4: ax.add_patch(FancyArrowPatch((x + bw + .04, .78), (x + bw + gap - .04, .78), arrowstyle="-|>", mutation_scale=7, lw=.6, color=INK))
    ax.text(-.12, .3, T("cuerda:", "string:"), ha="right", va="center", fontsize=7); ax.text(-.12, -.32, T("nivel:", "level:"), ha="right", va="center", fontsize=7, color=GREY)
    x5 = 4 * (bw + gap) + bw / 2; x1 = bw / 2; red = LC[4]
    ax.plot([x5, x5, x1, x1], [1.6, 2.02, 2.02, 1.64], color=red, lw=.7, solid_joinstyle="miter")
    ax.add_patch(FancyArrowPatch((x1, 1.72), (x1, 1.58), arrowstyle="-|>", mutation_scale=7, lw=.7, color=red))
    ax.text((x1 + x5) / 2, 2.3, T("cierre en 5: garganta", "closure at 5: throat") + " $\\to$ " + T("icosaedro", "icosahedron") + " $\\to$ $P^1(\\mathbb{F}_5)$ $\\to$ $\\mathbb{Z}[\\varphi]$ $\\to$ " + T("recta", "line"),
            ha="center", va="center", fontsize=7.8, color=red)
    x0 = 5 * (bw + gap) + .05; bw2, gap2 = 1.5, .3
    for j, (t1, t2) in enumerate([(T("rangos 5 a 11", "ranks 5\u201311"), T("sumas", "sums")), (T("rango 12", "rank 12"), "Leech, $H^{13}$"), ("[L]", T("monstruo", "Monster"))]):
        x = x0 + j * (bw2 + gap2)
        ax.add_patch(Rectangle((x, .3), bw2, .98, fill=False, ec=GREY, lw=.6, ls=(0, (3, 2)) if j == 2 else "-"))
        ax.text(x + bw2 / 2, 1.0, t1, ha="center", va="center", fontsize=6.8); ax.text(x + bw2 / 2, .56, t2, ha="center", va="center", fontsize=7.2)
        a0 = x0 - gap + .04 if j == 0 else x - gap2 + .04
        ax.add_patch(FancyArrowPatch((a0, .78), (x - .04, .78), arrowstyle="-|>", mutation_scale=7, lw=.6, color=INK))
    ax.set_xlim(-1.0, x0 + 3 * bw2 + 2 * gap2 + .1); ax.set_ylim(-.6, 2.5)
    save(fig, "fig00_route.png" if en else "fig00_recorrido.png")


def fig00b():
    """Lámina: el recorrido en miniaturas, sin texto, debajo del mapa. Arriba: la recta dorada (1D), el pentágono (2D), el
    icosaedro (3D), las 240 raíces de E8 en el plano de Coxeter (4D) y la garganta de horociclos (5D); el arco dorado es el cierre
    en 5. Abajo, más allá de 5: los rangos 5 a 11, Leech (anillo de 24) y el monstruo (literatura, punteado)."""
    L = Lamina(5600, 2300); y0 = 820; xs = [560 + 1120 * i for i in range(5)]
    x = xs[0]; L.line((x - 380, y0), (x + 380, y0), P_INK, 1, 3.0)
    for t, col in ((0, P_INK), (1 / phi, P_GOLD), (1, P_INK), (phi, P_GOLD)): L.dot(x - 380 + 760 * t / phi, y0, 13, col)
    x = xs[1]; R = 300; pts = [(x + R * math.sin(2 * math.pi * k / 5), y0 - R * math.cos(2 * math.pi * k / 5)) for k in range(5)]
    L.circle(x, y0, R, P_INK, 0.3, 1.4); L.poly(pts, P_GREEN, 1, 3.0, fillcol=P_GREEN, fa=0.08)
    L.poly([pts[(2 * k) % 5] for k in range(5)], P_GREEN, 0.7, 1.8)
    for q in pts: L.dot(*q, 11, P_GREEN)
    Vi = np.array([p_ for a_ in (1, -1) for b_ in (1, -1) for p_ in ((0, a_, b_ * phi), (a_, b_ * phi, 0), (b_ * phi, 0, a_))])
    P, v = Lamina.cam(math.radians(28), math.radians(22), 175, (xs[2], y0)); _solido(L, P, v, Vi, P_INK, 2.2, tint=P_ORANGE, ta=0.08)
    U = unit_icosians(); byre = lambda c: U[np.argmin(abs(U[:, 0] - c) + 1e-3 * np.arange(len(U)) / len(U))]
    M = np.array([qm(qm(byre(phi / 2), e), byre(-.5)) for e in np.eye(4)]).T; ev, Vv = np.linalg.eig(M)
    j = max(range(4), key=lambda j: (round(np.abs(U @ Vv[:, j].conj()).max(), 6), -j)); f = U @ Vv[:, j].conj(); f = f / np.abs(f).max()
    for z in f: L.dot(xs[3] + 320 * z.real / phi, y0 - 320 * z.imag / phi, 4.5, P_RED, fill=False, w=1.4)
    for z in f: L.dot(xs[3] + 320 * z.real, y0 - 320 * z.imag, 5.5, P_BLUE)
    x = xs[4]; base = y0 + 330
    for s_ in range(5):
        r = 40 * phi ** s_ * 0.95; L.circle(x, base - r, r, P_LEV[s_ + 1], 1, 2.4, fillcol=P_LEV[s_ + 1], fa=0.04)
    L.line((x - 380, base), (x + 380, base), P_INK, 1, 2.6); L.dot(x, base, 11, P_INK)
    for i in range(4): L.arrow((xs[i] + 420, y0), (xs[i + 1] - 400, y0), P_INK, 3.2, 26, 0.85)
    c = L.c; c.new_path(); c.move_to(xs[4], y0 - 420); c.curve_to(xs[4] - 300, y0 - 760, xs[0] + 300, y0 - 760, xs[0], y0 - 420)
    L.st(P_GOLD, 1, 4.0); L.pl([(xs[0], y0 - 400), (xs[0] - 22, y0 - 450), (xs[0] + 26, y0 - 446)], True); L.fill(P_GOLD, 1)
    y1 = 1850; bx = [2240, 3360, 4480]
    for k, x in enumerate(bx):
        L.poly([(x - 330, y1 - 300), (x + 330, y1 - 300), (x + 330, y1 + 300), (x - 330, y1 + 300)], P_INK, 0.9, 2.2, dash=(10, 8) if k == 2 else ())
    for i in range(1, 3): L.arrow((bx[i - 1] + 340, y1), (bx[i] - 340, y1), P_INK, 3.2, 26, 0.85)
    L.pl([(xs[4], base + 60), (xs[4], y1 - 440), (bx[0], y1 - 440)]); L.st(P_INK, 0.85, 3.2)
    L.arrow((bx[0], y1 - 442), (bx[0], y1 - 310), P_INK, 3.2, 26, 0.85)
    for m in range(7): L.circle(bx[0] - 250 + 83 * m, y1, 30, P_BLUE, 1, 2.0, fillcol=P_BLUE, fa=0.25)
    for k in range(24): a = 2 * math.pi * k / 24; L.dot(bx[1] + 220 * math.cos(a), y1 - 220 * math.sin(a), 11, P_VIOL)
    L.circle(bx[2], y1, 220, P_INK, 0.6, 2.0, (8, 8)); L.dot(bx[2], y1, 13, P_INK, fill=False, w=3)
    L.save("fig00b_miniaturas.png")

# ---------------------------------------------------------------- fig22: Prop. del cierre en F_5 (la cadena cerrada)
# ---------------------------------------------------------------- fig23: Prop. el icosaedro lleva a E8
def fig23():
    """Lámina: Props. fibras del icosaedro y McKay. (1) El icosaedro sombreado con las bases de las tres fibras: 12 vértices (oro),
    20 centros de cara (verde) y 30 puntos medios de arista (azul), las tres órbitas de los elementos de orden 5, 3 y 2.
    (2) Uno de los cinco cubos del dodecaedro, con sus dos tetraedros (la estela octángula). (3) El grafo de McKay del grupo
    binario del icosaedro, el diagrama afín de E8, con cada nodo de área proporcional a la dimensión de su representación."""
    U = unit_icosians(); Vb, Fc, Ed = _base(U, phi / 2), _base(U, .5), _base(U, 0.)
    assert (len(Vb), len(Fc), len(Ed)) == (12, 20, 30)
    Vb = Vb / np.linalg.norm(Vb, axis=1)[:, None]; caras = _caras(Vb)
    cen = np.array([Vb[idx].mean(0) for idx, n in caras])
    mid = np.array([(Vb[a_] + Vb[b_]) / 2 for a_ in range(12) for b_ in range(a_) if np.linalg.norm(Vb[a_] - Vb[b_]) < 1.1])
    un = lambda A: {tuple(np.round(x / np.linalg.norm(x), 5)) for x in A}
    assert len(cen) == 20 and len(mid) == 30 and un(cen) == un(Fc) and un(mid) == un(Ed)   # las órbitas de _base son esas
    L = Lamina(5400, 1900)
    P, v = Lamina.cam(math.radians(28), math.radians(22), 640, (900, 950))
    _solido(L, P, v, Vb, P_INK, 2.4, tint=P_GOLD, ta=0.05)
    for X_, col, r in ((mid, P_BLUE, 10), (cen, P_GREEN, 12), (Vb, P_GOLD, 15)):
        for q in X_:
            x, y = P(q)
            if q @ v > 1e-9: L.dot(x, y, r, col)
            else: L.dot(x, y, r * 0.6, col, fill=False, w=1.6)
    # (2) como la lámina 39 de Palacio: el dodecaedro con el cubo (±1,±1,±1) inscrito, la estela octángula del cubo y el icosaedro
    # dual, los tres sobre la esfera de radio sqrt3; aristas de una cara visible llenas, ocultas punteadas
    cube = np.array(list(itertools.product((1., -1.), repeat=3)))
    Dd = np.vstack([cube, [np.roll(np.array([0, a_ / phi, b_ * phi]), r) for a_ in (1, -1) for b_ in (1, -1) for r in range(3)]])
    Ic = np.array([np.roll(np.array([0, a_ * phi, b_ * 1.0]), r) for a_ in (1, -1) for b_ in (1, -1) for r in range(3)])
    Ic = Ic / np.linalg.norm(Ic[0]) * 3 ** .5
    assert np.allclose(np.linalg.norm(Dd, axis=1), 3 ** .5) and len(Dd) == 20
    cD, cI, cC = _caras(Dd), _caras(Ic), _caras(cube); assert (len(cD), len(cI), len(cC)) == (12, 20, 6)
    for idx, n_ in cD:                                                # cada pentágono tiene por diagonal una arista del cubo
        assert any(a_ < 8 and b_ < 8 and abs(np.linalg.norm(Dd[a_] - Dd[b_]) - 2) < 1e-9 for a_ in idx for b_ in idx)
    assert all(min(np.linalg.norm(Dd[idx].mean(0) / np.linalg.norm(Dd[idx].mean(0)) - w / np.linalg.norm(w)) for w in Ic) < 1e-9 for idx, n_ in cD)   # el icosaedro es el dual
    T1 = [k for k in range(8) if np.prod(cube[k]) > 0]; T2 = [k for k in range(8) if np.prod(cube[k]) < 0]
    P2, v2 = Lamina.cam(math.radians(-32), math.radians(21), 400, (2700, 960))
    def aristas(Vx, caras):
        E_ = {}
        for idx, n_ in caras:
            for k in range(len(idx)):
                e_ = tuple(sorted((idx[k], idx[(k + 1) % len(idx)]))); E_[e_] = E_.get(e_, False) or (n_ @ v2 > 0)
        return E_
    def alambre(Vx, caras, col, w, ocultas=True, a=1.0):
        Q_ = P2(Vx)
        for (a_, b_), vis in aristas(Vx, caras).items():
            if vis: L.line(Q_[a_], Q_[b_], col, a, w)
            elif ocultas: L.line(Q_[a_], Q_[b_], col, 0.35 * a, w * 0.55, (8, 8))
    L.circle(*P2(np.zeros(3)), 400 * 3 ** .5 * 0.794654472, P_INK, 0.45, 1.4, (5, 7))   # la esfera inscrita común
    fr = max(cD, key=lambda t: t[1] @ v2)                                # la cara pentagonal más de frente, en rojo tenue
    L.pl(P2(Dd[fr[0]]), True); L.fill(P_RED, 0.12)
    alambre(Ic, cI, P_GOLD, 2.0, ocultas=False)
    alambre(Dd, cD, P_INK, 2.4)
    for T, col in ((T1, P_RED), (T2, P_GREEN)):                         # la estela octángula: diagonales de las caras del cubo
        Q_ = P2(cube)
        for a_, b_ in itertools.combinations(T, 2):
            vis = any(a_ in idx and b_ in idx and n_ @ v2 > 0 for idx, n_ in cC)
            L.line(Q_[a_], Q_[b_], col, 0.9 if vis else 0.35, 2.4 if vis else 1.3, () if vis else (6, 6))
    alambre(cube, cC, P_BLUE, 3.6)
    for q in cube: L.dot(*P2(q), 11 if q @ v2 > 0 else 7, P_RED if np.prod(q) > 0 else P_GREEN, fill=q @ v2 > 0, w=2.2)
    for q in Ic:
        if q @ v2 > 0: L.dot(*P2(q), 8, P_GOLD)
    # (3) McKay: 1-2-3-4-5-6-4'-2' con 3' colgado de 6
    dims = [1, 2, 3, 4, 5, 6, 4, 2]; assert sum(d * d for d in dims) + 9 == 120
    xs = [3800 + 210 * i for i in range(8)]; y0 = 1150
    L.line((xs[0], y0), (xs[-1], y0), P_INK, 1, 3.0); L.line((xs[5], y0), (xs[5], y0 - 380), P_INK, 1, 3.0)
    for i, (x, d) in enumerate(zip(xs, dims)):
        L.circle(x, y0, 26 * d ** .5 * 1.4, P_INK, 1, 2.4, fillcol=P_GOLD if i == 0 else P_BLUE, fa=0.9 if i == 0 else 0.55)
    L.circle(xs[5], y0 - 380, 26 * 3 ** .5 * 1.4, P_INK, 1, 2.4, fillcol=P_BLUE, fa=0.55)
    L.sep(x=1800); L.sep(x=3600); L.save("fig23_icosaedro_E8.png")

# ---------------------------------------------------------------- fig25: Prop. el elemento de Coxeter en el diamante celeste
def _galois(p):
    """phi -> 1 - phi en las coordenadas de una unidad icosiana: phi/2 -> -1/(2 phi), 1/(2 phi) -> -phi/2."""
    def g(x):
        if abs(abs(x) - phi / 2) < 1e-9: return -np.sign(x) / (2 * phi)
        if abs(abs(x) - 1 / (2 * phi)) < 1e-9: return -np.sign(x) * phi / 2
        return x
    return np.array([g(x) for x in p])
def _coxeter_pesos():
    """Para x -> uxv (u de orden 10, v de orden 3, los de fig17): en cada lugar, el exponente e (en 2pi/30)
    de cada peso (m, mbar) de la izquierda y la derecha."""
    U = unit_icosians(); byre = lambda c: U[np.argmin(abs(U[:, 0] - c) + 1e-3 * np.arange(len(U)) / len(U))]
    u, v = byre(phi / 2), byre(-.5); out = {}
    for k in (1, 2):
        uk, vk = (u, v) if k == 1 else (_galois(u), _galois(v))
        L = np.array([qm(uk, e) for e in np.eye(4)]).T; R = np.array([qm(e, vk) for e in np.eye(4)]).T
        w, V = np.linalg.eig(L @ R)
        for j in range(4):
            x = V[:, j]; n = x.conj() @ x
            a = np.angle((x.conj() @ L @ x) / n) / (2 * np.pi) * 10; b = np.angle((x.conj() @ R @ x) / n) / (2 * np.pi) * 3
            m = (0.5 if a > 0 else -0.5, 0.5 if b > 0 else -0.5)
            e = int(round(np.angle(w[j]) / (2 * np.pi) * 30)) % 30
            assert abs(a - round(a)) < 1e-6 and abs(b - round(b)) < 1e-6
            out[(k, m)] = e
    return out
def _oct_mul(x, y):
    """Octoniones por Cayley-Dickson desde H: (a,b)(c,d) = (ac - d*b, da + bc*)."""
    qc = lambda p: np.array([p[0], -p[1], -p[2], -p[3]])
    a, b, c, d = x[:4], x[4:], y[:4], y[4:]
    return np.concatenate([qm(a, c) - qm(qc(d), b), qm(d, a) + qm(b, qc(c))])
def _e8_coxeter_plane(R):
    """Plano propio de e^{2 pi i/30} del producto de las reflexiones simples de E8 (coordenadas usuales)."""
    S = np.array([[1, -1, 0, 0, 0, 0, 0, 0], [0, 1, -1, 0, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0, 0, 0], [0, 0, 0, 1, -1, 0, 0, 0],
                  [0, 0, 0, 0, 1, -1, 0, 0], [0, 0, 0, 0, 0, 1, 1, 0], [-.5] * 8, [0, 0, 0, 0, 0, 1, -1, 0]], float)
    C = np.eye(8)
    for r in S: C = C @ (np.eye(8) - np.outer(r, r))
    w, V = np.linalg.eig(C); v = V[:, np.argmin(abs(w - np.exp(2j * np.pi / 30)))]
    return np.linalg.qr(np.stack([v.real, v.imag]).T)[0].T
def fig25():
    """Lámina del diamante, el cubo y E8, en el estilo de las láminas de Palacio (57, 41 y 43): fondo crema, sólidos sombreados
    por una luz fija, sombras caídas por rayos discontinuos y anillos de multiplicidad, doble marco, sin texto."""
    import cairocffi as cairo
    from PIL import Image
    E = _coxeter_pesos(); ex = sorted(E.values())
    assert ex == [m for m in range(1, 30) if math.gcd(m, 30) == 1] and all(E[(k, (-a, -b))] == 30 - E[(k, (a, b))] for (k, (a, b)) in E)
    INK = (0.09, 0.08, 0.07); PAPER = (0.972, 0.962, 0.94); GOLD = (0.72, 0.50, 0.06); VIOL = (0.45, 0.30, 0.62)
    RED = (0.83, 0.23, 0.17); BLUE = (0.18, 0.44, 0.70); GREEN = (0.18, 0.62, 0.36); ORANGE = (0.88, 0.54, 0.12); VIOL2 = (0.50, 0.36, 0.66)
    EVEN, ODD = GREEN, VIOL                                  # paridad +1 / -1 del cubo
    GREY = (0.55, 0.55, 0.55)
    Wp, Hp = 4200, 3700
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wp, Hp); c = cairo.Context(surf)
    c.set_source_rgb(*PAPER); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def camera(up, az, el, S, cen, ref):
        up = np.asarray(up, float); up /= np.linalg.norm(up); ref = np.asarray(ref, float)
        h1 = ref - np.dot(ref, up) * up; h1 /= np.linalg.norm(h1); h2 = np.cross(up, h1)
        hor = math.cos(az) * h1 + math.sin(az) * h2; v = math.cos(el) * hor + math.sin(el) * up
        right = np.cross(up, v); right /= np.linalg.norm(right); upv = np.cross(v, right)
        return (lambda p: np.stack([cen[0] + S * (np.asarray(p, float) @ right), cen[1] - S * (np.asarray(p, float) @ upv)], -1)), v
    def pl(xy, close=False):
        c.move_to(*xy[0]); [c.line_to(*q) for q in xy[1:]]
        if close: c.close_path()
    def st(col, a, w, dash=()):
        c.set_dash(list(dash)); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.set_dash([])
    def dot(x, y, r, col, fill=True, w=3.0):
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        if fill: c.set_source_rgba(*col, 1); c.fill()
        else: c.set_source_rgba(*PAPER, 1); c.fill_preserve(); st(col, 1, w)
    L = np.array([-0.5, 0.2, 0.84]); L /= np.linalg.norm(L)
    def solid(P, v, faces, diag=None):
        fs = [(np.mean(F, 0) @ v, F, nn) for F, nn in faces if nn @ v > 0]; fs.sort(key=lambda t: t[0])
        for dep, F, nn in fs:
            xy = P(F); lum = max(0, nn @ L); pl(xy, True); c.set_source_rgb(*PAPER); c.fill_preserve()
            c.set_source_rgba(*INK, 0.42 * (1 - lum) ** 1.4 + 0.03); c.fill_preserve(); st(INK, 1, 1.8)
            if diag:                                     # las diagonales de la cara: aristas de la estrella octangula
                for i, j in ((0, 2), (1, 3)):
                    col = EVEN if diag(F[i]) > 0 else ODD
                    pl(P(np.array([F[i], F[j]]))); st(col, 1, 4.2)
    def cube_faces(h, ctr=np.zeros(3)):
        out = []
        for i in range(3):
            for sg in (-1, 1):
                nn = np.zeros(3); nn[i] = sg; j, k = [x for x in range(3) if x != i]; F = []
                for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    w = ctr.copy(); w[i] += sg * h; w[j] += a_ * h; w[k] += b_ * h; F.append(w)
                out.append((np.array(F), nn))
        return out
    def shadows(P, pts, drop, col=INK, rings=(0, 8, 13, 18, 23)):
        mult = Counter(tuple(np.round(drop(q), 9)) for q in pts)
        for q in pts:
            a_, b_ = P(np.array([q, drop(q)])); c.move_to(*a_); c.line_to(*b_)
        st(INK, 0.28, 1.1, (5, 6))
        for q, m in mult.items():
            x, y = P(np.array(q)); r = rings[m]
            c.new_path(); c.arc(x, y, r + 5, 0, 2 * math.pi); c.set_source_rgba(*PAPER, 1); c.fill()
            for k in range(m): c.new_path(); c.arc(x, y, r - k * 5.2, 0, 2 * math.pi); st(col, 1, 2.0)
            c.new_path(); c.arc(x, y, 3.5, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
        return mult
    par = lambda q: 1 if np.prod(np.sign(np.round(q, 9))) > 0 else -1

    # ---------- fila 1, izquierda: el cubo de pie sobre un vértice O (la celda romboédrica de ángulo recto), con la diagonal
    # (1,1,1) vertical, como en el domo de Ewald; su esfera circunscrita toca el suelo en O, y el bicono de O al vértice opuesto
    # sobre el ecuador de esa esfera tiene por sección axial el cuadrado |R| + |T - sqrt3| <= sqrt3: el diamante de Penrose (lámina 57).
    # La sombra por la diagonal es el hexágono, que crece con el cubo.
    nn_ = np.ones(3) / 3 ** .5; e_ = [np.eye(3)[i] - nn_ / 3 ** .5 for i in range(3)]; a0_ = np.linalg.norm(e_[0])
    w1 = e_[0] / a0_; w2 = np.cross(nn_, w1)
    S1 = 132; P, v = camera(nn_, math.radians(70), math.radians(30), S1, (720, 1290), ref=[1, -1, 0])
    th = np.linspace(0, 2 * np.pi, 400); R0 = 3.7
    for k in range(3):                                   # el suelo Z[ω] por O, perpendicular a la diagonal
        d = e_[k] / a0_; perp = np.cross(nn_, d)
        for t in range(-9, 10):
            o = t * a0_ * math.sqrt(3) / 2
            if abs(o) >= R0: continue
            s_ = math.sqrt(R0 ** 2 - o ** 2); pl(P(np.array([perp * o - s_ * d, perp * o + s_ * d])))
    st(INK, 0.18, 1.2)
    pl(P(R0 * (np.outer(np.cos(th), w1) + np.outer(np.sin(th), w2))), True); st(INK, 0.85, 2.4)
    flat = lambda q: q - (q @ nn_) * nn_
    for side, col, dash in ((2, RED, ()), (4, ORANGE, (14, 10))):
        cub = np.array(list(itertools.product((0., side), repeat=3)))           # el cubo de lado 'side' de pie sobre O
        hexv = [flat(q) for q in cub if 0 < q @ nn_ < side * 3 ** .5 - 1e-9]
        assert len(hexv) == 6 and np.allclose([np.linalg.norm(h) for h in hexv], side * math.sqrt(2 / 3))
        hexv = sorted(hexv, key=lambda h: math.atan2(h @ w2, h @ w1)); pl(P(np.array(hexv)), True); st(col, 0.95, 2.8, dash)
    cube = np.array(list(itertools.product((0., 2.), repeat=3)))
    six = [q for q in cube if 0 < q @ nn_ < 2 * 3 ** .5 - 1e-9]
    for q in cube:
        if q @ nn_ > 1e-9: pl(P(np.array([q, flat(q)]))); st(INK, 0.28, 1.1, (5, 6))
    parO = lambda q: 1 if (int(round(q.sum() / 2)) % 2 == 0) else -1               # paridad del vértice (peso par/impar)
    for q in six: dot(*P(flat(q)), 12, EVEN if parO(q) > 0 else ODD, fill=parO(q) > 0, w=3.4)
    dot(*P(np.zeros(3)), 9, INK)
    # la esfera circunscrita (centro en la diagonal a altura sqrt3, radio sqrt3): pasa por los 8 vértices y toca el suelo en O
    C_ = 3 ** .5 * nn_; assert np.allclose(np.linalg.norm(cube - C_, axis=1), 3 ** .5)
    cx_, cy_ = P(C_); Rs = S1 * 3 ** .5
    g_ = cairo.RadialGradient(cx_ - .4 * Rs, cy_ - .4 * Rs, 0, cx_, cy_, Rs); g_.add_color_stop_rgba(0, 1, 1, 1, .75); g_.add_color_stop_rgba(.85, *PAPER, .4); g_.add_color_stop_rgba(1, *INK, .12)
    c.new_path(); c.arc(cx_, cy_, Rs, 0, 2 * math.pi); c.set_source(g_); c.fill(); c.new_path(); c.arc(cx_, cy_, Rs, 0, 2 * math.pi); st(INK, 0.6, 1.6)
    top = 2 * 3 ** .5 * nn_; eq = C_ + 3 ** .5 * (np.outer(np.cos(th), w1) + np.outer(np.sin(th), w2))
    for a_ in np.linspace(0, 2 * np.pi, 48, endpoint=False):          # el bicono: el rombo de Penrose girado
        g0 = C_ + 3 ** .5 * (math.cos(a_) * w1 + math.sin(a_) * w2)
        for tp in (np.zeros(3), top): pl(P(np.array([g0, tp]))); st(INK, 0.06 if (g0 - C_) @ v < 0 else 0.15, 0.9)
    fr_ = (eq - C_) @ v > 0
    for msk, a_, w_, ds in ((~fr_, 0.35, 1.4, (6, 6)), (fr_, 1, 2.6, ())):
        on = False
        for q, ok_ in zip(P(eq), msk):
            if ok_: (c.line_to if on else c.move_to)(*q); on = True
            else: on = False
        st(INK, a_, w_, ds)
    rt_ = np.cross(nn_, v); rt_ /= np.linalg.norm(rt_)                # la sección axial de frente: el diamante
    dia = np.array([np.zeros(3), C_ + 3 ** .5 * rt_, top, C_ - 3 ** .5 * rt_])
    assert np.isclose(np.linalg.norm(dia[1] - dia[0]), np.linalg.norm(dia[2] - dia[1])) and abs((dia[1] - dia[0]) @ (dia[2] - dia[1])) < 1e-9
    pl(P(dia), True); c.set_source_rgba(*RED, 0.12); c.fill_preserve(); st(RED, 1, 3.6)
    # el cubo en alambre, con la estrella octángula (diagonales de las caras: verde par, violeta impar)
    Ec_ = [(i, j) for i, j in itertools.combinations(range(8), 2) if abs(np.linalg.norm(cube[i] - cube[j]) - 2) < 1e-9]
    ctr = C_
    for i, j in Ec_:
        mid = (cube[i] + cube[j]) / 2; vis = any(((mid - ctr) * np.eye(3)[k]) @ np.eye(3)[k] != 0 and np.sign(cube[i][k] - 1) * v[k] > 0
                                                for k in range(3) if cube[i][k] == cube[j][k])
        pl(P(cube[[i, j]])); st(BLUE, 1 if vis else .5, 3.0 if vis else 1.6, () if vis else (10, 9))
    for i, j in itertools.combinations(range(8), 2):
        if abs(np.linalg.norm(cube[i] - cube[j]) - 2 * 2 ** .5) < 1e-9:
            kk = [k for k in range(3) if cube[i][k] == cube[j][k]][0]
            vis = np.sign(cube[i][kk] - 1) * v[kk] > 0
            pl(P(cube[[i, j]])); st(EVEN if parO(cube[i]) > 0 else ODD, 1 if vis else .45, 3.2 if vis else 1.6, () if vis else (8, 8))
    for q in cube: dot(*P(q), 9, EVEN if parO(q) > 0 else ODD, fill=parO(q) > 0, w=3)
    for q in (np.zeros(3), top): dot(*P(q), 11, INK)
    for q in (dia[1], dia[3]): dot(*P(q), 11, INK, fill=False, w=3)

    # ---------- fila 1, centro: el cubo {±1}^3 cae por (1,1,1) sobre Z[ω] (láminas 43 y 41)
    n = np.ones(3) / 3 ** .5; C0 = 3.6; R0 = 2.5
    e = [np.eye(3)[i] - n / 3 ** .5 for i in range(3)]; a0 = np.linalg.norm(e[0]); u1 = e[0] / a0; u2 = np.cross(n, u1)
    dropn = lambda q: q - (q @ n + C0) * n
    def floor_tri(P, R0=2.5):
        base = -C0 * n
        for k in range(3):
            d = e[k] / a0; perp = np.cross(n, d)
            for t in range(-8, 9):
                o = t * a0 * math.sqrt(3) / 2
                if abs(o) >= R0: continue
                s_ = math.sqrt(R0 ** 2 - o ** 2); pl(P(np.array([base + perp * o - s_ * d, base + perp * o + s_ * d])))
        st(INK, 0.18, 1.2)
        pl(P(base + R0 * (np.outer(np.cos(th), u1) + np.outer(np.sin(th), u2))), True); st(INK, 0.85, 2.4)
    # el dodecaedro con el cubo inscrito y el icosaedro dual (lámina 39), sobre el eje (1,1,1), cayendo sobre Z[ω]
    P, v = camera(n, math.radians(70), math.radians(30), 205, (2100, 760), ref=[1, -1, 0]); floor_tri(P, R0=3.0)
    cube = np.array(list(itertools.product((1., -1.), repeat=3)))
    Dd = np.array([q for q in cube] + [w for a_, b_ in itertools.product((1, -1), repeat=2) for w in
                   [np.roll(np.array([0, a_ / phi, b_ * phi]), r) for r in range(3)]])
    ico0 = np.array([w for a_, b_ in itertools.product((1, -1), repeat=2) for w in [np.roll(np.array([0, a_ * phi, b_ * 1.0]), r) for r in range(3)]])
    IcoS = ico0 / np.linalg.norm(ico0[0]) * 3 ** .5
    def edges_faces(Vx, ln, k):
        E_ = [(i, j) for i, j in itertools.combinations(range(len(Vx)), 2) if abs(np.linalg.norm(Vx[i] - Vx[j]) - ln) < 1e-9]
        F_ = {}
        for i, j in E_:
            for m in range(len(Vx)):
                if m in (i, j): continue
                nn = np.cross(Vx[j] - Vx[i], Vx[m] - Vx[i])
                if np.linalg.norm(nn) < 1e-9: continue
                nn /= np.linalg.norm(nn)
                if nn @ Vx[i] < 0: nn = -nn
                if all((Vx[t] - Vx[i]) @ nn <= 1e-9 for t in range(len(Vx))):
                    on = tuple(sorted(t for t in range(len(Vx)) if abs((Vx[t] - Vx[i]) @ nn) < 1e-9))
                    if len(on) == k: F_[on] = nn
        return E_, F_
    Ed, Fd = edges_faces(Dd, 2 / phi, 5); Ei, Fi = edges_faces(IcoS, np.min([np.linalg.norm(x - y) for x, y in itertools.combinations(IcoS, 2)]), 3)
    Ec, Fc = edges_faces(cube, 2.0, 4)
    assert len(Ed) == 30 and len(Fd) == 12 and len(Ei) == 30 and len(Fi) == 20 and len(Ec) == 12 and len(Fc) == 6
    fcn = [Dd[list(f)].mean(0) for f in Fd]                      # el icosaedro es el dual: centros de cara en sus direcciones
    assert all(min(abs(np.dot(cn / np.linalg.norm(cn), w / np.linalg.norm(w)) - 1) for w in IcoS) < 1e-9 for cn in fcn)
    for f in Fd:                                                 # cada pentágono tiene por diagonal una arista del cubo
        assert any(abs(np.linalg.norm(Dd[i] - Dd[j]) - 2) < 1e-9 and i < 8 and j < 8 for i, j in itertools.combinations(f, 2))
    rad = np.array([np.linalg.norm(q - (q @ n) * n) for q in IcoS]); rs = sorted(set(np.round(rad, 9)))
    assert len(rs) == 2 and abs(rs[1] / rs[0] - phi) < 1e-9
    inner = IcoS[np.abs(rad - rs[0]) < 1e-9]; outer = IcoS[np.abs(rad - rs[1]) < 1e-9]
    angf = lambda q: math.atan2((q + C0 * n) @ u2, (q + C0 * n) @ u1)
    def hexagon(pp, col, lw, dash=()):
        pp = sorted(pp, key=angf); pl(P(np.array(pp)), True); st(col, 0.9, lw, dash)
    assert sorted(map(tuple, np.round([dropn(phi * q) for q in inner], 9))) == sorted(map(tuple, np.round([dropn(q) for q in outer], 9)))
    hexagon([dropn(q) for q in inner], VIOL, 2.4); hexagon([dropn(q) for q in outer], GOLD, 2.6)
    hexagon([dropn(phi * q) for q in outer], GOLD, 2.2, (14, 10))          # el exterior de φI: el icosaedro crece por φ
    six = [q for q in cube if abs(q @ n) < 1.5]; hx = {tuple(q): dropn(q) for q in six}
    for (qa, pa), (qb, pb) in itertools.combinations(hx.items(), 2):     # cuerdas de la lámina 41, por longitud (radio 1)
        d = round(np.linalg.norm(pa - pb) / (2 * a0), 6); col, w = {1.0: (BLUE, 3.4), 1.732051: (ORANGE, 1.8), 2.0: (RED, 1.8)}[d]
        pl(P(np.array([pa, pb]))); st(col, 0.9, w)
    for q in IcoS:
        a_, b_ = P(np.array([q, dropn(q)])); c.move_to(*a_); c.line_to(*b_)
    st(GOLD, 0.35, 1.1, (5, 6))
    for q in IcoS: dot(*P(dropn(q)), 6, GOLD)
    mc = shadows(P, cube, dropn); assert sorted(Counter(mc.values()).items()) == [(1, 6), (2, 1)]
    for q in six: dot(*P(dropn(q)), 12, EVEN if par(q) > 0 else ODD, fill=par(q) > 0, w=3.4)
    # los sólidos, en alambre como en la lámina 39: aristas de una cara visible, llenas; ocultas del cubo, discontinuas
    def wire(Vx, E_, F_, col, lw, back):
        for i, j in E_:
            vis = any(i in f and j in f and nn @ v > 0 for f, nn in F_.items())
            if vis: pl(P(np.array([Vx[i], Vx[j]]))); st(col, 1, lw)
            elif back: pl(P(np.array([Vx[i], Vx[j]]))); st(col, 0.6, lw * 0.6, (10, 9))
    ctr = P(np.zeros(3)); c.new_path(); c.arc(*ctr, 205 * 3 ** .5 * 0.794654472, 0, 2 * math.pi); st(GREY, 0.55, 1.2, (4, 6))
    fr = max(Fd.items(), key=lambda t: t[1] @ v)[0]                       # la cara pentagonal más de frente, en rojo
    cyc = sorted(fr, key=lambda t: math.atan2(*(P(Dd[t]) - P(Dd[list(fr)].mean(0)))[::-1]))
    pl(P(Dd[cyc]), True); c.set_source_rgba(*RED, 0.16); c.fill()
    wire(IcoS, Ei, Fi, GOLD, 1.8, False); wire(Dd, Ed, Fd, INK, 2.2, False); wire(cube, Ec, Fc, BLUE, 3.4, True)
    for i, j in itertools.combinations(cyc, 2):
        ln = np.linalg.norm(Dd[i] - Dd[j])
        if abs(ln - 2 / phi) < 1e-9: pl(P(np.array([Dd[i], Dd[j]]))); st(RED, 1, 4.0)
        if abs(ln - 2) < 1e-9 and i < 8 and j < 8: pl(P(np.array([Dd[i], Dd[j]]))); st(BLUE, 1, 5.4)
    for q in cube:
        if q @ v > 0: dot(*P(q), 8, BLUE)
    for q in IcoS:
        if q @ v > 0: dot(*P(q), 6, GOLD)

    # ---------- fila 1, derecha: los 27 cubos (lámina 43) y los hexágonos de radio 1 y 2: el cubo crece
    P, v = camera(n, math.radians(70), math.radians(30), 205, (3500, 760), ref=[1, -1, 0]); floor_tri(P)
    pts = np.array(list(itertools.product(range(3), repeat=3)), float) - 1.0
    cnt = Counter(tuple(np.round(dropn(q), 9)) for q in pts); assert len(cnt) == 19
    for rr, col in ((1, GREEN), (2, BLUE)):
        V6 = [dropn(rr * np.array(w, float)) for w in ((1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1), (1, 0, 1))]
        pl(P(np.array(V6)), True); st(col, 0.95, 3.0)
    mf = shadows(P, pts, dropn); assert len(mf) == 19 and sorted(Counter(mf.values()).items()) == [(1, 12), (2, 6), (3, 1)]
    hs = 0.17; faces = []
    for q in pts: faces += cube_faces(hs, q)
    fs = [(np.mean(F, 0) @ v, F, nn) for F, nn in faces if nn @ v > 0]; fs.sort(key=lambda t: t[0])
    for dep, F, nn in fs:
        xy = P(F); lum = max(0, nn @ L); pl(xy, True); c.set_source_rgb(*PAPER); c.fill_preserve()
        c.set_source_rgba(*INK, 0.42 * (1 - lum) ** 1.4 + 0.03); c.fill_preserve(); st(INK, 1, 1.8)

    # ---------- fila 2, izquierda: la capa Z[ω] difractando sobre la semiesfera de Ewald (lámina 41): los haces se abren
    kE = 1.9; ww = np.exp(1j * np.pi / 3)
    Gl = np.array([i + j * ww for i in range(-3, 4) for j in range(-3, 4)]); Gb = Gl[abs(Gl) < kE]
    bb = np.c_[Gb.real, Gb.imag, np.sqrt(kE * kE - abs(Gb) ** 2)]; assert len(Gb) == 13
    sh1 = [i for i in range(len(Gb)) if abs(abs(Gb[i]) - 1) < 1e-9]; assert len(sh1) == 6
    assert all(abs(np.linalg.norm(bb[i] - bb[j]) - abs(Gb[i] - Gb[j])) < 1e-12 for i, j in itertools.combinations(sh1, 2))
    az, el = np.radians(-62), np.radians(24)
    dv = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)]); upv = np.array([-np.sin(el) * np.cos(az), -np.sin(el) * np.sin(az), np.cos(el)]); rtv = np.cross(upv, dv)
    cxE, cyE, SE = 720, 2860, 320
    PE = lambda Q: (cxE + SE * (np.asarray(Q) @ rtv), cyE - SE * (np.asarray(Q) @ upv))
    def lineE(p_, q_, rgb=INK, lw=1.5, dash=None, a=1): pl([p_, q_]); st(rgb, a, lw, dash or ())
    for g in Gl:
        if abs(g) < 2.3: x_, y_ = PE([g.real, g.imag, 0]); dot(x_, y_, 3, INK)
    tt = np.linspace(0, 2 * np.pi, 200)
    for hh in np.linspace(0, np.pi / 2, 7)[:-1]:
        pl([PE([kE * np.cos(hh) * np.cos(a_), kE * np.cos(hh) * np.sin(a_), kE * np.sin(hh)]) for a_ in tt]); st(GREY, 0.45, 1.0)
    for a_ in np.linspace(0, np.pi, 7)[:-1]:
        pl([PE([kE * np.cos(u_) * np.cos(a_), kE * np.cos(u_) * np.sin(a_), kE * np.sin(u_)]) for u_ in np.linspace(0, np.pi, 100)]); st(GREY, 0.45, 1.0)
    for i in range(len(Gb)):
        lineE(PE([Gb[i].real, Gb[i].imag, 0]), PE(bb[i]), GREY, 1.0, (4, 5))
        main = i in sh1 or abs(Gb[i]) < 1e-9
        lineE(PE([0, 0, 0]), PE(bb[i]), INK, 1.6 if main else 0.8, None, 1 if main else 0.35)
    for i, j in itertools.combinations(sh1, 2):
        d = round(abs(Gb[i] - Gb[j]), 6); col, w = {1.0: (BLUE, 3.4), 1.732051: (ORANGE, 2.4), 2.0: (RED, 2.4)}[d]
        lineE(PE(bb[i]), PE(bb[j]), col, w)
    for i in range(len(Gb)):
        x_, y_ = PE(bb[i]); dot(x_, y_, 9 if i in sh1 else 5, (1, 1, 1) if i in sh1 else GREY)
        c.new_path(); c.arc(x_, y_, 9 if i in sh1 else 5, 0, 2 * math.pi); st(INK, 1, 1.6)
    x_, y_ = PE([0, 0, 0]); dot(x_, y_, 6, INK)

    # ---------- fila 2, centro: la capa Z[ω] y sus varillas (lámina 8): esferas de Ewald de radios k y φk, 13 y 37 haces
    a1v = np.array([1.0, 0]); a2v = np.array([0.5, 3 ** .5 / 2])
    Gc = np.array([i * a1v + j * a2v for i in range(-6, 7) for j in range(-6, 7)]); Gc = Gc[np.hypot(*Gc.T) < 3.4]
    k1 = 1.9; k2 = k1 * phi; KS = [(k1, BLUE), (k2, GREEN)]; beams = {}
    for kk, _ in KS:
        ins = Gc[np.hypot(*Gc.T) < kk]; z_ = np.sqrt(kk * kk - np.sum(ins ** 2, 1)); beams[kk] = np.column_stack([ins, z_])
    assert len(beams[k1]) == 13 and len(beams[k2]) == 37
    def camz(az, el, S, cen):
        vv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        r_ = np.cross([0, 0, 1], vv); r_ /= np.linalg.norm(r_); u_ = np.cross(vv, r_)
        return (lambda q: np.stack([cen[0] + S * (np.asarray(q) @ r_), cen[1] - S * (np.asarray(q) @ u_)], -1)), vv
    def masked(P_, pts_, m_, col, a, w, dash=()):
        on = False
        for q, ok_ in zip(P_(pts_), m_):
            if ok_: (c.line_to if on else c.move_to)(*q); on = True
            else: on = False
        st(col, a, w, dash)
    TH = np.linspace(0, 2 * np.pi, 721)
    P, v = camz(math.radians(-62), math.radians(26), 178, (2100, 2900)); R0c = 3.4
    pl(P(np.stack([R0c * np.cos(TH), R0c * np.sin(TH), 0 * TH], 1)), True); c.set_source_rgba(*INK, 0.035); c.fill_preserve(); st(INK, 0.8, 2.2)
    for g in Gc:
        for d in (a1v, a2v, a2v - a1v):
            q = g + d
            if np.hypot(*q) < R0c: pl(P(np.array([[*g, 0], [*q, 0]])))
    st(INK, 0.15, 1.1)
    for g in Gc: pl(P(np.array([[*g, -0.25], [*g, 3.6]])))
    st((0.18, 0.55, 0.25), 0.55, 1.6, (4, 7))
    def hemi(kk, col, alpha):
        e1_ = np.cross(v, [0, 0, 1.0]); e1_ /= np.linalg.norm(e1_)
        base_ = np.stack([kk * np.cos(TH), kk * np.sin(TH), 0 * TH], 1)
        pl(P(base_), True); c.set_source_rgba(*col, alpha * 0.5); c.fill()
        tt_ = np.linspace(0, np.pi, 300)
        pl(P(np.stack([kk * np.cos(tt_) * e1_[0], kk * np.cos(tt_) * e1_[1], kk * np.sin(tt_)], 1))); st(col, 1, 2.6)
        fr_ = base_ @ v > 0; masked(P, base_, fr_, col, 1, 2.2); masked(P, base_, ~fr_, col, 0.35, 1.3, (6, 6))
        for t_ in np.linspace(0.25, 1.25, 4):
            hh = kk * math.sin(t_ * math.pi / 2.6); r_ = math.sqrt(kk * kk - hh * hh)
            ring = np.stack([r_ * np.cos(TH), r_ * np.sin(TH), np.full_like(TH, hh)], 1); fr_ = ring @ v > 0
            masked(P, ring, fr_, col, 0.30, 1.0); masked(P, ring, ~fr_, col, 0.12, 0.8, (4, 6))
    for kk, col in reversed(KS): hemi(kk, col, 0.10)
    for kk, col in KS:
        for b_ in beams[kk]: pl(P(np.array([[0, 0, 0], b_])))
        st(col, 0.75, 1.8)
        for b_ in beams[kk]: x_, y_ = P(b_); dot(x_, y_, 9 if kk == k1 else 7, col)
    a_, b_ = P(np.array([[0, 0, k2 + 0.9], [0, 0, 0.02]])); c.move_to(*a_); c.line_to(*b_); st(INK, 0.95, 3.0)
    d = (b_ - a_) / np.linalg.norm(b_ - a_); nv = np.array([-d[1], d[0]])
    c.move_to(*b_); c.line_to(*(b_ - 28 * d + 10 * nv)); c.line_to(*(b_ - 28 * d - 10 * nv)); c.close_path(); c.set_source_rgba(*INK, 1); c.fill()
    for g in Gc: x_, y_ = P(np.array([*g, 0])); dot(x_, y_, 4.5, INK)

    # ---------- fila 2, derecha: E8 en su plano de Coxeter: el semicubo par de {±1/2}^8 (lleno) y las 112 (huecas)
    half = np.array([np.array(s_) / 2 for s_ in itertools.product((1, -1), repeat=8) if np.prod(s_) > 0])
    two = []
    for i, j in itertools.combinations(range(8), 2):
        for a_, b_ in itertools.product((1, -1), repeat=2):
            w = np.zeros(8); w[i], w[j] = a_, b_; two.append(w)
    two = np.array(two); Rall = np.vstack([half, two]); Gm = Rall @ Rall.T
    assert len(Rall) == 240 and np.allclose(np.diag(Gm), 2) and np.allclose(Gm, np.round(Gm))
    Pc = _e8_coxeter_plane(Rall); assert sorted(Counter(np.round(np.hypot(*(Rall @ Pc.T).T), 6)).values()) == [30] * 8
    cx, cy, Sx = 3500, 2620, 540
    rads = sorted(set(np.round(np.hypot(*(Rall @ Pc.T).T), 6)))
    for r_ in rads: c.new_path(); c.arc(cx, cy, Sx * r_, 0, 2 * math.pi); st(INK, 0.12, 1.0)
    for q in two @ Pc.T: dot(cx + Sx * q[0], cy - Sx * q[1], 8, INK, fill=False, w=2.2)
    for q in half @ Pc.T: dot(cx + Sx * q[0], cy - Sx * q[1], 9, EVEN)

    # flechas del recorrido, como en la lámina de la cadena cerrada (sólo orden, sin cantidad): centro arriba -> izquierda arriba ->
    # izquierda abajo -> centro abajo -> derecha abajo -> derecha arriba -> centro arriba
    def arrow(a_, b_, col=GREY, w=7.0, head=46):
        a_ = np.array(a_, float); b_ = np.array(b_, float); d = (b_ - a_) / np.linalg.norm(b_ - a_); nv = np.array([-d[1], d[0]])
        c.move_to(*a_); c.line_to(*(b_ - d * head * 0.8)); st(col, 0.9, w)
        pl([b_, b_ - d * head + nv * head * 0.42, b_ - d * head - nv * head * 0.42], True); c.set_source_rgba(*col, 0.9); c.fill()
    for a_, b_ in (((1490, 900), (1310, 900)), ((700, 1610), (700, 1790)), ((1310, 2700), (1490, 2700)),
                   ((2710, 2700), (2890, 2700)), ((3500, 1790), (3500, 1610)), ((2890, 900), (2710, 900))):
        arrow(a_, b_)
    c.set_dash([]); c.set_source_rgba(*INK, 1); c.set_line_width(5); c.rectangle(30, 30, Wp - 60, Hp - 60); c.stroke()
    c.set_line_width(1.5); c.rectangle(44, 44, Wp - 88, Hp - 88); c.stroke()
    for x in (1400, 2800):
        c.move_to(x, 120); c.line_to(x, Hp - 120); st(INK, 0.25, 1.2, (6, 8))
    c.move_to(120, 1700); c.line_to(Wp - 120, 1700); st(INK, 0.25, 1.2, (6, 8))
    surf.flush(); arr = np.frombuffer(surf.get_data(), np.uint8).reshape(Hp, Wp, 4)[..., [2, 1, 0]]
    Image.fromarray(np.ascontiguousarray(arr)).save("fig25_diamante_E8.png"); print("guardada fig25_diamante_E8.png")



def fig26():
    """Lámina: la información se compacta. Izquierda, la construcción de Ewald en el plano (Fig. 1 de Palacio, redibujada sin
    texto): nodos de Z^2 para los números de onda 0.35 phi^s, s = 5..8, con el círculo límite de radio 2 omega (punteado) del
    mismo tamaño en los cuatro paneles; azul, los nodos dentro del círculo de Ewald; rojo, los que están a menos de 0.04 de él,
    con sus haces. Derecha, la lámina 32 de Palacio (la garganta desenrollada en el disco de Poincaré), generada con su código."""
    import os, importlib.util, tempfile
    src = os.environ.get("PALACIO_REPRODUCE", _PALACIO_DEFAULT)
    spec = importlib.util.spec_from_file_location("rh", src); rh = importlib.util.module_from_spec(spec); spec.loader.exec_module(rh)
    aqui = os.getcwd(); tmp = tempfile.mkdtemp(); rh._FIGC = os.path.join(tmp, ".cache_fig"); os.makedirs(rh._FIGC, exist_ok=True)
    try:
        os.chdir(tmp); rh._fig_disco()
    finally:
        os.chdir(aqui)
    L = Lamina(4200, 3250); c = L.c
    # ---- izquierda: Ewald en el plano, cuatro niveles al mismo tamaño
    nn = np.array([math.cos(.42), math.sin(.42), 0]); cuenta = []
    for k, s_ in enumerate((5, 6, 7, 8)):
        om = .35 * phi ** s_; G, Lim, I, S = rh._ewald_cuentas(om, 2, .08, nn); cen = -om * nn[:2]
        cx, cy = 620 + 920 * (k % 2), 590 + 920 * (k // 2); sc = 420 / (2.15 * om); X = lambda q: (cx + sc * q[0], cy - sc * q[1])
        r0 = min(9.0, max(2.0, 0.15 * sc)); cuenta.append((int(I.sum()), int(S.sum())))
        L.circle(cx, cy, sc * 2 * om, P_INK, 0.85, 2.0, (9, 8))                              # el círculo límite, del mismo tamaño
        for q in G[Lim & ~I]: L.dot(*X(q), r0 * 0.8, P_GREY)
        for q in G[I]: L.dot(*X(q), r0, P_BLUE)
        L.circle(*X(cen), sc * om, P_BLUE, 1, 3.2)                                        # el círculo de Ewald
        for q in G[S]: L.line(X(cen), X(q), P_RED, 0.7, 1.6)
        for q in G[S]: L.dot(*X(q), max(r0 * 1.5, 6.5), P_RED)
        L.arrow(X(cen), X((0, 0)), P_BLUE, 3.0, 26, 1.0); L.dot(*X((0, 0)), 8, P_INK)       # el vector de onda incidente, que acaba en O
    assert [a_ for a_, b_ in cuenta] == [50, 121, 324, 852], cuenta                          # test T295 de Palacio
    assert all(abs(cuenta[i + 1][0] / cuenta[i][0] - phi ** 2) < 0.25 for i in range(3))
    # ---- derecha: la lámina 32 de Palacio, sin su marco
    im = L.cairo.ImageSurface.create_from_png(os.path.join(tmp, "garganta_disco_modular.png"))
    assert (im.get_width(), im.get_height()) == (1900, 1900)
    x0, y0 = 2220, 100; c.save(); c.new_path(); c.arc(x0 + 950, y0 + 950, 824, 0, 2 * math.pi); c.clip(); c.set_source_surface(im, x0, y0); c.paint(); c.restore()   # sólo el disco, de centro (950, 950) y radio 820 en la lámina
    c.new_path(); c.arc(x0 + 950, y0 + 950 - 820, 10, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); L.st(P_INK, 1, 2.2)   # la cúspide D = 1
    L.line((2110, 120), (2110, 2060), P_INK, 0.25, 1.2, (6, 8)); L.sep(y=2110)
    # ---- abajo: el superespacio del corte y proyección (Fig. 3 de Palacio, redibujada sin texto). Cada punto es un pico
    # k = (n + m phi)/sqrt5 de la cadena de Fibonacci, en log_phi(sqrt5 k) contra su coordenada interna k* = (n - m/phi)/sqrt5;
    # su tinta crece con la amplitud |sinc(phi^2 k*)|; las hipérbolas k k* = ±1/5 llevan las unidades phi^n/sqrt5 (rojo).
    s5 = 5 ** .5; nn_, mm_ = np.meshgrid(np.arange(-260, 261), np.arange(-170, 171), indexing="ij")
    k_ = (nn_ + mm_ * phi) / s5; ks_ = (nn_ - mm_ / phi) / s5; ok_ = (k_ > .05) & (np.abs(ks_) < 1.75)
    xl_ = np.log(k_[ok_] * s5) / LOGPHI; kk_ = ks_[ok_]; sel_ = (xl_ > -1.0) & (xl_ < 12.4); xl_, kk_ = xl_[sel_], kk_[sel_]
    amp_ = np.abs(np.sinc(phi ** 2 * kk_))
    A_ = [abs(np.sinc(phi ** (2 - n) / s5)) for n in range(1, 5)]
    assert np.allclose(A_, [0.336, 0.702, 0.879, 0.953], atol=6e-4), A_                    # test T296 de Palacio
    X0, X1, YC, HY = 200, 4000, 2680, 1.75; sx = (X1 - X0) / 13.4; sy = 470 / HY
    XS = lambda x, y: (X0 + sx * (x + 1.0), YC - sy * y)
    L.line(XS(-1, 0), XS(12.4, 0), P_INK, 0.25, 1.2)
    for n in range(0, 13): L.line((XS(n, 0)[0], YC - 10), (XS(n, 0)[0], YC + 10), P_INK, 0.4, 1.4)   # las potencias de phi
    for x, y, a in sorted(zip(xl_, kk_, amp_), key=lambda t: t[2]):
        L.c.new_path(); L.c.arc(*XS(x, y), 2.0 + 13 * a * a, 0, 2 * math.pi); L.fill(P_INK, .12 + .88 * a * a)
    xx = np.linspace(-1, 12.4, 600)
    for sg in (1, -1): L.pl([XS(x, sg * phi ** (-x) / s5) for x in xx]); L.st(P_BLUE, 1, 2.6)
    for n in range(0, 13):
        ks = (-1 / phi) ** n / s5; assert abs(phi ** n / s5 * ks * (-1) ** n - 0.2) < 1e-12     # k k* = ±1/5
        L.circle(*XS(n, ks), 22, P_RED, 1, 3.2)
    L.save("fig26_compacta.png")

# ---------------------------------------------------------------- láminas de Palacio con el mismo contenido, generadas por su código
def laminas_palacio():
    """fig01 = lámina 45 (el toro), fig22 = lámina 56 (la cadena cerrada), fig12 = lámina 38 (raíces de la unidad y
    cristalografía), fig06 = lámina 47 (los anillos). Se generan con reproduce_hcp_v1.py de Palacio (variable PALACIO_REPRODUCE),
    con sus propias aserciones, y se copian con los nombres de este artículo."""
    import os, importlib.util, tempfile, shutil
    src = os.environ.get("PALACIO_REPRODUCE", _PALACIO_DEFAULT)
    spec = importlib.util.spec_from_file_location("rh", src); rh = importlib.util.module_from_spec(spec); spec.loader.exec_module(rh)
    aqui = os.getcwd(); tmp = tempfile.mkdtemp(); rh._FIGC = os.path.join(tmp, ".cache_fig"); os.makedirs(rh._FIGC, exist_ok=True)
    try:
        os.chdir(tmp); rh._fig_poliedros(); rh._fig_v3()
    finally:
        os.chdir(aqui)
    for a, b in (("v3_toro", "fig01_toro"), ("cadena_cerrada", "fig22_cadena_cerrada"),
                 ("ciclotomia_poligonos", "fig12_plano_termino"), ("v3_anillo", "fig06_anidamiento")):
        shutil.copy(os.path.join(tmp, a + ".png"), b + ".png"); print("guardada", b + ".png", "(lámina de Palacio", a + ")")

def fig24():
    """fig24: la lámina 34 de Palacio (el anillo de cada nivel se densifica en el icosaedro) con ocho esferas, sigma = 3..10, en dos filas de cuatro, y el
    fondo más intenso (lavado al 40 % en vez del 50 %). Se toma el código de _fig_densifica de reproduce_hcp_v1.py y sólo se cambian
    la lista de niveles, el tamaño, el lavado y el grosor del trazo de los niveles 8 a 10, que se afina para que no tape la esfera."""
    import os, importlib.util, tempfile, shutil, inspect, textwrap
    src = os.environ.get("PALACIO_REPRODUCE", _PALACIO_DEFAULT)
    spec = importlib.util.spec_from_file_location("rh", src); rh = importlib.util.module_from_spec(spec); spec.loader.exec_module(rh)
    code = inspect.getsource(rh._fig_densifica)
    for old, new_ in (("SIG=[2,3,4,5,6,7]", "SIG=[3,4,5,6,7,8,9,10]"), ("W,H=2400,1680; Rs=360", "W,H=3180,1680; Rs=360"),
                      ("pos=[(420+780*(i%3), 470+800*(i//3)) for i in range(6)]", "pos=[(420+780*(i%4), 470+800*(i//4)) for i in range(8)]"), ("for s in range(0,8):", "for s in range(0,11):"),
                      ("render_sphere(img,cx,cy,Rs,wash=0.50)", "render_sphere(img,cx,cy,Rs,wash=0.40)"),
                      ("stroke(front,9.0,(1,1,1),0.9); stroke(front,4.6,col,1.0)",
                       "f_=phi**(-0.85*max(s-7,0)); stroke(front,9.0*f_,(1,1,1),0.9); stroke(front,4.6*f_,col,1.0)"),
                      ("stroke(back,2.4,col,0.55)", "stroke(back,2.4*phi**(-0.85*max(s-7,0)),col,0.55)")):
        assert code.count(old) == 1, old; code = code.replace(old, new_)
    aqui = os.getcwd(); tmp = tempfile.mkdtemp(); rh._FIGC = os.path.join(tmp, ".cache_fig"); os.makedirs(rh._FIGC, exist_ok=True)
    exec(code, rh.__dict__)
    try:
        os.chdir(tmp); rh._fig_densifica()
    finally:
        os.chdir(aqui)
    shutil.copy(os.path.join(tmp, "garganta_icosaedro_densifica.png"), "fig24_anillo_densifica.png"); print("guardada fig24_anillo_densifica.png")

def _junta(izq, der, salida, H=2300):
    """Une dos láminas en una sola: quita el doble marco de cada una (rectángulos en 30 y 44), las lleva a la misma altura, las pone
    lado a lado sobre el papel con un separador punteado y dibuja el doble marco de las láminas alrededor."""
    from PIL import Image, ImageDraw
    PAP = tuple(int(round(255 * x)) for x in P_PAPER); INK_ = tuple(int(round(255 * x)) for x in P_INK)
    ims = []
    for f in (izq, der):
        im = Image.open(f).convert("RGB"); im = im.crop((52, 52, im.width - 52, im.height - 52))
        ims.append(im.resize((round(im.width * H / im.height), H), Image.LANCZOS))
    m, gap = 70, 90; W = ims[0].width + ims[1].width + gap + 2 * m; Ht = H + 2 * m
    out = Image.new("RGB", (W, Ht), PAP); out.paste(ims[0], (m, m)); out.paste(ims[1], (m + ims[0].width + gap, m))
    d = ImageDraw.Draw(out); xs = m + ims[0].width + gap // 2
    for y in range(m + 40, Ht - m - 40, 14): d.line([(xs, y), (xs, y + 6)], fill=(150, 148, 144), width=2)
    d.rectangle([30, 30, W - 31, Ht - 31], outline=INK_, width=5); d.rectangle([44, 44, W - 45, Ht - 45], outline=INK_, width=2)
    out.save(salida); print("guardada", salida, out.size)


def fig18c():
    """Lámina: la de fig18 con un cubo dentro de cada horosfera: el cubo de pie sobre el vértice O, con su diagonal vertical, inscrito
    en la esfera del nivel (diagonal = diámetro D_s); los cubos crecen con las esferas, anidados desde O como en la lámina 44 de
    Palacio, y el vértice opuesto a O es la cima de la esfera."""
    L = Lamina(2800, 2400); P, v = Lamina.cam(math.radians(-58), math.radians(16), 430, (1400, 1900))
    v = np.asarray(v, float)
    Ds = [(2 * phi ** s_) ** .5 for s_ in range(5)]
    assert all(abs(.5 * math.log(Ds[k + 1] ** 2) - .5 * math.log(Ds[k] ** 2) - LOGPHI / 2) < 1e-12 for k in range(4))
    R0 = 2.6; th = np.linspace(0, 2 * np.pi, 400)
    for t in np.arange(-2.5, 2.51, .5):
        s_ = math.sqrt(max(R0 ** 2 - t ** 2, 0)); L.line(P([t, -s_, 0]), P([t, s_, 0]), P_INK, 0.10, 1.0); L.line(P([-s_, t, 0]), P([s_, t, 0]), P_INK, 0.10, 1.0)
    L.pl(P(np.stack([R0 * np.cos(th), R0 * np.sin(th), 0 * th], 1)), True); L.fill(P_INK, 0.03, keep=True); L.st(P_INK, 0.85, 2.4)
    for s_ in range(4, -1, -1):
        D = Ds[s_]; cx, cy = P([0, 0, D / 2]); L.sphere(cx, cy, 430 * D / 2, rim=P_LEV[s_], w=2.8, a=0.55)
    # el marco del cubo de pie sobre O: tres aristas unitarias con e_i . z = 1/sqrt3, separadas 120 grados en azimut
    az0 = math.radians(20); c_ = 1 / 3 ** .5; h_ = math.sqrt(2 / 3)
    E = np.array([[h_ * math.cos(az0 + 2 * math.pi * i / 3), h_ * math.sin(az0 + 2 * math.pi * i / 3), c_] for i in range(3)])
    assert np.allclose(E @ E.T, np.eye(3)) and np.allclose(E.sum(0), [0, 0, 3 ** .5])
    idx = list(itertools.product((0, 1), repeat=3))
    edges = [(a, b) for a in idx for b in idx if a < b and sum(x != y for x, y in zip(a, b)) == 1]
    faces = [(i, val) for i in range(3) for val in (0, 1)]                   # cara: coordenada i fija en val
    for s_ in range(4, -1, -1):                                           # los cubos, del mayor al menor
        D = Ds[s_]; a = D / 3 ** .5; X = {q: a * (np.array(q, float) @ E) for q in idx}
        C = np.array([0, 0, D / 2])
        assert np.allclose([np.linalg.norm(X[q] - C) for q in idx], D / 2)             # inscrito en la horosfera
        assert np.allclose(X[(0, 0, 0)], 0) and np.allclose(X[(1, 1, 1)], [0, 0, D])    # O y la cima
        front = {f: ((1 if f[1] else -1) * E[f[0]]) @ v > 0 for f in faces}
        for f in faces:                                                   # caras visibles, apenas sombreadas
            if not front[f]: continue
            i, val = f; o = [j for j in range(3) if j != i]
            cyc = []
            for bits in ((0, 0), (1, 0), (1, 1), (0, 1)):
                q = [0, 0, 0]; q[i] = val; q[o[0]], q[o[1]] = bits; cyc.append(X[tuple(q)])
            L.pl(P(np.array(cyc)), True); L.fill(P_LEV[s_], 0.05)
        for p_, q_ in edges:
            i = [k for k in range(3) if p_[k] != q_[k]][0]
            adj = [f for f in faces if f[0] != i and p_[f[0]] == f[1]]
            vis = any(front[f] for f in adj)
            L.line(P(X[p_]), P(X[q_]), P_LEV[s_], 1 if vis else 0.45, 3.0 if vis else 1.6, () if vis else (7, 7))
    pv = np.array([[-R0, 0, 0], [R0, 0, 0], [R0, 0, 4.0], [-R0, 0, 4.0]])
    L.pl(P(pv), True); L.fill(P_GOLD, 0.05, keep=True); L.st(P_GOLD, 0.5, 1.4)
    for s_ in range(5):
        D = Ds[s_]; hc = np.stack([D / 2 * np.cos(th), 0 * th, D / 2 + D / 2 * np.sin(th)], 1)
        L.pl(P(hc), True); L.st(P_LEV[s_], 0.7, 2.2)
        L.dot(*P([0, 0, D]), 11, P_LEV[s_])
    L.line(P([0, 0, 0]), P([0, 0, 4.0]), P_INK, 0.6, 1.6, (6, 6)); L.dot(*P([0, 0, 0]), 11, P_INK)
    L.save("fig18c_garganta_cubos.png")

def fig00_en():
    """fig00 en inglés (fig00_route.png), para geometry_of_the_bridge.tex."""
    fig00(lang="en")

def fig_pares():
    """fig1314: la capa Z[ω] con las huellas de Ewald (izquierda) y el hexágono de lado 2 con la tríada (derecha); fig1819: las horosferas
    de la garganta (izquierda) y el corte por la diagonal en n = 1..5 (derecha). Cada par es una sola lámina."""
    _junta("fig13_capa.png", "fig14_seis_raiz_tres.png", "fig1314_capa_hexagono.png")
    _junta("fig18_garganta.png", "fig19_cierre_en_5.png", "fig1819_garganta_corte.png")
    _junta("fig18c_garganta_cubos.png", "fig19_cierre_en_5.png", "fig1819c_garganta_cubos_corte.png")


FIGS = [laminas_palacio, fig00, fig00_en, fig00b, fig23, fig25, fig02, fig03, fig05, fig07, fig08, fig09, fig10, fig11, fig26, fig13, fig14, fig15, fig16, fig17, fig18, fig18c, fig19, fig20, fig24, fig_pares]
if __name__ == "__main__" or globals().get("RUN_FIGS"):
    for f in FIGS: f()
