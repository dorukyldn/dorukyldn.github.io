"""E1-31 şekilleri: derin triyot ve R_on, anahtar, TX/RX anten anahtarı, kısılma, çalışma bölgeleri, kapı–savak görselleştirmesi, akım kaynağı modeli, kare yasası."""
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

from schemdraw import dsp
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())

# 1) Derin triyot: doğru yaklaşımı ve R_on
fig, axs = plt.subplots(1, 2, figsize=(7.8, 2.8))
ax = axs[0]; vov = .6; v = np.linspace(0, vov, 200)
ax.plot(v, k1 * (vov * v - v ** 2 / 2) * 1e6, color=COB, lw=2, label=T('parabol', 'parabola'))
ax.plot(v, k1 * vov * v * 1e6, color=ACC, lw=1.6, ls='--', label=T('$V_{DS}$ küçükken doğru', 'line for small $V_{DS}$'))
ax.axvspan(0, .12, color=GRN, alpha=.12); ax.text(.06, 250, T('derin\ntriyot', 'deep\ntriode'), ha='center', fontsize=9, color=GRN)
ax.set_xlabel('$V_{DS}$ (V)'); ax.set_ylabel('$I_D$ (µA)'); ax.legend(fontsize=8.5, frameon=False, loc='lower right'); ax.grid(alpha=.25); clean(ax)
ax.set_title(DEC(T('$V_{GS} - V_{TH}$ = 0.6 V', '$V_{GS} - V_{TH}$ = 0.6 V')), fontsize=10)
ax = axs[1]; vg = np.linspace(.55, 2.0, 300)
ax.plot(vg, 1 / (k1 * (vg - vth)), color=ACC, lw=2); ax.axvline(vth, color=GRY, ls='--', lw=1); ax.text(vth + .03, 8500, '$V_{TH}$', fontsize=10, color=GRY)
ax.set_ylim(0, 10000); ax.set_xlim(.4, 2.0); ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel('$R_{on}$ (Ω)'); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('$R_{on} = 1/[\\mu_n C_{ox}(W/L)(V_{GS} - V_{TH})]$', '$R_{on} = 1/[\\mu_n C_{ox}(W/L)(V_{GS} - V_{TH})]$'), fontsize=10)
fig.suptitle(T('örnek: $\\mu_n C_{ox}$ = 100 µA/V², $W/L$ = 10, $V_{TH}$ = 0,5 V', 'example: $\\mu_n C_{ox}$ = 100 µA/V², $W/L$ = 10, $V_{TH}$ = 0.5 V'), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-31-ron{SUF}.svg"))

# 2) Direnç ve anahtar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.0, 1.0))
d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Battery().down().reverse().toy(M.source[1] - .2).label('$V_{GS}$', loc='top'))
d.add(elm.Line().at(M.source).down(.2)); d.add(elm.Line().tox(M.gate[0] - .6))
d.add(elm.Line().at(M.source).toy(M.source[1] - .2)); d.add(elm.Line().at((M.source[0], M.source[1] - .2)).down(.6)); d.add(elm.Dot(open=True))
d.add(elm.Line().at(M.drain).up(.6)); d.add(elm.Dot(open=True))
d.add(elm.Line().at((M.gate[0] - 1.6, M.drain[1] + .9)).right(3.0).linestyle('--').color(GRY)) if False else None
L(d, (3.2, .3), '≡', fontsize=22)
d.add(elm.Resistor().at((4.4, -.2)).up(2.6).label('$R_{on}$', loc='bottom', color=ACC).color(ACC))
L(d, (1.6, -1.6), T('(a) küçük $V_{DS}$: ayarlanabilir direnç', '(a) small $V_{DS}$: tunable resistor'), fontsize=10.5, color=GRY)
x0 = 7.6
M = Fet(d, (x0, 1.0)); d.add(elm.Line().at(M.gate).left(.5)); d.add(elm.Dot(open=True)); L(d, (M.gate[0] - .85, M.gate[1]), 'G', halign='right')
d.add(elm.Line().at(M.drain).up(.4)); d.add(elm.Dot(open=True)); d.add(elm.Line().at(M.source).down(.4)); d.add(elm.Dot(open=True))
d.add(elm.Resistor().at((x0 + 2.6, -.2)).up(2.6).label(T('$V_{GS} > V_{TH}$: $R_{on}$', '$V_{GS} > V_{TH}$: $R_{on}$'), loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((x0 + 5.2, -.2)).up(.9)); d.add(elm.Line().at((x0 + 5.2, 2.4)).down(.9)); L(d, (x0 + 5.4, 1.1), T('$V_{GS} \\leq V_{TH}$: açık devre', '$V_{GS} \\leq V_{TH}$: open'), halign='left', color=COB)
L(d, (x0 + 3.0, -1.6), T('(b) anahtar', '(b) switch'), fontsize=10.5, color=GRY)
save_sd(d, str(OUT / f"e1-31-anahtar{SUF}.svg"))

# 3) TX/RX anten anahtarı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
b1 = d.add(dsp.Box(w=2, h=1).at((0, 2.4)).anchor('W').label('TX'))
d.add(elm.Line().at(b1.E).right(.6)); d.add(elm.Switch().right(1.6).label(T('$M_1$ (gönder)', '$M_1$ (transmit)'), loc='top', color=ACC).color(ACC)); d.add(elm.Line().right(.8)); d.add(elm.Dot()); xa = 2 + .6 + 1.6 + .8
b2 = d.add(dsp.Box(w=2, h=1).at((0, 0)).anchor('W').label('RX'))
d.add(elm.Line().at(b2.E).right(.6)); d.add(elm.Switch().right(1.6).label(T('$M_2$ (al)', '$M_2$ (receive)'), loc='top', color=COB).color(COB)); d.add(elm.Line().right(.8)); d.add(elm.Line().toy(2.4))
d.add(elm.Line().at((xa, 2.4)).up(.6)); d.add(elm.Antenna())
L(d, (2.4, -1.0), T('anahtarlar MOSFET ile yapılır; aynı anda yalnızca biri açık', 'the switches are MOSFETs; only one is on at a time'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-31-trx{SUF}.svg"))

# 4) Kısılma
fig, axs = plt.subplots(1, 2, figsize=(8.4, 2.9))
for kk, ax in enumerate(axs):
    base(ax)
    if kk == 0:
        ax.add_patch(Polygon([(3.2, 2.97), (6.8, 2.97), (6.8, 2.95), (3.2, 2.72)], fc=COB, alpha=.85, ec='none'))
        ax.set_title(T('(a) $V_{DS} = V_{GS} - V_{TH}$: yük savak ucunda sıfır', '(a) $V_{DS} = V_{GS} - V_{TH}$: zero charge at the drain end'), fontsize=9.5)
    else:
        ax.add_patch(Polygon([(3.2, 2.97), (6.2, 2.97), (6.2, 2.95), (3.2, 2.72)], fc=COB, alpha=.85, ec='none'))
        ax.annotate(T('kısılma noktası', 'pinch-off point'), xy=(6.2, 2.9), xytext=(6.9, 1.6), fontsize=8.5, color=ACC, arrowprops=dict(arrowstyle='->', color=ACC, lw=.9))
        ax.set_title(T('(b) $V_{DS} > V_{GS} - V_{TH}$: kanal savaktan önce biter', '(b) $V_{DS} > V_{GS} - V_{TH}$: channel ends before the drain'), fontsize=9.5)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-31-kisilma{SUF}.svg"))

# 5) Çalışma bölgeleri
v = np.linspace(0, 2.5, 400)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
for vgs, c in ((1.3, COB), (1.6, GRN), (1.9, ACC)):
    vo = vgs - vth; I = np.where(v < vo, k1 * (vo * v - v ** 2 / 2), k1 * vo ** 2 / 2)
    ax.plot(v, I * 1e3, color=c, lw=2, label=DEC(f'$V_{{GS}}$ = {vgs} V'))
vo = np.linspace(0, 1.5, 100); ax.plot(vo, k1 * vo ** 2 / 2 * 1e3, color=GRY, ls='--', lw=1)
ax.text(.35, 1.1, T('triyot', 'triode'), fontsize=11, color=GRY); ax.text(1.8, 1.1, T('doyma', 'saturation'), fontsize=11, color=GRY)
ax.text(1.48, .2, '$V_{DS} = V_{GS} - V_{TH}$', fontsize=8.5, color=GRY, rotation=0)
ax.set_xlabel('$V_{DS}$ (V)'); ax.set_ylabel('$I_D$ (mA)'); ax.set_ylim(0, 1.25); ax.legend(fontsize=8.5, frameon=False, loc='center right'); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('$\\mu_n C_{ox}$ = 100 µA/V², $W/L$ = 10, $V_{TH}$ = 0,5 V', '$\\mu_n C_{ox}$ = 100 µA/V², $W/L$ = 10, $V_{TH}$ = 0.5 V'), fontsize=9.5)
save_mpl(fig, str(OUT / f"e1-31-bolgeler{SUF}.svg"))

# 6) Kapı–savak görselleştirmesi
fig, ax = plt.subplots(figsize=(6.6, 2.6))
cases = ((T('triyot', 'triode'), 2.0, .6), (T('sınır', 'edge'), 2.0, 1.2), (T('doyma', 'saturation'), 2.0, 1.7))
for i, (t, g, dd) in enumerate(cases):
    x = i * 2.4
    ax.plot([x, x + .7], [g, g], color=ACC, lw=3); ax.text(x - .1, g, 'G', ha='right', va='center', fontsize=11, color=ACC)
    ax.plot([x + 1.0, x + 1.7], [dd, dd], color=COB, lw=3); ax.text(x + 1.8, dd, 'D', ha='left', va='center', fontsize=11, color=COB)
    ax.annotate('', xy=(x + .85, dd), xytext=(x + .85, g), arrowprops=dict(arrowstyle='<->', lw=1))
    lbl = ('$> V_{TH}$', '$= V_{TH}$', '$< V_{TH}$')[i]; ax.text(x + .9, (g + dd) / 2 - .05, lbl, fontsize=9, ha='left', va='center') if i == 0 else ax.text(x + .9, (g + dd) / 2 + .55, lbl, fontsize=9, ha='center')
    ax.plot([x, x + 1.7], [0, 0], color=GRY, lw=1.5); ax.text(x + .85, -.3, 'S', ha='center', fontsize=10, color=GRY)
    ax.text(x + .85, -.85, t, ha='center', fontsize=11)
ax.set_xlim(-.6, 7.2); ax.set_ylim(-1.1, 2.9); ax.axis('off')
save_mpl(fig, str(OUT / f"e1-31-gorsel{SUF}.svg"))

# 7) Doymada akım kaynağı ve model
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.0, 1.0))
d.add(elm.Line().at(M.gate).left(.6)); d.add(elm.Battery().down().reverse().toy(M.source[1] - .2).label('$V_{GS}$', loc='top'))
d.add(elm.Line().tox(M.source[0])); d.add(elm.Line().at(M.source).toy(M.source[1] - .2)); d.add(elm.Line().at((M.source[0], M.source[1] - .2)).down(.6)); d.add(elm.Dot(open=True))
d.add(elm.Line().at(M.drain).up(.6)); d.add(elm.Dot(open=True))
L(d, (M.source[0] + .4, M.drain[1] + .6), '$V_{DS} > V_{GS} - V_{TH}$', halign='left', fontsize=11, color=GRY)
L(d, (3.4, .4), '≡', fontsize=22)
d.add(elm.SourceI().at((4.6, -.2)).up(2.6).label('$I_D$', loc='bottom', color=ACC).color(ACC).reverse())
save_sd(d, str(OUT / f"e1-31-akim-kaynagi{SUF}.svg"))
d = schemdraw.Drawing(show=False); d.config(fontsize=13, unit=2)
x0 = 0
d.add(elm.Dot(open=True).at((x0, 1.4))); L(d, (x0 - .3, 1.4), 'G', halign='right')
L(d, (x0 + .2, .95), '+', fontsize=11); L(d, (x0 + .2, .3), '$V_{GS}$', fontsize=11, halign='left'); L(d, (x0 + .2, -.35), '−', fontsize=11)
d.add(elm.Dot(open=True).at((x0, -.8))); L(d, (x0 - .3, -.8), 'S', halign='right'); d.add(elm.Line().at((x0, -.8)).right(2.4))
d.add(elm.SourceControlledI().at((x0 + 2.4, -.8)).up(2.8).reverse().label('$\\frac{1}{2}\\mu_n C_{ox}\\frac{W}{L}(V_{GS} - V_{TH})^2$', loc='bottom', fontsize=12))
d.add(elm.Line().up(.3)); d.add(elm.Dot(open=True)); L(d, (x0 + 2.7, 2.3), 'D', halign='left')
L(d, (x0 + .2, 1.85), '$I_G = 0$', fontsize=11, color=GRY, halign='left')
save_sd(d, str(OUT / f"e1-31-model{SUF}.svg"))

# 8) Kare yasası
vg = np.linspace(0, 2.2, 300)
fig, ax = plt.subplots(figsize=(5.0, 2.7))
I = np.where(vg > vth, k1 / 2 * (vg - vth) ** 2, 0)
ax.plot(vg, I * 1e3, color=ACC, lw=2); ax.axvline(vth, color=GRY, ls='--', lw=1); ax.text(vth + .03, 1.2, '$V_{TH}$', fontsize=10, color=GRY)
ax.plot(1.914, 1.0, 'o', color=COB); ax.text(1.85, 1.08, DEC('1 mA @ 1.91 V'), fontsize=9, color=COB, ha='right')
ax.set_xlabel('$V_{GS}$ (V)'); ax.set_ylabel('$I_D$ (mA)'); ax.grid(alpha=.25); clean(ax)
ax.set_title(T('doymada kare yasası', 'square law in saturation'), fontsize=10)
save_mpl(fig, str(OUT / f"e1-31-kare{SUF}.svg"))
