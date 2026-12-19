"""M1-03 şekli: halka akımın B alanı ve üç kapalı yüzey (kesit)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Circle, Ellipse
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/mikrodalga/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

x = np.linspace(-3, 3, 300); X, Y = np.meshgrid(x, x)
def wire(I, x0):
    dx, dy = X - x0, Y; r2 = dx**2 + dy**2 + 0.01
    return -I*dy/r2, I*dx/r2
a = wire(1, -0.8); b = wire(-1, 0.8); Bx, By = a[0] + b[0], a[1] + b[1]
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.streamplot(X, Y, Bx, By, color=COB, density=1.0, linewidth=0.8, arrowsize=0.7)
ax.add_patch(Circle((-0.8, 0), 0.12, color=ACC)); ax.add_patch(Circle((0.8, 0), 0.12, color=ACC))
ax.text(-0.8, -0.42, '⊙ I', ha='center', fontsize=8.5, color=ACC); ax.text(0.8, -0.42, '⊗ I', ha='center', fontsize=8.5, color=ACC)
for (cx, cy, w, h, lab, dx) in [(-0.8, 0, 0.9, 0.9, T('A: halkayı sarar', 'A: wraps a loop'), -1.9),
                                 (2.1, 1.9, 1.2, 1.0, T('B: dışarıda', 'B: outside'), 0),
                                 (0.0, 0.0, 1.0, 2.8, T('C: halkalar keser', 'C: loops cross it'), 0)]:
    ax.add_patch(Ellipse((cx, cy), w, h, fill=False, ec=ACC if lab.startswith('C') else GR, lw=1.6, ls='--'))
ax.text(-1.35, 0.55, 'A', fontsize=10, color=GR, weight='bold')
ax.text(2.75, 2.55, 'B', fontsize=10, color=GR, weight='bold')
ax.text(0.5, 1.4, 'C', fontsize=10, color=ACC, weight='bold')
for k, (t, c) in enumerate([(T('A: içindeki halkalar\n   tamamen içeride', 'A: loops inside stay\n   entirely inside'), GR), (T('B: hiçbir halka kesmez', 'B: no loop crosses it'), GR), (T('C: her halka bir yerden\n   girer, başka yerden çıkar', 'C: each loop enters at\n   one place, leaves at another'), ACC)]):
    ax.text(3.3, 2.2 - 1.3*k, t, fontsize=8.5, color=c, va='top')
ax.text(3.3, -2.0, r'$\oint_S \mathbf{B}\cdot d\mathbf{s} = 0$', fontsize=11)
ax.text(3.3, -2.6, T('üçünde de', 'for all three'), fontsize=8.5)
ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
save_mpl(fig, str(OUT / f"m1-03-halka{SUF}.svg"))
