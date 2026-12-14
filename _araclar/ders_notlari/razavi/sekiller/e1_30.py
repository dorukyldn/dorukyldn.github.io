"""E1-30 şekilleri: V_D = 0 ve V_D > 0 için kanal, kanal boyunca gerilim ve yük, boyutlar ve L_drawn/L_eff, yükün hızı ve akım, I_D–V_DS paraboller, I_D–V_GS."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sekil_ortak import *
import numpy as np
import schemdraw, schemdraw.elements as elm
schemdraw.use('matplotlib')
OUT = pathlib.Path(__file__).resolve().parents[4] / "ders-notlari/razavi/img"
LANG = sys.argv[1] if len(sys.argv) > 1 else "tr"
def T(tr, en): return en if LANG == "en" else tr
SUF = "-en" if LANG == "en" else ""
DEC = (lambda s: s.replace('.', ',')) if LANG == 'tr' else (lambda s: s)
GRN = '#1f9e5a'; GRY = '#9a9a9a'
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
L = lambda d, xy, t, **k: d.add(elm.Label().at(xy).label(t, **k))
from matplotlib.patches import Rectangle, Polygon
def box(ax, x0, y0, x1, y1, fc, a=1, ec='black', lw=1.2):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, alpha=a, ec='none'))
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec=ec, lw=lw))
def wire(ax, pts, c='black', lw=1.4):
    xs, ys = zip(*pts); ax.plot(xs, ys, color=c, lw=lw)
def base(ax, lbl=True):
    box(ax, 0, 0, 10, 3, GRY, .08)
    box(ax, 1.2, 2.3, 3.2, 3, COB, .3); box(ax, 6.8, 2.3, 8.8, 3, COB, .3)
    box(ax, 3.0, 3, 7.0, 3.18, GRY, .45); box(ax, 3.0, 3.18, 7.0, 3.9, ACC, .3)
    ax.text(2.2, 2.62, 'n$^+$', ha='center', va='center', fontsize=10); ax.text(7.8, 2.62, 'n$^+$', ha='center', va='center', fontsize=10)
    for x, t in ((2.2, 'S'), (5.0, 'G'), (7.8, 'D')):
        y0 = 3.9 if t == 'G' else 3.0
        wire(ax, [(x, y0), (x, 4.5)]); ax.plot(x, 4.5, 'o', ms=5, mfc='white', mec='black'); ax.text(x, 4.75, t, ha='center', fontsize=11)
    ax.set_xlim(-.2, 10.2); ax.set_ylim(-.1, 5.4); ax.set_aspect('equal'); ax.axis('off')

# 1) Kanal: V_D = 0 ve V_D > 0
fig, axs = plt.subplots(1, 2, figsize=(8.4, 2.9))
for k, ax in enumerate(axs):
    base(ax)
    if k == 0:
        ax.add_patch(Rectangle((3.2, 2.72), 3.6, .25, fc=COB, alpha=.85, ec='none'))
        ax.text(2.2, 5.15, '0', ha='center', fontsize=9, color=GRY); ax.text(7.8, 5.15, '0', ha='center', fontsize=9, color=GRY); ax.text(5.0, 5.15, DEC('$V_G$ = 1 V'), ha='center', fontsize=9, color=GRY)
        ax.set_title(T('(a) $V_D = 0$: düzgün kanal, akım yok', '(a) $V_D = 0$: uniform channel, no current'), fontsize=9.5)
    else:
        ax.add_patch(Polygon([(3.2, 2.97), (6.8, 2.97), (6.8, 2.85), (3.2, 2.72)], fc=COB, alpha=.85, ec='none'))
        ax.text(2.2, 5.15, '0', ha='center', fontsize=9, color=GRY); ax.text(7.8, 5.15, DEC('0.6 V'), ha='center', fontsize=9, color=GRY); ax.text(5.0, 5.15, DEC('$V_G$ = 1 V'), ha='center', fontsize=9, color=GRY)
        ax.annotate('', xy=(3.4, 1.9), xytext=(6.6, 1.9), arrowprops=dict(arrowstyle='->', color=ACC, lw=1.5)); ax.text(5.0, 1.45, '$I_D$', ha='center', fontsize=10, color=ACC)
        ax.set_title(T('(b) $V_D > 0$: kanal savağa doğru incelir', '(b) $V_D > 0$: channel thins toward the drain'), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-30-kanal{SUF}.svg"))

# 2) Kanal boyunca gerilim ve yük (kendi çözümümüz)
Vov = .6; xx = np.linspace(0, 1, 300)
fig, axs = plt.subplots(1, 2, figsize=(7.8, 2.8))
for vds, c in ((.2, COB), (.4, GRN), (.6, ACC)):
    a = 2 * Vov * vds - vds ** 2; q = np.sqrt(np.maximum(Vov ** 2 - xx * a, 0)); V = Vov - q
    axs[0].plot(xx, V, color=c, lw=2, label=DEC(f'$V_{{DS}}$ = {vds} V')); axs[1].plot(xx, q / Vov, color=c, lw=2)
axs[0].set_xlabel('$x/L$'); axs[0].set_ylabel('$V(x)$ (V)'); axs[0].legend(fontsize=8.5, frameon=False); axs[0].set_title(T('kanal gerilimi', 'channel voltage'), fontsize=10)
axs[1].set_xlabel('$x/L$'); axs[1].set_ylabel(T('$Q_d(x)/Q_d(0)$', '$Q_d(x)/Q_d(0)$')); axs[1].set_title(T('kanal yük yoğunluğu', 'channel charge density'), fontsize=10)
axs[1].text(.96, .08, T('$V_{DS} = V_{GS} - V_{TH}$: savak ucunda sıfır', '$V_{DS} = V_{GS} - V_{TH}$: zero at drain end'), ha='right', fontsize=8.5, color=ACC)
for ax in axs: ax.grid(alpha=.25); clean(ax)
axs[1].set_ylim(0, 1.05); fig.suptitle(DEC('$V_{GS} - V_{TH}$ = 0.6 V'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-30-kanal-v{SUF}.svg"))

# 3) Boyutlar ve L_drawn / L_eff
fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.0))
ax = axs[0]
# basit 3B görünüm
def para(ax, x, y, w, h, dx, dy, fc, a):
    ax.add_patch(Polygon([(x, y), (x + w, y), (x + w + dx, y + dy), (x + dx, y + dy)], fc=fc, alpha=a, ec='black', lw=1))
    ax.add_patch(Polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], fc=fc, alpha=a * .8, ec='black', lw=1))
    ax.add_patch(Polygon([(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + dy - h), (x + w, y - h)], fc=fc, alpha=a * .6, ec='black', lw=1))
para(ax, 0, 1.0, 7, 1.0, 2.0, 1.4, GRY, .12)
para(ax, .6, 1.0, 1.8, .3, 2.0, 1.4, COB, .35); para(ax, 4.6, 1.0, 1.8, .3, 2.0, 1.4, COB, .35)
para(ax, 2.4, 1.12, 2.2, .12, 2.0, 1.4, GRY, .5); para(ax, 2.4, 1.6, 2.2, .48, 2.0, 1.4, ACC, .35)
ax.annotate('', xy=(2.4, 2.2), xytext=(4.6, 2.2), arrowprops=dict(arrowstyle='<->', lw=1.1)) if False else None
ax.annotate('', xy=(2.4, .45), xytext=(4.6, .45), arrowprops=dict(arrowstyle='<->', lw=1.1, color=ACC)); ax.text(3.5, .1, '$L$', ha='center', fontsize=12, color=ACC)
ax.annotate('', xy=(5.1, 1.62), xytext=(7.1, 3.02), arrowprops=dict(arrowstyle='<->', lw=1.1, color=ACC)); ax.text(6.5, 2.0, '$W$', fontsize=12, color=ACC)
ax.text(1.5, .7, 'n$^+$', ha='center', fontsize=9); ax.text(5.5, .7, 'n$^+$', ha='center', fontsize=9); ax.text(3.5, 1.35, T('kapı', 'gate'), ha='center', fontsize=9)
ax.set_xlim(-.3, 9.3); ax.set_ylim(-.3, 3.3); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(T('(a) $W$ ve $L$ tasarımcının elinde, $t_{ox}$ değil', '(a) $W$ and $L$ are the designer\'s; $t_{ox}$ is not'), fontsize=9.5)
ax = axs[1]
box(ax, 0, 0, 10, 3, GRY, .08)
ax.add_patch(Polygon([(1.2, 3), (3.6, 3), (3.6, 2.6), (3.2, 2.3), (1.2, 2.3)], fc=COB, alpha=.3, ec='black', lw=1.2))
ax.add_patch(Polygon([(6.4, 3), (8.8, 3), (8.8, 2.3), (6.8, 2.3), (6.4, 2.6)], fc=COB, alpha=.3, ec='black', lw=1.2))
box(ax, 3.2, 3, 6.8, 3.18, GRY, .45); box(ax, 3.2, 3.18, 6.8, 3.9, ACC, .3)
ax.annotate('', xy=(3.2, 4.3), xytext=(6.8, 4.3), arrowprops=dict(arrowstyle='<->', lw=1.1)); ax.text(5, 4.5, '$L_{drawn}$', ha='center', fontsize=10)
ax.annotate('', xy=(3.6, 1.9), xytext=(6.4, 1.9), arrowprops=dict(arrowstyle='<->', lw=1.1, color=ACC)); ax.text(5, 1.4, '$L_{eff}$', ha='center', fontsize=10, color=ACC)
ax.text(2.2, 2.62, 'n$^+$', ha='center', va='center', fontsize=10); ax.text(7.8, 2.62, 'n$^+$', ha='center', va='center', fontsize=10)
ax.annotate(T('yanal difüzyon', 'lateral diffusion'), xy=(3.45, 2.75), xytext=(.2, 4.4), fontsize=8.5, color=GRY, arrowprops=dict(arrowstyle='-', color=GRY, lw=.8))
ax.set_xlim(-.2, 10.2); ax.set_ylim(-.1, 5.0); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(T('(b) çizilen ve etkin kanal uzunluğu', '(b) drawn and effective channel length'), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-30-boyut{SUF}.svg"))

# 4) Yükün hızı → akım
fig, ax = plt.subplots(figsize=(6.4, 2.0))
box(ax, 0, 0, 10, 1, COB, .12)
ax.add_patch(Rectangle((5.0, 0), 2.2, 1, fc=COB, alpha=.45, ec='black', lw=1.2))
for x in np.linspace(.3, 9.7, 20):
    if not 4.9 < x < 7.3: ax.plot(x, .5, 'o', ms=4, color=COB)
ax.annotate('', xy=(7.2, -.35), xytext=(5.0, -.35), arrowprops=dict(arrowstyle='<->', lw=1.1)); ax.text(6.1, -.8, T('$v$ (1 saniyede alınan yol)', '$v$ (distance in 1 s)'), ha='center', fontsize=9.5)
ax.plot([7.2, 7.2], [-.1, 1.3], color=ACC, lw=2); ax.text(7.35, 1.15, T('bu kesitten 1 s\'de geçen yük = $|I_D|$', 'charge crossing here in 1 s = $|I_D|$'), fontsize=9.5, color=ACC)
ax.annotate('', xy=(9.5, 1.5), xytext=(.5, 1.5), arrowprops=dict(arrowstyle='->', lw=1.2, color=COB)); ax.text(.5, 1.7, T('elektronlar (S → D)', 'electrons (S → D)'), fontsize=9.5, color=COB)
ax.text(6.1, .5, '$Q_d \\cdot v$', ha='center', va='center', fontsize=10)
ax.set_xlim(-.2, 10.3); ax.set_ylim(-1.1, 2.1); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-30-hiz{SUF}.svg"))

# 5) I_D–V_DS paraboller
k = 200e-6 * 10; vth = .4
v = np.linspace(0, 1.0, 400)
fig, axs = plt.subplots(1, 2, figsize=(7.8, 2.9))
ax = axs[0]
for vgs, c in ((.8, COB), (1.0, GRN), (1.2, ACC)):
    vo = vgs - vth; I = k * (vo * v - v ** 2 / 2)
    m = v <= vo; ax.plot(v[m], I[m] * 1e6, color=c, lw=2, label=DEC(f'$V_{{GS}}$ = {vgs} V')); ax.plot(v[~m], I[~m] * 1e6, color=c, lw=1, ls=':')
    ax.plot(vo, k * vo ** 2 / 2 * 1e6, 'o', color=c, ms=5)
vo = np.linspace(0, .85, 100); ax.plot(vo, k * vo ** 2 / 2 * 1e6, color=GRY, ls='--', lw=1)
ax.text(.86, k * .85 ** 2 / 2 * 1e6 * .97, T('tepeler: $V_{DS} = V_{GS} - V_{TH}$', 'peaks: $V_{DS} = V_{GS} - V_{TH}$'), fontsize=8.5, color=GRY, ha='right', va='top') if False else None
ax.set_xlabel('$V_{DS}$ (V)'); ax.set_ylabel('$I_D$ (µA)'); ax.set_ylim(0, 700); ax.legend(fontsize=8.5, frameon=False, loc='upper left'); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('(a) $V_{GS}$ sabit', '(a) $V_{GS}$ fixed'), fontsize=10)
ax = axs[1]; vg = np.linspace(0, 1.2, 300); vds = .1
I = np.where(vg > vth, k * ((vg - vth) * vds - vds ** 2 / 2), 0); I = np.maximum(I, 0)
ax.plot(vg, I * 1e6, color=COB, lw=2); ax.axvline(vth, color=GRY, ls='--', lw=1); ax.text(vth + .02, 150, '$V_{TH}$', fontsize=10, color=GRY)
ax.text(1.0, 60, '?', fontsize=16, color=ACC)
ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel('$I_D$ (µA)'); ax.set_title(DEC(T('(b) $V_{DS}$ = 0.1 V sabit', '(b) $V_{DS}$ = 0.1 V fixed')), fontsize=10); ax.grid(alpha=.25); clean(ax)
fig.suptitle(T('örnek: $\\mu_n C_{ox}$ = 200 µA/V², $W/L$ = 10, $V_{TH}$ = 0,4 V', 'example: $\\mu_n C_{ox}$ = 200 µA/V², $W/L$ = 10, $V_{TH}$ = 0.4 V'), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-30-id{SUF}.svg"))
