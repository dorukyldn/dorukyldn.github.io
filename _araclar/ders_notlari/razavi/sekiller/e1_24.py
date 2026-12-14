"""E1-24 şekilleri: dejenerasyonlu akım kaynağı örnekleri, dirençli bölücüyle kutuplama, Thevenin eşdeğeri, β duyarlılığı, DC ve AC kuplaj, besleme duyarlılığı ve dejenerasyonun etkisi."""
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
VT = .026; IS = 1e-3 / np.exp(.8 / VT)
def ic_th(VTh, RTh, beta, RE=0):
    lo, hi = 1e-12, 1e-1
    for _ in range(300):
        ib = (lo * hi) ** .5; ic = beta * ib
        if ib * RTh + VT * np.log(ic / IS) + (ic + ib) * RE - VTh > 0: hi = ib
        else: lo = ib
    return beta * ib
def bjt(d, x, y): return d.add(elm.BjtNpn(circle=False).theta(0).at((x, y)).anchor('base'))
def vcc_top(d, xy, w=1.2):
    d.add(elm.Line().at(xy).left(w / 2)); d.add(elm.Line().right(w)); L(d, (xy[0] + w / 2 + .1, xy[1] + .35), '$V_{CC}$')

# 1) Örnek 1: C–E arasında R1
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = bjt(d, 2.0, 2.0)
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Battery().down().reverse().toy(0).label('$V_0$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at(Q.emitter).down(.3)); d.add(elm.Dot()); xe, ye = Q.emitter[0], Q.emitter[1] - .3
d.add(elm.Resistor().down(1.2).label('$R_E$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at(Q.collector).up(.3)); d.add(elm.Dot()); xc, yc = Q.collector[0], Q.collector[1] + .3
d.add(elm.Line().at((xc, yc)).right(1.3)); d.add(elm.Resistor().down(yc - ye).label('$R_1$', loc='bottom', color=COB).color(COB)); d.add(elm.Line().left(1.3))
d.add(elm.Line().at((xc, yc)).up(.8)); d.add(elm.Dot(open=True))
d.add(elm.Arrow().at((xc - .9, yc + 1.4)).to((xc - .1, yc + .85)).color(ACC)); L(d, (xc - 1.0, yc + 1.6), '$R_{out}$', color=ACC, halign='right')
save_sd(d, str(OUT / f"e1-24-ornek1{SUF}.svg"))

# 2) Örnek 2: emetörde ideal akım kaynağı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = bjt(d, 2.0, 2.0)
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Battery().down().reverse().toy(-.6).label('$V_0$', loc='top')); d.add(elm.Ground())
d.add(elm.SourceI().at(Q.emitter).down(1.8).label('$I_1$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at(Q.collector).up(.8)); d.add(elm.Dot(open=True)); xc, yc = Q.collector
d.add(elm.Arrow().at((xc + 1.0, yc + 1.4)).to((xc + .15, yc + .85)).color(ACC)); L(d, (xc + 1.1, yc + 1.6), '$R_{out} \\approx \\beta\\, r_o$', color=ACC, halign='left')
L(d, (xc + 1.2, yc - 2.2), T('küçük sinyalde\n$I_1$ → açık devre\n($R_E = \\infty$)', 'small-signal:\n$I_1$ → open circuit\n($R_E = \\infty$)'), color=GRY, fontsize=10, halign='left')
save_sd(d, str(OUT / f"e1-24-ornek2{SUF}.svg"))

# 3) Dirençli bölücüyle kutuplama
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = bjt(d, 2.6, 2.0); d.add(elm.Ground().at(Q.emitter))
d.add(elm.Line().at(Q.base).left(1.2)); d.add(elm.Dot()); xb, yb = Q.base[0] - 1.2, Q.base[1]; L(d, (xb - .2, yb + .4), 'X', halign='right')
d.add(elm.Resistor().at((xb, yb)).up(2.0).label('$R_1$', loc='bottom')); xt = yb + 2.0
d.add(elm.Resistor().at((xb, yb)).down(2.0).label('$R_2$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(xt - Q.collector[1]).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((xb, xt)).to((Q.collector[0] + .6, xt))); L(d, ((xb + Q.collector[0]) / 2, xt + .35), '$V_{CC}$')
d.add(elm.Line().at(Q.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.2, Q.collector[1]), '$V_{out}$', halign='left')
d.add(elm.Line().at((xb, yb)).left(1.2)); d.add(elm.Dot(open=True)); L(d, (xb - 1.45, yb), T('giriş', 'input'), halign='right', fontsize=10)
d.add(elm.Arrow().at((xb - 1.0, yb - 1.0)).to((xb - .5, yb - .1)).color(COB)); L(d, (xb - 1.0, yb - 1.3), '$R_{in} = r_\\pi \\parallel R_1 \\parallel R_2$', color=COB, halign='right')
save_sd(d, str(OUT / f"e1-24-bolucu{SUF}.svg"))

# 4) Thevenin eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Battery().at((0, 0)).up(2.4).label('$V_{Th} = \\dfrac{R_2}{R_1+R_2} V_{CC}$', loc='bottom'))
d.add(elm.Line().up(.6)); r = d.add(elm.Resistor().right(2.4).label('$R_{Th} = R_1 \\parallel R_2$', loc='top'))
lb = d.add(elm.Line().right(1.0)); d.add(elm.CurrentLabel(top=False, ofst=.25, length=.5).at(lb).label('$I_B$'))
Q = d.add(elm.BjtNpn(circle=False).theta(0).anchor('base')); d.add(elm.Line().at(Q.emitter).toy(0)); d.add(elm.Line().tox(0))
lc = d.add(elm.Line().at(Q.collector).up(.8)); d.add(elm.CurrentLabel(top=False, reverse=True, ofst=.25, length=.5).at(lc).label('$I_C = \\beta I_B$'))
save_sd(d, str(OUT / f"e1-24-thevenin{SUF}.svg"))

# 5) I_C'nin β'ya duyarlılığı
VCC = 2.5; betas = np.linspace(40, 250, 60)
fig, ax = plt.subplots(figsize=(6.4, 2.9))
for k, c in ((10, ACC), (100, COB)):
    Rs = VCC / (k * 10e-6); R2 = .8 / VCC * Rs; R1 = Rs - R2; Rth = R1 * R2 / Rs
    ax.plot(betas, [ic_th(.8, Rth, b) * 1e3 for b in betas], color=c, lw=2, label=T(f'bölücü akımı = {k}·$I_B$ ($R_{{Th}}$ = {DEC(f"{Rth / 1e3:.3g}")} kΩ)', f'divider current = {k}·$I_B$ ($R_{{Th}}$ = {Rth / 1e3:.3g} kΩ)'))
ax.axhline(1, color=GRY, ls='--', lw=1); ax.text(245, 1.03, T('hedef: 1 mA ($I_B$ ihmal)', 'target: 1 mA ($I_B$ ignored)'), ha='right', fontsize=9, color=GRY)
ax.axvline(100, color=GRY, ls=':', lw=.8)
ax.set_xlabel('β'); ax.set_ylabel('$I_C$ (mA)'); ax.set_ylim(0, 1.15); ax.grid(alpha=.25); ax.legend(fontsize=9, frameon=False, loc='lower right'); clean(ax)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
save_mpl(fig, str(OUT / f"e1-24-beta{SUF}.svg"))

# 6) DC ve AC kuplaj
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
for x0, ac in ((0, False), (7.2, True)):
    Q2 = bjt(d, x0 + 1.0, 2.0); d.add(elm.Ground().at(Q2.emitter)); L(d, (x0 + 1.4, 1.2), '$Q_1$', fontsize=11)
    d.add(elm.Resistor().at(Q2.collector).up(1.6).label('$R_{C1}$', loc='top')); yt = Q2.collector[1] + 1.6
    d.add(elm.Line().at(Q2.base).left(.5)); d.add(elm.Dot(open=True))
    xc, yc = Q2.collector
    if not ac:
        d.add(elm.Line().at((xc, yc)).right(1.8)); d.add(elm.Dot()); L(d, (xc + .9, yc + .35), DEC('0.8 V'), color=GRN, fontsize=10)
        Q1 = bjt(d, xc + 1.8, yc)
    else:
        d.add(elm.Capacitor().at((xc, yc)).right(1.6).label('$C_1$', loc='top', color=ACC).color(ACC)); d.add(elm.Dot())
        xb = xc + 1.6; d.add(elm.Resistor().at((xb, yc)).up(yt - yc).label('$R_1$', loc='top')); d.add(elm.Resistor().at((xb, yc)).down(1.8).label('$R_2$', loc='top')); d.add(elm.Ground())
        d.add(elm.Line().at((xb, yc)).right(.6)); Q1 = bjt(d, xb + .6, yc)
    d.add(elm.Ground().at(Q1.emitter)); L(d, (Q1.base[0] + 1.3, Q1.base[1] - .5), '$Q_2$', fontsize=11)
    d.add(elm.Resistor().at(Q1.collector).up(yt - Q1.collector[1]).label('$R_{C2}$', loc='bottom'))
    d.add(elm.Line().at((xc - .5, yt)).to((Q1.collector[0] + .4, yt))); L(d, (xc + 1.3, yt + .35), '$V_{CC}$', fontsize=11)
L(d, (2.8, -.9), T('(a) DC kuplaj', '(a) DC coupling'), color=GRY); L(d, (10.4, -.9), T('(b) AC kuplaj', '(b) AC coupling'), color=GRY)
save_sd(d, str(OUT / f"e1-24-kuplaj{SUF}.svg"))

# 7) Besleme duyarlılığı
dv = np.linspace(-.05, .05, 101)
fig, ax = plt.subplots(figsize=(6.4, 2.9))
ax.plot(dv * 100, [ic_th(.8 * (1 + x), 0, 100) * 1e3 for x in dv], color='black', lw=2, label=T('basit bölücü ($R_E$ = 0)', 'plain divider ($R_E$ = 0)'))
VB = .8 + 1.01e-3 * 400
ax.plot(dv * 100, [ic_th(VB * (1 + x), 0, 100, 400) * 1e3 for x in dv], color=GRN, lw=2, label=T('$R_E$ = 400 Ω ($V_B$ ≈ 1,2 V)', '$R_E$ = 400 Ω ($V_B$ ≈ 1.2 V)'))
ax.plot(5, np.exp(.04 / VT), 'o', color=ACC); ax.text(4.6, np.exp(.04 / VT), DEC('×4.66'), ha='right', va='center', fontsize=9.5, color=ACC)
ax.set_xlabel(T('$V_{CC}$ değişimi (%)', 'change in $V_{CC}$ (%)')); ax.set_ylabel('$I_C$ (mA)'); ax.set_ylim(0, 5); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}'))); ax.grid(alpha=.25)
ax.legend(fontsize=9, frameon=False, loc='upper left'); clean(ax)
save_mpl(fig, str(OUT / f"e1-24-besleme{SUF}.svg"))

# 8) Dejenerasyonlu kutuplama: baz yükselirse emetör de yükselir
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = bjt(d, 2.6, 2.0)
d.add(elm.Line().at(Q.base).left(1.2)); d.add(elm.Dot()); xb, yb = Q.base[0] - 1.2, Q.base[1]
d.add(elm.Resistor().at((xb, yb)).up(2.0).label('$R_1$', loc='top')); xt = yb + 2.0
d.add(elm.Resistor().at((xb, yb)).down(2.6).label('$R_2$', loc='top')); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.emitter).down(1.4).label('$R_E$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(xt - Q.collector[1]).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((xb, xt)).to((Q.collector[0] + .6, xt))); L(d, ((xb + Q.collector[0]) / 2, xt + .35), '$V_{CC}$ ↑ 5%')
L(d, (xb + .5, yb + .45), '$V_B$ ↑', color=COB, halign='left', fontsize=11)
L(d, (Q.emitter[0] + .35, Q.emitter[1] - .1), '$V_E$ ↑', color=ACC, halign='left', fontsize=11)
L(d, (Q.emitter[0] + 1.2, Q.emitter[1] + 1.2), T('$\\Delta V_{BE} < \\Delta V_B$', '$\\Delta V_{BE} < \\Delta V_B$'), color=GRN, halign='left', fontsize=11)
save_sd(d, str(OUT / f"e1-24-dejen-bias{SUF}.svg"))
