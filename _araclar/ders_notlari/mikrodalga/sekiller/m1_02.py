"""M1-02 şekilleri: alan "sis" + akı çizgileri, iki kapalı yüzey, koaksiyel hatta Gauss yasası."""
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

# 1) Sürekli alan (sis) ve üzerine çizilen akı çizgileri: +q ve -q
x = np.linspace(-3, 3, 300); X, Y = np.meshgrid(x, x)
def field(q, x0):
    dx, dy = X - x0, Y; r3 = (dx**2 + dy**2 + 0.02)**1.5
    return q*dx/r3, q*dy/r3
E1 = field(1, -1); E2 = field(-1, 1); Ex, Ey = E1[0] + E2[0], E1[1] + E2[1]
mag = np.log10(np.hypot(Ex, Ey))
fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
ax = axs[0]
ax.imshow(mag, extent=(-3, 3, -3, 3), origin='lower', cmap='Greys', alpha=0.55, vmin=-1.5, vmax=1.5)
ax.set_title(T('alan her yerde: |D| (sis)', 'field is everywhere: |D| (fog)'), fontsize=9)
ax = axs[1]
ax.streamplot(X, Y, Ex, Ey, color=COB, density=0.9, linewidth=0.9, arrowsize=0.8)
ax.set_title(T('çizgiler yalnızca yönü izler', 'lines only trace direction'), fontsize=9)
for ax in axs:
    ax.add_patch(Circle((-1, 0), 0.15, color=ACC)); ax.add_patch(Circle((1, 0), 0.15, color=GR))
    ax.text(-1, 0.32, '+q', ha='center', fontsize=9, color=ACC); ax.text(1, 0.32, '−q', ha='center', fontsize=9)
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
save_mpl(fig, str(OUT / f"m1-02-sis{SUF}.svg"))

# 2) İki yol: yüzeyden akı ve hacimden yük
fig, ax = plt.subplots(figsize=(6.0, 3.2)); ax.set_xlim(-4.2, 4.2); ax.set_ylim(-2.8, 2.3); ax.set_aspect('equal'); ax.axis('off')
rng = np.random.default_rng(3)
pts = rng.normal(0, 0.45, (90, 2)) * [1.3, 1]
pts = pts[(pts[:, 0]/1.6)**2 + (pts[:, 1]/1.2)**2 < 1][:60]
ax.scatter(pts[:, 0], pts[:, 1], s=8, color=ACC)
ax.add_patch(Ellipse((0, 0), 3.4, 2.6, fill=False, ec=COB, lw=1.5))
th = np.linspace(0, 2*np.pi, 400); rr = 1 + 0.18*np.sin(3*th) + 0.1*np.cos(5*th)
ax.plot(3.2*rr*np.cos(th), 1.9*rr*np.sin(th), color=GR, lw=1.3, ls='--')
for t in np.linspace(0, 2*np.pi, 12, endpoint=False):
    px, py = 1.7*np.cos(t), 1.3*np.sin(t); nx, ny = np.cos(t)/1.7, np.sin(t)/1.3; n = np.hypot(nx, ny)
    ax.annotate('', xy=(px + 0.5*nx/n, py + 0.5*ny/n), xytext=(px, py), arrowprops=dict(arrowstyle='->', color=COB, lw=1))
ax.text(-4.1, 2.0, T('1. yol: yüzeyden akı', 'way 1: flux through surface'), fontsize=9, color=COB)
ax.text(-4.1, 1.6, r'$\oint_S \mathbf{D}\cdot d\mathbf{s}$', fontsize=10, color=COB)
ax.text(1.8, 2.0, T('2. yol: hacimdeki yük', 'way 2: charge in volume'), fontsize=9, color=ACC)
ax.text(2.6, 1.6, r'$\iiint_V \rho_v\, dv$', fontsize=10, color=ACC)
ax.text(0, -2.7, T('herhangi bir kapalı yüzey olur (kesikli): sonuç aynı Q', 'any closed surface works (dashed): same Q'), ha='center', fontsize=8.5, color=GR)
save_mpl(fig, str(OUT / f"m1-02-iki-yol{SUF}.svg"))

# 3) Koaksiyel hat: kesit + E(r)
e0 = 8.8541878128e-12; er = 2.1; a = 0.46; b = a*np.exp(50*np.sqrt(er)/60)
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw=dict(width_ratios=[1, 1.4], wspace=0.45))
ax = axs[0]; ax.set_xlim(-1.9, 1.9); ax.set_ylim(-1.9, 1.9); ax.set_aspect('equal'); ax.axis('off')
ax.add_patch(Circle((0, 0), b, fc='none', ec=GR, lw=3)); ax.add_patch(Circle((0, 0), a, fc=GR, ec=GR))
ax.add_patch(Circle((0, 0), 1.0, fc='none', ec=COB, lw=1.3, ls='--'))
for t in np.linspace(0, 2*np.pi, 8, endpoint=False):
    ax.annotate('', xy=(1.35*np.cos(t), 1.35*np.sin(t)), xytext=(0.55*np.cos(t), 0.55*np.sin(t)), arrowprops=dict(arrowstyle='->', color=ACC, lw=1))
ax.text(0, -1.85, T('Gauss silindiri, yarıçap r', 'Gaussian cylinder, radius r'), ha='center', fontsize=8.5, color=COB)
ax = axs[1]
r = np.linspace(a, b, 200); V = 1.0; L = np.log(b/a)
ax.plot(r, V/(r*1e-3*L), color=ACC, lw=1.8)
ax.set_xlabel(T('r (mm)', 'r (mm)')); ax.set_ylabel(T('|E| (V/m), V = 1 V', '|E| (V/m), V = 1 V'))
ax.set_xlim(0, b*1.1); ax.axvline(a, color=GR, lw=0.8, ls=':'); ax.axvline(b, color=GR, lw=0.8, ls=':')
ax.text(a, 1950, 'a', ha='center', fontsize=9); ax.text(b, 1950, 'b', ha='center', fontsize=9)
ax.set_ylim(0, 2100); ax.grid(alpha=0.3)
save_mpl(fig, str(OUT / f"m1-02-koaks{SUF}.svg"))
