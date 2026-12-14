"""Razavi Elektronik 2, Ders 42: geri besleme katsayisinin hesabi ve tam analiz ornekleri"""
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

NF = lambda d, xy, a='drain': d.add(elm.AnalogNFet().theta(0).at(xy).anchor(a))  # kapı sağda
PFr = lambda d, xy, a='source': d.add(elm.AnalogPFet().theta(0).at(xy).anchor(a))  # kapı sağda
lab = lambda d, xy, t, h='left', c=None, fs=11: L(d, xy, t, halign=h, fontsize=fs, **({'color': c} if c else {}))
def iref(d, xy, ytop, t='$I_{ref}$'):
    d.add(elm.SourceI().at(xy).up().toy(ytop).reverse().label(t, loc='bottom', color=GRN).color(GRN)); rail(d, xy[0] - .6, xy[0] + .6, ytop)
def ndiode(d, x, y=0, name='$M_1$'):
    """Kapısı sağda diyot bağlı NMOS; savak düğümü Dn = (x, y+.5)."""
    M = NF(d, (x, y)); d.add(elm.Ground().at(M.source)); lab(d, (x - .35, y - .9), name, 'right')
    d.add(elm.Line().at(M.drain).up(.5)); Dn = d.here; d.add(elm.Dot())
    gx = M.gate[0] + .4; d.add(elm.Line().at(M.gate).tox(gx)); d.add(elm.Line().toy(Dn[1])); d.add(elm.Line().tox(x))
    d.add(elm.Dot().at((gx, M.gate[1]))); return M, Dn, gx

Nr = lambda d, xy, a='collector': d.add(elm.BjtNpn(circle=True).theta(0).at(xy).anchor(a).reverse())  # baz sağda

VCC, RC, IEE, VT = 3.0, 1e3, .5e-3, .026   # VARSAYIM (kendi notumuz)

def F(a):
    clean(a)
    if LANG == 'tr':
        a.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}'))); a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: DEC(f'{v:g}')))
dv = np.linspace(-.25, .25, 1001)                     # V
K, ISS, RD, VTH = 10e-3, 1e-3, 1e3, .4    # VARSAYIM: k = μnCox W/L (A/V²)
DVM = np.sqrt(2 * ISS / K)
def did(dv, valid=True):
    x = np.asarray(dv, float); r = .5 * K * x * np.sqrt(np.clip(4 * ISS / K - x**2, 0, None))
    return np.where(np.abs(x) <= DVM, r, np.sign(x) * ISS) if valid else r
