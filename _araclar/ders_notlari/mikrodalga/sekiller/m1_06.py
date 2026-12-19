"""M1-06 şekilleri: malzeme sınıfları dörtlüsü, anizotropide D ile E'nin yönü, ferritin iki dairesel kutup için etkin μ."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import FancyBboxPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Dörtlü
fig, ax = plt.subplots(figsize=(6.4, 3.9)); ax.set_xlim(0, 10); ax.set_ylim(0, 6.8); ax.axis('off')
cells = [(0.3, 3.7, T('Sıradan (izotrop)', 'Ordinary (isotropic)'), r'$\mathbf{D}=\varepsilon\mathbf{E}$' + '\n' + r'$\mathbf{B}=\mu\mathbf{H}$', True),
         (5.2, 3.7, T('Anizotrop', 'Anisotropic'), r'$\mathbf{D}=[\varepsilon]\mathbf{E}$' + '\n' + r'$\mathbf{B}=[\mu]\mathbf{H}$', False),
         (0.3, 0.2, T('Çift izotrop', 'Bi-isotropic'), r'$\mathbf{D}=\varepsilon\mathbf{E}+\xi\mathbf{H}$' + '\n' + r'$\mathbf{B}=\zeta\mathbf{E}+\mu\mathbf{H}$', False),
         (5.2, 0.2, T('Çift anizotrop', 'Bi-anisotropic'), r'$\mathbf{D}=[\varepsilon]\mathbf{E}+[\xi]\mathbf{H}$' + '\n' + r'$\mathbf{B}=[\zeta]\mathbf{E}+[\mu]\mathbf{H}$', False)]
for x, y, t, eq, hot in cells:
    ax.add_patch(FancyBboxPatch((x, y), 4.5, 2.8, boxstyle='round,pad=0.05', fc='none', ec=ACC if hot else COB, lw=2 if hot else 1.3))
    ax.text(x + 2.25, y + 2.3, t, ha='center', fontsize=10, weight='bold')
    ax.text(x + 2.25, y + 1.1, eq, ha='center', va='center', fontsize=11, linespacing=1.8)
ax.text(5.0, 6.65, T('skaler → tensör', 'scalar → tensor'), ha='center', fontsize=8.5, color=GR)
ax.text(5.0, 3.28, T('+ manyeto-elektrik bağlaşım', '+ magneto-electric coupling'), ha='center', fontsize=8.5, color=GR)
save_mpl(fig, str(OUT / f"m1-06-siniflar{SUF}.svg"))

# 2) Anizotrop: D ile E farklı yönde; ferrit μ±
fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.0), gridspec_kw=dict(width_ratios=[1, 1.4], wspace=0.35))
ax = axs[0]; ax.set_xlim(-0.2, 1.3); ax.set_ylim(-0.2, 1.3); ax.set_aspect('equal'); ax.axis('off')
th = np.radians(45); E = np.array([np.cos(th), np.sin(th)]); D = np.diag([9.4, 11.6]) @ E; D = D/np.linalg.norm(D)
ax.annotate('', xy=(1.15, 0), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color=GR)); ax.text(1.18, -0.02, 'a', fontsize=9, color=GR)
ax.annotate('', xy=(0, 1.15), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color=GR)); ax.text(-0.02, 1.2, 'c', fontsize=9, color=GR)
ax.annotate('', xy=E, xytext=(0, 0), arrowprops=dict(arrowstyle='->', color=COB, lw=2)); ax.text(E[0] + 0.03, E[1] - 0.08, 'E', color=COB, fontsize=10)
ax.annotate('', xy=D*1.05, xytext=(0, 0), arrowprops=dict(arrowstyle='->', color=ACC, lw=2)); ax.text(D[0]*1.05 - 0.1, D[1]*1.05 + 0.03, 'D', color=ACC, fontsize=10)
ax.text(0.55, -0.17, T('safir: εa = 9,4, εc = 11,6', 'sapphire: εa = 9.4, εc = 11.6'), ha='center', fontsize=8)
ax.set_title(T('D, E ile 6° açı yapar', 'D is 6° off E'), fontsize=9)
ax = axs[1]
f = np.linspace(0.5, 20, 1000); f0, fm = 2.8, 5.04
mu = 1 + f0*fm/(f0**2 - f**2); k = f*fm/(f0**2 - f**2)
mp = mu + k; mm = mu - k
mp[np.abs(f - f0) < 0.15] = np.nan
ax.plot(f, mp, color=COB, lw=1.7, label=r'$\mu_+ = \mu + \kappa$')
ax.plot(f, mm, color=ACC, lw=1.7, label=r'$\mu_- = \mu - \kappa$')
ax.axhline(1, color=GR, lw=0.7, ls=':'); ax.axvline(10, color=GR, lw=0.7, ls='--')
ax.set_ylim(-4, 6); ax.set_xlim(0, 20); ax.grid(alpha=0.3)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel(T('etkin bağıl μ', 'effective relative μ'))
ax.legend(fontsize=8, loc='upper right'); ax.set_title(T('mıknatıslanmış ferrit (Polder)', 'magnetised ferrite (Polder)'), fontsize=9)
save_mpl(fig, str(OUT / f"m1-06-anizo{SUF}.svg"))
