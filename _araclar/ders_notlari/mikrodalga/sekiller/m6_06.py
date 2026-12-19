"""M6-06 şekilleri: köprülü T = T ∥ seri köprü; iki şönt kapasitörün kaskadı (Redheffer yıldız çarpımı)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)

# ---- 1) Köprülü T ağının ayrıştırılması
d = schemdraw.Drawing(show=False); d.config(fontsize=10, unit=2)
def kopru_t(x0, t=True, b=True):
    global d
    p1 = (x0, 0)
    d += elm.Dot(open=True).at(p1)
    if t:
        d += elm.ResistorIEC().right().at(p1).label('$Z_A$', loc='bottom')
        d += (m := elm.Dot())
        d += elm.ResistorIEC().right().label('$Z_B$', loc='bottom')
        d += elm.Dot(open=True)
        d += elm.ResistorIEC().down(1.8).at(m.center).label('$Z_C$', loc='bottom')
    else:
        d += elm.Line().right(4).at(p1).color('#bbbbbb').linestyle(':')
        d += elm.Dot(open=True)
    if b:
        d += elm.Line().up(1.2).at(p1)
        d += elm.ResistorIEC().right(4).label('$Z_D$')
        d += elm.Line().down(1.2)
    d += elm.Line().at((x0, -1.8)).right(4)
    d += elm.Dot(open=True).at((x0, -1.8)); d += elm.Dot(open=True).at((x0 + 4, -1.8))
def kopru(x0, t, b):
    global d
    kopru_t(x0, t, b)
kopru(0, True, True)
d += elm.Label().at((5.0, -0.4)).label('=', fontsize=16)
kopru(6, True, False)
d += elm.Label().at((11.0, -0.4)).label('∥', fontsize=16)
d += elm.Dot(open=True).at((12, 0))
d += elm.ResistorIEC().right(4).at((12, 0)).label('$Z_D$')
d += elm.Dot(open=True)
d += elm.Line().at((12, -1.8)).right(4)
d += elm.Dot(open=True).at((12, -1.8)); d += elm.Dot(open=True).at((16, -1.8))
d += elm.Label().at((2, -2.7)).label(T('köprülü T', 'bridged T'))
d += elm.Label().at((8, -2.7)).label(T('T: $[Z]$ kolay', 'T: $[Z]$ easy'))
d += elm.Label().at((14, -2.7)).label(T('seri $Z_D$: $[Y]$ kolay', 'series $Z_D$: $[Y]$ easy'))
save_sd(d, str(OUT / f"m6-06-kopru{SUF}.svg"))

# ---- 2) İki şönt kapasitör arasında hat: |S11| uzunluğa göre
Z0 = 50.0; Y = 0.01j
def S_abcd(M):
    A, B, C, D = M.ravel(); den = A + B/Z0 + C*Z0 + D
    return np.array([[(A + B/Z0 - C*Z0 - D)/den, 2*(A*D - B*C)/den], [2/den, (-A + B/Z0 - C*Z0 + D)/den]])
def star(a, b):
    g = 1/(1 - a[1, 1]*b[0, 0])
    return np.array([[a[0, 0] + a[0, 1]*b[0, 0]*a[1, 0]*g, a[0, 1]*b[0, 1]*g], [a[1, 0]*b[1, 0]*g, b[1, 1] + b[1, 0]*a[1, 1]*b[0, 1]*g]])
sh = lambda y: np.array([[1, 0], [y, 1]], complex)
line = lambda bl: np.array([[np.cos(bl), 1j*Z0*np.sin(bl)], [1j*np.sin(bl)/Z0, np.cos(bl)]])
Sc = S_abcd(sh(Y))
x = np.linspace(0, 0.5, 401)
s_star = np.array([abs(star(star(Sc, S_abcd(line(2*np.pi*v))), Sc)[0, 0]) for v in x])
xm = np.linspace(0, 0.5, 21)
s_abcd = np.array([abs(S_abcd(sh(Y) @ line(2*np.pi*v) @ sh(Y))[0, 0]) for v in xm])
s_naif = abs(Sc[0, 0]) + abs(Sc[0, 0])  # en kötü toplam, çoklu yansımasız
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.plot(x, s_star, color=COB, lw=1.6, label=T('yıldız çarpımı', 'star product'))
ax.plot(xm, s_abcd, 'o', color=ACC, ms=4, label=T('ABCD çarpımı → S', 'ABCD product → S'))
ax.axhline(abs(Sc[0, 0]), color=GR, lw=1.0, ls='--')
ax.text(0.01, abs(Sc[0, 0]) + 0.015, T('tek kapasitör: 0,243', 'single capacitor: 0.243'), fontsize=7.5, color='#333333')
ax.set_xlim(0, 0.5); ax.set_ylim(0, 0.5)
ax.set_xlabel(T('kapasitörler arası hat uzunluğu ℓ / λ', 'line length between capacitors ℓ / λ')); ax.set_ylabel('$|S_{11}|$')
ax.xaxis.set_major_formatter(FMT); ax.yaxis.set_major_formatter(FMT); ax.grid(alpha=0.25); ax.legend(fontsize=8, loc='lower right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-06-yildiz{SUF}.svg"))
print(s_star.min(), x[s_star.argmin()], s_star.max(), x[s_star.argmax()])
