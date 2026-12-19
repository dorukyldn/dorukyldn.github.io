"""M6-07 şekilleri: kaynak–iki kapılı–yük ve yansıma katsayıları; yüke aktarılan güç ve verim."""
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

# ---- 1) Kaynak, iki kapılı ağ, yük ve dört yansıma katsayısı
fig, ax = plt.subplots(figsize=(6.4, 2.6)); ax.set_xlim(-0.3, 11.3); ax.set_ylim(-1.7, 1.6); ax.axis('off'); ax.set_aspect('equal')
# kaynak
ax.add_patch(plt.Circle((0.6, 0), 0.45, fc='none', ec='#333333', lw=1.3)); ax.text(0.6, 0, '~', ha='center', va='center', fontsize=13)
ax.text(0.05, 0.6, '$V_s$', ha='center', fontsize=9)
ax.add_patch(plt.Rectangle((1.5, 0.75), 1.0, 0.4, fc='white', ec='#333333', lw=1.2)); ax.text(2.0, 1.35, '$Z_s$', ha='center', fontsize=9)
ax.plot([0.6, 0.6, 1.5], [0.45, 0.95, 0.95], color='#333333', lw=1.2); ax.plot([0.6, 0.6, 4.6], [-0.45, -0.95, -0.95], color='#333333', lw=1.2)
ax.plot([2.5, 4.6], [0.95, 0.95], color='#333333', lw=1.2)
ax.add_patch(plt.Rectangle((4.6, -1.15), 1.8, 2.3, fc='#e8eeff', ec=COB, lw=1.4)); ax.text(5.5, 0, '$[S]$', ha='center', va='center', fontsize=12)
ax.plot([6.4, 9.6, 9.6], [0.95, 0.95, 0.45], color='#333333', lw=1.2); ax.plot([6.4, 9.6, 9.6], [-0.95, -0.95, -0.45], color='#333333', lw=1.2)
ax.add_patch(plt.Rectangle((9.4, -0.45), 0.4, 0.9, fc='white', ec='#333333', lw=1.2)); ax.text(10.05, 0, '$Z_L$', va='center', fontsize=9)
def ok(x0, x1, y, lab):
    ax.annotate('', xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=1.1, mutation_scale=9))
    ax.text((x0 + x1)/2, y + 0.14, lab, ha='center', fontsize=9, color=ACC)
ok(3.9, 2.9, 0.25, '$\\Gamma_s$'); ok(3.2, 4.4, -0.45, '$\\Gamma_{in}$')
ok(7.8, 6.6, -0.45, '$\\Gamma_{out}$'); ok(7.1, 8.9, 0.25, '$\\Gamma_L$')
ax.text(5.5, -1.6, T('$\\Gamma_s$, $\\Gamma_L$: yerel (yalnız kaynak / yük);  $\\Gamma_{in}$, $\\Gamma_{out}$: ağ dahil', '$\\Gamma_s$, $\\Gamma_L$: local (source / load only);  $\\Gamma_{in}$, $\\Gamma_{out}$: network included'), ha='center', fontsize=7.8, color='#333333')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-07-sema{SUF}.svg"))

# ---- 2) Gerçel kaynak: yüke aktarılan güç ve verim, R_L/R_s'ye göre
r = np.logspace(-2, 2, 500)
p = 4*r/(1 + r)**2; eta = r/(1 + r)
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.semilogx(r, p, color=COB, lw=1.7, label=T('$P_L / P_{av}$ (yüke aktarılan güç)', '$P_L / P_{av}$ (power delivered to load)'))
ax.semilogx(r, eta, color=ACC, lw=1.5, ls='--', label=T('verim $R_L/(R_s+R_L)$', 'efficiency $R_L/(R_s+R_L)$'))
ax.axvline(1, color=GR, lw=0.8); ax.plot([1], [1], 'o', color=COB, ms=4); ax.plot([1], [0.5], 'o', color=ACC, ms=4)
ax.text(1.12, 1.02, T('eşlenik uyum: güç en çok, verim %50', 'conjugate match: max power, 50 % efficiency'), fontsize=7.8, color='#333333', va='bottom')
ax.set_xlim(0.01, 100); ax.set_ylim(0, 1.15)
ax.set_xlabel('$R_L / R_s$'); ax.set_ylabel(T('oran', 'ratio'))
ax.yaxis.set_major_formatter(FMT); ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: dec(v)))
ax.grid(alpha=0.25, which='both'); ax.legend(fontsize=8, loc='center left')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-07-guc{SUF}.svg"))
