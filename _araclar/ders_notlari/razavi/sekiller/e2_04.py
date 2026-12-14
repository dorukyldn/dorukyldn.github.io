"""E2-04 şekilleri: kazancın I_D ve W ile ölçeklenmesi, girişin yanlışlıkla kaskod kapısına bağlanması, NMOS ve PMOS girişli CS, PMOS girişli kaskod kuvvetlendirici."""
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
PFet = lambda d, xy, a='gate': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a).reverse())
Npn = lambda d, xy, a='collector': d.add(elm.BjtNpn(circle=True).theta(0).at(xy).anchor(a))
Pnp = lambda d, xy, a='emitter': d.add(elm.BjtPnp(circle=True).theta(0).at(xy).anchor(a))
def bias(d, xy, lab):
    d.add(elm.Line().at(xy).left(.4)); L(d, (xy[0] - .5, xy[1]), lab, halign='right', fontsize=11)
def vin(d, xy):
    d.add(elm.Line().at(xy).left(.4)); d.add(elm.Dot(open=True)); L(d, (xy[0] - .6, xy[1]), '$V_{in}$', halign='right', fontsize=11, color=ACC)
def ncas(d, x, ytop, inp=True, labs=('$M_1$', '$M_2$')):
    """Üstte kaskod (M1), altta giriş (M2); ytop: M1 savağı."""
    M1 = Fet(d, (x, ytop), a='drain'); bias(d, M1.gate, '$V_{b1}$')
    M2 = Fet(d, (x, M1.source[1] - .5), a='drain'); d.add(elm.Line().at(M1.source).toy(M2.drain[1]))
    (vin if inp else (lambda d, xy: bias(d, xy, '$V_{b2}$')))(d, M2.gate); d.add(elm.Ground().at(M2.source))
    L(d, (x + .35, M1.drain[1] - .9), labs[0], halign='left', fontsize=11); L(d, (x + .35, M2.drain[1] - .9), labs[1], halign='left', fontsize=11)
    return M1, M2
def outd(d, xy, t='$V_{out}$', l=.9):
    d.add(elm.Dot().at(xy)); d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); L(d, (xy[0] + l + .2, xy[1]), t, halign='left', fontsize=11)
def isrc(d, xy, ytop):
    d.add(elm.Line().at(xy).up(.3)); d.add(elm.SourceI().up().toy(ytop - .1).reverse().label('$I_1$', loc='bottom')); rail(d, xy[0] - .6, xy[0] + .6, ytop)

def pcas(d, x, ytop, ybot, inp=False):
    """VDD'de M4 (alt PMOS), altında M3 (kaskod); M3 savağı ybot'a iner."""
    P4 = PFet(d, (x, ytop), a='source'); rail(d, x - .6, x + .6, ytop)
    (vin if inp else (lambda d, xy: bias(d, xy, '$V_{b4}$')))(d, P4.gate)
    P3 = PFet(d, (P4.drain[0], P4.drain[1] - .5), a='source'); d.add(elm.Line().at(P4.drain).toy(P3.source[1])); bias(d, P3.gate, '$V_{b3}$')
    d.add(elm.Line().at(P3.drain).toy(ybot))
    L(d, (x + .35, P4.source[1] - .9), '$M_4$', halign='left', fontsize=11); L(d, (x + .35, P3.source[1] - .9), '$M_3$', halign='left', fontsize=11)
    return P3, P4

# 1) Ölçekleme
fig, ax = plt.subplots(figsize=(6.2, 3.3)); a = np.logspace(np.log10(.25), np.log10(4), 100)
ax.loglog(a, 1 / a, color=ACC, lw=2, label=T('$I_D \\to a\\,I_D$ ($W$ sabit): $A_v \\propto 1/a$', '$I_D \\to a\\,I_D$ ($W$ fixed): $A_v \\propto 1/a$'))
ax.loglog(a, a, color=COB, lw=2, label=T('$W \\to a\\,W$ ($I_D$ sabit): $A_v \\propto a$', '$W \\to a\\,W$ ($I_D$ fixed): $A_v \\propto a$'))
ax.loglog(a, np.ones_like(a), color=GRY, lw=1.4, ls='--', label=T('ikisi birlikte: $W/I_D$ sabit', 'both together: $W/I_D$ fixed'))
for x in (.5, 2): ax.plot(x, 1 / x if x < 1 else x, 'o', color=GRN, ms=5)
ax.set_xlabel(T('ölçek çarpanı $a$', 'scale factor $a$')); ax.set_ylabel(T('$A_v$ / $A_{v0}$', '$A_v$ / $A_{v0}$')); ax.legend(frameon=False, fontsize=9, loc='upper center'); clean(ax)
ax.set_ylim(.2, 8); tk = [.25, .5, 1, 2, 4]
for f in (ax.set_xticks, ax.set_yticks): f(tk)
for f in (ax.set_xticklabels, ax.set_yticklabels): f([DEC(str(t)) for t in tk])
ax.minorticks_off(); ax.set_title(T('kaskod (ideal ya da kaskod yük): $A_v \\propto g_m^2 r_o^2 \\propto W / I_D$', 'cascode (ideal or cascode load): $A_v \\propto g_m^2 r_o^2 \\propto W / I_D$'), fontsize=10)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-04-olcek{SUF}.svg"))

