"""E1-27 şekilleri: emetör izleyici, küçük sinyal eşdeğeri, gerilim bölücü eşdeğeri, EF→CE ve EF→CB kaskatları, giriş ve çıkış empedansı, bazda seri direnç."""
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

def ef(d, x, y, rc=False, rcgray=False):
    """Bazı solda emetör izleyici; R_E emetörden toprağa. Q döner."""
    Q = d.add(elm.BjtNpn(circle=False).theta(0).at((x, y)).anchor('base'))
    if rc:
        r = d.add(elm.Resistor().at(Q.collector).up(1.6).label(T('$R_C$ (olsa da olmasa da)', '$R_C$ (present or not)') if rcgray else '$R_C$', loc='bottom', color=GRY if rcgray else None, fontsize=10 if rcgray else None))
        if rcgray: r.color(GRY)
        top = Q.collector[1] + 1.6
    else:
        d.add(elm.Line().at(Q.collector).up(.8)); top = Q.collector[1] + .8
    d.add(elm.Line().at((Q.collector[0] - .5, top)).right(1.0)); L(d, (Q.collector[0], top + .35), '$V_{CC}$')
    d.add(elm.Line().at(Q.emitter).down(.4)); d.add(elm.Dot())
    xe, ye = Q.emitter[0], Q.emitter[1] - .4
    d.add(elm.Resistor().at((xe, ye)).down(1.8).label('$R_E$', loc='bottom')); d.add(elm.Ground())
    return Q, (xe, ye)

# 1) Emetör izleyici
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q, (xe, ye) = ef(d, 2.0, 2.4)
d.add(elm.Line().at(Q.base).left(.9)); d.add(elm.Dot(open=True)); L(d, (Q.base[0] - 1.15, Q.base[1]), '$v_{in}$', halign='right', color=COB)
d.add(elm.Line().at((xe, ye)).right(1.2)); d.add(elm.Dot(open=True)); L(d, (xe + 1.45, ye), '$v_{out}$', halign='left', color=ACC)
L(d, (Q.base[0] + 1.25, Q.base[1] - .1), '$Q_1$', halign='left')
save_sd(d, str(OUT / f"e1-27-ef{SUF}.svg"))

