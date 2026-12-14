"""E1-21 şekilleri: CE katını tanıma, mikrofon iç direnci ve giriş zayıflaması, giriş empedansı ölçümü, hoparlör yükü ve iki tasarım, Thevenin eşdeğeri ve çıkış empedansı, CE özeti."""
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

def ce(d, x, y, out=True, vin='$v_{in}$', rc='$R_C$'):
    """Sade gösterimle CE katı; Q döndürür."""
    Q = d.add(elm.BjtNpn(circle=False).theta(0).at((x, y)).anchor('base'))
    d.add(elm.Ground().at(Q.emitter))
    d.add(elm.Line().at(Q.base).left(1.0)); d.add(elm.SourceSin().down(1.0).label(vin, loc='top')); d.add(elm.Battery().down(1.2).reverse().label('$V_0$', loc='top')); d.add(elm.Ground())
    d.add(elm.Resistor().at(Q.collector).up(1.8).label(rc, loc='top'))
    d.add(elm.Line().left(.6)); d.add(elm.Line().right(1.2)); L(d, (Q.collector[0] + .9, Q.collector[1] + 2.15), '$V_{CC}$')
    if out:
        d.add(elm.Line().at(Q.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.2, Q.collector[1]), '$v_{out}$', halign='left')
    return Q

# 1) CE katını tanıma
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = ce(d, 2.0, 2.0)
L(d, (Q.base[0] - .2, Q.base[1] + .9), T('giriş → baz', 'input → base'), color=COB, fontsize=11, halign='right')
d.add(elm.Arrow().at((Q.base[0] - .9, Q.base[1] + .7)).to((Q.base[0] - .1, Q.base[1] + .1)).color(COB))
L(d, (Q.collector[0] + 1.3, Q.collector[1] - .7), T('çıkış ← kolektör', 'output ← collector'), color=ACC, fontsize=11, halign='left')
L(d, (Q.emitter[0] + 1.2, Q.emitter[1] + .2), T('emetör: ortak (AC toprak)', 'emitter: common (AC ground)'), color=GRY, fontsize=10, halign='left')
save_sd(d, str(OUT / f"e1-21-tanima{SUF}.svg"))

# 2) Mikrofon iç direnci: küçük sinyal eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(3).label('$v_{in}$', loc='top'))
d.add(elm.Resistor().right(2.0).label('$R_M$', loc='top', color=COB).color(COB)); d.add(elm.Line().right(.8)); d.add(elm.Dot()); L(d, (2.8, 3.4), 'B')
d.add(elm.Resistor().down(3).label('$r_\\pi$', loc='bottom')); L(d, (3.75, 2.55), '+'); L(d, (3.8, 1.5), '$v_\\pi$', halign='left'); L(d, (3.75, .45), '−')
d.add(elm.SourceControlledI().at((5.0, 3)).down(3).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Line().at((5.0, 3)).right(1.8)); d.add(elm.Dot()); d.add(elm.Resistor().down(3).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((6.8, 3)).up(.8)); d.add(elm.Dot(open=True)); L(d, (7.15, 3.85), '$v_{out}$', halign='left')
d.add(elm.Line().at((0, 0)).right(6.8))
d.add(elm.Line().at((-1.0, -.5)).to((-1.0, 4.2)).color(COB).linestyle(':')); d.add(elm.Line().at((-1.0, 4.2)).to((2.3, 4.2)).color(COB).linestyle(':'))
d.add(elm.Line().at((2.3, 4.2)).to((2.3, -.5)).color(COB).linestyle(':')); d.add(elm.Line().at((2.3, -.5)).to((-1.0, -.5)).color(COB).linestyle(':'))
L(d, (.65, -.9), T('mikrofon modeli', 'microphone model'), color=COB, fontsize=10)
save_sd(d, str(OUT / f"e1-21-mikrofon{SUF}.svg"))