# 2) Yanlış bağlantı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1, M2 = ncas(d, 1.6, 0); isrc(d, M1.drain, 2.4); outd(d, (M1.drain[0], M1.drain[1] + .3))
yb = M2.source[1] - 1.0; L(d, (1.8, yb), '$G_m \\approx g_{m2}$', fontsize=12); L(d, (1.8, yb - .7), T('(a) doğru', '(a) correct'), fontsize=10, color=GRY)
M1 = Fet(d, (7.6, 0), a='drain'); vin(d, M1.gate)
M2 = Fet(d, (7.6, M1.source[1] - .5), a='drain'); d.add(elm.Line().at(M1.source).toy(M2.drain[1])); bias(d, M2.gate, '$V_{b2}$'); d.add(elm.Ground().at(M2.source))
L(d, (7.95, M1.drain[1] - .9), '$M_1$', halign='left', fontsize=11); L(d, (7.95, M2.drain[1] - .9), '$M_2$', halign='left', fontsize=11)
isrc(d, M1.drain, 2.4); outd(d, (M1.drain[0], M1.drain[1] + .3))
L(d, (7.8, yb), '$G_m \\approx g_{m1} / (1 + g_{m1} r_{o2})$', fontsize=12); L(d, (7.8, yb - .7), T('(b) giriş yanlışlıkla kaskod kapısında', '(b) input mistakenly at the cascode gate'), fontsize=10, color=GRY)
M = Fet(d, (14.0, 0), a='drain'); vin(d, M.gate); d.add(elm.Resistor().at(M.source).down(1.8).label('$r_{o2}$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
d.add(elm.Line().at(M.drain).up(.4)); d.add(elm.Line().right(1.2)); d.add(elm.Line().down(1.0)); d.add(elm.Ground()); L(d, (M.drain[0] + 1.35, M.drain[1] - .1), '$I_{out}$ ↓', fontsize=11, color=COB, halign='left')
L(d, (14.35, M.drain[1] - .9), '$M_1$', halign='left', fontsize=11)
L(d, (14.0, yb - .7), T('(c) adım A: ağır dejenerasyon', '(c) step A: heavy degeneration'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-04-yanlis{SUF}.svg"))

# 3) NMOS ve PMOS girişli CS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2); YT = 2.6
M1 = Fet(d, (1.6, 0), a='drain'); vin(d, M1.gate); d.add(elm.Ground().at(M1.source))
P2 = PFet(d, (M1.drain[0], YT), a='source'); bias(d, P2.gate, '$V_b$'); d.add(elm.Line().at(P2.drain).toy(M1.drain[1])); rail(d, 1.0, 2.2, YT)
outd(d, (M1.drain[0], M1.drain[1] + .3)); L(d, (1.95, -.9), '$M_1$', halign='left', fontsize=11); L(d, (1.95, YT - .9), '$M_2$', halign='left', fontsize=11)
L(d, (1.8, -3.0), '$A_v = -g_{m1} (r_{o1} \\parallel r_{o2})$', fontsize=12); L(d, (1.8, -3.7), T('(a) NMOS giriş', '(a) NMOS input'), fontsize=10, color=GRY)
M1 = Fet(d, (8.4, 0), a='drain'); bias(d, M1.gate, '$V_b$'); d.add(elm.Ground().at(M1.source))
P2 = PFet(d, (M1.drain[0], YT), a='source'); vin(d, P2.gate); d.add(elm.Line().at(P2.drain).toy(M1.drain[1])); rail(d, 7.8, 9.0, YT)
outd(d, (M1.drain[0], M1.drain[1] + .3)); L(d, (8.75, -.9), '$M_1$', halign='left', fontsize=11); L(d, (8.75, YT - .9), '$M_2$', halign='left', fontsize=11)
L(d, (8.6, -3.0), '$A_v = -g_{m2} (r_{o1} \\parallel r_{o2})$', fontsize=12); L(d, (8.6, -3.7), T('(b) PMOS giriş', '(b) PMOS input'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-04-cs-np{SUF}.svg"))

# 4) NMOS ve PMOS girişli kaskod
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2); YT = 5.0
for x, pin, cap in ((1.6, False, T('(a) NMOS giriş: $A_v \\approx -g_{m2}(R_n \\parallel R_p)$', '(a) NMOS input: $A_v \\approx -g_{m2}(R_n \\parallel R_p)$')),
                    (9.0, True, T('(b) PMOS giriş: $A_v \\approx -g_{m4}(R_n \\parallel R_p)$', '(b) PMOS input: $A_v \\approx -g_{m4}(R_n \\parallel R_p)$'))):
    M1, M2 = ncas(d, x, 0, inp=not pin); P3, P4 = pcas(d, x, YT, M1.drain[1], inp=pin)
    outd(d, (M1.drain[0], M1.drain[1] + .4)); L(d, (x + .2, M2.source[1] - 1.1), cap, fontsize=11, color=GRY)
save_sd(d, str(OUT / f"e2-04-kaskod-np{SUF}.svg"))
