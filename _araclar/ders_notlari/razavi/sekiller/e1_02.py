"""E1-02 şekilleri: bor katkılı kafes, n tipi Si'de n,p(T), sürüklenme, akım türetmesi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Polygon, FancyArrowPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""

# 1) Bor katkılı kafes: eksik bağ = boşluk
fig, ax = plt.subplots(figsize=(5.4, 4.2))
n = 4
for i in range(n):
    for j in range(n):
        for dx, dy in ((1, 0), (0, 1)):
            if i + dx < n and j + dy < n:
                ax.plot([i, i + dx], [j, j + dy], color='black', lw=1.2, alpha=.35)
                for f in (.38, .62):
                    if (i, j, dx, dy, f) == (1, 2, 1, 0, .62):
                        ax.add_patch(plt.Circle((i + f, j), .08, fill=False, ec=ACC, lw=1.8))
                    else:
                        ax.plot(i + dx * f, j + dy * f, 'o', ms=4.2, color=COB)
for i in range(n):
    for j in range(n):
        b = (i, j) == (1, 2)
        ax.add_patch(plt.Circle((i, j), .24, fc=ACC if b else '#fefefe', ec='black', lw=1.3))
        ax.text(i, j, 'B' if b else 'Si', ha='center', va='center', fontsize=10, weight='bold', color='#fefefe' if b else '#111111')
ax.annotate(T('boşluk: B yalnız 3\nelektron paylaşabilir', 'hole: B can share\nonly 3 electrons'), (1.62, 2), (3.75, 2.55), color=ACC, fontsize=10,
            arrowprops=dict(arrowstyle='->', color=ACC))
ax.set_xlim(-.6, n + 1.3); ax.set_ylim(-.6, n - .4); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-02-bor-katki{SUF}.svg"))

# 2) n tipi Si (N_D = 1e15): n ve p'nin sıcaklıkla değişimi
k = 8.617e-5
TT = np.linspace(250, 450, 300)
ni = 5.2e15 * TT**1.5 * np.exp(-1.12 / (2 * k * TT))
ND = 1e15
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.semilogy(TT, np.full_like(TT, ND), color=COB, lw=2.2, label=T('$n \\approx N_D$ (çoğunluk)', '$n \\approx N_D$ (majority)'))
ax.semilogy(TT, ni**2 / ND, color=ACC, lw=2.2, label=T('$p \\approx n_i^2/N_D$ (azınlık)', '$p \\approx n_i^2/N_D$ (minority)'))
ax.semilogy(TT, ni, color='black', lw=1.2, ls='--', label='$n_i$')
ax.set_xlabel(T('Sıcaklık T (K)', 'Temperature T (K)')); ax.set_ylabel(T('Yoğunluk (cm$^{-3}$)', 'Density (cm$^{-3}$)'))
ax.set_title(T('n tipi Si, $N_D = 10^{15}$ cm$^{-3}$', 'n-type Si, $N_D = 10^{15}$ cm$^{-3}$'), fontsize=11, color='black')
ax.legend(frameon=False, loc='lower right', fontsize=10); ax.grid(alpha=.25, which='both')
save_mpl(fig, str(OUT / f"e1-02-n-p-sicaklik{SUF}.svg"))

# 3) Sürüklenme: Si çubuğu + pil, elektrik alanı, elektronlar
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.add_patch(plt.Rectangle((0, 0), 6, 1.7, fc='#9db4f5', ec='black', lw=1.4, alpha=.35))
ax.text(3, 1.85, T('Si (katkılı ya da katkısız)', 'Si (doped or undoped)'), ha='center', fontsize=10, color='black')
for x in (1.0, 2.2, 3.4, 4.6):
    ax.add_patch(FancyArrowPatch((x + .9, .75), (x + .1, .75), arrowstyle='-|>', mutation_scale=12, color=ACC, lw=1.5))
    ax.plot(x + .95, .75, 'o', ms=7, color=ACC)
    ax.text(x + .95, .75, '−', ha='center', va='center', fontsize=8, color='#fefefe', weight='bold')
ax.add_patch(FancyArrowPatch((.5, 1.35), (5.5, 1.35), arrowstyle='-|>', mutation_scale=14, color=COB, lw=2))
ax.text(5.6, 1.35, '$E$', fontsize=13, va='center', color=COB)
ax.text(3, .2, T('elektronlar $v = \\mu_n E$ hızıyla alana ters yönde sürüklenir', 'electrons drift against the field at $v = \\mu_n E$'), ha='center', fontsize=9.5, color=ACC)
# pil
ax.plot([0, 0, 2.6], [.7, -.9, -.9], color='black', lw=1.4); ax.plot([3.4, 6, 6], [-.9, -.9, .7], color='black', lw=1.4)
ax.plot([2.6, 2.6], [-1.25, -.55], color='black', lw=2.2); ax.plot([3.4, 3.4], [-1.1, -.7], color='black', lw=3.5)
ax.plot([2.6, 3.4], [-.9, -.9], alpha=0)
ax.text(2.45, -.45, '+', fontsize=12, color='black'); ax.text(3.5, -.45, '−', fontsize=12, color='black')
ax.text(3.0, -1.55, '$V_B$', ha='center', fontsize=12, color='black')
ax.set_xlim(-.4, 6.6); ax.set_ylim(-1.8, 2.15); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-02-suruklenme{SUF}.svg"))

# 4) Akım türetmesi: 1 saniyede kesitten geçen yük hacmi
fig, ax = plt.subplots(figsize=(6.4, 3.2))
dx, dy = .9, .6  # perspektif kayması
def box(x0, x1, y0, h, fc, a):
    f = [(x0, y0), (x1, y0), (x1, y0 + h), (x0, y0 + h)]
    t = [(x0, y0 + h), (x1, y0 + h), (x1 + dx, y0 + h + dy), (x0 + dx, y0 + h + dy)]
    r = [(x1, y0), (x1 + dx, y0 + dy), (x1 + dx, y0 + h + dy), (x1, y0 + h)]
    for pts in (f, t, r):
        ax.add_patch(Polygon(pts, closed=True, fc=fc, ec='black', lw=1.2, alpha=a))
box(0, 6.5, 0, 1.4, '#9db4f5', .25)
box(3.0, 5.0, 0, 1.4, ACC, .35)
ax.add_patch(Polygon([(5.0, 0), (5.0 + dx, dy), (5.0 + dx, 1.4 + dy), (5.0, 1.4)], closed=True, fc=COB, ec=COB, lw=1.8, alpha=.5))
ax.annotate('', (3.0, -.35), (5.0, -.35), arrowprops=dict(arrowstyle='<->', color='black'))
ax.text(4.0, -.75, T('$v \\times 1$ s', '$v \\times 1$ s'), ha='center', fontsize=11, color='black')
ax.annotate(T('kesit $A = W h$', 'cross-section $A = W h$'), (5.45, .5), (5.6, -.75), fontsize=10, color=COB, arrowprops=dict(arrowstyle='->', color=COB))
ax.text(6.5 + dx + .1, .3, '$h$', fontsize=11, color='black'); ax.text(7.05, 1.55, '$W$', fontsize=11, color='black')
ax.text(1.4, .55, T('yoğunluk $n$\n(e$^-$/cm$^3$)', 'density $n$\n(e$^-$/cm$^3$)'), ha='center', fontsize=10, color='black')
ax.add_patch(FancyArrowPatch((2.0, 1.0), (2.9, 1.0), arrowstyle='-|>', mutation_scale=12, color=ACC, lw=1.5))
ax.text(4.0, 2.55, T('bu hacimdeki yük 1 s içinde kesiti geçer:  $I = v\\,W h\\,n\\,q$', 'charge in this volume crosses in 1 s:  $I = v\\,W h\\,n\\,q$'),
        ha='center', fontsize=10, color=ACC)
ax.set_xlim(-.3, 8.4); ax.set_ylim(-1.0, 2.9); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-02-akim-turetme{SUF}.svg"))
print("ok")
