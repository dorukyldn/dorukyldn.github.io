"""RF-07 şekilleri: direnç izi ve kareler, saçaklanma, metal yığını ve parazitikler, MOS kapasitesi C–V, parmak kondansatör."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/rfic/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
GR = '#888888'

# 1) Direnç: üstten görünüş, kareler; yılan biçimi; oranlı dirençler
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.0), gridspec_kw=dict(width_ratios=[1.25, 1]))
ax = axs[0]
ax.add_patch(Rectangle((0, 0), 5, 1, fc=COB, alpha=0.25, ec=COB, lw=1.5))
for i in range(1, 5): ax.plot([i, i], [0, 1], color=COB, lw=0.8, ls=':')
for i in range(5): ax.text(i + 0.5, 0.5, str(i + 1), ha='center', va='center', fontsize=10)
ax.add_patch(Rectangle((-0.5, 0), 0.5, 1, fc=GR, alpha=0.5)); ax.add_patch(Rectangle((5, 0), 0.5, 1, fc=GR, alpha=0.5))
ax.annotate('', (5, -0.35), (0, -0.35), arrowprops=dict(arrowstyle='<->')); ax.text(2.5, -0.65, '$l$', ha='center')
ax.annotate('', (-0.8, 1), (-0.8, 0), arrowprops=dict(arrowstyle='<->')); ax.text(-1.05, 0.5, '$w$', ha='center', va='center')
ax.text(2.5, 1.35, T(r'$R=\rho\,l/(w\,h)=R_□\cdot l/w$   (5 kare)', r'$R=\rho\,l/(w\,h)=R_□\cdot l/w$   (5 squares)'), ha='center', fontsize=10, color=ACC)
ax.set_xlim(-1.4, 6); ax.set_ylim(-0.9, 1.7); ax.set_aspect('equal'); ax.axis('off')
ax = axs[1]
def snake(x0, n, c):
    for i in range(n):
        ax.add_patch(Rectangle((x0 + i * 0.6, 0), 0.3, 3, fc=c, alpha=0.3, ec=c))
        if i < n - 1:
            y = 3 if i % 2 == 0 else -0.3
            ax.add_patch(Rectangle((x0 + i * 0.6, y), 0.9, 0.3, fc=GR, alpha=0.5))
snake(0, 4, COB); snake(3.0, 5, ACC)
ax.text(0.9, -0.9, '$R$', ha='center', color=COB, fontsize=11); ax.text(4.2, -0.9, r'$\frac{5}{4}R$', ha='center', color=ACC, fontsize=12)
ax.set_xlim(-0.4, 6.0); ax.set_ylim(-1.3, 3.6); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-07-direnc{SUF}.svg"))

# 2) Paralel levha ve saçaklanma (alan çizgileri)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
W, d, t = 6.0, 1.2, 0.25
ax.add_patch(Rectangle((-W / 2, d / 2), W, t, fc=ACC, alpha=0.8)); ax.add_patch(Rectangle((-W / 2, -d / 2 - t), W, t, fc=COB, alpha=0.8))
for x in np.linspace(-W / 2 + 0.4, W / 2 - 0.4, 11):
    ax.annotate('', (x, -d / 2), (x, d / 2), arrowprops=dict(arrowstyle='->', color=GR, lw=0.9))
for s in (-1, 1):
    for k, r in enumerate([0.25, 0.55, 0.9]):
        th = np.linspace(-np.pi / 2, np.pi / 2, 50)
        cx = s * W / 2; xs = cx + s * (r + 0.05) * np.cos(th) * 1.1; ys = (d / 2 + r * 0.6) * np.sin(-th)
        ax.plot(xs, ys, color=ACC, lw=1)
ax.text(0, d / 2 + t + 0.2, '+q', ha='center'); ax.text(0, -d / 2 - t - 0.45, '−q', ha='center')
ax.text(W / 2 + 1.3, 0, T('saçak\nalanı', 'fringing\nfield'), color=ACC, fontsize=10, va='center')
ax.annotate('', (-W / 2 - 0.3, d / 2), (-W / 2 - 0.3, -d / 2), arrowprops=dict(arrowstyle='<->')); ax.text(-W / 2 - 0.55, 0, '$d$', va='center', ha='right')
ax.set_xlim(-W / 2 - 1.6, W / 2 + 2.4); ax.set_ylim(-1.6, 1.6); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-07-sacak{SUF}.svg"))

# 3) Metal yığını: M1-M2 ve M7-M8 kondansatörü, toprak düzlemine olan parazitikler
fig, ax = plt.subplots(figsize=(6.8, 3.8))
ax.add_patch(Rectangle((-0.5, -0.6), 9.5, 0.6, fc=GR, alpha=0.4)); ax.text(4.25, -0.35, T('alttaş (toprak)', 'substrate (ground)'), ha='center', fontsize=9)
for k in range(1, 9): ax.text(-0.9, k * 0.5, f'M{k}', fontsize=8, va='center', color=GR); ax.plot([-0.5, 9], [k * 0.5, k * 0.5], color=GR, lw=0.3, ls=':')
def plate(x, k, c): ax.add_patch(Rectangle((x, k * 0.5 - 0.08), 2.4, 0.16, fc=c))
plate(0.6, 1, COB); plate(0.6, 2, ACC); plate(5.6, 7, COB); plate(5.6, 8, ACC)
for x0, kb in ((0.6, 1), (5.6, 7)):
    ax.annotate('', (x0 + 1.2, 0), (x0 + 1.2, kb * 0.5 - 0.08), arrowprops=dict(arrowstyle='<->', color=COB, lw=1))
ax.text(1.8, 1.45, T('M1–M2: alt levha toprağa yakın', 'M1–M2: bottom plate close to ground'), ha='center', fontsize=9)
ax.text(6.8, 4.45, T('M7–M8: parazitik ~7 kat küçük', 'M7–M8: parasitic ~7× smaller'), ha='center', fontsize=9)
ax.set_xlim(-1.2, 9.2); ax.set_ylim(-0.7, 4.8); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-07-yigin{SUF}.svg"))

# 4) Eşdeğer devre: yüzen kondansatör + iki parazitik
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=1.6)
d.add(elm.Dot(open=True).at((0, 0))); d.add(elm.Label().at((0, 0.5)).label('A'))
d.add(elm.Line().right(1)); d.add(elm.Dot()); d.add(elm.Capacitor().down(2).label('$C_{pA}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Capacitor().right(3).at((1, 0)).label('$C$')); d.add(elm.Dot())
d.add(elm.Capacitor().down(2).label('$C_{pB}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().right(1).at((4, 0))); d.add(elm.Dot(open=True)); d.add(elm.Label().at((5, 0.5)).label('B'))
save_sd(d, str(OUT / f"rf-07-esdeger{SUF}.svg"))

# 5) MOS kondansatörü C–V (nitel)
V = np.linspace(-2, 2, 400); Vt = 0.45
C = 1 - 0.7 * np.exp(-((V - 0.0) / 0.35) ** 2) * (V < Vt) - 0.7 * np.exp(-((V - 0.0) / 0.35) ** 2) * (V >= Vt) * np.exp(-((V - Vt) / 0.12) ** 2 * 0)
C = 1 - 0.7 / (1 + np.exp(-(V + 0.3) / 0.12)) + 0.7 / (1 + np.exp(-(V - Vt) / 0.1))
fig, ax = plt.subplots(figsize=(6.2, 3.0))
ax.plot(V, C, color=COB, lw=2)
ax.axvline(Vt, color=ACC, lw=1, ls='--'); ax.text(Vt + 0.05, 0.45, '$V_T$', color=ACC)
ax.text(-1.5, 1.05, T('birikim', 'accumulation'), fontsize=9); ax.text(-0.35, 0.22, T('tükenim', 'depletion'), fontsize=9); ax.text(1.0, 1.05, T('evirtim', 'inversion'), fontsize=9)
ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel(r'$C/C_{ox}$'); ax.set_ylim(0, 1.2); ax.grid(alpha=0.3)
ax.set_title(T('nitel çizim (VARSAYIM)', 'qualitative sketch (ASSUMPTION)'), fontsize=9)
save_mpl(fig, str(OUT / f"rf-07-mos{SUF}.svg"))

# 6) Parmak (interdigitated) kondansatör: üstten ve kesit
fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.2), gridspec_kw=dict(width_ratios=[1, 1.1]))
ax = axs[0]
ax.add_patch(Rectangle((0, 0), 0.5, 4.4, fc=COB)); ax.add_patch(Rectangle((4.3, 0), 0.5, 4.4, fc=ACC))
for i in range(4):
    y = 0.2 + i * 1.1
    ax.add_patch(Rectangle((0.5, y), 3.3, 0.3, fc=COB)); ax.add_patch(Rectangle((1.0, y + 0.55), 3.3, 0.3, fc=ACC))
ax.text(0.25, -0.4, '1', ha='center'); ax.text(4.55, -0.4, '2', ha='center')
ax.set_title(T('üstten: tek katman', 'top view: one layer'), fontsize=10)
ax.set_xlim(-0.3, 5.1); ax.set_ylim(-0.7, 4.7); ax.set_aspect('equal'); ax.axis('off')
ax = axs[1]
for row, yk in enumerate((1.2, 0)):
    for i in range(6):
        c = COB if (i + row) % 2 == 0 else ACC
        ax.add_patch(Rectangle((i * 0.9, yk), 0.5, 0.5, fc=c))
ax.text(5.6, 1.45, '$M_{x+1}$', fontsize=10, va='center'); ax.text(5.6, 0.25, '$M_x$', fontsize=10, va='center')
ax.set_title(T('kesit: yan + dikey kapasite', 'cross-section: lateral + vertical'), fontsize=10)
ax.set_xlim(-0.3, 6.6); ax.set_ylim(-0.6, 2.2); ax.set_aspect('equal'); ax.axis('off')
save_mpl(fig, str(OUT / f"rf-07-parmak{SUF}.svg"))
