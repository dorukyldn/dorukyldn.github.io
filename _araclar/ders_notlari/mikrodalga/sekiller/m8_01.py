"""M8-01 şekilleri: kısa ve yarım dalga dipol örüntüleri; iki elemanlı dizinin örüntüsü (λ/2 ve λ aralık)."""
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

t = np.linspace(1e-4, 2 * np.pi - 1e-4, 1441)
def polar_setup(ax):
    ax.set_theta_zero_location('N'); ax.set_theta_direction(-1)
    ax.set_rticks([0.5, 1.0]); ax.set_yticklabels([]); ax.grid(alpha=0.35)
    ax.set_thetagrids(range(0, 360, 45), fontsize=8)

# ---- 1) Dipol örüntüleri (güç, doğrusal ölçek)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.6), subplot_kw=dict(projection='polar'))
Us = np.sin(t) ** 2
Uh = (np.cos(np.pi / 2 * np.cos(t)) / np.sin(t)) ** 2
for ax, U, ttl, bw in ((axs[0], Us, T('kısa dipol', 'short dipole'), 90.0), (axs[1], Uh, T('yarım dalga dipol', 'half-wave dipole'), 78.08)):
    polar_setup(ax)
    ax.plot(t, U, color=COB, lw=1.8)
    ax.plot(t, 0.5 + 0 * t, color=GR, lw=0.8, ls=':')
    h = np.deg2rad(90 - bw / 2), np.deg2rad(90 + bw / 2)
    for a in h:
        ax.plot([a, a], [0, 1.05], color=ACC, lw=1)
    ax.set_title(ttl + T(f'\nHPBW = {dec(bw)}°', f'\nHPBW = {dec(bw)}°'), fontsize=10, pad=12)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m8-01-dipol{SUF}.svg"))

# ---- 2) İki elemanlı dizi (eleman ekseni 0°-180° doğrultusunda)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.6), subplot_kw=dict(projection='polar'))
for ax, d in zip(axs, (0.5, 1.0)):
    polar_setup(ax)
    AF = np.abs(np.cos(np.pi * d * np.cos(t)))
    ax.plot(t, AF, color=COB, lw=1.8)
    ax.plot([0, 0], [0.0, 0.25], color=ACC, lw=0); ax.plot([0, np.pi], [0.12, 0.12], 'o', color=ACC, ms=5)
    ax.set_title(T('aralık ', 'spacing ') + (r'$\lambda/2$' if d == 0.5 else r'$\lambda$'), fontsize=10, pad=12)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m8-01-dizi{SUF}.svg"))
