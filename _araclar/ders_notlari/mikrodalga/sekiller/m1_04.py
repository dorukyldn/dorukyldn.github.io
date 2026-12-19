"""M1-04 şekilleri: boşluklu halka ve Faraday deneyi; halka probunda gerilim-frekans."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.0), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.35))
ax = axs[0]; ax.set_xlim(-2.0, 2.6); ax.set_ylim(-2.0, 2.2); ax.set_aspect('equal'); ax.axis('off')
# halka (boşluklu)
ax.plot([-1.2, -1.2, 1.2, 1.2, 0.12], [-0.9, 0.9, 0.9, -0.9, -0.9], color=GR, lw=2.5)
ax.plot([-0.12, -1.2], [-0.9, -0.9], color=GR, lw=2.5)
ax.plot([-0.12], [-0.9], 'o', color=GR, ms=4); ax.plot([0.12], [-0.9], 'o', color=GR, ms=4)
ax.text(0, -1.45, r'$V_{emf}$', fontsize=10, color=ACC, ha='center')
for xx in [-0.6, 0, 0.6]:
    for yy in [-0.35, 0.35]:
        ax.text(xx, yy, '⊙', fontsize=12, color=COB, ha='center', va='center')
ax.text(0, 1.25, T('B(t) artıyor (sayfadan dışarı)', 'B(t) increasing (out of page)'), fontsize=8.5, color=COB, ha='center')
ax.add_patch(FancyArrowPatch((1.5, 0.6), (1.5, -0.6), connectionstyle='arc3,rad=-0.4', arrowstyle='->', mutation_scale=12, color=ACC))
ax.text(1.95, 0, T('Lenz', 'Lenz'), fontsize=8, color=ACC, va='center')
# halka probu gerilimi
ax = axs[1]
f = np.logspace(6, 10, 200); mu0 = 1.25663706212e-6; H = 1.0
for d_mm, c in [(2, GR), (5, COB), (10, ACC)]:
    A = np.pi*(d_mm*1e-3/2)**2
    ax.loglog(f, 2*np.pi*f*mu0*H*A, color=c, lw=1.8, label=T(f'halka çapı {d_mm} mm', f'loop diameter {d_mm} mm'))
ax.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax.set_ylabel(T('|V| (V), H = 1 A/m', '|V| (V), H = 1 A/m'))
ax.grid(alpha=0.3, which='major'); ax.legend(fontsize=8, loc='upper left')
save_mpl(fig, str(OUT / f"m1-04-halka{SUF}.svg"))
