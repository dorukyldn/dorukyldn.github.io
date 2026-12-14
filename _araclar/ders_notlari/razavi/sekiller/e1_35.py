"""E1-35 şekilleri: CMOS kesiti (n-kuyu), bölge örnekleri, otomotiv radarı, ortak kaynaklı katın dalga biçimleri, ortak kaynaklı kat ve küçük sinyal modeli."""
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
from matplotlib.patches import Rectangle
from schemdraw import dsp
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
PFet = lambda d, xy, a='gate': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a).reverse())

# 1) CMOS kesiti
fig, ax = plt.subplots(figsize=(8.0, 2.8))
def bx(x0, y0, x1, y1, fc, a=1, lw=1.2):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=fc, alpha=a, ec='none')); ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc='none', ec='black', lw=lw))
bx(0, 0, 20, 3, GRY, .08); ax.text(.4, .35, T('p-alttaş (pul, ≈300 µm)', 'p-substrate (wafer, ≈300 µm)'), fontsize=10)
def dev(x, imp, gc, lbl):
    bx(x + 1.2, 2.3, x + 3.0, 3, imp, .3); bx(x + 6.0, 2.3, x + 7.8, 3, imp, .3)
    bx(x + 2.8, 3, x + 6.2, 3.18, GRY, .45); bx(x + 2.8, 3.18, x + 6.2, 3.9, gc, .3)
    for xx in (x + 2.1, x + 6.9): ax.text(xx, 2.62, lbl, ha='center', va='center', fontsize=10)
dev(0, COB, ACC, 'n$^+$')
bx(10.0, 1.2, 19.4, 3, ACC, .12); ax.text(18.9, 1.45, T('n-kuyu', 'n-well'), ha='right', fontsize=10, color=ACC)
dev(10.7, ACC, COB, 'p$^+$')
ax.text(4.5, 4.3, 'NMOS', ha='center', fontsize=11, color=COB); ax.text(15.2, 4.3, 'PMOS', ha='center', fontsize=11, color=ACC)
ax.set_xlim(-.2, 20.2); ax.set_ylim(-.1, 4.8); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-35-cmos{SUF}.svg"))

# 2) Bölge örnekleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
ex = (('n', '0.8', '0.1', '0.9', T('(a) $V_{GS}$ = 0,7 V\n$V_{DS}$ = 0,8 V ≥ 0,2 V\ndoyma', '(a) $V_{GS}$ = 0.7 V\n$V_{DS}$ = 0.8 V ≥ 0.2 V\nsaturation')),
      ('n', '0.8', '0.8', '0.2', T('(b) kaynak 0,2 V ucu!\n$V_{GS}$ = 0,6 V, $V_{DS}$ = 0,6 V\ndoyma', '(b) source is the 0.2 V end!\n$V_{GS}$ = 0.6 V, $V_{DS}$ = 0.6 V\nsaturation')),
      ('p', '0', '0.8', '0.1', T('(c) kaynak 0,8 V ucu!\n$V_{GS}$ = −0,8 V, $V_{DS}$ = −0,7 V\ndoyma', '(c) source is the 0.8 V end!\n$V_{GS}$ = −0.8 V, $V_{DS}$ = −0.7 V\nsaturation')),
      ('p', '0.1', '0.6', '0.8', T('(d) $V_{GS}$ = −0,7 V\nD, G\'nin 0,5 V üstünde < 0,6 V\ndoyma', '(d) $V_{GS}$ = −0.7 V\nD is 0.5 V above G < 0.6 V\nsaturation')))
for i, (t, vg, vbot, vtop, verdict) in enumerate(ex):
    x = i * 4.6
    M = Fet(d, (x, 0)) if t == 'n' else PFet(d, (x, 0))
    top = M.drain if t == 'n' else M.source; bot = M.source if t == 'n' else M.drain
    d.add(elm.Line().at(M.gate).left(.4)); d.add(elm.Dot(open=True)); L(d, (M.gate[0] - .65, M.gate[1]), DEC(vg + ' V'), halign='right', color=ACC)
    d.add(elm.Line().at(top).up(.3)); d.add(elm.Dot(open=True)); L(d, (top[0] + .25, top[1] + .35), DEC(vtop + ' V'), halign='left', color=COB)
    d.add(elm.Line().at(bot).down(.3)); d.add(elm.Dot(open=True)); L(d, (bot[0] + .25, bot[1] - .35), DEC(vbot + ' V'), halign='left', color=COB)
    L(d, (x + .2, -2.7), verdict, fontsize=11, color=GRY)
