"""M5-04 şekilleri: dikdörtgen dalga kılavuzu kip desenleri ve kesim frekansı çizelgeleri."""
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
from matplotlib.colors import LinearSegmentedColormap

def dec(s): return s.replace('.', ',') if LANG == 'tr' else s
CM = LinearSegmentedColormap.from_list('k', ['#fefefe', '#bcd0ff', COB])

# ---- 1) kip desenleri: |E_t| ve E_t okları, a = 2b
a, b = 2.0, 1.0
x = np.linspace(0, a, 161); y = np.linspace(0, b, 81); X, Y = np.meshgrid(x, y)
def et(kind, m, n):
    kx, ky = m*np.pi/a, n*np.pi/b
    if kind == 'TE':
        ex = ky*np.cos(kx*X)*np.sin(ky*Y); ey = -kx*np.sin(kx*X)*np.cos(ky*Y)
    else:
        ex = kx*np.cos(kx*X)*np.sin(ky*Y); ey = ky*np.sin(kx*X)*np.cos(ky*Y)
    return ex, ey
fig, axs = plt.subplots(2, 3, figsize=(6.8, 3.0))
for ax, (k, m, n) in zip(axs.flat, [('TE', 1, 0), ('TE', 2, 0), ('TE', 0, 1), ('TE', 1, 1), ('TE', 2, 1), ('TM', 1, 1)]):
    ex, ey = et(k, m, n); mag = np.hypot(ex, ey); mag /= mag.max()
    ax.imshow(mag, extent=(0, a, 0, b), origin='lower', cmap=CM, vmin=0, vmax=1, aspect='equal')
    s = (slice(4, None, 10), slice(5, None, 12))
    ax.quiver(X[s], Y[s], ex[s], ey[s], color='#111111', scale=None, width=0.006, headwidth=4, pivot='mid', alpha=0.7)
    ax.add_patch(plt.Rectangle((0, 0), a, b, fill=False, ec='#555555', lw=1.6))
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(-0.03, a + 0.03); ax.set_ylim(-0.03, b + 0.03)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title(f'{k}$_{{{m}{n}}}$', fontsize=8.5)
fig.tight_layout(h_pad=0.6, w_pad=0.6)
save_mpl(fig, str(OUT / f"m5-04-kipler{SUF}.svg"))

# ---- 2) kesim frekansı çizelgeleri
c = 299792458
guides = [('3 × 2 cm', 0.03, 0.02), ('4 × 2 cm', 0.04, 0.02), ('WR-90', 0.02286, 0.01016)]
FM = 16
fig, ax = plt.subplots(figsize=(6.8, 3.1))
for i, (nm, A, B) in enumerate(guides):
    G_ = {}
    for m in range(6):
        for n in range(6):
            if m == 0 and n == 0: continue
            f = round(c/2*np.sqrt((m/A)**2 + (n/B)**2)/1e9, 4)
            G_.setdefault(f, []).append(f'TE{m}{n}')
            if m and n: G_[f].append(f'TM{m}{n}')
    fs = sorted(G_); yb = (2 - i)*1.5; f1, f2 = fs[0], fs[1]
    ax.add_patch(plt.Rectangle((f1, yb - 0.28), f2 - f1, 0.56, color=COB, alpha=0.12))
    for f in fs:
        if f > FM: break
        lbs = G_[f]; tm = any(l.startswith('TM') for l in lbs)
        ax.plot([f, f], [yb - 0.25, yb + 0.25], color=COB if f == f1 else ('#8a3fd1' if tm else ACC), lw=1.6)
        te = [l for l in lbs if l.startswith('TE')]
        lab = '/'.join(te) + (' + TM' if tm else '')
        ax.text(f + 0.05, yb + 0.3, lab, fontsize=6, rotation=50, ha='left', va='bottom', color='#333333')
    ax.text(-0.3, yb, nm, ha='right', va='center', fontsize=8)
    ax.text((f1 + f2)/2, yb - 0.45, dec(f'{f1:.2f}–{f2:.2f} GHz'), ha='center', fontsize=6.6, color=COB)
ax.set_xlim(0, FM); ax.set_ylim(-0.7, 4.3); ax.set_yticks([])
for sp in ('left', 'top', 'right'): ax.spines[sp].set_visible(False)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: dec(f'{v:g}')))
ax.set_xlabel(T('kesim frekansı (GHz); mavi bant: tek kipli aralık; mor: aynı frekansta TE ve TM',
                'cutoff frequency (GHz); blue band: single-mode range; purple: TE and TM at the same frequency'), fontsize=7.5)
ax.tick_params(labelsize=7)
fig.tight_layout()
save_mpl(fig, str(OUT / f"m5-04-kesim{SUF}.svg"))