def mospair(d, x0, mode='denge', W=3.0):
    YT = 2.6; M1 = Fet(d, (x0, 0), a='drain'); M2 = NF(d, (x0 + W, 0))
    d.add(elm.Resistor().at(M1.drain).up().toy(YT).label('$R_D$', loc='top')); d.add(elm.Resistor().at(M2.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, x0 - .6, x0 + W + .6, YT)
    for M, s, o in ((M1, -1, 'X'), (M2, 1, 'Y')):
        d.add(elm.Dot().at(M.drain)); d.add(elm.Line().at(M.drain).right(.5) if s > 0 else elm.Line().at(M.drain).left(.5)); d.add(elm.Dot(open=True)); lab(d, (M.drain[0] + .7 * s, M.drain[1]), o, 'left' if s > 0 else 'right')
    lab(d, (x0 + .25, -1.2), '$M_1$'); lab(d, (x0 + W - .25, -1.2), '$M_2$', 'right')
    P = (x0 + W / 2, M1.source[1] - .4)
    d.add(elm.Line().at(M1.source).toy(P[1])); d.add(elm.Line().tox(M2.source[0])); d.add(elm.Line().toy(M2.source[1])); d.add(elm.Dot().at(P)); lab(d, (P[0] + .2, P[1] + .3), 'P', fs=10)
    d.add(elm.SourceI().at(P).down(1.3).label('$I_{SS}$', loc='bottom')); d.add(elm.Ground())
    if mode == 'denge':
        xl = M1.gate[0] - .4; d.add(elm.Line().at(M1.gate).tox(xl)); d.add(elm.Dot())
        d.add(elm.Line().at((xl, M1.gate[1])).left(.6)); d.add(elm.Battery().down(1.4).reverse().label('$V_{CM,in}$', loc='top')); d.add(elm.Ground())
        yb = P[1] - 2.3; d.add(elm.Line().at((xl, M1.gate[1])).toy(yb)); d.add(elm.Line().tox(M2.gate[0] + .4)); d.add(elm.Line().toy(M2.gate[1])); d.add(elm.Line().tox(M2.gate[0]))
        lab(d, (x0 + .12, .5), '$I_{SS}/2$ ↓', c=COB, fs=10); lab(d, (x0 + W - .12, .5), '$I_{SS}/2$ ↓', 'right', c=COB, fs=10)
    else:
        d.add(elm.Line().at(M1.gate).left(.4)); d.add(elm.Dot(open=True)); lab(d, (M1.gate[0] - .6, M1.gate[1]), '$V_{in1}$', 'right', c=ACC)
        d.add(elm.Line().at(M2.gate).right(.4)); d.add(elm.Dot(open=True)); lab(d, (M2.gate[0] + .6, M2.gate[1]), '$V_{in2}$', c=ACC)
        if mode == 'kesim':
            lab(d, (x0 + .12, .5), '$I_{SS}$ ↓', c=COB, fs=10); lab(d, (x0 + W - .12, .5), '→ 0', 'right', c=ACC, fs=10)
            lab(d, (x0 - .5, -2.0), '$V_{GS1} = \\sqrt{2I_{SS}/k} + V_{TH}$', 'right', c=GRY, fs=10); lab(d, (x0 + W + .5, -2.0), '$V_{GS2} = V_{TH}$', c=GRY, fs=10)
    return P


def T2(d, p, q): d.add(elm.Line().at(p).to(q))

# 1) K'nin dört topolojide ölçümü
def kbox(d, x0, y0, gin, gout, ttl):
    d.add(dsp.Box(w=1.8, h=1.2).at((x0, y0)).anchor('W').label('$K$', fontsize=12).color(GRN))
    xi = x0 - 1.0
    T2(d, (x0, y0), (xi, y0))
    if gin == 'v':
        d.add(elm.SourceV().at((xi, y0 - 1.6)).up(1.6).label('$V_1$', loc='bottom', fontsize=10, color=ACC).color(ACC)); d.add(elm.Ground().at((xi, y0 - 1.6)))
    else:
        d.add(elm.SourceI().at((xi, y0 - 1.6)).up(1.6).label('$I_1$', loc='bottom', fontsize=10, color=ACC).color(ACC)); d.add(elm.Ground().at((xi, y0 - 1.6)))
    xo = x0 + 1.8
    if gout == 'v':
        T2(d, (xo, y0), (xo + .8, y0)); d.add(elm.Dot(open=True)); lab(d, (xo + 1.0, y0), '$V_2$', c=COB, fs=11)
        lab(d, (xo + 1.0, y0 - .6), T('(açık)', '(open)'), c=GRY, fs=9)
    else:
        T2(d, (xo, y0), (xo + 1.0, y0)); d.add(elm.Line().at((xo + 1.0, y0)).down(.8)); d.add(elm.Ground())
        d.add(elm.Arrow().at((xo + .9, y0 + .3)).left(.7).color(COB)); lab(d, (xo + .55, y0 + .65), '$I_2$', 'center', c=COB, fs=11)
    lab(d, (x0 + .9, y0 - 2.7), ttl, 'center', c=GRY, fs=10)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
kbox(d, 0, 0, 'v', 'v', T('gerilim-gerilim: $K = V_2/V_1$', 'voltage-voltage: $K = V_2/V_1$'))
kbox(d, 7.0, 0, 'v', 'i', T('gerilim-akım: $K = I_2/V_1$', 'voltage-current: $K = I_2/V_1$'))
kbox(d, 0, -4.2, 'i', 'v', T('akım-gerilim: $K = V_2/I_1$', 'current-voltage: $K = V_2/I_1$'))
kbox(d, 7.0, -4.2, 'i', 'i', T('akım-akım: $K = I_2/I_1$', 'current-current: $K = I_2/I_1$'))
save_sd(d, str(OUT / f"e2-42-ktablo{SUF}.svg"))

# 2) RF için K testi
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
d.add(elm.SourceV().at((0, -1.6)).up(1.6).label('$V_1$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground().at((0, -1.6)))
d.add(elm.Resistor().at((0, 0)).right(2.4).label('$R_F$', loc='top', fontsize=11, color=GRN).color(GRN))
d.add(elm.Line().right(1.0)); d.add(elm.Line().down(.8)); d.add(elm.Ground())
d.add(elm.Arrow().at((3.3, .35)).left(.7).color(COB)); lab(d, (2.95, .75), '$I_2$', 'center', c=COB, fs=11)
lab(d, (4.0, -1.0), '$I_2 = -V_1/R_F \\Rightarrow K = -1/R_F$', 'left', c=COB, fs=11)
save_sd(d, str(OUT / f"e2-42-rfk{SUF}.svg"))

# 3) Q_F tamponlu iki katlı devre: açık çevrim
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
c = GRN; YT = 2.6
Q1 = Npn(d, (0, 0), a='base'); vin(d, Q1.base)
d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_{C1}$', loc='bottom'))
C1 = Q1.collector; xq2 = C1[0] + 4.0; d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(xq2)); lab(d, (C1[0] + .3, C1[1] + .3), 'X', fs=10)
Q2 = Npn(d, (xq2, C1[1]), a='base'); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_{C2}$', loc='bottom')); d.add(elm.Ground().at(Q2.emitter))
O = Q2.collector; xr = O[0] + 1.5
d.add(elm.Dot().at(O)); d.add(elm.Line().at(O).tox(xr)); P = d.here; outd(d, P, '$V_{out}$', .7)
d.add(elm.Resistor().at(P).down(1.6).label('$R_1$', loc='bottom', color=c).color(c)); U = d.here
d.add(elm.Dot(open=True)); lab(d, (U[0] + .25, U[1]), T('açık', 'open'), c=ACC, fs=9)
d.add(elm.Line().at(U).down(.35).color(c)); d.add(elm.Resistor().down(1.5).label('$R_2$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
E1 = Q1.emitter; d.add(elm.Line().at(E1).down(1.4)); EN = d.here; d.add(elm.Dot())
d.add(elm.SourceI().at(EN).down(1.4).label('$I_F$', loc='bottom', fontsize=10)); d.add(elm.Ground())
QF = d.add(elm.BjtNpn(circle=True).theta(0).at((EN[0] + 1.4, EN[1])).anchor('emitter').reverse())
d.add(elm.Line().at(EN).tox(QF.emitter[0]))
d.add(elm.Line().at(QF.collector).up(.3)); qc = d.here; rail(d, qc[0] - .4, qc[0] + .4, qc[1], '$V_{CC}$')
lab(d, (QF.center[0] - .6, QF.center[1] + .5), '$Q_F$', 'right', fs=10)
B = QF.base; xb = B[0] + .5; d.add(elm.Line().at(B).tox(xb)); d.add(elm.Dot())
d.add(elm.Resistor().at((xb, B[1])).down(1.4).label('$R_2$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
d.add(elm.Line().at((xb, B[1])).right(1.0).color(c)); d.add(elm.Resistor().down(1.4).label('$R_1$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
rail(d, -.6, xr + .6, YT, '$V_{CC}$')
lab(d, (Q1.center[0] + .6, Q1.center[1] - .3), '$Q_1$', fs=10); lab(d, (Q2.center[0] + .55, Q2.center[1] - .2), '$Q_2$', fs=10)
save_sd(d, str(OUT / f"e2-42-qf{SUF}.svg"))

# 4) CE + EF TIA: kapalı ve açık çevrim
def cetia(d, x0, acik):
    YT = 2.8
    Q1 = Npn(d, (x0, 0), a='base'); d.add(elm.Ground().at(Q1.emitter))
    d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_C$', loc='bottom'))
    C1 = Q1.collector; xq = C1[0] + 1.3; d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(xq))
    Q2 = Npn(d, (xq, C1[1]), a='base'); d.add(elm.Line().at(Q2.collector).toy(YT)); rail(d, C1[0] - .6, xq + 2.6, YT, '$V_{CC}$')
    d.add(elm.Line().at(Q2.emitter).down(.3)); O = d.here; d.add(elm.Dot())
    d.add(elm.SourceI().at(O).down(1.4).label('$I_2$', loc='bottom', fontsize=10)); d.add(elm.Ground())
    d.add(elm.Line().at(O).right(1.4)); P = d.here; outd(d, P, '$V_{out}$', .6)
    B = Q1.base; d.add(elm.Line().at(B).left(.6)); N = d.here; d.add(elm.Dot())
    d.add(elm.Line().at(N).left(1.0)); S = d.here
    d.add(elm.SourceI().at(S).down(1.6).reverse().label('$I_{in}$', loc='top', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground())
    if not acik:
        d.add(elm.Line().at(N).down(2.6)); d.add(elm.Resistor().right().tox(P[0]).label('$R_F$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Line().toy(P[1])); d.add(elm.Dot())
    else:
        d.add(elm.Resistor().at(N).down(1.6).label('$R_F$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
        d.add(elm.Dot().at(P)); d.add(elm.Resistor().at(P).down(1.6).label('$R_F$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
    lab(d, (Q1.center[0] + .55, Q1.center[1] - .3), '$Q_1$', fs=10); lab(d, (Q2.center[0] + .55, Q2.center[1] + .3), '$Q_2$', fs=10)
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
cetia(d, 0, False); lab(d, (1.2, -4.0), T('(a) CE + EF TIA', '(a) CE + EF TIA'), 'center', c=GRY, fs=10)
cetia(d, 8.5, True); lab(d, (9.7, -4.0), T('(b) açık çevrim', '(b) open loop'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-42-cetia{SUF}.svg"))