# 3) Giriş zayıflaması: |A_v| / g_m R_C = r_pi / (r_pi + R_M)
fig, ax = plt.subplots(figsize=(6.4, 2.9))
RM = np.logspace(1, 5, 300)
for rpi, c, lb in ((2600, COB, T('$r_\\pi$ = 2,6 kΩ (1 mA, β = 100)', '$r_\\pi$ = 2.6 kΩ (1 mA, β = 100)')), (26000, GRN, T('$r_\\pi$ = 26 kΩ (0,1 mA)', '$r_\\pi$ = 26 kΩ (0.1 mA)'))):
    ax.semilogx(RM, rpi / (rpi + RM), color=c, lw=2, label=lb)
ax.axhline(.5, color=GRY, ls='--', lw=.8); ax.text(12, .53, T('yarı kazanç: $R_M = r_\\pi$', 'half gain: $R_M = r_\\pi$'), fontsize=9, color=GRY)
ax.plot(100, 2600 / 2700, 'o', color=ACC); ax.text(160, .72, DEC('100 Ω → 0.96'), fontsize=9, color=ACC)
ax.set_xlabel(T('mikrofon iç direnci $R_M$ (Ω)', 'microphone internal resistance $R_M$ (Ω)')); ax.set_ylabel('$r_\\pi/(r_\\pi + R_M)$')
ax.set_ylim(0, 1.05); ax.grid(alpha=.25, which='both'); ax.legend(fontsize=9, frameon=False, loc='lower left'); clean(ax)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:.2g}')))
save_mpl(fig, str(OUT / f"e1-21-zayiflama{SUF}.svg"))

# 4) Giriş empedansı ölçümü
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceV().at((0, 0)).up(3).label('$v_x$', loc='top'))
lx = d.add(elm.Line().right(2.0)); d.add(elm.CurrentLabel(top=True, reverse=False, ofst=.25, length=.6).at(lx).label('$i_x$'))
d.add(elm.Dot()); d.add(elm.Resistor().down(3).label('$r_\\pi$', loc='top')); L(d, (2.35, 2.55), '+'); L(d, (2.4, 1.5), '$v_\\pi$', halign='left'); L(d, (2.35, .45), '−')
d.add(elm.SourceControlledI().at((4.2, 3)).down(3).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Line().at((4.2, 3)).right(1.8)); d.add(elm.Resistor().down(3).label('$R_C$', loc='bottom'))
d.add(elm.Line().at((0, 0)).right(6.0))
d.add(elm.Arrow().at((1.0, 4.1)).to((2.0, 3.2)).color(ACC)); L(d, (.9, 4.35), '$R_{in} = v_x/i_x = r_\\pi$', color=ACC, halign='right')
save_sd(d, str(OUT / f"e1-21-rin{SUF}.svg"))

# 5) Hoparlör yükü: iki tasarım
VT = .026
des = [(1e-3, 1000.0), (10e-3, 100.0)]
fig, ax = plt.subplots(figsize=(6.4, 2.9))
xs = np.arange(2); w = .36
a0 = [ic / VT * rc for ic, rc in des]; a1 = [ic / VT * (rc * 8 / (rc + 8)) for ic, rc in des]
b0 = ax.bar(xs - w / 2, a0, w, color=GRY, label=T('hoparlörsüz', 'no speaker'))
b1 = ax.bar(xs + w / 2, a1, w, color=ACC, label=T('8 Ω hoparlörle', 'with 8 Ω speaker'))
for b, v in list(zip(b0, a0)) + list(zip(b1, a1)): ax.text(b.get_x() + b.get_width() / 2, v + 1, DEC(f'{v:.2f}' if v < 10 else f'{v:.0f}'), ha='center', fontsize=9.5)
ax.set_xticks(xs); ax.set_xticklabels([T('A: 1 mA, 1 kΩ\n$R_{out}$ = 1 kΩ', 'A: 1 mA, 1 kΩ\n$R_{out}$ = 1 kΩ'), T('B: 10 mA, 100 Ω\n$R_{out}$ = 100 Ω', 'B: 10 mA, 100 Ω\n$R_{out}$ = 100 Ω')])
ax.set_ylabel('|$A_v$|'); ax.set_ylim(0, 52); ax.legend(fontsize=9, frameon=False, loc='upper center'); clean(ax)
save_mpl(fig, str(OUT / f"e1-21-hoparlor{SUF}.svg"))

