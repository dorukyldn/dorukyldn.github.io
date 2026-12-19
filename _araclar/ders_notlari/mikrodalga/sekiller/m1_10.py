"""M1-10 şekilleri: faz farkına göre polarizasyon sürekliliği (arkadan bakış); Poincaré küresi."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# Arkadan bakış: z ekrandan içeri, x sağa, y aşağı (sağ el). Çizimde dikey ekseni -y olarak gösteriyoruz.
wt = np.linspace(0, 2*np.pi, 300)
cases = [(1, 0), (1, 45), (1, 90), (1, 135), (1, 180), (0.5, 90)]
fig, axs = plt.subplots(1, 6, figsize=(7.0, 1.9))
for ax, (b, d) in zip(axs, cases):
    P = np.array([1, b*np.exp(1j*np.radians(d))])
    ex = np.real(P[0]*np.exp(1j*wt)); ey = np.real(P[1]*np.exp(1j*wt))
    X, Y = ex, -ey  # ekranda yukarı = -y
    ax.plot(X, Y, color=COB, lw=1.5)
    i0, i1 = 0, 12
    ax.annotate('', xy=(X[i1], Y[i1]), xytext=(X[i0], Y[i0]), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.4))
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_aspect('equal'); ax.axis('off')
    ax.axhline(0, color=GR, lw=0.4); ax.axvline(0, color=GR, lw=0.4)
    lab = f'Δ = {d}°' + ('' if b == 1 else '\n|b| = 0,5' if LANG == 'tr' else '\n|b| = 0.5')
    ax.set_title(lab, fontsize=8)
save_mpl(fig, str(OUT / f"m1-10-sureklilik{SUF}.svg"))

# Poincaré küresi
fig = plt.figure(figsize=(4.4, 3.6)); ax = fig.add_subplot(projection='3d')
u = np.linspace(0, 2*np.pi, 60); v = np.linspace(0, np.pi, 30)
ax.plot_wireframe(np.outer(np.cos(u), np.sin(v)), np.outer(np.sin(u), np.sin(v)), np.outer(np.ones_like(u), np.cos(v)), color=GR, lw=0.3, alpha=0.5)
ax.plot(np.cos(u), np.sin(u), 0*u, color=COB, lw=1.8)
ax.scatter([0], [0], [1], color=ACC, s=30); ax.scatter([0], [0], [-1], color=ACC, s=30)
ax.text(0, 0, 1.18, T('kutup: dairesel (bir el)', 'pole: circular (one hand)'), ha='center', fontsize=8, color=ACC)
ax.text(0, 0, -1.35, T('karşı kutup: diğer el', 'opposite pole: other hand'), ha='center', fontsize=8, color=ACC)
ax.text(1.05, 1.15, -0.15, T('ekvator: doğrusal\n(tam tur = 180° eğim)', 'equator: linear\n(full turn = 180° tilt)'), fontsize=8, color=COB)
ax.text(-0.2, -2.5, -0.75, T('ara noktalar:\neliptik', 'elsewhere:\nelliptical'), fontsize=8, color=GR)
ax.set_box_aspect((1, 1, 1)); ax.axis('off'); ax.view_init(elev=18, azim=30)
save_mpl(fig, str(OUT / f"m1-10-poincare{SUF}.svg"))