L(d, (6.8, -4.4), DEC(T('$V_{TH,n}$ = 0.5 V, $V_{TH,p}$ = −0.6 V; kaynak oka göre değil gerilime göre belirlenir', '$V_{TH,n}$ = 0.5 V, $V_{TH,p}$ = −0.6 V; the source is set by the voltages, not by the arrow')), fontsize=11.5)
save_sd(d, str(OUT / f"e1-35-bolgeler{SUF}.svg"))

# 3) Radar
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
o = d.add(dsp.Oscillator().at((0, 2)).anchor('W').label(T('osilatör', 'oscillator'), loc='bottom'))
d.add(elm.Line().at(o.E).right(.6)); pa = d.add(dsp.Amp().anchor('input').label('PA', loc='bottom')); d.add(elm.Line().at(pa.out).right(.5)); d.add(elm.Line().up(.4)); d.add(dsp.Antenna())
L(d, (1.8, 3.6), 'TX', color=ACC)
a2 = (pa.out[0] + .5, -1.2)
d.add(dsp.Antenna().at((a2[0], a2[1] + .4))); d.add(elm.Line().at((a2[0], a2[1] + .4)).down(.4)); d.add(elm.Line().left(.5))
lna = d.add(dsp.Amp().left().anchor('input').label('LNA', loc='top')); d.add(elm.Line().at(lna.out).left(.6))
pr = d.add(dsp.Box(w=2.6, h=1.0).anchor('E').label(T('işleme', 'processing')))
L(d, (1.8, -2.4), 'RX', color=COB)
xc = a2[0] + 6.2
d.add(elm.Line().at((a2[0] + .8, 2.6)).tox(xc - .2).color(ACC)); d.add(elm.Line().at((xc - .5, 2.75)).to((xc - .2, 2.6)).color(ACC)); d.add(elm.Line().at((xc - .5, 2.45)).to((xc - .2, 2.6)).color(ACC))
d.add(elm.Line().at((xc - .2, .2)).tox(a2[0] + .8).color(COB)); d.add(elm.Line().at((a2[0] + 1.1, .35)).to((a2[0] + .8, .2)).color(COB)); d.add(elm.Line().at((a2[0] + 1.1, .05)).to((a2[0] + .8, .2)).color(COB))
d.add(dsp.Box(w=1.6, h=3.0).at((xc, 1.4)).anchor('W').label(T('hedef\naraç', 'target\nvehicle')))
L(d, ((a2[0] + xc) / 2, 3.1), T('gönderilen dalga', 'transmitted wave'), fontsize=10, color=ACC)
L(d, ((a2[0] + xc) / 2, -.3), T('yansıyan dalga (Doppler kayması)', 'reflected wave (Doppler-shifted)'), fontsize=10, color=COB)
L(d, (4.6, -3.4), T('uzaklık: $d = c\\,\\tau/2$ ($\\tau$: gidiş-dönüş süresi);  hız: frekans kayması', 'distance: $d = c\\,\\tau/2$ ($\\tau$: round-trip time);  speed: frequency shift'), fontsize=10.5)
save_sd(d, str(OUT / f"e1-35-radar{SUF}.svg"))

