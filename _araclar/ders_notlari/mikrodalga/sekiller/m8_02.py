"""M8-02 şekilleri: uydu bağlantı bütçesi basamak grafiği; serbest uzay yol kaybı ile kablo kaybının uzaklıkla değişimi."""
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

c = 2.998e8
# ---- 1) Bağlantı bütçesi (ders örneği 1)
lam = c / 12.45e9; L0 = 20 * np.log10(4 * np.pi * 39e6 / lam)
items = [(r'$P_t$', 10 * np.log10(120)), (r'$G_t$', 34.0), (T('yol kaybı $L_0$', 'path loss $L_0$'), -L0), (r'$G_r$', 33.5)]
fig, ax = plt.subplots(figsize=(6.4, 3.6))
lvl = 0.0
for i, (n, v) in enumerate(items):
    col = COB if v > 0 else ACC
    ax.bar(i, v, bottom=lvl, color=col, width=0.6)
    if v > 0: ax.text(i, lvl + v + 4, dec(round(v, 1)) + ' dB', ha='center', va='bottom', fontsize=9)
    else: ax.text(i + 0.34, lvl + v / 2, dec(round(v, 1)) + ' dB', ha='left', va='center', fontsize=9)
    if i: ax.plot([i - 1.3, i - 0.3], [lvl, lvl], color=GR, lw=0.8)
    lvl += v
ax.bar(len(items), lvl, color='#111111', width=0.6)
ax.text(len(items), lvl - 4, dec(round(lvl, 1)) + ' dBW', ha='center', va='top', fontsize=9)
ax.plot([len(items) - 1.3, len(items) - 0.3], [lvl, lvl], color=GR, lw=0.8)
ax.set_xticks(range(len(items) + 1)); ax.set_xticklabels([n for n, _ in items] + [r'$P_r$'])
ax.axhline(0, color=GR, lw=0.7); ax.set_ylabel('dBW'); ax.set_ylim(-170, 80); ax.grid(axis='y', alpha=0.3)
ax.yaxis.set_major_formatter(FMT)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m8-02-butce{SUF}.svg"))

# ---- 2) Yol kaybı ve kablo kaybı
R = np.logspace(0, 4, 400)
lam = c / 2.45e9
Lfs = 20 * np.log10(4 * np.pi * R / lam)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.semilogx(R, Lfs, color=COB, lw=1.8, label=T('serbest uzay, 2,45 GHz (izotropik antenler)', 'free space, 2.45 GHz (isotropic antennas)'))
for a, ls in ((0.2, '--'), (0.05, ':')):
    ax.semilogx(R, a * R, color=ACC, lw=1.6, ls=ls, label=T(f'kablo, {dec(a)} dB/m (VARSAYIM)', f'cable, {dec(a)} dB/m (ASSUMPTION)'))
ax.set_ylim(0, 200); ax.set_xlabel(T('uzaklık (m)', 'distance (m)')); ax.set_ylabel(T('kayıp (dB)', 'loss (dB)'))
ax.yaxis.set_major_formatter(FMT); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8, loc='upper left')
fig.tight_layout()
save_mpl(fig, str(OUT / f"m8-02-kayip{SUF}.svg"))
