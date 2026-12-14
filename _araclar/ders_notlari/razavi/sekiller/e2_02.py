"""E2-02 şekilleri: bipolar dejenere ve kaskod akım kaynağı, MOS–bipolar karma kaskodlar, n ve p tipi (kaskod) akım kaynakları, genel devrenin geçiş iletkenliği G_m ve A_v = −G_m R_out yöntemi, CE örneği."""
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
from schemdraw import dsp
k1 = 100e-6 * 10; vth = .5
Fet = lambda d, xy, a='gate': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a).reverse())
def vdd(d, xy, t='$V_{DD}$'):
    d.add(elm.Line().at((xy[0] - .5, xy[1])).right(1.0).linewidth(3)); L(d, (xy[0] + .6, xy[1] + .05), t, halign='left')
def inp(d, M, sin=True, lbl='$V_0$'):
    d.add(elm.Line().at(M.gate).left(.9))
    if sin: d.add(elm.SourceSin().down(1.2).label('$v_{in}$', loc='top', color=ACC).color(ACC))
    d.add(elm.Battery().down(1.0).reverse().label(lbl, loc='top')); d.add(elm.Ground())
def outp(d, xy, t='$V_{out}$', l=1.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left')

# 1) Dejenere CS ve küçük sinyal modeli
def rail(d, x1, x2, y, t='$V_{DD}$'):
    d.add(elm.Line().at((x1, y)).tox(x2).linewidth(3)); L(d, (x2 + .15, y + .05), t, halign='left')
import matplotlib.pyplot as plt
OA = lambda d, xy, a='in1', flip=False: d.add((elm.Opamp(leads=True).right().flip() if flip else elm.Opamp(leads=True).right()).anchor(a).at(xy))
def vbat(d, xy, lab, l=.9, h=1.4):
    d.add(elm.Line().at(xy).left(l)); d.add(elm.Battery().down(h).reverse().label(lab, loc='top')); d.add(elm.Ground())
def test(d, xy, h=2.2, w=1.4):
    """Üstteki düğüme V_A test kaynağı ve I_A oku."""
    d.add(elm.Line().at(xy).up(.6)); d.add(elm.Line().right(w)); top = d.here
    d.add(elm.Battery().down(h).label('$V_A$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
    L(d, (xy[0] + .7, xy[1] + .95), '$I_A$ ↓', fontsize=11, color=COB)
PFet = lambda d, xy, a='gate': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a).reverse())
Npn = lambda d, xy, a='collector': d.add(elm.BjtNpn(circle=True).theta(0).at(xy).anchor(a))
Pnp = lambda d, xy, a='emitter': d.add(elm.BjtPnp(circle=True).theta(0).at(xy).anchor(a))
def bbat(d, xy, lab, l=.6, h=1.2):
    d.add(elm.Line().at(xy).left(l)); d.add(elm.Battery().down(h).reverse().label(lab, loc='top')); d.add(elm.Ground())
def outn(d, xy, t='$R_{out}$'):
    d.add(elm.Line().at(xy).up(.5)); d.add(elm.Dot(open=True)); L(d, (xy[0] + .25, xy[1] + .75), t, halign='left', fontsize=11, color=COB)

# 1) Bipolar dejenere ve kaskod
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (1.4, 0)); bbat(d, Q.base, '$V_{b1}$'); outn(d, Q.collector)
d.add(elm.Resistor().at(Q.emitter).down(1.6).label('$R_E$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
L(d, (Q.collector[0] + .4, Q.collector[1] - .7), '$Q_1$', halign='left')
L(d, (1.0, -4.7), '$(1 + g_m r_o)(R_E \\parallel r_\\pi) + r_o$', fontsize=11)
Q1 = Npn(d, (7.4, 0)); bbat(d, Q1.base, '$V_{b1}$', l=1.2); outn(d, Q1.collector)
Q2 = Npn(d, (Q1.emitter[0], Q1.emitter[1] - .5)); d.add(elm.Line().at(Q1.emitter).toy(Q2.collector[1])); bbat(d, Q2.base, '$V_{b2}$', l=.5, h=.9); d.add(elm.Ground().at(Q2.emitter))
L(d, (Q1.collector[0] + .4, Q1.collector[1] - .7), '$Q_1$', halign='left'); L(d, (Q2.collector[0] + .4, Q2.collector[1] - .7), '$Q_2$', halign='left')
L(d, (7.2, -4.7), '$(1 + g_{m1} r_{o1})(r_{o2} \\parallel r_{\\pi 1}) + r_{o1}$', fontsize=11)
L(d, (1.0, -5.4), T('(a) dejenere', '(a) degenerated'), fontsize=10, color=GRY); L(d, (7.2, -5.4), T('(b) kaskod', '(b) cascode'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-02-bjt{SUF}.svg"))

# 2) Karma kaskodlar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = Fet(d, (1.6, 0), a='drain'); vbat(d, M1.gate, '$V_{b1}$', l=1.2, h=1.0); outn(d, M1.drain, '$R_{out,A}$')
Q2 = Npn(d, (M1.source[0], M1.source[1] - .5)); d.add(elm.Line().at(M1.source).toy(Q2.collector[1])); bbat(d, Q2.base, '$V_{b2}$', l=.5, h=.9); d.add(elm.Ground().at(Q2.emitter))
L(d, (M1.drain[0] + .4, M1.drain[1] - .9), '$M_1$', halign='left'); L(d, (Q2.collector[0] + .4, Q2.collector[1] - .7), '$Q_2$', halign='left')
L(d, (1.4, -5.1), '$\\approx g_{m1} r_{o1}\\, r_{o2}$', fontsize=12); L(d, (1.4, -5.8), '(A)', fontsize=10, color=GRY)
Q1 = Npn(d, (8.2, 0)); bbat(d, Q1.base, '$V_{b1}$', l=1.2); outn(d, Q1.collector, '$R_{out,B}$')
M2 = Fet(d, (Q1.emitter[0], Q1.emitter[1] - .5), a='drain'); d.add(elm.Line().at(Q1.emitter).toy(M2.drain[1])); vbat(d, M2.gate, '$V_{b2}$', l=.5, h=.9); d.add(elm.Ground().at(M2.source))
L(d, (Q1.collector[0] + .4, Q1.collector[1] - .7), '$Q_1$', halign='left'); L(d, (M2.drain[0] + .4, M2.drain[1] - .9), '$M_2$', halign='left')
L(d, (8.0, -5.1), '$\\approx g_{mQ1} r_{oQ1}\\,(r_{oM2} \\parallel r_{\\pi 1})$', fontsize=12); L(d, (8.0, -5.8), '(B)', fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-02-karma{SUF}.svg"))

# 3) n ve p tipi akım kaynakları, p tipi kaskodlar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
d.add(elm.Line().at((0, 1.2)).right(1.6)); L(d, (.8, 1.55), T('devre', 'circuit'), fontsize=10, color=GRY)
d.add(elm.Dot().at((.8, 1.2))); d.add(elm.SourceI().at((.8, 1.2)).down(1.8).label(T('n tipi', 'n-type'), loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
rail(d, 2.6, 4.4, 3.2); d.add(elm.SourceI().at((3.5, 3.2)).down(1.8).label(T('p tipi', 'p-type'), loc='bottom', color=ACC).color(ACC)); d.add(elm.Dot())
d.add(elm.Line().at((2.6, 1.4)).right(1.8)); L(d, (3.5, 1.0), T('devre', 'circuit'), fontsize=10, color=GRY)
# PMOS kaskod
P2 = PFet(d, (7.2, 2.2), a='source'); rail(d, 6.6, 8.4, P2.source[1] + .0) if False else None
d.add(elm.Line().at(P2.source).up(.3)); rail(d, P2.source[0] - .6, P2.source[0] + .8, P2.source[1] + .3)
P1 = PFet(d, (P2.drain[0], P2.drain[1] - .5), a='source'); d.add(elm.Line().at(P2.drain).toy(P1.source[1]))
d.add(elm.Line().at(P1.drain).down(.4)); d.add(elm.Dot(open=True)); L(d, (P1.drain[0] + .25, P1.drain[1] - .7), '$R_{out}$', halign='left', fontsize=11, color=COB)
d.add(elm.Line().at(P2.gate).left(.4)); L(d, (P2.gate[0] - .5, P2.gate[1]), '$V_{b2}$', halign='right', fontsize=11)
d.add(elm.Line().at(P1.gate).left(.4)); L(d, (P1.gate[0] - .5, P1.gate[1]), '$V_{b1}$', halign='right', fontsize=11)
L(d, (P2.source[0] + .4, P2.source[1] - .8), '$M_2$', halign='left'); L(d, (P1.source[0] + .4, P1.source[1] - .8), '$M_1$', halign='left')
# PNP kaskod
X0 = 11.4; Qa = Pnp(d, (X0, 2.6)); d.add(elm.Line().at(Qa.emitter).up(.2)); rail(d, X0 - .4, X0 + 1.2, Qa.emitter[1] + .2, '$V_{CC}$')
Qb = Pnp(d, (Qa.collector[0], Qa.collector[1] - .5)); d.add(elm.Line().at(Qa.collector).toy(Qb.emitter[1]))
d.add(elm.Line().at(Qb.collector).down(.4)); d.add(elm.Dot(open=True)); L(d, (Qb.collector[0] + .25, Qb.collector[1] - .7), '$R_{out}$', halign='left', fontsize=11, color=COB)
d.add(elm.Line().at(Qa.base).left(.4)); L(d, (Qa.base[0] - .5, Qa.base[1]), '$V_{b2}$', halign='right', fontsize=11)
d.add(elm.Line().at(Qb.base).left(.4)); L(d, (Qb.base[0] - .5, Qb.base[1]), '$V_{b1}$', halign='right', fontsize=11)
L(d, (2.2, -3.0), T('(a) n ve p tipi', '(a) n- and p-type'), fontsize=10, color=GRY); L(d, (7.0, -3.0), T('(b) PMOS kaskod', '(b) PMOS cascode'), fontsize=10, color=GRY); L(d, (11.4, -3.0), T('(c) pnp kaskod', '(c) pnp cascode'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-02-ptipi{SUF}.svg"))

# 4) G_m ve R_out ile kazanç
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
def kutu(d, x, lab):
    B = d.add(dsp.Box(w=2.6, h=1.6).at((x, 0)).anchor('W').label(T('doğrusal\ndevre', 'linear\ncircuit'), fontsize=10))
    L(d, (x + 1.3, 1.3), lab, fontsize=11, color=GRY); return B
B = kutu(d, 1.6, T('(a) adım A: $G_m$', '(a) step A: $G_m$'))
d.add(elm.Line().at(B.W).left(.8)); d.add(elm.SourceSin().down(1.6).label('$V_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at(B.E).right(1.0)); d.add(elm.Line().down(1.6)); d.add(elm.Ground())
L(d, (B.E[0] + 1.25, B.E[1] - .8), '$I_{out}$ ↓', fontsize=11, color=COB, halign='left')
L(d, (B.E[0] + .1, -2.8), '$G_m = I_{out} / V_{in}$', fontsize=12)
B = kutu(d, 9.4, T('(b) adım B: $R_{out}$', '(b) step B: $R_{out}$'))
d.add(elm.Line().at(B.W).left(.8)); d.add(elm.Line().down(1.6)); d.add(elm.Ground())
d.add(elm.Line().at(B.E).right(1.4)); d.add(elm.SourceSin().down(1.6).label('$V_X$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
L(d, (B.E[0] + .7, B.E[1] + .35), '$I_X$ ←', fontsize=11, color=COB)
L(d, (B.E[0] + .1, -2.8), '$R_{out} = V_X / I_X$', fontsize=12)
L(d, (9.0, -3.9), '$A_v = V_{out}/V_{in} = -G_m R_{out}$', fontsize=14, color=COB)
save_sd(d, str(OUT / f"e2-02-gm{SUF}.svg"))

# 5) CE örneği
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (2.0, 0)); d.add(elm.Line().at(Q.base).left(.6)); d.add(elm.SourceSin().down(1.6).label('$V_{in}$', loc='top', color=ACC).color(ACC)); d.add(elm.Ground()); d.add(elm.Ground().at(Q.emitter))
d.add(elm.Line().at(Q.collector).up(.4)); d.add(elm.Dot()); C = d.here
d.add(elm.Line().right(1.4)); d.add(elm.Line().down(1.8)); d.add(elm.Ground()); L(d, (C[0] + 1.55, C[1] - .9), '$I_{out}$ ↓', fontsize=11, color=COB, halign='left')
d.add(elm.Line().at(C).up(.3)); d.add(elm.Resistor().up(1.2).label('$R_C$', loc='bottom')); d.add(elm.Ground().theta(180))
L(d, (1.6, -2.9), '$G_m = g_m$', fontsize=12); L(d, (1.6, -3.6), T('(a) çıkış AC kısa devre', '(a) output AC-shorted'), fontsize=10, color=GRY)
Q = Npn(d, (8.6, 0)); d.add(elm.Line().at(Q.base).left(.6)); d.add(elm.Ground()); d.add(elm.Ground().at(Q.emitter))
d.add(elm.Line().at(Q.collector).up(.4)); d.add(elm.Dot()); C = d.here
d.add(elm.Line().right(1.0)); d.add(elm.Dot(open=True)); L(d, (C[0] + 1.2, C[1]), '$R_{out} = r_o \\parallel R_C$', fontsize=11, color=COB, halign='left')
d.add(elm.Line().at(C).up(.3)); d.add(elm.Resistor().up(1.2).label('$R_C$', loc='bottom')); d.add(elm.Ground().theta(180))
L(d, (9.2, -2.9), '$A_v = -g_m (r_o \\parallel R_C)$', fontsize=12); L(d, (9.2, -3.6), T('(b) giriş sıfır, $R_{out}$', '(b) input zeroed, $R_{out}$'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-02-ce{SUF}.svg"))

# 6) Karma kaskod karşılaştırması: beta'ya göre
fig, ax = plt.subplots(figsize=(6.4, 3.4)); I = .5e-3; VT = .026; ro = 20e3; gmM = 2 * I / .2; gmB = I / VT
b = np.linspace(20, 400, 300); rpi = b / gmB
RA = (1 + gmM * ro) * ro + ro; RB = (1 + gmB * ro) * (ro * rpi / (ro + rpi)) + ro
ax.plot(b, np.full_like(b, RA / 1e6), color=ACC, lw=2, label=T('(A) MOS kaskod, BJT altta', '(A) MOS cascode, BJT below'))
ax.plot(b, RB / 1e6, color=COB, lw=2, label=T('(B) BJT kaskod, MOS altta', '(B) BJT cascode, MOS below'))
ax.set_xlabel('β'); ax.set_ylabel('$R_{out}$ (MΩ)'); ax.legend(frameon=False, fontsize=9, loc='lower right'); clean(ax)
ax.set_title(DEC(T('$I$ = 0,5 mA, $r_o$ = 20 kΩ; $g_{m,MOS}$ = 5 mS, $g_{m,BJT}$ = 19,2 mS', '$I$ = 0.5 mA, $r_o$ = 20 kΩ; $g_{m,MOS}$ = 5 mS, $g_{m,BJT}$ = 19.2 mS')), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-02-karsilastirma{SUF}.svg"))
i = np.argmin(abs(RB - RA)); print('kesisim beta', b[i], RA, RB[np.argmin(abs(b-100))])
