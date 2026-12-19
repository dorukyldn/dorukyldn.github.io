"""RF-09 şekilleri: bobinin |Z| ve Q eğrisi (öz rezonans), alttaşı hendeklerle bölmek, deri etkisi, tel ve ayna görüntüsü."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle, Circle, Wedge
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Bobin modeli: L=2.8 nH, Rs=2 ohm, Cp=50 fF  -> |Z| ve Q
L, Rs, Cp = 2.8e-9, 2.0, 50e-15
f = np.logspace(8, 11, 2000); w = 2 * np.pi * f
Z = 1 / (1 / (Rs + 1j * w * L) + 1j * w * Cp)
Q = Z.imag / Z.real
fsr = 1 / (2 * np.pi * np.sqrt(L * Cp))
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.2))
ax = axs[0]; ax.loglog(f / 1e9, np.abs(Z), color=COB, lw=2); ax.loglog(f / 1e9, w * L, color=GR, ls=':', lw=1.2)
ax.axvline(fsr / 1e9, color=ACC, ls='--', lw=1); ax.text(fsr / 1e9 * 1.1, 3, T('öz rezonans\n≈ %.1f GHz' % (fsr / 1e9), 'self-resonance\n≈ %.1f GHz' % (fsr / 1e9)), color=ACC, fontsize=9)
ax.text(0.3, 1.3, T('endüktif', 'inductive'), fontsize=9); ax.text(40, 1.3, T('kapasitif', 'capacitive'), fontsize=9, ha='center')
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('|Z| (Ω)'); ax.grid(alpha=0.3, which='both')
ax = axs[1]; m = Q > 0; ax.semilogx(f[m] / 1e9, Q[m], color=COB, lw=2); ax.semilogx(f / 1e9, w * L / Rs, color=GR, ls=':', lw=1.2)
ax.axvline(fsr / 1e9, color=ACC, ls='--', lw=1)
ax.set_ylim(0, 60); ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('Q'); ax.grid(alpha=0.3, which='both')
ax.text(0.15, 52, T('noktalı: yalnız $\\omega L/R_s$', 'dotted: $\\omega L/R_s$ only'), fontsize=8, color=GR)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-09-srf{SUF}.svg"))

# 2) Hendeklerle bölünmüş alttaş: tek parça / 2x2 / 4x4 ve göreli kayıp
fig, axs = plt.subplots(1, 3, figsize=(8.4, 3.0))
for ax, k in zip(axs, (1, 2, 4)):
    a = 4 / k
    ax.add_patch(Rectangle((0, 0), 4, 4, fc=GR, alpha=0.25))
    for i in range(1, k):
        ax.plot([i * a, i * a], [0, 4], color='currentColor' if False else '#555555', lw=2.5); ax.plot([0, 4], [i * a, i * a], color='#555555', lw=2.5)
    for i in range(k):
        for j in range(k):
            ax.add_patch(Circle(((i + 0.5) * a, (j + 0.5) * a), 0.33 * a, fc='none', ec=COB, lw=1.2))
    ax.set_title(T('göreli kayıp ≈ ', 'relative loss ≈ ') + ('1' if k == 1 else f'1/{k * k}'), fontsize=10, color=ACC)
    ax.set_xlim(-0.1, 4.1); ax.set_ylim(-0.1, 4.1); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-09-hendek{SUF}.svg"))

# 3) Deri etkisi: yuvarlak tel kesiti + R_ac/R_dc (halka yaklaşımı), Cu, r = 12.5 µm
mu0 = 4e-7 * np.pi; sig = 5.8e7; r = 12.5e-6
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.2), gridspec_kw=dict(width_ratios=[1, 1.5]))
ax = axs[0]
d0 = 0.3
ax.add_patch(Circle((0, 0), 1, fc=GR, alpha=0.2, ec='#555555'))
ax.add_patch(Wedge((0, 0), 1, 0, 360, width=d0, fc=ACC, alpha=0.6))
ax.annotate('', (1, 0), (1 - d0, 0), arrowprops=dict(arrowstyle='<->')); ax.text(1 - d0 / 2, 0.08, '$\\delta$', ha='center')
ax.text(0, -0.1, T('kullanılmayan\niç kısım', 'unused\ninterior'), ha='center', fontsize=9)
ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2); ax.set_aspect('equal'); ax.axis('off')
ax = axs[1]
f = np.logspace(6, 11, 400); dl = 1 / np.sqrt(np.pi * f * mu0 * sig)
Aeff = np.where(dl < r, np.pi * (r * r - (r - dl) ** 2), np.pi * r * r)
ax.loglog(f / 1e9, np.pi * r * r / Aeff, color=COB, lw=2)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('$R_{ac}/R_{dc}$'); ax.grid(alpha=0.3, which='both')
ax.set_title(T('bakır tel, yarıçap 12,5 µm (halka yaklaşımı)', 'copper wire, radius 12.5 µm (annulus approx.)'), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"rf-09-deri{SUF}.svg"))

# 4) Toprak düzlemi üstünde tel ve ayna görüntüsü
fig, ax = plt.subplots(figsize=(5.6, 3.6))
ax.plot([-3, 3], [0, 0], color=GR, lw=3); ax.text(2.9, 0.12, T('toprak düzlemi (alttaş)', 'ground plane (substrate)'), ha='right', fontsize=8, color=GR)
ax.add_patch(Circle((0, 1.2), 0.18, fc='none', ec=COB, lw=2)); ax.add_patch(Circle((0, 1.2), 0.05, fc=COB))
ax.add_patch(Circle((0, -1.2), 0.18, fc='none', ec=ACC, lw=2, ls='--')); ax.plot([-0.1, 0.1], [-1.3, -1.1], color=ACC); ax.plot([-0.1, 0.1], [-1.1, -1.3], color=ACC)
for rr in (0.45, 0.75):
    ax.add_patch(Circle((0, 1.2), rr, fc='none', ec=COB, lw=0.8, ls=':'))
ax.text(-0.75, 1.5, '$+i$', color=COB); ax.text(0.3, -1.05, T('$-i$ (ayna)', '$-i$ (image)'), color=ACC)
ax.annotate('', (1.8, 1.2), (0.2, 1.2), arrowprops=dict(arrowstyle='<->', color=GR)); ax.text(1.0, 1.32, '$x$', ha='center')
ax.text(-2.9, 1.9, r'$B(x)=\frac{\mu_0 i}{2\pi x}$', fontsize=12, color=COB)
ax.set_xlim(-3, 3); ax.set_ylim(-1.6, 2.2); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-09-ayna{SUF}.svg"))
