"""M7-04 şekilleri: yönlü kuplör kapıları ve güç akışı; yönlülüğün yansıma ölçümüne etkisi."""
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

# ---- 1) Yönlü kuplör: kapılar ve güç akışı
fig, ax = plt.subplots(figsize=(6.0, 2.7)); ax.set_xlim(-0.6, 10.6); ax.set_ylim(-2.2, 2.0); ax.axis('off'); ax.set_aspect('equal')
ax.plot([1, 9], [0.9, 0.9], color='#333333', lw=2.2); ax.plot([1, 9], [-0.9, -0.9], color='#333333', lw=2.2)
ax.add_patch(plt.Rectangle((3.2, -1.25), 3.6, 2.5, fc='none', ec=COB, lw=1.2, ls='--'))
for x, y, n, ad in ((0.6, 0.9, '1', T('giriş', 'input')), (9.4, 0.9, '2', T('geçiş', 'through')),
                    (9.4, -0.9, '3', T('kuplajlı', 'coupled')), (0.6, -0.9, '4', T('yalıtılmış', 'isolated'))):
    ax.text(x, y, n, ha='center', va='center', fontsize=10, fontweight='bold', color=COB)
    ax.text(x, y + (0.45 if y > 0 else -0.5), ad, ha='center', va='center', fontsize=8)
ax.annotate('', xy=(8.6, 1.35), xytext=(1.4, 1.35), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=1.4))
ax.text(5, 1.6, '$P_2 = \\alpha^2 P_1$', ha='center', fontsize=8.5, color=ACC)
ax.annotate('', xy=(8.6, -1.5), xytext=(5.2, 0.6), arrowprops=dict(arrowstyle='-|>', color=ACC, lw=1.2, connectionstyle='arc3,rad=-0.2'))
ax.text(7.6, -1.95, '$P_3 = \\beta^2 P_1$', ha='center', fontsize=8.5, color=ACC)
ax.text(2.0, -1.95, T('$P_4 \\approx 0$ (ideal)', '$P_4 \\approx 0$ (ideal)'), ha='center', fontsize=8.5, color=GR)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-04-kuplor{SUF}.svg"))

# ---- 2) Yönlülük ve yansıma ölçümü: ölçülen RL'nin sınırları
rl = np.linspace(5, 40, 400); g = 10**(-rl/20)
fig, ax = plt.subplots(figsize=(6.0, 3.1))
ax.plot(rl, rl, color='#333333', lw=1.0, ls=':', label=T('ideal (sonsuz yönlülük)', 'ideal (infinite directivity)'))
for D, c in ((20, GR), (30, ACC), (40, COB)):
    e = 10**(-D/20)
    hi = -20*np.log10(g + e); lo_g = np.abs(g - e); lo = -20*np.log10(np.maximum(lo_g, 1e-6))
    ax.fill_between(rl, hi, np.minimum(lo, 60), color=c, alpha=0.18)
    ax.plot(rl, hi, color=c, lw=1.3, label=T(f'D = {D} dB', f'D = {D} dB')); ax.plot(rl, np.minimum(lo, 60), color=c, lw=1.3)
ax.set_xlim(5, 40); ax.set_ylim(0, 60)
ax.set_xlabel(T('yükün gerçek geri dönüş kaybı (dB)', 'true return loss of load (dB)')); ax.set_ylabel(T('ölçülen geri dönüş kaybı (dB)', 'measured return loss (dB)'))
ax.grid(alpha=0.25); ax.legend(fontsize=7.5, loc='upper left')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m7-04-yonluluk{SUF}.svg"))
