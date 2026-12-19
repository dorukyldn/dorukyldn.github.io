"""M1-05 şekilleri: telin içinde ve dışında H(r); kapasitörde iki yüzey ve yer değiştirme akımı."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle, Ellipse, FancyArrowPatch
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) H(r): içeride doğrusal, dışarıda 1/r
a = 1.0; I = 1.0; r = np.linspace(0, 6, 400)
H = np.where(r < a, I*r/(2*np.pi*(a*1e-3)**2)*1e-3, I/(2*np.pi*np.maximum(r, 1e-9)*1e-3))
fig, ax = plt.subplots(figsize=(5.6, 2.8))
ax.plot(r, H, color=COB, lw=1.8)
ax.axvspan(0, a, color=GR, alpha=0.2); ax.text(0.5, 20, T('tel', 'wire'), ha='center', fontsize=9)
ax.text(1.15, 150, r'$H = \frac{I r}{2\pi a^2}$', fontsize=10, color=COB)
ax.text(3.0, 70, r'$H = \frac{I}{2\pi r}$', fontsize=10, color=COB)
ax.set_xlabel(T('r (mm)', 'r (mm)')); ax.set_ylabel(T('H (A/m), I = 1 A, a = 1 mm', 'H (A/m), I = 1 A, a = 1 mm'))
ax.grid(alpha=0.3); ax.set_xlim(0, 6); ax.set_ylim(0, 180)
save_mpl(fig, str(OUT / f"m1-05-tel{SUF}.svg"))

# 2) Kapasitör: iki yüzey
fig, ax = plt.subplots(figsize=(6.2, 2.8)); ax.set_xlim(-4, 4); ax.set_ylim(-1.8, 1.8); ax.set_aspect('equal'); ax.axis('off')
ax.plot([-4, -0.35], [0, 0], color=GR, lw=2.2); ax.plot([0.35, 4], [0, 0], color=GR, lw=2.2)
ax.add_patch(Rectangle((-0.42, -1.1), 0.14, 2.2, color=GR)); ax.add_patch(Rectangle((0.28, -1.1), 0.14, 2.2, color=GR))
for y in [-0.7, -0.25, 0.25, 0.7]:
    ax.annotate('', xy=(0.26, y), xytext=(-0.26, y), arrowprops=dict(arrowstyle='->', color=ACC, lw=1))
ax.annotate('', xy=(-2.4, 0), xytext=(-3.4, 0), arrowprops=dict(arrowstyle='->', color=COB, lw=1.6))
ax.text(-2.9, 0.18, 'i(t)', fontsize=9.5, color=COB, ha='center')
ax.add_patch(Ellipse((-1.6, 0), 0.35, 1.6, fill=False, ec=COB, lw=1.4, ls='--'))
ax.text(-1.6, -1.25, r'$S_1$: ' + T('telden', 'through wire'), ha='center', fontsize=8.5, color=COB)
ax.add_patch(Ellipse((0, 0), 0.35, 1.6, fill=False, ec=ACC, lw=1.4, ls='--'))
ax.text(0, 1.35, r'$S_2$: ' + T('boşluktan', 'through gap'), ha='center', fontsize=8.5, color=ACC)
ax.text(0, -1.5, r'$\partial D/\partial t$', ha='center', fontsize=9.5, color=ACC)
ax.text(1.0, 0.9, T('S₁ kesitinden: J (iletim)', 'through S₁: J (conduction)'), fontsize=8.5)
ax.text(1.0, 0.45, T('S₂ kesitinden: ∂D/∂t, aynı i(t)', 'through S₂: ∂D/∂t, same i(t)'), fontsize=8.5)
save_mpl(fig, str(OUT / f"m1-05-kapasitor{SUF}.svg"))
