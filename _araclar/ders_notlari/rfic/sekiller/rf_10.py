"""RF-10 şekilleri: iki telli hat ve akı alanı, L'·C' sabitliği, dağılmış RLGC modeli, ilerleyen dalga."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) İki telli hat: akı alanı
fig, ax = plt.subplots(figsize=(6.4, 2.8))
ax.add_patch(Rectangle((0, 0.1), 8, 1.8, fc=ACC, alpha=0.15, hatch='//', ec=ACC, lw=0))
ax.add_patch(Rectangle((0, 1.9), 8, 0.2, fc=COB)); ax.add_patch(Rectangle((0, -0.1), 8, 0.2, fc=COB))
ax.annotate('', (7.2, 2.4), (5.6, 2.4), arrowprops=dict(arrowstyle='->', color=COB, lw=1.5)); ax.text(6.4, 2.55, '$i$', color=COB, ha='center')
ax.annotate('', (5.6, -0.45), (7.2, -0.45), arrowprops=dict(arrowstyle='->', color=COB, lw=1.5)); ax.text(6.4, -0.85, '$i$', color=COB, ha='center')
ax.annotate('', (8.4, 2.0), (8.4, 0.0), arrowprops=dict(arrowstyle='<->')); ax.text(8.6, 1.0, '$h$', va='center')
ax.annotate('', (8, -1.1), (0, -1.1), arrowprops=dict(arrowstyle='<->')); ax.text(4, -1.45, '$l$', ha='center')
ax.text(3, 1.0, T('akı $\\Phi$ bu alandan', 'flux $\\Phi$ through this area'), ha='center', color=ACC, fontsize=10)
ax.text(-0.2, 2.0, T('yarıçap $r$', 'radius $r$'), ha='right', va='center', fontsize=9)
ax.set_xlim(-1.6, 9.2); ax.set_ylim(-1.7, 2.9); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-10-ikitel{SUF}.svg"))

# 2) L' ve C' (tam iki telli hat formülleri) ve çarpımları
mu0 = 4e-7 * np.pi; e0 = 8.854e-12; er = 3.9
D_r = np.logspace(np.log10(2.05), 3, 300)   # merkezler arası / yarıçap
ac = np.arccosh(D_r / 2)
Lp = mu0 / np.pi * ac; Cp = np.pi * e0 * er / ac
fig, ax = plt.subplots(figsize=(6.4, 3.3))
ax.semilogx(D_r, Lp * 1e6, color=COB, lw=2, label=T("$L'$ (nH/mm)", "$L'$ (nH/mm)"))
ax.semilogx(D_r, Cp * 1e12 / 100, color=ACC, lw=2, label=T("$C'$ (100 fF/mm)", "$C'$ (100 fF/mm)"))
ax.semilogx(D_r, Lp * Cp / (mu0 * e0 * er), color=GR, lw=1.5, ls='--', label=r"$L'C'/(\mu\varepsilon)$")
ax.set_xlabel(T('telller arası uzaklık / tel yarıçapı', 'wire spacing / wire radius').replace('telller', 'teller')); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=9)
ax.set_title(T('iki telli hat, $\\varepsilon_r$ = 3,9', 'two-wire line, $\\varepsilon_r$ = 3.9'), fontsize=10)
save_mpl(fig, str(OUT / f"rf-10-lc{SUF}.svg"))

# 3) Dağılmış model
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.5)
d.add(elm.Dot(open=True).at((0, 0)))
x = 0
for k in range(3):
    d.add(elm.Inductor2().right(1.8).at((x, 0)).label("$L'dx$"))
    d.add(elm.Resistor().right(1.8).label("$R'dx$")); d.add(elm.Dot())
    xx = x + 3.6
    d.add(elm.Capacitor().down(2).at((xx, 0)).label("$C'dx$", loc='bottom'))
    d.add(elm.Line().right(1.8).at((xx, 0))); d.add(elm.Resistor().down(2).label("$G'dx$", loc='bottom'))
    x = xx + 1.8
d.add(elm.Line().right(0.6).at((x, 0))); d.add(elm.Dot(open=True))
d.add(elm.Line().at((0, -2)).right(x + 0.6))
d.add(elm.Dot(open=True).at((0, -2))); d.add(elm.Dot(open=True).at((x + 0.6, -2)))
save_sd(d, str(OUT / f"rf-10-dagilmis{SUF}.svg"))

# 4) İlerleyen dalga: kayıpsız ve kayıplı
x = np.linspace(0, 6, 800)
fig, axs = plt.subplots(1, 2, figsize=(8.4, 2.9), sharey=True)
for ax, a, ttl in ((axs[0], 0.0, T('kayıpsız', 'lossless')), (axs[1], 0.35, T('kayıplı', 'lossy'))):
    for k, (t, c) in enumerate(((0, COB), (0.25, ACC))):
        ax.plot(x, np.exp(-a * x) * np.cos(2 * np.pi * (x - t)), color=c, lw=1.6, label='$t=0$' if k == 0 else '$t=T/4$')
    if a: ax.plot(x, np.exp(-a * x), color=GR, ls='--', lw=1); ax.plot(x, -np.exp(-a * x), color=GR, ls='--', lw=1); ax.text(4.2, 0.4, '$e^{-\\alpha x}$', color=GR)
    ax.set_title(ttl, fontsize=10); ax.set_xlabel(T('konum $x$ (dalga boyu)', 'position $x$ (wavelengths)')); ax.grid(alpha=0.3)
axs[0].set_ylabel('$v(x,t)$'); axs[0].legend(fontsize=8, loc='lower left')
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-10-dalga{SUF}.svg"))
