"""M6-03 şekilleri: seri empedans ölçüm koşulları; iletim hattı parçasının Z parametreleri."""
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

# ---- 1) Seri Z_A: Y11 ölçümü (kapı 2 kısa) ve Z11 ölçümü (kapı 2 açık)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
def seri(x0, kisa, ad):
    global d
    d += elm.SourceV().up().at((x0, -2)).label('$V_1$', loc='left')
    d += elm.Line().right(1).label('$I_1 \\rightarrow$', loc='top', fontsize=9)
    d += elm.ResistorIEC().right(2.5).label('$Z_A$')
    d += elm.Line().right(1)
    p2 = d.here
    if kisa:
        d += elm.Line().down(2).at(p2).color(ACC).label(T('kısa', 'short'), loc='bottom', color=ACC)
    else:
        d += elm.Dot(open=True).at(p2)
        d += elm.Dot(open=True).at((p2[0], p2[1] - 2))
        d += elm.Label().at((p2[0] + 0.15, p2[1] - 1)).label(T('açık', 'open'), color=ACC, halign='left')
    d += elm.Line().left(4.5).at((p2[0], p2[1] - 2))
    d += elm.Label().at((x0 + 2.25, -3.0)).label(ad)
seri(0, True, T('$Y_{11}$: kapı 2 kısa → $I_1 = V_1/Z_A$', '$Y_{11}$: port 2 shorted → $I_1 = V_1/Z_A$'))
seri(7.5, False, T('$Z_{11}$: kapı 2 açık → $I_1 = 0$', '$Z_{11}$: port 2 open → $I_1 = 0$'))
save_sd(d, str(OUT / f"m6-03-seri{SUF}.svg"))

# ---- 2) Uzunluğu ℓ olan hat parçasının Z parametreleri
Z0 = 50.0
x = np.linspace(0.004, 0.996, 900)   # ℓ/λ ∈ (0, 1)
bl = 2*np.pi*x
z11 = -Z0/np.tan(bl); z12 = -Z0/np.sin(bl)
def kir(y):
    y = y.copy(); y[np.abs(y) > 400] = np.nan; return y
fig, ax = plt.subplots(figsize=(6.0, 3.2))
ax.plot(x, kir(z11), color=COB, lw=1.6, label=T('Im $Z_{11}$ = $-Z_0\\cot\\beta\\ell$', 'Im $Z_{11}$ = $-Z_0\\cot\\beta\\ell$'))
ax.plot(x, kir(z12), color=ACC, lw=1.6, label=T('Im $Z_{12}$ = $-Z_0\\csc\\beta\\ell$', 'Im $Z_{12}$ = $-Z_0\\csc\\beta\\ell$'))
for xv in (0.5,):
    ax.axvline(xv, color=GR, lw=0.8, ls='--')
ax.text(0.5, 330, T(' λ/2: Z yok', ' λ/2: no Z'), color='#333333', fontsize=8, ha='left')
ax.plot([0.125, 0.125], [-50, -70.71], 'o', color='#333333', ms=4)
ax.annotate(T('λ/8: −j50 ve −j70,7 Ω', 'λ/8: −j50 and −j70.7 Ω'), xy=(0.125, -70.7), xytext=(0.17, -230), fontsize=8, arrowprops=dict(arrowstyle='-', color=GR, lw=0.8))
ax.axhline(0, color=GR, lw=0.6)
ax.set_xlim(0, 1); ax.set_ylim(-400, 400)
ax.set_xlabel(T('ℓ / λ', 'ℓ / λ')); ax.set_ylabel(T('reaktans (Ω), $Z_0$ = 50 Ω', 'reactance (Ω), $Z_0$ = 50 Ω'))
ax.xaxis.set_major_formatter(FMT); ax.grid(alpha=0.25); ax.legend(fontsize=8, loc='lower right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-03-hat{SUF}.svg"))
