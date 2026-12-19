"""M2-05 şekilleri: kısa/açık devre hat girişi, 72 Ω yükün empedans dönüşümü."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'


def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
Z0 = 50
l = np.linspace(0, 1, 4001)
bl = 2*np.pi*l

# 1) Kısa ve açık devre hat: X_in / Z0
xs = np.tan(bl); xo = -1/np.tan(bl + 1e-12)
for arr in (xs, xo):
    arr[np.abs(arr) > 6] = np.nan
fig, ax = plt.subplots(figsize=(6.4, 3.0))
for k in range(4):
    a, b = k*0.25, (k+1)*0.25
    if k % 2 == 0:
        ax.axvspan(a, b, color=COB, alpha=0.06, lw=0)
ax.plot(l, xs, color=COB, lw=1.8, label=T('kısa devre: $X_{in}/Z_0 = \\tan\\beta\\ell$', 'short: $X_{in}/Z_0 = \\tan\\beta\\ell$'))
ax.plot(l, xo, color=ACC, lw=1.6, ls='--', label=T('açık devre: $X_{in}/Z_0 = -\\cot\\beta\\ell$', 'open: $X_{in}/Z_0 = -\\cot\\beta\\ell$'))
ax.axhline(0, color='#444444', lw=0.6)
ax.text(0.11, 4.0, T('kısa devre\nendüktif', 'short\ninductive'), ha='center', fontsize=7.5, color=COB)
ax.text(0.385, 4.0, T('kısa devre\nkapasitif', 'short\ncapacitive'), ha='center', fontsize=7.5, color=COB)
ax.set_xlim(0, 1); ax.set_ylim(-6, 6)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1]); ax.set_xticklabels([dec(s) for s in ['0', '0.25', '0.5', '0.75', '1']])
ax.set_xlabel(T('hat uzunluğu  ℓ / λ', 'line length  ℓ / λ')); ax.set_ylabel(r'$X_{in}\,/\,Z_0$')
ax.legend(fontsize=7.5, frameon=False, loc='upper center', bbox_to_anchor=(0.5, 1.2), ncol=2)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-05-kisaacik{SUF}.svg"))

# 2) 72 Ω yük, 50 Ω hat: giriş empedansı
ZL = 72
t = np.tan(bl)
Zin = Z0*(ZL + 1j*Z0*t)/(Z0 + 1j*ZL*t)
fig, ax = plt.subplots(figsize=(6.4, 2.9))
ax.plot(l, Zin.real, color=COB, lw=1.8, label=r'$R_{in}$')
ax.plot(l, Zin.imag, color=ACC, lw=1.6, ls='--', label=r'$X_{in}$')
ax.axhline(72, color=GR, lw=0.6, ls=':'); ax.axhline(34.72, color=GR, lw=0.6, ls=':')
ax.axhline(0, color='#444444', lw=0.6)
ax.text(1.01, 72, dec('72 Ω = Z₀·VSWR'), fontsize=7.5, color=GR, va='center')
ax.text(1.01, 34.7, dec('34.7 Ω = Z₀/VSWR'), fontsize=7.5, color=GR, va='center')
ax.set_xlim(0, 1); ax.set_ylim(-25, 80)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1]); ax.set_xticklabels([dec(s) for s in ['0', '0.25', '0.5', '0.75', '1']])
ax.set_xlabel(T('yükten uzaklık  ℓ / λ   (72 Ω yük, 50 Ω hat)', 'distance from load  ℓ / λ   (72 Ω load, 50 Ω line)'))
ax.set_ylabel('Ω')
ax.legend(fontsize=8, frameon=False, loc='lower right', ncol=2)
ax.spines[['top', 'right']].set_visible(False)
save_mpl(fig, str(OUT / f"m2-05-donusum{SUF}.svg"))
