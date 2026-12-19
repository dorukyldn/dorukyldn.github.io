"""M7-01 şekilleri: seri ve paralel RLC; paralel rezonatörün normalize empedansı (Q = 2, 10, 50)."""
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

# ---- 1) Seri ve paralel RLC
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
d += elm.Dot(open=True).label('$Z_{in}$', 'left')
d += elm.ResistorIEC().right().label('$R$')
d += elm.Inductor2().right().label('$L$')
d += elm.Capacitor().down().label('$C$', loc='bottom')
d += elm.Line().left(4)
d += elm.Dot(open=True)
d += elm.Label().at((2, -3.0)).label(T('seri RLC', 'series RLC'))
x0 = 7.5
d += elm.Dot(open=True).at((x0, 0)).label('$Z_{in}$', 'left')
d += elm.Line().right(1)
d += elm.ResistorIEC().down().label('$R$', loc='bottom')
d += elm.Line().at((x0 + 1, 0)).right(1.5)
d += elm.Inductor2().down().label('$L$', loc='bottom')
d += elm.Line().at((x0 + 2.5, 0)).right(1.5)
d += elm.Capacitor().down().label('$C$', loc='bottom')
d += elm.Line().left(4)
d += elm.Dot(open=True)
d += elm.Label().at((x0 + 2, -3.0)).label(T('paralel RLC', 'parallel RLC'))
save_sd(d, str(OUT / f"m7-01-rlc{SUF}.svg"))

# ---- 2) Paralel RLC: |Z_in|/R ve faz, üç Q değeri
x = np.linspace(0.6, 1.4, 1601)
fig, ax = plt.subplots(figsize=(6.0, 3.1))
renk = {2: GR, 10: ACC, 50: COB}
for q in (2, 10, 50):
    z = 1/(1 + 1j*q*(x - 1/x))
    ax.plot(x, abs(z), color=renk[q], lw=1.6, label=f'$Q$ = {q}')
ax.axhline(1/np.sqrt(2), color='#333333', lw=0.8, ls='--')
ax.text(0.61, 1/np.sqrt(2) + 0.02, T('yarı güç: 1/√2', 'half power: 1/√2'), fontsize=7.5, color='#333333')
# Q=10 bant genişliği oku
lo = (-1/10 + np.sqrt(1/100 + 4))/2; hi = lo + 1/10
ax.annotate('', xy=(hi, 0.68), xytext=(lo, 0.68), arrowprops=dict(arrowstyle='<->', color=ACC, lw=1.0))
ax.text(1.065, 0.665, T('BW = 1/Q', 'BW = 1/Q'), ha='left', fontsize=7.5, color=ACC)
ax.set_xlim(0.6, 1.4); ax.set_ylim(0, 1.08)
ax.set_xlabel('$\\omega/\\omega_0$'); ax.set_ylabel('$|Z_{in}|/R$')
ax.xaxis.set_major_formatter(FMT); ax.yaxis.set_major_formatter(FMT); ax.grid(alpha=0.25); ax.legend(fontsize=8, loc='upper right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-01-q{SUF}.svg"))
