"""M2-02 şekilleri: koaksiyel hatta empedansa göre kayıp/gerilim/güç; bozulmasız hat."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Hava dolu koaksiyel hat, dış yarıçap sabit
x = np.linspace(1.15, 12, 2000); Z = 60*np.log(x)
loss = (1+x)/np.log(x); loss /= loss.min()
V = np.log(x)/x; V /= V.max()
P = np.log(x)/x**2; P /= P.max()
fig, ax = plt.subplots(figsize=(6.2, 2.9))
ax.plot(Z, 1/loss, color=COB, lw=1.8, label=T('1 / iletken kaybı', '1 / conductor loss'))
ax.plot(Z, V, color=ACC, lw=1.6, ls='--', label=T('en büyük gerilim', 'maximum voltage'))
ax.plot(Z, P, color=GR, lw=1.6, ls='-.', label=T('en büyük güç', 'maximum power'))
for z0, c in [(76.7, COB), (60, ACC), (30, GR)]:
    ax.axvline(z0, color=c, lw=0.6, ls=':')
    ax.text(z0+1, 0.08, f'{z0:g} Ω'.replace('.', ',') if LANG == 'tr' else f'{z0:g} Ω', color=c, fontsize=8)
ax.axvline(50, color='#444444', lw=1.0)
ax.text(51, 1.03, '50 Ω', fontsize=8)
ax.set_xlabel(T('Z₀ (Ω), hava dolu', 'Z₀ (Ω), air-filled')); ax.set_ylabel(T('bağıl değer (en iyi = 1)', 'relative (best = 1)'))
ax.set_xlim(10, 140); ax.set_ylim(0, 1.12)
ax.legend(fontsize=8, frameon=False, loc='center right', bbox_to_anchor=(1, 0.42)); ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-02-koaks{SUF}.svg"))

# 2) Bozulmasız hat
f = np.logspace(2, 8, 500); w = 2*np.pi*f
L, C, R = 250e-9, 100e-12, 0.5
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.7))
for G, col, lab in [(1e-7, ACC, T('R/L ≠ G/C (G çok küçük)', 'R/L ≠ G/C (G very small)')),
                    (R*C/L, COB, T('R/L = G/C (bozulmasız)', 'R/L = G/C (distortionless)'))]:
    g = np.sqrt((R+1j*w*L)*(G+1j*w*C))
    axs[0].loglog(f, g.real*8.686*1000, color=col, lw=1.6, label=lab)
    axs[1].semilogx(f, w/g.imag/1e8, color=col, lw=1.6)
axs[0].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); axs[0].set_ylabel(T('α (dB/km)', 'α (dB/km)'))
axs[1].set_xlabel(T('frekans (Hz)', 'frequency (Hz)')); axs[1].set_ylabel(T('faz hızı (10⁸ m/s)', 'phase velocity (10⁸ m/s)'))
axs[0].legend(fontsize=7.5, frameon=False, loc='lower right')
for a in axs: a.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m2-02-bozulmasiz{SUF}.svg"))
