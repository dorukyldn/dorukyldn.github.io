"""M7-02 şekilleri: hat rezonatörlerinde gerilim dağılımı; λ/2 açık uçlu mikroşerit rezonatör: tam empedans ve RLC modeli."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'
import matplotlib.pyplot as plt
import schemdraw, schemdraw.elements as elm
from matplotlib.ticker import FuncFormatter
def dec(v, p=None):
    s = f'{v:g}'; return s.replace('.', ',') if LANG == 'tr' else s
FMT = FuncFormatter(dec)

# ---- 1) Üç rezonatörde |V(z)| dağılımı (giriş solda, z = 0; uç sağda, z = ℓ)
fig, axs = plt.subplots(1, 3, figsize=(6.6, 2.4), sharey=True)
kur = [(T('kısa devre uçlu λ/2', 'short-circuited λ/2'), 'k', 0.5),
       (T('kısa devre uçlu λ/4', 'short-circuited λ/4'), 'k', 0.25),
       (T('açık uçlu λ/2', 'open-circuited λ/2'), 'a', 0.5)]
for ax, (ad, uc, L1) in zip(axs, kur):
    for n, c, ls in ((1, COB, '-'), (2, ACC, '--')):
        Ln = L1*n if L1 == 0.5 else L1*(2*n - 1)   # λ/4 için 3λ/4
        z = np.linspace(0, Ln, 400)
        d = Ln - z      # uca uzaklık
        v = np.abs(np.sin(2*np.pi*d)) if uc == 'k' else np.abs(np.cos(2*np.pi*d))
        ax.plot(z/Ln, v, color=c, lw=1.5, ls=ls, label=(f'$n$ = {n}' if L1 == 0.5 else ('λ/4' if n == 1 else '3λ/4')))
    ax.set_title(ad, fontsize=8); ax.set_xticks([0, 1]); ax.set_xticklabels([T('giriş', 'input'), T('uç', 'end')], fontsize=7.5)
    ax.set_ylim(0, 1.15); ax.legend(fontsize=7, loc='upper center', ncol=2, frameon=False)
    ax.axvline(1, color='#333333', lw=2.2)
axs[0].set_ylabel('$|V(z)|$ (norm.)', fontsize=8); axs[0].set_yticks([0, 1])
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-02-dagilim{SUF}.svg"))

# ---- 2) Açık uçlu λ/2 mikroşerit: tam Z_in ve paralel RLC modeli
c0 = 2.998e8; f0 = 5e9; ee = 1.80; Z0 = 50.0; alpha = 0.0725 + 0.0241
l = c0/(2*f0*np.sqrt(ee))
f = np.linspace(4.97e9, 5.03e9, 1201); w = 2*np.pi*f
beta = w*np.sqrt(ee)/c0; g = alpha + 1j*beta
zin = Z0/np.tanh(g*l)                       # açık uç: Z0 coth(γℓ)
w0 = 2*np.pi*f0; R = Z0/(alpha*l); C = np.pi/(2*w0*Z0); Lr = 1/(w0**2*C)
zr = 1/(1/R + 1/(1j*w*Lr) + 1j*w*C)
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.plot((f - f0)/1e6, abs(zin)/1e3, color=COB, lw=2.2, label=T('tam: $Z_0\\coth\\gamma\\ell$', 'exact: $Z_0\\coth\\gamma\\ell$'))
ax.plot((f - f0)/1e6, abs(zr)/1e3, color=ACC, lw=1.3, ls='--', label=T('paralel RLC modeli', 'parallel RLC model'))
ax.axhline(R/np.sqrt(2)/1e3, color=GR, lw=0.8, ls=':')
ax.set_xlabel(T('$f - 5$ GHz (MHz)', '$f - 5$ GHz (MHz)')); ax.set_ylabel(T('$|Z_{in}|$ (kΩ)', '$|Z_{in}|$ (kΩ)'))
ax.set_xlim(-30, 30); ax.xaxis.set_major_formatter(FMT); ax.yaxis.set_major_formatter(FMT); ax.grid(alpha=0.25); ax.legend(fontsize=8, loc='upper right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-02-model{SUF}.svg"))
m = abs(zin) >= R/np.sqrt(2)
print('R', R, 'BW MHz', (f[m][-1] - f[m][0])/1e6, 'Q', f0/(f[m][-1] - f[m][0]), 'peak', abs(zin).max())
