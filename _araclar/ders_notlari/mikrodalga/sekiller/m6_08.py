"""M6-08 şekilleri: ağ öncesi/sonrası düzen; dönüştürücü kaybının uyumsuzluk ve yutma payları."""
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

# ---- 1) Ağsız ve ağlı sistem
fig, ax = plt.subplots(figsize=(6.2, 2.6)); ax.set_xlim(-0.3, 10.6); ax.set_ylim(-2.9, 1.3); ax.axis('off'); ax.set_aspect('equal')
def sistem(y, ag, etiket, pl):
    ax.add_patch(plt.Circle((0.5, y), 0.35, fc='none', ec='#333333', lw=1.2)); ax.text(0.5, y, '~', ha='center', va='center', fontsize=11)
    ax.add_patch(plt.Rectangle((1.3, y + 0.45), 0.9, 0.32, fc='white', ec='#333333', lw=1.1)); ax.text(1.75, y + 0.95, '$Z_s$', ha='center', fontsize=8.5)
    ax.plot([0.5, 0.5, 1.3], [y + 0.35, y + 0.61, y + 0.61], color='#333333', lw=1.1)
    ax.plot([0.5, 0.5, 8.6], [y - 0.35, y - 0.61, y - 0.61], color='#333333', lw=1.1)
    if ag:
        ax.plot([2.2, 4.0], [y + 0.61, y + 0.61], color='#333333', lw=1.1)
        ax.add_patch(plt.Rectangle((4.0, y - 0.75), 1.8, 1.5, fc='#e8eeff', ec=COB, lw=1.3)); ax.text(4.9, y, T('ağ', 'network'), ha='center', va='center', fontsize=9)
        ax.plot([5.8, 8.6], [y + 0.61, y + 0.61], color='#333333', lw=1.1)
    else:
        ax.plot([2.2, 8.6], [y + 0.61, y + 0.61], color='#333333', lw=1.1)
    ax.plot([8.6, 8.6], [y + 0.61, y + 0.4], color='#333333', lw=1.1); ax.plot([8.6, 8.6], [y - 0.61, y - 0.4], color='#333333', lw=1.1)
    ax.add_patch(plt.Rectangle((8.45, y - 0.4), 0.3, 0.8, fc='white', ec='#333333', lw=1.1)); ax.text(8.95, y, '$Z_L$', va='center', fontsize=8.5)
    ax.text(9.8, y, pl, va='center', fontsize=9, color=ACC)
    ax.text(-0.2, y + 0.95, etiket, fontsize=8, color='#333333')
sistem(0, False, T('ağ yok', 'without network'), '$P_{L0}$')
sistem(-2.0, True, T('ağ var', 'with network'), '$P_{L}$')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-08-duzen{SUF}.svg"))

# ---- 2) Dönüştürücü kaybı = uyumsuzluk kaybı + yutma kaybı (50 Ω sistem)
ad = [T('3 dB T zayıflatıcı (M6-04)', '3 dB T attenuator (M6-04)'),
      T('seri −j50 Ω kapasitör', 'series −j50 Ω capacitor'),
      T('seri 100 Ω + şönt 100 Ω', 'series 100 Ω + shunt 100 Ω'),
      T('λ/4 hatlı bölücü (M6-05)', 'divider with λ/4 line (M6-05)')]
LM = np.array([0.000, 0.969, 1.005, 7.615]); Ls = np.array([3.003, 0.000, 7.782, 13.233])
y = np.arange(len(ad))[::-1]
fig, ax = plt.subplots(figsize=(6.2, 2.9))
ax.barh(y, LM, color=ACC, height=0.55, label=T('uyumsuzluk kaybı $L_M$ (geri yansıyan)', 'mismatch loss $L_M$ (reflected back)'))
ax.barh(y, Ls, left=LM, color=COB, height=0.55, label=T('yutma kaybı $L_\\sigma$ (ağda ısı)', 'dissipative loss $L_\\sigma$ (heat in network)'))
for yi, a, b in zip(y, LM, Ls):
    ax.text(a + b + 0.3, yi, dec(round(a + b, 2)) + ' dB', va='center', fontsize=8)
ax.set_yticks(y); ax.set_yticklabels(ad, fontsize=8)
ax.set_xlim(0, 24); ax.set_xlabel(T('dönüştürücü kaybı $L_T$ (dB)', 'transducer loss $L_T$ (dB)'))
ax.xaxis.set_major_formatter(FMT); ax.grid(alpha=0.25, axis='x'); ax.legend(fontsize=7.5, loc='upper right')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m6-08-kayip{SUF}.svg"))
