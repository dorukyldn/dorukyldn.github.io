"""RF-08 şekilleri: solenoid ve Ampère döngüsü, kare spiral bobin, alttaşta girdap akımları, bobin modeli."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle, Ellipse, Circle
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Solenoid kesiti ve Ampère döngüsü
fig, ax = plt.subplots(figsize=(6.6, 2.9))
ax.add_patch(Rectangle((0, -0.8), 8, 1.6, fc=GR, alpha=0.18))
for x in np.arange(0.3, 8, 0.5):
    ax.add_patch(Circle((x, 0.95), 0.13, fc='none', ec=COB)); ax.plot([x - 0.07, x + 0.07], [0.88, 1.02], color=COB, lw=1); ax.plot([x - 0.07, x + 0.07], [1.02, 0.88], color=COB, lw=1)
    ax.add_patch(Circle((x, -0.95), 0.13, fc='none', ec=COB)); ax.add_patch(Circle((x, -0.95), 0.03, fc=COB))
ax.annotate('', (7.6, 0), (0.4, 0), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.5)); ax.text(4, 0.15, '$B=\\mu_0 N i$', color=ACC, ha='center')
ax.add_patch(Rectangle((2.5, 0.45), 3, 1.25, fc='none', ec=ACC, ls='--', lw=1.2))
ax.text(5.6, 1.55, T('Ampère döngüsü (uzunluk $l$)', 'Amperian loop (length $l$)'), color=ACC, fontsize=9)
ax.text(8.2, 0, T('çekirdek\nyarıçap $r$', 'core\nradius $r$'), fontsize=9, va='center')
ax.set_xlim(-0.2, 10); ax.set_ylim(-1.3, 2.0); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-08-solenoid{SUF}.svg"))

# 2) Kare spiral bobin (n = 3)
fig, ax = plt.subplots(figsize=(4.6, 4.6))
n, dout, w, s = 3, 200, 10, 6
pts = []; x0, y0 = -dout / 2 + w / 2, -dout / 2 + w / 2
L = dout - w
x, y = x0 - 30, y0
pts.append((x, y)); x = x0; pts.append((x, y))
dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
seg = L; k = 0
for i in range(4 * n):
    dx, dy = dirs[i % 4]
    x += dx * seg; y += dy * seg; pts.append((x, y))
    if i % 4 == 3 or i % 4 == 1: pass
    if i >= 1 and i % 2 == 1: seg -= (w + s)
pts = np.array(pts)
ax.plot(pts[:, 0], pts[:, 1], color=COB, lw=7, solid_capstyle='butt', solid_joinstyle='miter')
xe, ye = pts[-1]
ax.plot([xe, xe], [ye, ye], color=COB)
ax.plot([xe, -dout / 2 - 30], [ye, ye], color=ACC, lw=5, alpha=0.8, zorder=0)
ax.text(-dout / 2 - 40, ye - 14, T('alt metal (köprü)', 'underpass'), fontsize=8, color=ACC)
ax.annotate('', (dout / 2, -dout / 2 - 18), (-dout / 2, -dout / 2 - 18), arrowprops=dict(arrowstyle='<->')); ax.text(0, -dout / 2 - 34, '$d_{out}$', ha='center')
ax.set_xlim(-dout / 2 - 50, dout / 2 + 20); ax.set_ylim(-dout / 2 - 45, dout / 2 + 15); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-08-spiral{SUF}.svg"))

# 3) Alttaşa inen akı ve girdap akımı
fig, ax = plt.subplots(figsize=(6.6, 3.4))
ax.add_patch(Rectangle((-4, -2.4), 8, 0.9, fc=GR, alpha=0.35)); ax.text(3.9, -2.32, T('iletken alttaş', 'conductive substrate'), ha='right', va='bottom', fontsize=8)
ax.add_patch(Rectangle((-1.5, 0.0), 3, 0.18, fc=COB)); ax.text(-1.6, 0.3, T('spiral bobin', 'spiral inductor'), ha='right', fontsize=9, color=COB)
for a, b in ((1.4, 1.2), (2.0, 1.6), (2.6, 2.0)):
    th = np.linspace(-np.pi / 2, np.pi / 2, 100)
    for sgn in (-1, 1):
        ax.plot(sgn * (0.2 + a * np.cos(th)) * 0.9, b * np.sin(th) + 0.1 - 0.0, color=ACC, lw=1)
ax.annotate('', (0, -1.6), (0, 1.5), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.5)); ax.text(0.1, 1.55, '$\\Phi$', color=ACC)
ax.add_patch(Ellipse((0, -1.95), 3.2, 0.5, fc='none', ec=COB, lw=1.5, ls='--'))
ax.annotate('', (1.55, -1.85), (1.6, -2.05), arrowprops=dict(arrowstyle='->', color=COB))
ax.text(-1.75, -2.05, T('girdap akımı', 'eddy current'), fontsize=9, color=COB, ha='right', va='center')
ax.set_xlim(-4, 4); ax.set_ylim(-2.5, 2.2); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-08-girdap{SUF}.svg"))

# 4) Bobin modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Dot(open=True).at((0, 0))); d.add(elm.Label().at((0, 0.5)).label('1'))
d.add(elm.Line().right(1)); d.add(elm.Dot())
d.add(elm.Capacitor().down(2).label('$C_{s1}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Inductor2().right(2.4).at((1, 0)).label('$L$')); d.add(elm.Resistor().right(2.2).label('$R_s$'))
d.add(elm.Dot()); d.add(elm.Capacitor().down(2).label('$C_{s2}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().right(1).at((5.6, 0))); d.add(elm.Dot(open=True)); d.add(elm.Label().at((6.6, 0.5)).label('2'))
d.add(elm.Line().up(1.4).at((1, 0))); d.add(elm.Capacitor().right(4.6).label('$C_p$')); d.add(elm.Line().down(1.4))
d.add(elm.Line().up(2.8).at((1, 0)).linestyle(':')); d.add(elm.Resistor().right(4.6).label(T('$R_p$ (çekirdek kaybı)', '$R_p$ (core loss)'))); d.add(elm.Line().down(2.8).linestyle(':'))
save_sd(d, str(OUT / f"rf-08-model{SUF}.svg"))
