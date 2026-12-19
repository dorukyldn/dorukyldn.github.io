"""M1-01 şekilleri: Maxwell denklemlerinin dört biçimi, malzemenin kutuplanması, iletim/yer değiştirme akımı oranı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, FancyArrowPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Dörtlü tablo
fig, ax = plt.subplots(figsize=(6.4, 4.2)); ax.set_xlim(0, 10); ax.set_ylim(0, 7.0); ax.axis('off')
boxes = [
    (0.3, 3.9, T('Zaman bölgesi, integral', 'Time domain, integral'),
     r'$\oint_C \mathbf{E}\cdot d\mathbf{l} = -\frac{\partial}{\partial t}\iint_S \mathbf{B}\cdot d\mathbf{s}$', T('en genel, en zor', 'most general, hardest')),
    (5.2, 3.9, T('Frekans bölgesi, integral', 'Frequency domain, integral'),
     r'$\oint_C \mathbf{E}\cdot d\mathbf{l} = -j\omega\iint_S \mathbf{B}\cdot d\mathbf{s}$', T('sınır koşulu türetmek için', 'for deriving boundary conditions')),
    (0.3, 0.3, T('Zaman bölgesi, diferansiyel', 'Time domain, differential'),
     r'$\nabla\times\mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$', T('ara yüzde türev patlar', 'derivatives blow up at interfaces')),
    (5.2, 0.3, T('Frekans bölgesi, diferansiyel', 'Frequency domain, differential'),
     r'$\nabla\times\mathbf{E} = -j\omega\mathbf{B}$', T('en çok kullanılan', 'used most')),
]
for x, y, t, eq, note in boxes:
    hot = x > 5 and y < 1
    ax.add_patch(FancyBboxPatch((x, y), 4.5, 2.8, boxstyle='round,pad=0.05', fc='none', ec=ACC if hot else COB, lw=2.0 if hot else 1.3))
    ax.text(x + 2.25, y + 2.35, t, ha='center', fontsize=9.5, weight='bold')
    ax.text(x + 2.25, y + 1.4, eq, ha='center', fontsize=11)
    ax.text(x + 2.25, y + 0.45, note, ha='center', fontsize=8.5, color=GR)
ax.annotate('', xy=(5.15, 5.3), xytext=(4.85, 5.3), arrowprops=dict(arrowstyle='->', color=GR))
ax.annotate('', xy=(5.15, 1.7), xytext=(4.85, 1.7), arrowprops=dict(arrowstyle='->', color=GR))
ax.text(5.0, 6.95, T('Fourier: ∂/∂t → jω', 'Fourier: ∂/∂t → jω'), ha='center', fontsize=8.5, color=GR)
ax.text(2.55, 3.45, T('Stokes / diverjans teoremi', 'Stokes / divergence theorem'), ha='center', fontsize=8, color=GR)
ax.annotate('', xy=(5.6, 3.15), xytext=(5.6, 3.85), arrowprops=dict(arrowstyle='->', color=GR))
ax.annotate('', xy=(4.4, 3.15), xytext=(4.4, 3.85), arrowprops=dict(arrowstyle='->', color=GR))
save_mpl(fig, str(OUT / f"m1-01-dortlu{SUF}.svg"))

# 2) Kutuplanma: alan yokken ve alan varken
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.7))
for k, ax in enumerate(axs):
    ax.set_xlim(0, 6); ax.set_ylim(0, 4); ax.set_aspect('equal'); ax.axis('off')
    sh = 0.4 * k
    for i in range(3):
        for j in range(2):
            cx, cy = 1.0 + 2.0 * i, 1.0 + 2.0 * j
            ax.add_patch(Circle((cx - sh, cy), 0.62, fc=GR, alpha=0.35, ec='none'))
            ax.add_patch(Circle((cx, cy), 0.16, fc=ACC, ec='none'))
            if k:
                ax.annotate('', xy=(cx + 0.45, cy + 0.0), xytext=(cx - 0.45, cy), arrowprops=dict(arrowstyle='->', color=COB, lw=1.2))
    ax.set_title(T('E = 0: bulut merkezde', 'E = 0: cloud centred') if k == 0 else T('E uygulandı: bulut kaydı → P', 'E applied: cloud shifts → P'), fontsize=9)
    if k:
        ax.annotate('', xy=(5.9, -0.1), xytext=(0.1, -0.1), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.6), annotation_clip=False)
        ax.text(3.0, -0.45, r'$\mathbf{E}$', ha='center', fontsize=10, color=ACC)
save_mpl(fig, str(OUT / f"m1-01-kutup{SUF}.svg"))

# 3) |J_iletim| / |J_yer değiştirme| = σ/(ωε)
e0 = 8.8541878128e-12
f = np.logspace(5, 11, 300)
fig, ax = plt.subplots(figsize=(6.2, 3.2))
for n, s, er, c in [(T('bakır (σ = 5,8e7 S/m)', 'copper (σ = 5.8e7 S/m)'), 5.8e7, 1, COB),
                    (T('deniz suyu (σ = 4 S/m, εr = 81)', 'sea water (σ = 4 S/m, εr = 81)'), 4, 81, ACC),
                    (T('kuru toprak (σ = 1e-3 S/m, εr = 4)', 'dry soil (σ = 1e-3 S/m, εr = 4)'), 1e-3, 4, GR)]:
    ax.loglog(f, s / (2 * np.pi * f * e0 * er), color=c, lw=1.8, label=n)
ax.axhline(1, color=GR, lw=0.8, ls='--')
ax.text(1.2e5, 0.06, T('iletim = yer değiştirme', 'conduction = displacement'), fontsize=8, color=GR)
ax.plot([887.7e6], [1], 'o', color=ACC); ax.text(1.0e9, 3, '888 MHz', fontsize=8, color=ACC)
ax.set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); ax.set_ylabel(r'$\sigma / (\omega\varepsilon)$')
ax.set_ylim(1e-5, 1e14); ax.grid(alpha=0.3, which='major'); ax.legend(fontsize=8, loc='upper right')
save_mpl(fig, str(OUT / f"m1-01-oran{SUF}.svg"))