# 4) Ortak kaynaklı katın dalga biçimleri
V0, V1, RL = .9, 1.8, 10e3; i0 = k1 * (V0 - vth) ** 2 / 2; vm = .05; t = np.linspace(0, 2, 400); vin = vm * np.sin(2 * np.pi * t)
iD = k1 * (V0 + vin - vth) ** 2 / 2
fig, axs = plt.subplots(3, 1, figsize=(6.2, 4.6), sharex=True)
for ax, y, c, lab, ref in ((axs[0], V0 + vin, ACC, '$V_{GS}$ (V)', V0), (axs[1], iD * RL, GRN, '$V_{R_L}$ (V)', i0 * RL), (axs[2], V1 - iD * RL, COB, '$V_{out}$ (V)', V1 - i0 * RL)):
    ax.plot(t, y, color=c, lw=2); ax.axhline(ref, color=GRY, ls=':', lw=1); ax.set_ylabel(lab); ax.grid(alpha=.25); clean(ax)
axs[0].text(2.02, V0, '$V_0$', va='center', fontsize=9, color=GRY); axs[1].text(2.02, i0 * RL, '$I_{D0}R_L$', va='center', fontsize=9, color=GRY); axs[2].text(2.02, V1 - i0 * RL, '$V_1 - I_{D0}R_L$', va='center', fontsize=9, color=GRY)
axs[2].set_xlabel(T('zaman', 'time')); axs[2].set_xticks([])
fig.suptitle(DEC(T('$V_0$ = 0.9 V, $V_1$ = 1.8 V, $R_L$ = 10 kΩ, $I_{D0}$ = 80 µA, $v_{mic}$ = ±50 mV: $V_{out}$ ters fazda, ≈ ±0.2 V', '$V_0$ = 0.9 V, $V_1$ = 1.8 V, $R_L$ = 10 kΩ, $I_{D0}$ = 80 µA, $v_{mic}$ = ±50 mV: $V_{out}$ inverted, ≈ ±0.2 V')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-35-dalga{SUF}.svg"))

# 5) Ortak kaynaklı kat ve küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 1.2)); ys = M.source[1] - .6
d.add(elm.Line().at(M.gate).left(.9)); d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_0$', loc='top'))
d.add(elm.Line().at(M.source).toy(ys)); d.add(elm.Line().at((M.gate[0] - .9, ys)).tox(M.source[0] + 2.4)); d.add(elm.Ground().at((M.source[0], ys)))
d.add(elm.Resistor().at(M.drain).up(1.6).label('$R_D$', loc='bottom')); yt = M.drain[1] + 1.6
d.add(elm.Line().right().tox(M.source[0] + 2.4)); d.add(elm.Battery().down().toy(ys).reverse().label('$V_1$', loc='bottom'))
d.add(elm.Line().at(M.drain).right(1.0)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + 1.2, M.drain[1]), '$V_{out}$', halign='left')
L(d, (M.drain[0] - .2, M.drain[1] - .9), '$M_1$', halign='right') if False else None
L(d, (2.0, ys - 1.4), T('giriş kapıda, çıkış savakta', 'input at the gate, output at the drain'), fontsize=10, color=GRY)
L(d, (6.6, .6), '⇒', fontsize=22)
x0 = 8.0; yb = -1.0; ytp = 1.6
d.add(elm.SourceSin().at((x0, yb)).up().toy(ytp).label('$v_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().right(1.2))
d.add(elm.Gap().down().toy(yb).label(['+', '$v_1$', '−'], loc='bottom'))
d.add(elm.Line().at((x0, yb)).tox(x0 + 4.6)); d.add(elm.Ground().at((x0 + 2.3, yb)))
d.add(elm.SourceControlledI().at((x0 + 3.0, ytp)).down().toy(yb).label('$g_m v_1$', loc='bottom', color=COB).color(COB))
d.add(elm.Line().at((x0 + 3.0, ytp)).tox(x0 + 4.6)); d.add(elm.Resistor().down().toy(yb).label('$R_D$', loc='bottom'))
d.add(elm.Line().at((x0 + 4.6, ytp)).right(.6)); d.add(elm.Dot(open=True)); L(d, (x0 + 5.4, ytp), '$v_{out}$', halign='left')
L(d, (x0 + 2.4, yb - 1.4), '$v_{out}/v_{in} = -g_m R_D$', fontsize=12, color=ACC)
save_sd(d, str(OUT / f"e1-35-cs{SUF}.svg"))