# 2) Küçük sinyal eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(3).label('$v_{in}$', loc='top'))
d.add(elm.Line().right(1.2)); d.add(elm.Dot()); L(d, (1.2, 3.4), 'B')
d.add(elm.Resistor().right(3.0).label('$r_\\pi$', loc='top')); L(d, (1.55, 2.6), '+'); L(d, (2.7, 2.4), '$v_\\pi$'); L(d, (3.85, 2.6), '−')
d.add(elm.Dot()); L(d, (4.55, 2.7), 'E', halign='left')
d.add(elm.SourceControlledI().at((4.2, 5.6)).down(2.6).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
d.add(elm.Dot().at((4.2, 5.6))); L(d, (4.2, 5.95), T('C (AC toprak)', 'C (AC ground)'), fontsize=10, color=GRY)
re = d.add(elm.Resistor().at((4.2, 3)).down(3).label('$R_E$', loc='bottom'))
d.add(elm.CurrentLabel(top=False, ofst=.35, length=.6).at(re).label('$v_{out}/R_E$', fontsize=10))
d.add(elm.Line().at((4.2, 3)).right(1.4)); d.add(elm.Dot(open=True)); L(d, (5.9, 3), '$v_{out}$', halign='left', color=ACC)
d.add(elm.Line().at((0, 0)).right(4.2))
save_sd(d, str(OUT / f"e1-27-ks{SUF}.svg"))

# 3) Gerilim bölücü eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.SourceSin().at((0, 0)).up(2.4).label('$v_{in}$', loc='top', color=COB).color(COB))
d.add(elm.Resistor().right(2.4).label('$1/g_m$', loc='top', color=ACC).color(ACC)); d.add(elm.Dot())
d.add(elm.Resistor().down(2.4).label('$R_E$', loc='bottom')); d.add(elm.Line().left(2.4))
d.add(elm.Line().at((2.4, 2.4)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (3.7, 2.4), '$v_{out}$', halign='left')
L(d, (1.4, -.7), '$A_v = R_E/(R_E + 1/g_m)$', fontsize=11)
save_sd(d, str(OUT / f"e1-27-bolucu{SUF}.svg"))

# 4) EF → CE
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1, (xe, ye) = ef(d, 1.5, 3.0); L(d, (Q1.base[0] + 1.25, Q1.base[1] - .1), '$Q_1$', halign='left')
d.add(elm.Line().at(Q1.base).left(.8)); d.add(elm.Dot(open=True)); L(d, (Q1.base[0] - 1.05, Q1.base[1]), '$v_{in}$', halign='right')
L(d, (xe - .3, ye + .05), 'X', halign='right')
d.add(elm.Line().at((xe, ye)).right(1.6))
Q2 = d.add(elm.BjtNpn(circle=False).theta(0).anchor('base').at((xe + 1.6, ye))); L(d, (Q2.base[0] + 1.25, Q2.base[1] - .1), '$Q_2$', halign='left')
d.add(elm.Ground().at(Q2.emitter))
d.add(elm.Resistor().at(Q2.collector).up(1.6).label('$R_C$', loc='bottom'))
d.add(elm.Line().left(.5)); d.add(elm.Line().right(1.0)); L(d, (Q2.collector[0], Q2.collector[1] + 1.95), '$V_{CC}$')
d.add(elm.Line().at(Q2.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q2.collector[0] + 1.2, Q2.collector[1]), '$v_{out}$', halign='left')
d.add(elm.Arrow().at((xe + .9, ye - 1.0)).to((xe + 1.5, ye - .1)).color(ACC)); L(d, (xe + .9, ye - 1.35), '$r_{\\pi 2}$', color=ACC)
save_sd(d, str(OUT / f"e1-27-ef-ce{SUF}.svg"))

# 5) EF → CB
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1, (xe, ye) = ef(d, 1.5, 3.0); L(d, (Q1.base[0] + 1.25, Q1.base[1] - .1), '$Q_1$', halign='left')
d.add(elm.Line().at(Q1.base).left(.8)); d.add(elm.Dot(open=True)); L(d, (Q1.base[0] - 1.05, Q1.base[1]), '$v_{in}$', halign='right')
L(d, (xe - .3, ye + .05), 'X', halign='right')
d.add(elm.Line().at((xe, ye)).right(3.6))
Q2 = d.add(elm.BjtNpn(circle=False).theta(0).anchor('emitter').at((xe + 3.6, ye))); L(d, (Q2.base[0] + 1.3, Q2.base[1] - .3), '$Q_2$', halign='left')
d.add(elm.Line().at(Q2.base).left(.7)); d.add(elm.Dot(open=True)); L(d, (Q2.base[0] - .75, Q2.base[1] + .45), T('$V_0$ (sabit)', '$V_0$ (fixed)'), fontsize=10)
d.add(elm.Resistor().at(Q2.collector).up(1.4).label('$R_C$', loc='bottom'))
d.add(elm.Line().left(.5)); d.add(elm.Line().right(1.0)); L(d, (Q2.collector[0], Q2.collector[1] + 1.75), '$V_{CC}$')
d.add(elm.Line().at(Q2.collector).right(.9)); d.add(elm.Dot(open=True)); L(d, (Q2.collector[0] + 1.2, Q2.collector[1]), '$v_{out}$', halign='left')
d.add(elm.Arrow().at((xe + 2.8, ye - 1.0)).to((xe + 3.4, ye - .1)).color(ACC)); L(d, (xe + 2.8, ye - 1.35), '$1/g_{m2}$', color=ACC)
save_sd(d, str(OUT / f"e1-27-ef-cb{SUF}.svg"))

# 6) Giriş empedansı: R_C fark etmez
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q, (xe, ye) = ef(d, 2.4, 2.4, rc=True, rcgray=True)
d.add(elm.Line().at(Q.base).left(1.4)); d.add(elm.Dot(open=True))
d.add(elm.Arrow().at((Q.base[0] - .5, Q.base[1] + .5)).left(.8).color(ACC)); L(d, (Q.base[0] - 1.0, Q.base[1] + .95), '$R_{in}$', color=ACC)
L(d, (2.6, -1.7), '$R_{in} = r_\\pi + (\\beta+1)R_E$', fontsize=11, color=ACC)
save_sd(d, str(OUT / f"e1-27-rin{SUF}.svg"))

# 7) Çıkış empedansı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Ground().at((0, 0)))
d.add(elm.Line().at((0, 0)).up(3)); L(d, (-.35, 3.0), 'B ($v_{in}$ = 0)', halign='right', fontsize=10)
d.add(elm.Resistor().at((0, 3)).right(3.0).label('$r_\\pi$', loc='top')); L(d, (.35, 2.6), '+'); L(d, (1.5, 2.4), '$v_\\pi$'); L(d, (2.65, 2.6), '−')
d.add(elm.Dot())
d.add(elm.SourceControlledI().at((3.0, 5.6)).down(2.6).label('$g_m v_\\pi$', loc='bottom', ofst=.15))
L(d, (3.0, 5.95), T('C (AC toprak)', 'C (AC ground)'), fontsize=10, color=GRY)
d.add(elm.Line().at((3.0, 3)).right(1.8))
ix = d.add(elm.Line().right(.01)) if False else None
d.add(elm.Line().at((4.8, 3)).down(.4)); s = d.add(elm.SourceV().down(2.2).reverse().label('$v_X$', loc='bottom')); d.add(elm.Line().down(.4))
d.add(elm.CurrentLabel(top=True, ofst=.3, length=.6).at(d.add(elm.Line().at((3.0, 3)).right(.001)) if False else elm.Line().at((3.6, 3)).to((4.6, 3))).label('$i_X$')) if False else None
L(d, (4.1, 3.35), '$i_X$ →', fontsize=11)
d.add(elm.Line().at((4.8, 3)).right(1.6)); r = d.add(elm.Resistor().down(3).label(T('$R_E$ (paralel)', '$R_E$ (parallel)'), loc='bottom', color=GRY).color(GRY))
d.add(elm.Line().at((0, 0)).right(6.4))
L(d, (3.0, -.75), '$v_X/i_X \\approx 1/g_m$ ⇒ $R_{out} = (1/g_m) \\parallel R_E$', fontsize=11, color=ACC)
save_sd(d, str(OUT / f"e1-27-rout{SUF}.svg"))

# 8) Bazda seri direnç ve eşdeğeri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q, (xe, ye) = ef(d, 3.2, 2.4)
d.add(elm.Resistor().at(Q.base).left(2.0).label('$R_B$', loc='top', color=COB).color(COB)); d.add(elm.Dot(open=True)); L(d, (Q.base[0] - 2.25, Q.base[1]), '$v_{in}$', halign='right')
d.add(elm.Line().at((xe, ye)).right(1.0)); d.add(elm.Dot(open=True)); L(d, (xe + 1.25, ye), '$v_{out}$', halign='left')
L(d, (6.6, 1.2), '≡', fontsize=22)
x0 = 7.6
d.add(elm.SourceSin().at((x0, -1.0)).up(2.4).label('$v_{in}$', loc='top'))
d.add(elm.Resistor().right(3.0).label('$1/g_m + R_B/(\\beta+1)$', loc='top', color=ACC).color(ACC)); d.add(elm.Dot())
d.add(elm.Resistor().down(2.4).label('$R_E$', loc='bottom')); d.add(elm.Line().left(3.0))
d.add(elm.Line().at((x0 + 3.0, 1.4)).right(.9)); d.add(elm.Dot(open=True)); L(d, (x0 + 4.15, 1.4), '$v_{out}$', halign='left')
save_sd(d, str(OUT / f"e1-27-rb{SUF}.svg"))

# 9) R_B'nin etkisi (kendi hesabımız)
beta, IC, RE = 100, 1e-3, 1000.
gm = IC / VT; RB = np.linspace(0, 20e3, 300)
Av = RE / (RE + 1 / gm + RB / (beta + 1)); Ro = 1 / (1 / RE + 1 / (1 / gm + RB / (beta + 1)))
fig, ax = plt.subplots(figsize=(6.4, 3.0)); ax2 = ax.twinx()
ax.plot(RB / 1e3, Ro, color=ACC, lw=2); ax.set_ylabel('$R_{out}$ (Ω)', color=ACC)
ax2.plot(RB / 1e3, Av, color=COB, lw=2); ax2.set_ylabel('$A_v$', color=COB); ax2.set_ylim(.8, 1.0)
for rb in (0, 10e3):
    a = RE / (RE + 1 / gm + rb / (beta + 1)); r = 1 / (1 / RE + 1 / (1 / gm + rb / (beta + 1)))
    ax.plot(rb / 1e3, r, 'o', color=ACC); ax.text(rb / 1e3 + .4, r + 6, DEC(f'{r:.0f} Ω'), fontsize=9, color=ACC)
    ax2.plot(rb / 1e3, a, 'o', color=COB); ax2.text(rb / 1e3 + .4, a + .006, DEC(f'{a:.3f}'), fontsize=9, color=COB)
ax.set_xlabel(T('$R_B$ (kΩ)', '$R_B$ (kΩ)')); ax.set_ylim(0, 200); ax.grid(alpha=.25)
ax.set_title(T('$I_C$ = 1 mA, $R_E$ = 1 kΩ, β = 100', '$I_C$ = 1 mA, $R_E$ = 1 kΩ, β = 100'), fontsize=10)
for s in ('top',): ax.spines[s].set_visible(False); ax2.spines[s].set_visible(False)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e1-27-rb-etki{SUF}.svg"))
