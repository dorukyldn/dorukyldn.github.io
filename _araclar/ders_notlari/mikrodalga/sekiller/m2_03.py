"""M2-03 şekli: mikroşerit hatta Z0 ve etkin geçirgenliğin W/h ile değişimi (εr = 4,5), kesit."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

def eeff(er, u): return (er+1)/2 + (er-1)/2/np.sqrt(1+12/u)
def z0(er, u):
    e = eeff(er, u)
    return np.where(u <= 1, 60/np.sqrt(e)*np.log(8/u + u/4), 120*np.pi/(np.sqrt(e)*(u + 1.393 + 0.667*np.log(u + 1.444))))

fig = plt.figure(figsize=(7.2, 2.9))
gs = fig.add_gridspec(1, 2, width_ratios=[1, 2.2])
ax0 = fig.add_subplot(gs[0, 0])
ax0.add_patch(Rectangle((0, 0), 4, 0.12, color=GR))
ax0.add_patch(Rectangle((0, 0.12), 4, 1.0, facecolor=COB, alpha=0.25, edgecolor='none'))
ax0.add_patch(Rectangle((1.5, 1.12), 1.0, 0.12, color=ACC))
ax0.annotate('', xy=(1.5, 1.45), xytext=(2.5, 1.45), arrowprops=dict(arrowstyle='<->', color=ACC, lw=1))
ax0.text(2.0, 1.55, 'W', ha='center', color=ACC, fontsize=10)
ax0.annotate('', xy=(3.6, 0.12), xytext=(3.6, 1.12), arrowprops=dict(arrowstyle='<->', color=COB, lw=1))
ax0.text(3.7, 0.55, 'h', color=COB, fontsize=10)
ax0.text(0.15, 0.55, 'εr', color=COB, fontsize=10)
ax0.text(2.0, -0.3, T('toprak düzlemi', 'ground plane'), ha='center', color=GR, fontsize=8)
ax0.set_xlim(-0.2, 4.4); ax0.set_ylim(-0.5, 1.9); ax0.set_aspect('equal'); ax0.axis('off')

ax = fig.add_subplot(gs[0, 1])
u = np.logspace(-1, 1.3, 400)
for er, ls in [(4.5, '-'), (2.2, '--'), (10.2, ':')]:
    ax.loglog(u, z0(er, u), color=COB, lw=1.6, ls=ls, label=f'εr = {er:g}'.replace('.', ',') if LANG == 'tr' else f'εr = {er:g}')
ax.axhline(50, color=GR, lw=0.6); ax.plot([1.88], [50], 'o', color=ACC, ms=5)
ax.annotate(T('W/h = 1,88 → 50 Ω', 'W/h = 1.88 → 50 Ω'), xy=(1.88, 50), xytext=(0.12, 25), color=ACC, fontsize=8, arrowprops=dict(arrowstyle='->', color=ACC, lw=0.8))
ax.set_xlabel('W / h'); ax.set_ylabel('Z₀ (Ω)'); ax.set_ylim(10, 250)
ax.legend(fontsize=8, frameon=False, loc='upper right'); ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m2-03-mikroserit{SUF}.svg"))
