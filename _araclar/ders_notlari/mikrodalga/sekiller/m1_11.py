"""M1-11 şekilleri: kayıplı ortamda sönümlenen dalga; kayıp tanjantına göre α, β, ∠η; karmaşık k bileşenleri."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Sönümlenen dalga
beta, alpha = 2*np.pi, 0.35
z = np.linspace(0, 6, 1200)
fig, ax = plt.subplots(figsize=(6.6, 2.6))
ax.plot(z, np.exp(-alpha*z), color=GR, lw=1, ls='--'); ax.plot(z, -np.exp(-alpha*z), color=GR, lw=1, ls='--')
ax.plot(z, np.exp(-alpha*z)*np.cos(beta*z), color=COB, lw=1.6)
ax.annotate('', xy=(1, 1.12), xytext=(2, 1.12), arrowprops=dict(arrowstyle='<->', color=ACC))
ax.text(1.5, 1.2, T('λ = 2π/β', 'λ = 2π/β'), ha='center', color=ACC, fontsize=9)
za = 1/alpha
ax.plot([za, za], [-1.1, np.exp(-1)], color=ACC, lw=0.8, ls=':')
ax.text(za+0.08, -1.05, T('z = 1/α (genlik 1/e)', 'z = 1/α (amplitude 1/e)'), color=ACC, fontsize=9)
ax.text(4.3, 0.45, r'$e^{-\alpha z}$', color=GR, fontsize=11)
ax.set_xlabel('z'); ax.set_ylabel('E'); ax.set_ylim(-1.2, 1.35); ax.set_xlim(0, 6)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m1-11-sonum{SUF}.svg"))

# 2) α/k, β/k ve ∠η, tanδ = σ/(ωε) ekseninde (k = ω√(με))
t = np.logspace(-3, 3, 400)
a = np.sqrt(0.5*(np.sqrt(1+t**2)-1)); b = np.sqrt(0.5*(np.sqrt(1+t**2)+1))
ang = 0.5*np.degrees(np.arctan(t))
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.8))
ax1.loglog(t, b, color=COB, lw=1.6, label=r'$\beta/(\omega\sqrt{\mu\varepsilon})$')
ax1.loglog(t, a, color=ACC, lw=1.6, label=r'$\alpha/(\omega\sqrt{\mu\varepsilon})$')
ax1.loglog(t, t/2, color=GR, lw=0.8, ls='--')
ax1.text(0.03, 1.5e-4, T('iyi dielektrik:\nα ≈ (k/2)·tanδ', 'good dielectric:\nα ≈ (k/2)·tanδ'), fontsize=8, color=GR)
ax1.text(25, 0.02, T('iyi iletken:\nα ≈ β', 'good conductor:\nα ≈ β'), fontsize=8, color=GR)
ax1.axvline(1, color=GR, lw=0.5, ls=':')
ax1.set_xlabel(r'$\tan\delta = \sigma/(\omega\varepsilon)$'); ax1.set_ylim(1e-4, 50)
ax1.legend(fontsize=8, frameon=False, loc='upper left')
ax2.semilogx(t, ang, color=COB, lw=1.6)
ax2.axhline(45, color=GR, lw=0.6, ls='--'); ax2.text(1.5e-3, 41, '45°', color=GR, fontsize=9)
ax2.axvline(1, color=GR, lw=0.5, ls=':')
ax2.set_xlabel(r'$\tan\delta = \sigma/(\omega\varepsilon)$'); ax2.set_ylabel(T('∠η (derece)', '∠η (degrees)'))
ax2.set_ylim(0, 50)
for x in (ax1, ax2): x.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m1-11-gecis{SUF}.svg"))

# 3) Karmaşık k bileşenleri: dört durum
x, y = np.meshgrid(np.linspace(0, 3, 300), np.linspace(0, 3, 300))
k = 2*np.pi
cases = [(k, k, T('kx, ky gerçel', 'kx, ky real')),
         (-1j*1.2, k, T('kx sanal, ky gerçel', 'kx imaginary, ky real')),
         (k, -1j*1.2, T('kx gerçel, ky sanal', 'kx real, ky imaginary')),
         (-1j*1.2, -1j*1.2, T('kx, ky sanal', 'kx, ky imaginary'))]
fig, axs = plt.subplots(1, 4, figsize=(7.4, 2.2))
for ax, (kx, ky, lab) in zip(axs, cases):
    F = np.real(np.exp(-1j*(kx*x + ky*y)))
    ax.imshow(F, origin='lower', extent=(0, 3, 0, 3), cmap='coolwarm', vmin=-1, vmax=1)
    ax.set_title(lab, fontsize=8); ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel('x', fontsize=8); ax.set_ylabel('y', fontsize=8)
save_mpl(fig, str(OUT / f"m1-11-bilesen{SUF}.svg"))
