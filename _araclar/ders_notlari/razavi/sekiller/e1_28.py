"""E1-28 şekilleri: bölücüyle kutuplanmış CB girişi, tampon olarak emetör izleyici (hoparlör), EF kutuplaması, faydalı empedanslar, diyot bağlı transistör, pnp dejenerasyonlu CE kaskadı."""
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
VT = .026
Npn = lambda d, xy, a='base': d.add(elm.BjtNpn(circle=False).theta(0).at(xy).anchor(a))
Pnp = lambda d, xy, a='base': d.add(elm.BjtPnp(circle=False).theta(0).at(xy).anchor(a))
def rail(d, x, y, w=1.0, t='$V_{CC}$'):
    d.add(elm.Line().at((x - w / 2, y)).right(w)); L(d, (x, y + .35), t)
def oc(d, xy, t, side='left', c=None):
    d.add(elm.Dot(open=True).at(xy)); L(d, (xy[0] + (.3 if side == 'left' else -.3), xy[1]), t, halign=side, color=c)

# 1) Bölücüyle kutuplanmış CB: emetöre bakış
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (3.0, 2.6))
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot()); xb, yb = Q.base[0] - .8, Q.base[1]
d.add(elm.Resistor().at((xb, yb)).up(2.0).label('$R_1$', loc='top')); yt = yb + 2.0
d.add(elm.Resistor().at((xb, yb)).down(1.6).label('$R_2$', loc='top')); d.add(elm.Ground())
d.add(elm.Resistor().at(Q.collector).up(yt - Q.collector[1]).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((xb, yt)).to((Q.collector[0] + .6, yt))); L(d, ((xb + Q.collector[0]) / 2, yt + .35), '$V_{CC}$')
d.add(elm.Line().at(Q.emitter).down(.6)); d.add(elm.Dot()); xe, ye = Q.emitter[0], Q.emitter[1] - .6
d.add(elm.Resistor().at((xe, ye)).down(1.8).label('$R_E$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at((xe, ye)).right(1.2)); d.add(elm.Dot(open=True)); L(d, (xe + 1.45, ye), T('giriş', 'input'), halign='left', fontsize=10)
d.add(elm.Arrow().at((xe + .45, ye - .2)).up(.9).color(ACC)); L(d, (xe + .65, ye + .45), T('yukarı: $1/g_m + (R_1 \\parallel R_2)/(\\beta+1)$', 'up: $1/g_m + (R_1 \\parallel R_2)/(\\beta+1)$'), halign='left', color=ACC, fontsize=10.5)
d.add(elm.Arrow().at((xe + .45, ye - .3)).down(.9).color(COB)); L(d, (xe + .65, ye - .9), T('aşağı: $R_E$', 'down: $R_E$'), halign='left', color=COB, fontsize=10.5)
save_sd(d, str(OUT / f"e1-28-cb-bolucu{SUF}.svg"))

# 2) Hoparlör: doğrudan ve tamponlu
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (1.0, 1.2)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Line().at(Q.base).left(.6)); oc(d, (Q.base[0] - .6, Q.base[1]), '$v_{in}$', 'right')
d.add(elm.Resistor().at(Q.collector).up(2.2).label('$R_C$', loc='bottom')); yt = Q.collector[1] + 2.2
d.add(elm.Line().at(Q.collector).right(1.4)); d.add(elm.Resistor().up(2.2).label('$R_{SP}$ ≈ 8 Ω', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((Q.collector[0] - .4, yt)).to((Q.collector[0] + 1.8, yt))); L(d, (Q.collector[0] + .7, yt + .35), '$V_{CC}$')
L(d, (Q.collector[0] + .7, -2.6), T('(a) doğrudan', '(a) direct'), fontsize=11, color=GRY)
x0 = 6.2
Q1 = Npn(d, (x0, 1.2)); d.add(elm.Ground().at(Q1.emitter)); d.add(elm.Line().at(Q1.base).left(.6)); oc(d, (Q1.base[0] - .6, Q1.base[1]), '$v_{in}$', 'right')
L(d, (Q1.base[0] + 1.2, Q1.base[1] - .15), '$Q_1$', halign='left', fontsize=11)
d.add(elm.Resistor().at(Q1.collector).up(2.2).label('$R_C$', loc='bottom')); yt = Q1.collector[1] + 2.2
d.add(elm.Line().at(Q1.collector).right(.6)); d.add(elm.Dot()); L(d, (Q1.collector[0] + .6, Q1.collector[1] - .35), 'X')
Q2 = Npn(d, (Q1.collector[0] + .6, Q1.collector[1])); L(d, (Q2.base[0] + 1.2, Q2.base[1] - .15), '$Q_2$', halign='left', fontsize=11)
d.add(elm.Line().at(Q2.collector).toy(yt))
d.add(elm.Line().at(Q2.emitter).down(.5)); d.add(elm.Dot()); xe, ye = Q2.emitter[0], Q2.emitter[1] - .5
d.add(elm.Resistor().at((xe, ye)).down(1.8).label('$R_E$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at((xe, ye)).right(1.9)); d.add(elm.Resistor().up(yt - ye).label('$R_{SP}$', loc='bottom', color=ACC).color(ACC))
d.add(elm.Line().at((Q1.collector[0] - .4, yt)).to((xe + 1.9, yt))); L(d, ((Q1.collector[0] + xe + 1.9) / 2, yt + .35), '$V_{CC}$')
L(d, (xe, -2.6), T('(b) emetör izleyici tamponlu', '(b) with an emitter-follower buffer'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-28-hoparlor{SUF}.svg"))

# 3) Kazanç ve Q2 akımı (kendi hesabımız)
beta, RC, RSP, RE, IC1 = 100, 1000., 8., 500., 1e-3
gm1 = IC1 / VT; I2 = np.logspace(-4, -1.3, 300)
def tot(i2):
    gm2 = i2 / VT; rp2 = beta / gm2; Rl = RE * RSP / (RE + RSP)
    rin = rp2 + (beta + 1) * Rl; a1 = gm1 * RC * rin / (RC + rin); a2 = Rl / (Rl + 1 / gm2); return a1 * a2
direct = gm1 * RC * RSP / (RC + RSP)
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.semilogx(I2 * 1e3, tot(I2), color=ACC, lw=2, label=T('tamponlu (b)', 'buffered (b)'))
ax.axhline(direct, color=GRY, ls='--', lw=1.5, label=T('doğrudan (a)', 'direct (a)'))
for i in (1e-3, 10e-3):
    g = tot(i); ax.plot(i * 1e3, g, 'o', color=ACC); ax.text(i * 1e3 * 1.08, g + .7, DEC(f'{g:.1f}'), fontsize=9, color=ACC)
ax.text(.12, direct + .9, DEC(f'{direct:.2f}'), fontsize=9, color=GRY)
ax.set_xlabel(T('$Q_2$ kolektör akımı (mA)', '$Q_2$ collector current (mA)')); ax.set_ylabel('$|A_v|$')
ax.set_title(T('$I_{C1}$ = 1 mA, $R_C$ = 1 kΩ, $R_E$ = 500 Ω, $R_{SP}$ = 8 Ω, β = 100', '$I_{C1}$ = 1 mA, $R_C$ = 1 kΩ, $R_E$ = 500 Ω, $R_{SP}$ = 8 Ω, β = 100'), fontsize=9.5)
ax.grid(alpha=.25, which='both'); ax.legend(fontsize=9, frameon=False, loc='upper left'); ax.set_ylim(0, 20); clean(ax)
save_mpl(fig, str(OUT / f"e1-28-hoparlor-kazanc{SUF}.svg"))

# 4) EF kutuplaması: ayrık ve tümleşik
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
Q = Npn(d, (2.4, 2.6))
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot()); xb, yb = Q.base[0] - .8, Q.base[1]
d.add(elm.Resistor().at((xb, yb)).up(2.0).label('$R_1$', loc='top')); yt = yb + 2.0
d.add(elm.Resistor().at((xb, yb)).down(2.0).label('$R_2$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at(Q.collector).toy(yt)); d.add(elm.Line().at((xb, yt)).to((Q.collector[0] + .5, yt))); L(d, ((xb + Q.collector[0]) / 2, yt + .35), '$V_{CC}$')
d.add(elm.Line().at(Q.emitter).down(.4)); d.add(elm.Dot()); xe, ye = Q.emitter[0], Q.emitter[1] - .4
d.add(elm.Resistor().at((xe, ye)).down(1.6).label('$R_E$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((xe, ye)).right(.8)); d.add(elm.Dot(open=True)); L(d, (xe + 1.05, ye), '$v_{out}$', halign='left')
L(d, (xe + .95, ye - .5), '≈ $(V_{CC} - V_{BE})/2$', halign='left', color=GRN, fontsize=10)
L(d, (xb - .25, yb + .35), T('$V_{out}$ + $V_{BE}$', '$V_{out}$ + $V_{BE}$'), halign='right', color=GRN, fontsize=10)
L(d, (1.9, -1.6), T('(a) ayrık', '(a) discrete'), fontsize=11, color=GRY)
x0 = 8.2
Q = Npn(d, (x0, 2.6)); d.add(elm.Line().at(Q.base).left(.8)); oc(d, (Q.base[0] - .8, Q.base[1]), '$v_{in}$', 'right')
d.add(elm.Line().at(Q.collector).up(.8)); rail(d, Q.collector[0], Q.collector[1] + .8)
d.add(elm.Line().at(Q.emitter).down(.4)); d.add(elm.Dot()); xe, ye = Q.emitter[0], Q.emitter[1] - .4
d.add(elm.Line().at((xe, ye)).right(.8)); d.add(elm.Dot(open=True)); L(d, (xe + 1.05, ye), '$v_{out}$', halign='left')
d.add(elm.Line().at((xe, ye)).down(.4))
Q3 = Npn(d, (xe, ye - .4), 'collector')
d.add(elm.Ground().at(Q3.emitter))
d.add(elm.Line().at(Q3.base).left(.6)); d.add(elm.Battery().down().reverse().toy(Q3.emitter[1] - .35).label('$V_b$', loc='top')); d.add(elm.Ground())
L(d, (Q3.base[0] + 1.25, Q3.base[1] - .1), T('akım\nkaynağı', 'current\nsource'), halign='left', fontsize=10, color=COB)
L(d, (x0, -1.6), T('(b) tümleşik devrede', '(b) in an integrated circuit'), fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e1-28-ef-bias{SUF}.svg"))

# 5) Faydalı empedanslar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
def ac(d, xy):
    d.add(elm.Line().at(xy).left(.5)); L(d, (xy[0] - .55, xy[1]), 'AC', halign='right', fontsize=9, color=GRY)
# (a) bazdan: r_pi
Q = Npn(d, (1.0, 2.0)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Line().at(Q.collector).up(.6)); L(d, (Q.collector[0], Q.collector[1] + .9), '…', fontsize=10)
d.add(elm.Line().at(Q.base).left(.8)); d.add(elm.Dot(open=True)); d.add(elm.Arrow().at((Q.base[0] - .2, Q.base[1] + .4)).left(.8).color(ACC))
L(d, (1.4, -.9), '$r_\\pi$', color=ACC, fontsize=14)
# (b) kolektörden: r_o
x0 = 4.4
Q = Npn(d, (x0, 2.0)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Line().at(Q.base).left(.5)); L(d, (Q.base[0] - .55, Q.base[1]), 'AC', halign='right', fontsize=9, color=GRY)
d.add(elm.Line().at(Q.collector).up(.6)); d.add(elm.Dot(open=True)); d.add(elm.Arrow().at((Q.collector[0] + .35, Q.collector[1] + 1.2)).down(.7).color(ACC))
L(d, (x0 + .8, -.9), '$r_o$', color=ACC, fontsize=14)
# (c) emetörden: 1/g_m
x0 = 7.8
Q = Npn(d, (x0, 2.0)); d.add(elm.Line().at(Q.base).left(.5)); L(d, (Q.base[0] - .55, Q.base[1]), 'AC', halign='right', fontsize=9, color=GRY)
d.add(elm.Line().at(Q.collector).up(.6)); L(d, (Q.collector[0], Q.collector[1] + .9), '…', fontsize=10)
d.add(elm.Line().at(Q.emitter).down(.6)); d.add(elm.Dot(open=True)); d.add(elm.Arrow().at((Q.emitter[0] + .35, Q.emitter[1] - 1.2)).up(.7).color(ACC))
L(d, (x0 + .8, -.9), '$1/g_m$ ($V_A = \\infty$)', color=ACC, fontsize=12)
# (d) diyot bağlı
x0 = 11.4
Q = Npn(d, (x0, 2.0))
d.add(elm.Line().at(Q.collector).up(.4)); d.add(elm.Dot()); yc = Q.collector[1] + .4
d.add(elm.Line().at((Q.collector[0], yc)).left(Q.collector[0] - Q.base[0] + .3)); d.add(elm.Line().toy(Q.base[1])); d.add(elm.Line().right(.3))
d.add(elm.Line().at((Q.collector[0], yc)).up(.4)); d.add(elm.Dot(open=True))
d.add(elm.Ground().at(Q.emitter))
d.add(elm.Arrow().at((Q.collector[0] + .35, yc + 1.2)).down(.7).color(ACC))
L(d, (x0 + .8, -.9), '$1/g_m$', color=ACC, fontsize=14)
for x, t in ((1.4, T('(a) baza bakış', '(a) into the base')), (4.8, T('(b) kolektöre bakış', '(b) into the collector')), (8.6, T('(c) emetöre bakış', '(c) into the emitter')), (12.2, T('(d) diyot bağlı', '(d) diode-connected'))):
    L(d, (x, -1.6), t, fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-28-empedans{SUF}.svg"))

# 6) Quiz: emetörde diyot bağlı Q2
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = Npn(d, (1.0, 4.0)); L(d, (Q1.base[0] + 1.2, Q1.base[1] - .15), '$Q_1$', halign='left', fontsize=11)
d.add(elm.Line().at(Q1.base).left(.6)); oc(d, (Q1.base[0] - .6, Q1.base[1]), '$v_{in}$', 'right')
d.add(elm.Resistor().at(Q1.collector).up(1.6).label('$R_C$', loc='bottom')); rail(d, Q1.collector[0], Q1.collector[1] + 1.6)
d.add(elm.Line().at(Q1.collector).right(.8)); oc(d, (Q1.collector[0] + .8, Q1.collector[1]), '$v_{out}$')
d.add(elm.Resistor().at(Q1.emitter).down(1.6).label('$R_E$', loc='bottom'))
yq = Q1.emitter[1] - 1.6
Q2 = Npn(d, (Q1.emitter[0], yq), 'collector'); L(d, (Q2.base[0] + 1.2, Q2.base[1] - .15), '$Q_2$', halign='left', fontsize=11)
d.add(elm.Line().at((Q2.collector[0], yq)).left(Q2.collector[0] - Q2.base[0] + .3)); d.add(elm.Line().toy(Q2.base[1])); d.add(elm.Line().right(.3))
d.add(elm.Ground().at(Q2.emitter))
L(d, (3.9, 2.0), '≡', fontsize=22)
x0 = 5.6
Q = Npn(d, (x0, 4.0)); d.add(elm.Line().at(Q.base).left(.6)); oc(d, (Q.base[0] - .6, Q.base[1]), '$v_{in}$', 'right')
d.add(elm.Resistor().at(Q.collector).up(1.6).label('$R_C$', loc='bottom')); rail(d, Q.collector[0], Q.collector[1] + 1.6)
d.add(elm.Line().at(Q.collector).right(.8)); oc(d, (Q.collector[0] + .8, Q.collector[1]), '$v_{out}$')
d.add(elm.Resistor().at(Q.emitter).down(1.6).label('$R_E$', loc='bottom'))
d.add(elm.Resistor().down(1.6).label('$1/g_{m2}$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
save_sd(d, str(OUT / f"e1-28-quiz{SUF}.svg"))

# 7) npn CE → pnp dejenerasyonlu CE
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = Npn(d, (1.0, 1.2)); L(d, (Q1.base[0] + .3, Q1.base[1] - .6), '$Q_1$', halign='right', fontsize=11)
d.add(elm.Ground().at(Q1.emitter)); d.add(elm.Line().at(Q1.base).left(.6)); oc(d, (Q1.base[0] - .6, Q1.base[1]), '$v_{in}$', 'right')
d.add(elm.Resistor().at(Q1.collector).up(2.6).label('$R_{C1}$', loc='bottom')); yt = Q1.collector[1] + 2.6
d.add(elm.Line().at(Q1.collector).up(.6)); d.add(elm.Dot()); xx, yx = Q1.collector[0], Q1.collector[1] + .6; L(d, (xx - .3, yx), 'X', halign='right')
d.add(elm.Line().at((xx, yx)).right(2.6))
Q2 = Pnp(d, (xx + 2.6, yx)); L(d, (Q2.base[0] + 1.2, Q2.base[1] + .05), '$Q_2$', halign='left', fontsize=11)
d.add(elm.Resistor().at(Q2.emitter).up(yt - Q2.emitter[1]).label('$R_E$', loc='bottom'))
d.add(elm.Line().at((xx - .4, yt)).to((Q2.emitter[0] + .4, yt))); L(d, ((xx + Q2.emitter[0]) / 2, yt + .35), '$V_{CC}$')
d.add(elm.Resistor().at(Q2.collector).down(Q2.collector[1] - (Q1.emitter[1] - .0)).label('$R_{C2}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(Q2.collector).right(.8)); oc(d, (Q2.collector[0] + .8, Q2.collector[1]), '$v_{out}$')
d.add(elm.Arrow().at((xx + 1.5, yx - 1.0)).to((xx + 2.3, yx - .1)).color(ACC)); L(d, (xx + 1.5, yx - 1.35), '$r_{\\pi 2} + (\\beta+1)R_E$', color=ACC, fontsize=10.5)
save_sd(d, str(OUT / f"e1-28-pnp{SUF}.svg"))
