"""E1-37 şekilleri: MOS akım kaynakları, akım kaynağı yüklü CS, diyot bağlı cihaz, diyot yüklü CS, çıkış empedansı testi, sinyal seviyesiyle kazanç değişimi."""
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
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
PFet = lambda d, xy, a='gate': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a).reverse())
def vdd(d, xy, t='$V_{DD}$'):
    d.add(elm.Line().at((xy[0] - .5, xy[1])).right(1.0).linewidth(3)); L(d, (xy[0] + .6, xy[1] + .05), t, halign='left')
def inp(d, M, sin=True, lbl='$V_0$'):
    d.add(elm.Line().at(M.gate).left(.9))
    if sin: d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC))
    d.add(elm.Battery().down(1.0).reverse().label(lbl, loc='top')); d.add(elm.Ground())
def outp(d, xy, t='$V_{out}$', l=1.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left')

# 1) MOS akım kaynakları
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.6, 0)); inp(d, M, sin=False, lbl='$V_b$'); d.add(elm.Ground().at(M.source)); d.add(elm.Line().at(M.drain).up(.5)); d.add(elm.Dot(open=True)); L(d, (M.drain[0] + .25, M.drain[1] + .6), 'X', halign='left')
L(d, (3.6, -.2), '≡', fontsize=20)
d.add(elm.Line().at((5.0, M.drain[1] + .5)).down(.3)); d.add(elm.Resistor().down(2.0).label('$r_o$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
d.add(elm.Dot(open=True).at((5.0, M.drain[1] + .5))); L(d, (5.25, M.drain[1] + .6), 'X', halign='left')
L(d, (3.2, -3.6), T('NMOS: düğümden toprağa çeker', 'NMOS: sinks from the node to ground'), fontsize=10, color=GRY)
x0 = 9.6
P = PFet(d, (x0, 0)); vdd(d, (P.source[0], P.source[1] + .4)); d.add(elm.Line().at(P.source).up(.4))
d.add(elm.Line().at(P.gate).left(.9)); d.add(elm.Battery().up().toy(P.source[1] + .4).label('$V_b$', loc='bottom')); d.add(elm.Line().tox(P.source[0]))
d.add(elm.Line().at(P.drain).down(.5)); d.add(elm.Dot(open=True)); L(d, (P.drain[0] + .25, P.drain[1] - .6), 'X', halign='left')
L(d, (x0 + 2.2, -.2), '≡', fontsize=20)
d.add(elm.Resistor().at((x0 + 3.6, P.source[1] + .4)).down(2.0).label('$r_o$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Line().down(.3)); d.add(elm.Dot(open=True)); vdd(d, (x0 + 3.6, P.source[1] + .4), '')
L(d, (x0 + 1.6, -3.6), T('PMOS: $V_{DD}$\'den düğüme iter', 'PMOS: sources from $V_{DD}$ into the node'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-37-akim-kaynaklari{SUF}.svg"))

# 2) Akım kaynağı yüklü CS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 0)); inp(d, M); d.add(elm.Ground().at(M.source))
P = d.add(elm.AnalogPFet().theta(0).anchor('drain').at((M.drain[0], M.drain[1] + .8)).reverse())
d.add(elm.Line().at(M.drain).toy(P.drain[1])); vdd(d, (P.source[0], P.source[1] + .4)); d.add(elm.Line().at(P.source).up(.4))
d.add(elm.Line().at(P.gate).left(.6)); L(d, (P.gate[0] - .8, P.gate[1]), '$V_b$', halign='right')
outp(d, (M.drain[0], M.drain[1] + .4)); L(d, (M.drain[0] + .3, M.drain[1] - .9), '$M_1$', halign='left'); L(d, (P.drain[0] + .3, P.drain[1] + .9), '$M_2$', halign='left')
L(d, (5.8, -1.0), '⇒', fontsize=20)
M = Fet(d, (8.6, 0)); inp(d, M); d.add(elm.Ground().at(M.source))
d.add(elm.Resistor().at(M.drain).up(2.0).label('$r_{o2}$', loc='bottom', color=ACC).color(ACC)); vdd(d, (M.drain[0], M.drain[1] + 2.0), T('AC toprak', 'AC ground'))
outp(d, (M.drain[0], M.drain[1] + .4))
L(d, (6.8, -4.2), '$A_v = -g_{m1}\\,(r_{o1} \\parallel r_{o2})$', fontsize=13)
save_sd(d, str(OUT / f"e1-37-cs-akim{SUF}.svg"))

# 3) Diyot bağlı cihaz
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (1.2, 0)); d.add(elm.Line().at(M.gate).left(.5)); d.add(elm.Line().toy(M.drain[1] + .4)); d.add(elm.Line().tox(M.drain[0])); d.add(elm.Line().toy(M.drain[1]))
d.add(elm.Line().at((M.drain[0], M.drain[1] + .4)).up(.3)); d.add(elm.Dot(open=True)); d.add(elm.Line().at(M.source).down(.3)); d.add(elm.Dot(open=True))
P = PFet(d, (4.0, 0)); d.add(elm.Line().at(P.gate).left(.5)); d.add(elm.Line().toy(P.drain[1] - .4)); d.add(elm.Line().tox(P.drain[0])); d.add(elm.Line().toy(P.drain[1]))
d.add(elm.Line().at((P.drain[0], P.drain[1] - .4)).down(.3)); d.add(elm.Dot(open=True)); d.add(elm.Line().at(P.source).up(.3)); d.add(elm.Dot(open=True))
L(d, (2.6, -2.6), T('kapı savağa bağlı', 'gate tied to drain'), fontsize=10, color=GRY)
x0 = 7.4; yb = -1.6; yt = 1.6
d.add(elm.SourceV().at((x0, yb)).up().toy(yt).label('$v_X$', loc='top', color=ACC).color(ACC)); L(d, (x0 + .7, yt + .35), '$i_X$ →', color=ACC)
d.add(elm.Line().at((x0, yt)).tox(x0 + 4.4)); d.add(elm.Line().at((x0, yb)).tox(x0 + 4.4))
d.add(elm.Gap().at((x0 + 1.4, yt)).down().toy(yb).label(['+', '$v_1 = v_X$', '−'], loc='bottom'))
d.add(elm.SourceControlledI().at((x0 + 2.8, yt)).down().toy(yb).label('$g_m v_1$', loc='bottom', color=COB).color(COB))
d.add(elm.Resistor().at((x0 + 4.4, yt)).down().toy(yb).label('$r_o$', loc='bottom'))
L(d, (x0 + 2.2, yb - 1.0), '$v_X/i_X = \\frac{1}{g_m} \\parallel r_o \\approx \\frac{1}{g_m}$', fontsize=13)
save_sd(d, str(OUT / f"e1-37-diyot{SUF}.svg"))

# 4) Diyot yüklü CS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 0)); inp(d, M); d.add(elm.Ground().at(M.source))
M2 = Fet(d, (M.drain[0], M.drain[1] + .6), a='source'); d.add(elm.Line().at(M.drain).toy(M2.source[1]))
d.add(elm.Line().at(M2.gate).left(.5)); d.add(elm.Line().toy(M2.drain[1] + .4)); d.add(elm.Line().tox(M2.drain[0])); d.add(elm.Line().at(M2.drain).toy(M2.drain[1] + .4)); d.add(elm.Line().up(.2)); vdd(d, (M2.drain[0], M2.drain[1] + .6))
outp(d, (M.drain[0], M.drain[1] + .3)); L(d, (M.drain[0] + .3, M.drain[1] - .9), '$M_1$', halign='left'); L(d, (M2.drain[0] + .3, M2.drain[1] - .5), '$M_2$', halign='left')
L(d, (5.8, -1.0), '⇒', fontsize=20)
M = Fet(d, (8.6, 0)); inp(d, M); d.add(elm.Ground().at(M.source))
d.add(elm.Resistor().at(M.drain).up(2.0).label('$1/g_{m2}$', loc='bottom', color=ACC).color(ACC)); vdd(d, (M.drain[0], M.drain[1] + 2.0))
outp(d, (M.drain[0], M.drain[1] + .4))
L(d, (6.8, -4.2), T('$\\lambda = 0$: $A_v = -\\frac{g_{m1}}{g_{m2}} = -\\sqrt{\\frac{(W/L)_1}{(W/L)_2}}$', '$\\lambda = 0$: $A_v = -\\frac{g_{m1}}{g_{m2}} = -\\sqrt{\\frac{(W/L)_1}{(W/L)_2}}$'), fontsize=13)
save_sd(d, str(OUT / f"e1-37-cs-diyot{SUF}.svg"))

# 5) Çıkış empedansı testi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (2.4, 0)); d.add(elm.Line().at(M.gate).left(.9)); d.add(elm.Line().down(1.2).color(GRY)); d.add(elm.Battery().down(1.0).reverse().label('$V_0$', loc='top')); d.add(elm.Ground())
L(d, (M.gate[0] - 1.1, M.gate[1] - .6), T('$v_{in}$ = 0\n(kısa devre)', '$v_{in}$ = 0\n(shorted)'), halign='right', fontsize=10, color=GRY)
d.add(elm.Ground().at(M.source)); d.add(elm.Resistor().at(M.drain).up(1.8).label('$R_D$', loc='bottom')); vdd(d, (M.drain[0], M.drain[1] + 1.8))
d.add(elm.Line().at(M.drain).right(1.6)); d.add(elm.SourceV().down(1.6).reverse().label('$v_X$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (M.drain[0] + .8, M.drain[1] + .35), '$i_X$ ←', color=ACC)
L(d, (3.4, -4.2), '$R_{out} = R_D \\parallel r_o$,  $R_{in} = \\infty$', fontsize=13)
save_sd(d, str(OUT / f"e1-37-rout{SUF}.svg"))

# 6) Sinyal seviyesiyle kazanç değişimi
V0, RD = .9, 10e3; t = np.linspace(0, 2, 400)
fig, axs = plt.subplots(1, 2, figsize=(8.4, 2.9))
for vm, c, ls in ((.02, COB, '-'), (.3, ACC, '-')):
    vgs = V0 + vm * np.sin(2 * np.pi * t)
    axs[0].plot(t, k1 * (vgs - vth) ** 2 / 2 * 1e6, color=c, lw=2, label=DEC(f'$V_m$ = {vm * 1000:.0f} mV'))
    axs[1].plot(t, k1 * (vgs - vth) * RD, color=c, lw=2, label=DEC(f'$V_m$ = {vm * 1000:.0f} mV'))
axs[0].set_ylabel('$I_D$ (µA)'); axs[0].set_title(T('savak akımı', 'drain current'), fontsize=10)
axs[1].set_ylabel('$|A_v|_{anlık} = g_m(t)R_D$' if LANG == 'tr' else '$|A_v|_{inst} = g_m(t)R_D$'); axs[1].set_title(T('anlık kazanç', 'instantaneous gain'), fontsize=10)
for ax in axs: ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time')); ax.grid(alpha=.25); clean(ax); ax.legend(fontsize=8.5, frameon=False, loc='upper right')
fig.suptitle(DEC(T('$V_0$ = 0.9 V, $R_D$ = 10 kΩ: büyük sinyalde kazanç pozitif tepede yüksek, negatif tepede düşük', '$V_0$ = 0.9 V, $R_D$ = 10 kΩ: with a large signal the gain is high at the positive peak, low at the negative peak')), fontsize=9)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-37-seviye{SUF}.svg"))
