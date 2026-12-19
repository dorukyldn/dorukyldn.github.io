"""M1-14 şekilleri: duran dalga zarfları (r = −1, +1, 1/3) ve SWR–|r| ilişkisi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
D = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)

z = np.linspace(-1.25, 0, 600); b = 2*np.pi
fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.7), sharey=True)
for ax, r, lab in zip(axs, [-1, 1, 1/3], ['r = −1', 'r = +1', D('r = 0.33')]):
    Ep = np.exp(-1j*b*z) + r*np.exp(1j*b*z); Hp = np.exp(-1j*b*z) - r*np.exp(1j*b*z)
    for wt in np.linspace(0, np.pi, 6, endpoint=False):
        ax.plot(z, np.real(Ep*np.exp(1j*wt)), color=COB, lw=0.5, alpha=0.45)
    ax.plot(z, np.abs(Ep), color=COB, lw=1.8, label='|E|')
    ax.plot(z, np.abs(Hp), color=ACC, lw=1.4, ls='--', label='|H|·η₁')
    ax.axvline(0, color=GR, lw=1.2)
    for q in np.arange(-1.25, 0.01, 0.25): ax.axvline(q, color=GR, lw=0.3, ls=':')
    ax.set_title(lab, fontsize=9); ax.set_xlabel('z / λ'); ax.set_ylim(-2.1, 3.0)
    ax.spines[['top', 'right']].set_visible(False)
axs[0].legend(fontsize=8, frameon=False, loc='upper left', ncol=2)
axs[2].annotate('', xy=(-0.5, 4/3), xytext=(-0.5, 2/3), arrowprops=dict(arrowstyle='<->', color=GR))
axs[2].text(-1.2, 1.9, D('SWR = |E|max / |E|min = 2'), fontsize=7.5, color=GR)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m1-14-duran{SUF}.svg"))

g = np.linspace(0, 0.95, 300); s = (1+g)/(1-g)
fig, ax = plt.subplots(figsize=(5.4, 2.6))
ax.semilogy(g, s, color=COB, lw=1.8)
for sv in [1.5, 2, 3]:
    gv = (sv-1)/(sv+1); ax.plot([gv], [sv], 'o', color=ACC, ms=4)
    ax.text(gv+0.02, sv*0.82, D(f'SWR {sv:g} → |r| = {gv:.2f}'), fontsize=8, color=ACC)
ax.set_xlabel('|r|'); ax.set_ylabel('SWR'); ax.set_ylim(1, 50)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m1-14-swr{SUF}.svg"))
