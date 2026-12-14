"""Razavi Elektronik 2, Ders 41: yukleme etkileri ve dongunun dogru acilmasi"""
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

# 1) Açıklayıcı örnek: R_out ve R_in,K bir bölücü oluşturur
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
d.add(elm.SourceControlledV().at((0, -1.4)).up(2.4).label('$A_1 V_1$', loc='bottom', fontsize=11, color=COB).color(COB)); d.add(elm.Ground().at((0, -1.4)))
d.add(elm.Resistor().at((0, 1.0)).right(2.2).label('$R_{out}$', loc='top', fontsize=11, color=ACC).color(ACC)); O = d.here; d.add(elm.Dot())
d.add(elm.Resistor().at(O).down(2.4).label('$R_{in,K}$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground())
outd(d, O, '$V_{out}$', 1.0)
lab(d, (-0.3, 2.0), '$V_1 = V_{in} - K V_{out}$', 'left', c=GRY, fs=10)
lab(d, (4.6, -0.6), '$V_{out} = A_1 V_1 \\cdot R_{in,K} / (R_{in,K} + R_{out})$', 'left', c=GRN, fs=11)
save_sd(d, str(OUT / f"e2-41-bolucu{SUF}.svg"))

# 2) Döngüyü açmak: K'nin iki kopyası
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
S = d.add(dsp.SumSigma().at((0.6, 0)).anchor('center'))
d.add(elm.Line().at((-1.2, 0)).tox(S.W[0])); d.add(elm.Dot(open=True).at((-1.2, 0))); lab(d, (-1.2, .4), '$V_{in}$', 'center', c=ACC, fs=11)
d.add(dsp.Box(w=2.4, h=1.6).at((2, 0)).anchor('W').label('$A_1$', fontsize=13).color(COB)); T2(d, (S.E[0], 0), (2, 0))
T2(d, (4.4, 0), (7.6, 0)); d.add(elm.Dot(open=True)); lab(d, (7.8, 0), '$V_{out}$', fs=11)
d.add(dsp.Box(w=1.8, h=1.2).at((5.4, -2.4)).anchor('W').label('$K$', fontsize=12).color(GRN)); T2(d, (6.2, 0), (6.2, -1.8)); d.add(elm.Dot().at((6.2, 0)))
T2(d, (7.2, -2.4), (7.8, -2.4)); lab(d, (8.0, -2.4), T('? (çıkış ucu)', '? (output port)'), c=ACC, fs=10)
d.add(dsp.Box(w=1.8, h=1.2).at((-2.8, -2.4)).anchor('W').label('$K$', fontsize=12).color(GRN)); T2(d, (-1.0, -2.4), (S.S[0], -2.4)); T2(d, (S.S[0], -2.4), (S.S[0], S.S[1]))
T2(d, (-2.8, -2.4), (-3.4, -2.4)); lab(d, (-3.6, -2.4), T('(giriş ucu) ?', '(input port) ?'), 'right', c=ACC, fs=10)
lab(d, (-1.9, -3.4), T('girişe bağlı kopya', 'copy at the input'), 'center', c=GRN, fs=10)
lab(d, (6.3, -3.4), T('çıkışa bağlı kopya', 'copy at the output'), 'center', c=GRN, fs=10)
lab(d, (0.35, -.75), '−', 'right', fs=11)
save_sd(d, str(OUT / f"e2-41-kopya{SUF}.svg"))

# 3) Bipolar ortak bazlı kat + bölücü: kapalı ve açık çevrim
YT = 2.8
def cb(d, x0, acik):
    Q = Nr(d, (x0, 0), a='base'); C, E, B = Q.collector, Q.emitter, Q.base
    d.add(elm.Resistor().at(C).up().toy(YT).label('$R_C$', loc='bottom')); rail(d, C[0] - .6, C[0] + (4.4 if acik else 3.6), YT, '$V_{CC}$')
    d.add(elm.Line().at(E).down(.5)); d.add(elm.Dot(open=True)); lab(d, (E[0] - .25, E[1] - .5), '$V_{in}$', 'right', c=ACC, fs=11)
    xr = C[0] + (3.6 if acik else 2.6); d.add(elm.Dot().at(C)); d.add(elm.Line().at(C).tox(xr)); P = d.here; outd(d, P, '$V_{out}$', .7)
    if not acik:
        d.add(elm.Resistor().at(P).down(1.8).label('$R_1$', loc='bottom')); U = d.here; d.add(elm.Dot())
        d.add(elm.Resistor().down(1.6).label('$R_2$', loc='bottom')); d.add(elm.Ground())
        d.add(elm.Line().at(U).tox(B[0] + .5)); d.add(elm.Line().toy(B[1])); d.add(elm.Line().tox(B[0]))
    else:
        c = GRN
        d.add(elm.Resistor().at(P).down(1.5).label('$R_1$', loc='bottom', color=c).color(c)); U = d.here
        d.add(elm.Dot(open=True)); lab(d, (U[0] + .25, U[1]), T('açık', 'open'), c=ACC, fs=9)
        d.add(elm.Resistor().at((U[0], U[1] - .35)).down(1.5).label('$R_2$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
        d.add(elm.Line().at((U[0], U[1])).down(.35).color(c))
        xb = B[0] + .5; d.add(elm.Line().at(B).tox(xb)); d.add(elm.Dot())
        d.add(elm.Line().at((xb, B[1])).down(.4)); d.add(elm.Resistor().down(1.4).label('$R_2$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
        d.add(elm.Line().at((xb, B[1] - .4)).left(.01))
        d.add(elm.Line().at((xb, B[1] - .4)).tox(xb + 1.0).color(c)); d.add(elm.Resistor().down(1.4).label('$R_1$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
    return Q
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
cb(d, 0, False); lab(d, (1.3, -4.3), T('(a) kapalı çevrim', '(a) closed loop'), 'center', c=GRY, fs=10)
cb(d, 8.0, True); lab(d, (9.3, -4.3), T('(b) açık çevrim: çıkışta $R_1 + R_2$, bazda $R_1 \\parallel R_2$', '(b) open loop: $R_1 + R_2$ at the output, $R_1 \\parallel R_2$ at the base'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-41-cb{SUF}.svg"))

# 4) İki katlı devre: açık çevrim
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
c = GRN; YT = 2.6
Q1 = Npn(d, (0, 0), a='base'); vin(d, Q1.base)
d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_{C1}$', loc='bottom'))
C1 = Q1.collector; xq2 = C1[0] + 1.4; d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(xq2)); lab(d, (C1[0] + .3, C1[1] + .3), 'X', fs=10)
Q2 = Npn(d, (xq2, C1[1]), a='base'); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_{C2}$', loc='bottom')); d.add(elm.Ground().at(Q2.emitter))
O = Q2.collector; xr = O[0] + 1.5
d.add(elm.Dot().at(O)); d.add(elm.Line().at(O).tox(xr)); P = d.here; outd(d, P, '$V_{out}$', .7)
d.add(elm.Resistor().at(P).down(1.6).label('$R_1$', loc='bottom', color=c).color(c)); U = d.here
d.add(elm.Dot(open=True)); lab(d, (U[0] + .25, U[1]), T('açık', 'open'), c=ACC, fs=9)
d.add(elm.Line().at(U).down(.35).color(c)); d.add(elm.Resistor().down(1.5).label('$R_2$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
rail(d, -.6, xr + .6, YT, '$V_{CC}$')
E1 = Q1.emitter; d.add(elm.Line().at(E1).down(.4)); EN = d.here; d.add(elm.Dot())
d.add(elm.Resistor().at(EN).down(1.4).label('$R_2$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
d.add(elm.Line().at(EN).right(1.0).color(c)); d.add(elm.Resistor().down(1.4).label('$R_1$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
lab(d, (EN[0] - .3, EN[1]), '$R_1 \\parallel R_2$', 'right', c=COB, fs=10)
lab(d, (Q1.center[0] - .7, Q1.center[1] + .3), '$Q_1$', 'right', fs=10); lab(d, (Q2.center[0] + .55, Q2.center[1] - .2), '$Q_2$', fs=10)
save_sd(d, str(OUT / f"e2-41-ikikat{SUF}.svg"))

# 5) TIA'lar: açık çevrim
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
YT = 2.8
Q1 = Nr(d, (0, 0), a='base'); d.add(elm.Line().at(Q1.base).right(.4)); d.add(elm.Ground())
E1 = Q1.emitter; d.add(elm.Line().at(E1).down(.4)); EN = d.here; d.add(elm.Dot())
d.add(elm.SourceI().at(EN).down(1.4).reverse().label('$I_{in}$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground())
d.add(elm.Line().at(EN).left(1.2).color(c)); d.add(elm.Resistor().down(1.4).label('$R_F$', loc='top', color=c).color(c)); d.add(elm.Ground())
d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_{C1}$', loc='bottom'))
C1 = Q1.collector; xq2 = C1[0] + 1.6; d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(xq2)); lab(d, (C1[0] + .3, C1[1] + .3), 'X', fs=10)
Q2 = Npn(d, (xq2, C1[1]), a='base'); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_{C2}$', loc='bottom')); d.add(elm.Ground().at(Q2.emitter))
O = Q2.collector; xr = O[0] + 1.4; d.add(elm.Dot().at(O)); d.add(elm.Line().at(O).tox(xr)); P = d.here; outd(d, P, '$V_{out}$', .7)
d.add(elm.Resistor().at(P).down(1.8).label('$R_F$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
rail(d, C1[0] - .6, xr + .6, YT, '$V_{CC}$')
lab(d, (Q1.center[0] - .7, Q1.center[1] + .3), '$Q_1$', 'right', fs=10); lab(d, (Q2.center[0] + .55, Q2.center[1] - .2), '$Q_2$', fs=10)
lab(d, (2.0, -4.2), T('(a) CB + CE TIA: $R_F$ girişte ve çıkışta toprağa', '(a) CB + CE TIA: $R_F$ to ground at input and output'), 'center', c=GRY, fs=10)
x0 = 10.0
O2 = d.add(elm.Opamp(leads=True).right().anchor('in1').at((x0, 0)))
N = O2.in1
d.add(elm.Line().at(O2.in2).left(.4)); d.add(elm.Line().down(.4)); d.add(elm.Ground())
d.add(elm.Line().at(N).left(1.6)); A = d.here; d.add(elm.Dot())
d.add(elm.Resistor().at(A).down(2.2).label('$R_F$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
d.add(elm.Line().at(A).left(1.4)); B = d.here
d.add(elm.SourceI().at(B).down(2.2).reverse().label('$I_{in}$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground())
lab(d, (O2.center[0] - .1, O2.center[1]), '$A_0$', 'center', fs=10)
Q = O2.out; d.add(elm.Line().at(Q).right(.8)); P = d.here; outd(d, P, '$V_{out}$', .7)
d.add(elm.Resistor().at(P).down(2.0).label('$R_F$', loc='bottom', color=c).color(c)); d.add(elm.Ground())
lab(d, (x0 + 1.4, -4.2), T('(b) op-amp TIA: kazanç $-A_0 R_F$, $R_{in} = R_F$', '(b) op-amp TIA: gain $-A_0 R_F$, $R_{in} = R_F$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-41-tia{SUF}.svg"))
