"""M5-03 şekilleri: paralel plaka kılavuz; kip profilleri, dağılım ve etkin indis."""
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

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
FMT = plt.FuncFormatter(lambda v, p: dec(f'{v:g}'))

# ---- 1) kip profilleri: TE_m -> E_x ~ sin(m pi y/d), TM_m -> E_y ~ cos(m pi y/d)
y = np.linspace(0, 1, 300)
fig, axs = plt.subplots(1, 6, figsize=(6.8, 2.6), sharey=True)
items = [('TM₀ = TEM', 0, 'cos', COB), ('TE₁', 1, 'sin', ACC), ('TM₁', 1, 'cos', COB),
         ('TE₂', 2, 'sin', ACC), ('TM₂', 2, 'cos', COB), ('TE₃', 3, 'sin', ACC)]
for ax, (nm, m, fn, c) in zip(axs, items):
    v = np.sin(m*np.pi*y) if fn == 'sin' else np.cos(m*np.pi*y)
    ax.fill_betweenx(y, 0, v, color=c, alpha=0.18); ax.plot(v, y, color=c, lw=1.6)
    ax.axhline(0, color='#555555', lw=2.2); ax.axhline(1, color='#555555', lw=2.2); ax.plot([0, 0], [0, 1], color=GR, lw=0.5)
    ax.set_xlim(-1.2, 1.2); ax.set_xticks([]); ax.set_title(nm, fontsize=8.5)
    ax.text(0, -0.13, 'E_x' if fn == 'sin' else 'E_y', ha='center', fontsize=7, color=GR)
    for s in ('top', 'right', 'bottom'): ax.spines[s].set_visible(False)
axs[0].set_ylabel('y / d', fontsize=8); axs[0].yaxis.set_major_formatter(FMT); axs[0].tick_params(labelsize=7)
axs[0].set_ylim(-0.2, 1.05); axs[0].set_yticks([0, 0.5, 1])
fig.tight_layout(w_pad=0.3)
save_mpl(fig, str(OUT / f"m5-03-kipler{SUF}.svg"))

# ---- 2) dağılım (beta d vs k d) ve hava dolgulu etkin indis
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.0))
kd = np.linspace(0, 12, 600)
a1.plot(kd, kd, color=GR, lw=0.9, ls='--')
for m in range(4):
    k2 = kd[kd > m*np.pi]; b = np.sqrt(k2**2 - (m*np.pi)**2)
    a1.plot(k2, b, color=COB if m == 0 else ACC, lw=1.5, alpha=1 - 0.18*m)
    a1.text(min(11.6, m*np.pi + 0.25), 0.4 if m else 10.6, f'm = {m}', fontsize=7, color=COB if m == 0 else ACC)
a1.set_xlabel('k d', fontsize=8); a1.set_ylabel('β d', fontsize=8); a1.set_xlim(0, 12); a1.set_ylim(0, 12)
a1.xaxis.set_major_formatter(FMT); a1.yaxis.set_major_formatter(FMT); a1.tick_params(labelsize=7)
a1.set_title(T('dağılım: β = √(k² − (mπ/d)²)', 'dispersion: β = √(k² − (mπ/d)²)'), fontsize=8.5)
F = np.linspace(0, 4.2, 800)
for m in range(4):
    f2 = F[F > m]; ne = np.sqrt(1 - (m/f2)**2) if m else np.ones_like(f2)
    a2.plot(f2, ne, color=COB if m == 0 else ACC, lw=1.5, alpha=1 - 0.18*m)
    if m: vg = 1/np.sqrt(1 - (m/f2)**2)
a2.plot(F[F > 1], np.sqrt(1 - (1/F[F > 1])**2), color=ACC, lw=1.5)
a2.plot(F[F > 1], 1/np.sqrt(1 - (1/F[F > 1])**2), color=ACC, lw=1.0, ls=':')
a2.text(1.25, 2.15, T('m = 1: v_p / c', 'm = 1: v_p / c'), fontsize=7, color=ACC)
a2.text(2.6, 0.6, T('n_eff (m = 1, 2, 3)', 'n_eff (m = 1, 2, 3)'), fontsize=7, color=ACC)
a2.text(0.15, 1.06, T('TEM: n_eff = 1', 'TEM: n_eff = 1'), fontsize=7, color=COB)
a2.set_xlabel(T('f / f_c1 (hava dolgu)', 'f / f_c1 (air fill)'), fontsize=8); a2.set_ylabel(T('n_eff  ve  v_p / c', 'n_eff  and  v_p / c'), fontsize=8)
a2.set_ylim(0, 2.5); a2.set_xlim(0, 4.2); a2.xaxis.set_major_formatter(FMT); a2.yaxis.set_major_formatter(FMT); a2.tick_params(labelsize=7)
a2.set_title(T('etkin indis < 1: faz hızı > c', 'effective index < 1: phase velocity > c'), fontsize=8.5)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m5-03-dagilim{SUF}.svg"))
