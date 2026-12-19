"""M1-09 şekilleri: temel ve sezgisel parametreler haritası; n = 3 ortama giren dalga."""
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

fig, ax = plt.subplots(figsize=(6.6, 3.3)); ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis('off')
ax.add_patch(FancyBboxPatch((0.2, 1.6), 3.0, 2.8, boxstyle='round,pad=0.06', fc='none', ec=ACC, lw=2))
ax.text(1.7, 3.95, T('temel', 'fundamental'), ha='center', fontsize=10, weight='bold')
ax.text(1.7, 2.9, r'$\mu,\ \varepsilon,\ \sigma$', ha='center', fontsize=14)
ax.text(1.7, 2.05, T('Maxwell\'de geçer,\nsezgisel değil', "appear in Maxwell,\nnot intuitive"), ha='center', fontsize=7.8, color=GR)
rows = [(r'$v = 1/\sqrt{\mu\varepsilon} = c_0/n$', T('hız', 'speed')),
        (r'$n = \sqrt{\mu_r\varepsilon_r}$', T('kırılma indisi', 'refractive index')),
        (r'$\lambda = \lambda_0/n = v/f$', T('dalga boyu', 'wavelength')),
        (r'$k = 2\pi/\lambda = k_0 n$', T('dalga sayısı', 'wave number')),
        (r'$\eta = \sqrt{\mu/\varepsilon} = \eta_0\sqrt{\mu_r/\varepsilon_r}$', T('empedans', 'impedance'))]
for i, (eq, nm) in enumerate(rows):
    y = 5.3 - i*1.1
    ax.add_patch(FancyBboxPatch((4.6, y - 0.38), 7.1, 0.76, boxstyle='round,pad=0.04', fc='none', ec=COB, lw=1.1))
    ax.text(4.8, y, nm, va='center', fontsize=8.8, color=COB)
    ax.text(7.2, y, eq, va='center', fontsize=10.5)
    ax.annotate('', xy=(4.55, y), xytext=(3.3, 3.0), arrowprops=dict(arrowstyle='->', color=GR, lw=0.8))
ax.text(8.1, 0.0, T('sezgisel: dalga hakkında doğrudan bilgi verir', 'intuitive: tell us directly about the wave'), ha='center', fontsize=8, color=GR)
save_mpl(fig, str(OUT / f"m1-09-harita{SUF}.svg"))

z = np.linspace(-2, 2, 800)
fig, ax = plt.subplots(figsize=(6.2, 2.4))
y = np.where(z < 0, np.cos(2*np.pi*z), np.cos(2*np.pi*3*z))
ax.plot(z, y, color=COB, lw=1.6)
ax.axvspan(0, 2, color=GR, alpha=0.18)
ax.text(-1.0, 1.25, T('n = 1: λ₀', 'n = 1: λ₀'), ha='center', fontsize=9)
ax.text(1.0, 1.25, T('n = 3: λ₀/3, hız c₀/3, f aynı', 'n = 3: λ₀/3, speed c₀/3, same f'), ha='center', fontsize=9)
ax.annotate('', xy=(-1, -1.15), xytext=(-2, -1.15), arrowprops=dict(arrowstyle='<->', color=ACC)); ax.text(-1.5, -1.45, 'λ₀', ha='center', color=ACC, fontsize=9)
ax.annotate('', xy=(1/3 + 0.0, -1.15), xytext=(0.0, -1.15), arrowprops=dict(arrowstyle='<->', color=ACC)); ax.text(0.17, -1.45, 'λ₀/3', ha='center', color=ACC, fontsize=9)
ax.set_ylim(-1.6, 1.5); ax.set_xlim(-2, 2); ax.set_xlabel('z / λ₀'); ax.set_yticks([])
save_mpl(fig, str(OUT / f"m1-09-giris{SUF}.svg"))
