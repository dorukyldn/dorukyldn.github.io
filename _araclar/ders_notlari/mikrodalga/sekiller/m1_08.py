"""M1-08 şekilleri: düzlem dalganın E ve H bileşenleri (H, η0 ile ölçekli); ileri ve geri dalganın zaman içinde ilerlemesi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

z = np.linspace(0, 2, 400); e = np.cos(2*np.pi*z)
fig = plt.figure(figsize=(6.4, 3.4)); ax = fig.add_subplot(projection='3d')
ax.plot(z, np.zeros_like(z), e, color=COB, lw=2, label=T('E (V/m), x yönünde', 'E (V/m), along x'))
ax.plot(z, e, np.zeros_like(z), color=ACC, lw=2, label=T('η₀·H (V/m), y yönünde', 'η₀·H (V/m), along y'))
for zz in np.linspace(0, 2, 17):
    v = np.cos(2*np.pi*zz)
    ax.plot([zz, zz], [0, 0], [0, v], color=COB, lw=0.6, alpha=0.6)
    ax.plot([zz, zz], [0, v], [0, 0], color=ACC, lw=0.6, alpha=0.6)
ax.plot([0, 2.25], [0, 0], [0, 0], color=GR, lw=1)
ax.text(2.3, 0, 0, 'z, k', fontsize=9)
ax.set_ylim(-1.1, 1.1); ax.set_zlim(-1.1, 1.1); ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([]); ax.set_box_aspect((2.6, 1.3, 1))
ax.xaxis.pane.fill = ax.yaxis.pane.fill = ax.zaxis.pane.fill = False
ax.grid(False); ax.view_init(elev=22, azim=-35)
ax.legend(fontsize=8, loc='upper left')
save_mpl(fig, str(OUT / f"m1-08-dalga{SUF}.svg"))

fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.6), sharey=True)
z = np.linspace(0, 3, 400)
for ax, s, t in [(axs[0], -1, T('ileri dalga: E⁺e^(−jkz)', 'forward wave: E⁺e^(−jkz)')), (axs[1], 1, T('geri dalga: E⁻e^(+jkz)', 'backward wave: E⁻e^(+jkz)'))]:
    for k, (wt, c) in enumerate([(0, COB), (np.pi/3, ACC)]):
        ax.plot(z, np.cos(wt + s*2*np.pi*z), color=c, lw=1.6, label=f'ωt = {0 if k == 0 else "π/3"}')
    x0 = 0.25 if s < 0 else 0.0833 + 0.25
    ax.annotate('', xy=(1.0 + (0.4 if s < 0 else -0.4), 1.22), xytext=(1.0, 1.22), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=1.8))
    ax.set_title(t, fontsize=9); ax.set_xlabel('z / λ'); ax.set_ylim(-1.3, 1.4); ax.grid(alpha=0.3)
axs[0].legend(fontsize=7.5, loc='lower left')
save_mpl(fig, str(OUT / f"m1-08-yon{SUF}.svg"))
