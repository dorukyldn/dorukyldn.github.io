"""E1-19 şekilleri: pnp küçük sinyal modeli, pnp'li devre ve eşdeğeri, iki transistörlü sınama devresi ve sadeleştirme, V→I→V dönüşümü, ortak emetörlü kuvvetlendiricinin gelişimi, kazanç tanımı."""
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
GRN = '#1f9e5a'; GRY = '#9a9a9a'
def clean(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
L = lambda d, xy, t, **k: d.add(elm.Label().at(xy).label(t, **k))

# 1) pnp küçük sinyal modeli = npn'inki (emetör üstte çizilmiş)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
P = d.add(elm.BjtPnp(circle=False).theta(0).at((1.4, 2.0)).anchor('base'))
d.add(elm.Line().at(P.base).left(.6)); L(d, (P.base[0] - .9, P.base[1]), 'B')
d.add(elm.Line().at(P.emitter).up(.5)); L(d, (P.emitter[0] + .35, P.emitter[1] + .5), 'E')
d.add(elm.Line().at(P.collector).down(.5)); L(d, (P.collector[0] + .35, P.collector[1] - .5), 'C')
d.add(elm.Arrow().at((3.6, 2.0)).right(1.0))
xe = 9.0; yE = 3.8; yC = .2
d.add(elm.Dot(open=True).at((5.4, 2.0))); L(d, (5.05, 2.0), 'B')
d.add(elm.Line().at((5.4, 2.0)).right(.8)); d.add(elm.Resistor().up(yE - 2.0).label('$r_\\pi$', loc='top'))
d.add(elm.Line().right(xe - 6.2))
L(d, (6.6, 2.35), '+'); L(d, (6.65, 2.9), '$v_\\pi$', halign='left'); L(d, (6.6, 3.5), '−')
d.add(elm.SourceControlledI().at((xe, yC)).up(yE - yC).label('$g_m v_\\pi$', loc='top', ofst=.15))
d.add(elm.Line().at((xe, yE)).right(1.6)); d.add(elm.Resistor().down(yE - yC).label('$r_o$', loc='bottom')); d.add(elm.Line().left(1.6))
d.add(elm.Line().at((xe, yE)).up(.4)); d.add(elm.Dot(open=True)); L(d, (xe + .35, yE + .5), 'E')
d.add(elm.Line().at((xe, yC)).down(.4)); d.add(elm.Dot(open=True)); L(d, (xe + .35, yC - .5), 'C')
save_sd(d, str(OUT / f"e1-19-pnp-ks{SUF}.svg"))

# 2) pnp'li örnek devre ve küçük sinyal eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
top = 6.0
P = d.add(elm.BjtPnp(circle=False).theta(0).at((2.6, 2.6)).anchor('base'))
d.add(elm.Resistor().at(P.emitter).toy(top).label('$R_E$', loc='bottom'))
d.add(elm.Resistor().at(P.collector).toy(0).label('$R_C$', loc='bottom'))
d.add(elm.Line().at(P.base).left(1.4))
d.add(elm.SourceSin().up(1.5).label('$v_{in}$', loc='bottom'))
d.add(elm.Battery().up().toy(top).label('$V_0$', loc='bottom'))
d.add(elm.Line().right(P.emitter[0] + 1.6 - (P.base[0] - 1.4)))
d.add(elm.Battery().down().reverse().toy(0).label('$V_1$', loc='bottom'))
d.add(elm.Line().left(1.6))
d.add(elm.Arrow().at((6.2, 3.0)).right(1.0))
x0 = 7.8; xE = x0 + 2.4
d.add(elm.Line().at((x0, top)).right(4.6)); d.add(elm.Line().at((xE, 0)).right(x0 + 4.6 - xE))
d.add(elm.Line().at((x0 + 4.6, 0)).up(top).label(T('$V_1$, $V_0$\n→ kısa', '$V_1$, $V_0$\n→ short'), loc='bottom', fontsize=10))
d.add(elm.SourceSin().at((x0, 3.6)).up(top - 3.6).label('$v_{in}$', loc='top'))
d.add(elm.Dot().at((x0, 3.6))); L(d, (x0 - .35, 3.4), 'B')
d.add(elm.Resistor().at((x0, 3.6)).right(xE - x0).label('$r_\\pi$', loc='top'))
L(d, (x0 + .3, 3.15), '+'); L(d, (x0 + 1.2, 3.1), '$v_\\pi$'); L(d, (xE - .3, 3.15), '−')
d.add(elm.Dot().at((xE, 3.6))); L(d, (xE + .25, 3.85), 'E')
d.add(elm.Resistor().at((xE, 3.6)).up(top - 3.6).label('$R_E$', loc='bottom'))
d.add(elm.SourceControlledI().at((xE, 1.2)).up(2.4).label('$g_m v_\\pi$', loc='top', ofst=.15))
d.add(elm.Line().at((xE, 3.6)).right(1.2)); d.add(elm.Resistor().down(2.4).label('$r_o$', loc='bottom')); d.add(elm.Line().left(1.2))
d.add(elm.Dot().at((xE, 1.2))); L(d, (xE - .3, 1.0), 'C')
d.add(elm.Resistor().at((xE, 1.2)).down(1.2).label('$R_C$', loc='bottom'))
save_sd(d, str(OUT / f"e1-19-ornek{SUF}.svg"))

# 3) İki transistörlü sınama devresi
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
top = 7.0
Q1 = d.add(elm.BjtNpn(circle=False).theta(0).at((2.6, 1.9)).anchor('base')); L(d, (Q1.base[0] + 1.4, Q1.base[1]), '$Q_1$')
Q2 = d.add(elm.BjtPnp(circle=False).theta(0).at((2.6, 5.1)).anchor('base')); L(d, (Q2.base[0] + 1.4, Q2.base[1]), '$Q_2$')
d.add(elm.Line().at(Q1.emitter).toy(0)); d.add(elm.Line().at(Q2.emitter).toy(top))
d.add(elm.Line().at(Q1.collector).toy(3.5)); d.add(elm.Line().at(Q2.collector).toy(3.5)); d.add(elm.Dot().at((Q1.collector[0], 3.5)))
d.add(elm.Line().at((Q1.collector[0], 3.5)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (Q1.collector[0] + 1.45, 3.5), '$v_{out}$')
d.add(elm.Line().at(Q1.base).left(1.0)); d.add(elm.Line().at(Q2.base).left(1.0)); d.add(elm.Line().at((1.6, Q1.base[1])).toy(Q2.base[1]))
d.add(elm.Dot().at((1.6, 3.5))); d.add(elm.Line().at((1.6, 3.5)).left(1.2))
d.add(elm.SourceSin().down(1.6).label('$v_{in}$', loc='top')); d.add(elm.Battery().down().reverse().toy(0).label('$V_1$', loc='top'))
d.add(elm.Line().right(Q1.emitter[0] + 2.6 - .4))
d.add(elm.Battery().up().toy(top).label('$V_2$', loc='bottom')); d.add(elm.Line().left(Q1.emitter[0] + 2.6 - Q2.emitter[0]))
save_sd(d, str(OUT / f"e1-19-sinama{SUF}.svg"))
# tam küçük sinyal eşdeğeri: hepsi düğümden toprağa
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
x0 = 0; yN = 3.6
d.add(elm.SourceSin().at((x0, 0)).up(yN).label('$v_{in}$', loc='top'))
d.add(elm.Line().at((x0, yN)).right(2.4)); d.add(elm.Dot().at((x0 + 1.2, yN))); d.add(elm.Dot().at((x0 + 2.4, yN))); L(d, (x0 + .6, yN + .35), 'B')
d.add(elm.Resistor().at((x0 + 1.2, yN)).down(yN).label('$r_{\\pi1}$', loc='bottom'))
d.add(elm.Resistor().at((x0 + 2.4, yN)).down(yN).label('$r_{\\pi2}$', loc='bottom'))
xo = x0 + 4.0
d.add(elm.Line().at((xo, yN)).right(6.0)); L(d, (xo + 3.0, yN + .4), '$v_{out}$')
for k, (el, lb) in enumerate(((elm.SourceControlledI, '$g_{m1}v_{\\pi1}$'), (elm.SourceControlledI, '$g_{m2}v_{\\pi2}$'), (elm.Resistor, '$r_{o1}$'), (elm.Resistor, '$r_{o2}$'))):
    d.add(el().at((xo + 2.0 * k, yN)).down(yN)); d.add(elm.Dot().at((xo + 2.0 * k, yN))); L(d, (xo + 2.0 * k, -.5), lb, fontsize=11)
d.add(elm.Line().at((x0, 0)).right(xo + 6.0 - x0))
L(d, (x0 + 1.8, -.5), '$v_{\\pi1} = v_{\\pi2}$', color=COB)
save_sd(d, str(OUT / f"e1-19-sinama-ks{SUF}.svg"))

# 4) V → I → V
fig, ax = plt.subplots(figsize=(7.0, 1.7)); ax.axis('off'); ax.set_xlim(0, 10); ax.set_ylim(0, 2)
for x, t, c in ((2.2, T('V → I\n(transistör, $g_m$)', 'V → I\n(transistor, $g_m$)'), COB), (5.9, T('I → V\n(direnç, $R_L$)', 'I → V\n(resistor, $R_L$)'), ACC)):
    ax.add_patch(plt.Rectangle((x, .3), 2.6, 1.4, fill=False, edgecolor=c, lw=2)); ax.text(x + 1.3, 1.0, t, ha='center', va='center', fontsize=10.5, color=c)
for x0_, x1_, t in ((.6, 2.2, '$v_{in}$'), (4.8, 5.9, '$i_c$'), (8.5, 9.9, '$v_{out}$')):
    ax.annotate('', (x1_, 1.0), (x0_, 1.0), arrowprops=dict(arrowstyle='->', lw=1.6)); ax.text((x0_ + x1_) / 2, 1.2, t, ha='center', fontsize=12)
save_mpl(fig, str(OUT / f"e1-19-v-i-v{SUF}.svg"))

# 5) Ortak emetörlüye giden yol
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
def ce(x0, bias, v1, cap):
    Q = d.add(elm.BjtNpn(circle=False).theta(0).at((x0 + 2.0, 2.4)).anchor('base'))
    d.add(elm.Line().at(Q.base).left(1.0))
    if bias:
        d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top')); d.add(elm.Battery().down().reverse().toy(0).label('$V_0$', loc='top'))
    else:
        d.add(elm.SourceSin().down().toy(0).label('$v_{in}$', loc='top'))
    d.add(elm.Line().at(Q.emitter).toy(0)); d.add(elm.Line().at((x0 + 1.0, 0)).right(Q.emitter[0] - x0 - 1.0 + 1.6))
    d.add(elm.Line().at(Q.collector).up(.4)); d.add(elm.Dot()); d.add(elm.Line().right(.6)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + .75, Q.collector[1] + .75), '$v_{out}$')
    if v1:
        d.add(elm.Resistor().at((Q.collector[0], Q.collector[1] + .4)).up(1.6).label('$R_L$', loc='top'))
        d.add(elm.Line().right(1.6)); d.add(elm.Battery().down().reverse().toy(0).label('$V_1$', loc='bottom'))
    else:
        d.add(elm.Line().at((Q.collector[0], Q.collector[1] + .4)).up(1.0)); d.add(elm.Line().right(1.6)); d.add(elm.Resistor().down().toy(0).label('$R_L$', loc='bottom'))
    L(d, (x0 + 2.4, -.7), cap, fontsize=11)
ce(0, False, False, T('(a) kutuplama yok', '(a) no bias'))
ce(5.2, True, False, T('(b) $I_{C0}$ için yol yok', '(b) no path for $I_{C0}$'))
ce(10.4, True, True, T('(c) ortak emetörlü', '(c) common emitter'))
save_sd(d, str(OUT / f"e1-19-ce-yol{SUF}.svg"))

# 6) Kazanç tanımı
fig, ax = plt.subplots(figsize=(6.2, 2.4)); t = np.linspace(0, 2, 400)
ax.plot(t, .2 * np.sin(2 * np.pi * t), color=COB, lw=2, label='$v_{in}$'); ax.plot(t, -1.0 * np.sin(2 * np.pi * t), color=ACC, lw=2, label='$v_{out}$ ($A_v = -5$)')
ax.axhline(0, color=GRY, lw=.8); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(T('zaman', 'time')); ax.set_ylim(-1.2, 1.7); ax.legend(frameon=False, fontsize=10, loc='upper center', ncol=2); clean(ax)
save_mpl(fig, str(OUT / f"e1-19-kazanc{SUF}.svg"))