# 6) Thevenin eşdeğeri ve hoparlör
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceV().at((0, 0)).up(3).label('$-g_m R_C\\, v_{in}$', loc='top'))
d.add(elm.Resistor().right(2.4).label('$R_{out} = R_C$', loc='top', color=ACC).color(ACC)); d.add(elm.Dot(open=True))
d.add(elm.Line().right(1.4)); d.add(elm.Resistor().down(3).label('$R_{SP}$', loc='top', color=COB).color(COB)); L(d, (4.25, 2.5), '+'); L(d, (4.3, 1.5), '$v_{SP}$', halign='left'); L(d, (4.25, .5), '−')
d.add(elm.Line().left(3.8))
L(d, (1.2, -.6), T('kuvvetlendiricinin Thevenin eşdeğeri', 'Thevenin equivalent of the amplifier'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e1-21-thevenin{SUF}.svg"))

# 7) Çıkış empedansı hesabı: v_in = 0
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Line().at((0, 0)).up(3)); L(d, (-.2, 1.5), T('$v_{in}$ = 0\n(kısa)', '$v_{in}$ = 0\n(short)'), halign='right', fontsize=10, color=GRY)
d.add(elm.Line().right(1.6)); d.add(elm.Resistor().down(3).label('$r_\\pi$', loc='top')); L(d, (1.9, 2.3), '$v_\\pi$ = 0', halign='left', fontsize=10)
d.add(elm.Line().at((1.6, 3)).right(2.8)); d.add(elm.SourceControlledI().at((4.4, 3)).down(3).label('$g_m v_\\pi$ = 0', loc='top', ofst=.15).color(GRY))
d.add(elm.Line().at((4.4, 3)).right(2.4)); d.add(elm.Resistor().down(3).color(ACC).label('$r_o$', loc='top', color=ACC).linestyle('--'))
d.add(elm.Line().at((6.8, 3)).right(1.6)); d.add(elm.Resistor().down(3).label('$R_C$', loc='top'))
lx = d.add(elm.Line().at((8.4, 3)).right(1.6)); d.add(elm.CurrentLabel(top=True, reverse=True, ofst=.25, length=.6).at(lx).label('$i_x$'))
d.add(elm.SourceV().down(3).reverse().label('$v_x$', loc='bottom'))
d.add(elm.Line().left(10.0))
L(d, (5.0, -.6), '$R_{out} = v_x/i_x = R_C \\parallel r_o$', color=ACC)
save_sd(d, str(OUT / f"e1-21-rout{SUF}.svg"))

# 8) CE özeti
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = ce(d, 2.0, 2.0, out=False)
d.add(elm.Line().at(Q.collector).right(1.6)); d.add(elm.Dot(open=True)); L(d, (Q.collector[0] + 1.9, Q.collector[1]), '$v_{out}$', halign='left')
d.add(elm.Arrow().at((Q.base[0] - .6, Q.base[1] + 1.1)).to((Q.base[0] - .05, Q.base[1] + .05)).color(COB)); L(d, (Q.base[0] - .65, Q.base[1] + 1.35), '$R_{in} = r_\\pi$', color=COB, halign='right')
d.add(elm.Arrow().at((Q.collector[0] + 1.6, Q.collector[1] - 1.0)).to((Q.collector[0] + .9, Q.collector[1] - .05)).color(ACC)); L(d, (Q.collector[0] + 1.7, Q.collector[1] - 1.2), '$R_{out} = R_C \\parallel r_o$', color=ACC, halign='left')
L(d, (Q.collector[0] + 1.7, Q.collector[1] - 2.0), '$A_v = -g_m (R_C \\parallel r_o)$', halign='left')
save_sd(d, str(OUT / f"e1-21-ozet{SUF}.svg"))
