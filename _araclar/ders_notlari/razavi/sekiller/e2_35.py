"""Razavi Elektronik 2, Ders 35: gerilim-gerilim geri besleme ornekleri ve uygulama"""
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


YT, YU = 2.6, -2.8

# 1) CG + bölücü ve birim kazançlı tampon
def cgdiv(d, x0):
    M = NF(d, (x0, 0)); D = M.drain
    d.add(elm.Resistor().at(D).up().toy(YT).label('$R_D$', loc='bottom', fontsize=11)); rail(d, x0 - .6, x0 + 3.2, YT)
    d.add(elm.Dot().at(D)); xr = M.gate[0] + 2.0
    d.add(elm.Line().at(D).tox(xr)); P = d.here; d.add(elm.Dot())
    d.add(elm.Line().at(P).right(.8)); d.add(elm.Dot(open=True)); lab(d, (P[0] + 1.0, P[1]), '$V_{out}$', fs=11)
    d.add(elm.Resistor().at(P).down().toy(M.gate[1]).label('$R_1$', loc='bottom', fontsize=11)); U = d.here; d.add(elm.Dot())
    d.add(elm.Resistor().down(1.6).label('$R_2$', loc='bottom', fontsize=11)); d.add(elm.Ground())
    d.add(elm.Line().at(U).tox(M.gate[0]))
    d.add(elm.Line().at(M.source).down(.6)); d.add(elm.Dot(open=True)); lab(d, (M.source[0] - .25, M.source[1] - .6), '$V_{in}$', 'right', c=ACC)
    d.add(elm.Arrow().at((M.source[0] + .35, M.source[1] - 1.5)).up(.8).color(COB)); lab(d, (M.source[0] + .5, M.source[1] - 1.2), '$R_{in}$', c=COB, fs=11)
    d.add(elm.Arrow().at((P[0] + .5, P[1] + .8)).left(.5).color(COB)); lab(d, (P[0] + .6, P[1] + .8), '$R_{out}$', c=COB, fs=11)
    return M

def buf(d, x0):
    M1 = NF(d, (x0, 0)); D = M1.drain
    d.add(elm.Resistor().at(D).up().toy(YT).label('$R_D$', loc='bottom', fontsize=11))
    d.add(elm.Dot().at(D)); x2 = M1.gate[0] + 1.6
    M2 = Fet(d, (x2, D[1] + .0), a='gate')
    d.add(elm.Line().at(D).tox(M2.gate[0]))
    d.add(elm.Line().at(M2.drain).toy(YT)); rail(d, x0 - .6, M2.drain[0] + 1.2, YT)
    d.add(elm.Line().at(M2.source).down(.4)); O = d.here; d.add(elm.Dot())
    d.add(elm.SourceI().down(1.4).label('$I_1$', loc='bottom', fontsize=10)); d.add(elm.Ground())
    outd(d, O, '$V_{out}$', 1.0)
    d.add(elm.Line().at(O).left(.4)); d.add(elm.Line().toy(M1.gate[1])); d.add(elm.Line().tox(M1.gate[0]))
    d.add(elm.Line().at(M1.source).down(.6)); d.add(elm.Dot(open=True)); lab(d, (M1.source[0] - .25, M1.source[1] - .6), '$V_{in}$', 'right', c=ACC)
    lab(d, (x0 - .35, -.9), '$M_1$', 'right'); lab(d, (M2.drain[0] + .35, M2.drain[1] - .9), '$M_2$')
    return M1, M2

d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
cgdiv(d, 0); lab(d, (1.4, -4.6), T('(a) CG + direnç bölücü', '(a) CG + resistive divider'), 'center', c=GRY, fs=10)
buf(d, 8.0); lab(d, (9.8, -4.6), T('(b) CG + kaynak izleyici: $K = 1$', '(b) CG + source follower: $K = 1$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-35-tampon{SUF}.svg"))

# 2) Hoparlör sürme
def spk(d, xy):
    d.add(elm.Resistor().at(xy).down(1.6).label(T('8 Ω\nhoparlör', '8 Ω\nspeaker'), loc='bottom', fontsize=10, color=ACC).color(ACC)); d.add(elm.Ground())
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
A = d.add(dsp.Amp().at((0, 0)).anchor('input').label('$A_0$', fontsize=11))
d.add(elm.Line().at((-0.6, 0)).to(A.input)); d.add(elm.Dot(open=True).at((-0.6, 0))); lab(d, (-.8, 0), '$V_{in}$', 'right', c=ACC)
d.add(elm.Resistor().at(A.out).right(1.8).label('$R_{out1}$', loc='top', fontsize=10)); B = d.here
Q = Npn(d, B, a='base'); d.add(elm.Line().at(Q.collector).up(.5)); rail(d, Q.collector[0] - .6, Q.collector[0] + .6, Q.collector[1] + .5, '$V_{CC}$')
d.add(elm.Line().at(Q.emitter).down(.3)); E = d.here; d.add(elm.Dot()); d.add(elm.SourceI().down(1.4).label('$I_1$', loc='bottom', fontsize=10)); d.add(elm.Ground())
d.add(elm.Line().at(E).right(1.2)); S = d.here; spk(d, S)
d.add(elm.Arrow().at((S[0] + .8, S[1])).left(.7).color(COB)); lab(d, (S[0] + .9, S[1] + .1), '$R_{out1}/(\\beta+1) + 1/g_m$', c=COB, fs=10)
lab(d, (2.5, -4.7), T('(a) açık çevrim: çıkış direnci 8 Ω için hâlâ büyük', '(a) open loop: output resistance still large for 8 Ω'), 'center', c=GRY, fs=10)
x = 10.5
O = OA(d, (x, 0), a='in2', flip=True)
d.add(elm.Line().at(O.in2).left(.4)); d.add(elm.Dot(open=True)); lab(d, (O.in2[0] - .6, O.in2[1]), '$V_{in}$', 'right', c=ACC)
d.add(elm.Resistor().at(O.out).right(1.6).label('$R_{out1}$', loc='top', fontsize=10)); B = d.here
Q = Npn(d, B, a='base'); d.add(elm.Line().at(Q.collector).up(.5)); rail(d, Q.collector[0] - .6, Q.collector[0] + .6, Q.collector[1] + .5, '$V_{CC}$')
d.add(elm.Line().at(Q.emitter).down(.3)); E = d.here; d.add(elm.Dot()); d.add(elm.SourceI().down(1.4).label('$I_1$', loc='bottom', fontsize=10)); d.add(elm.Ground())
d.add(elm.Line().at(E).right(1.2)); S = d.here; d.add(elm.Dot()); spk(d, S)
d.add(elm.Line().at(S).right(.6)); d.add(elm.Line().toy(-4.0)); d.add(elm.Line().tox(O.in1[0] - .5)); d.add(elm.Line().toy(O.in1[1])); d.add(elm.Line().tox(O.in1[0]))
lab(d, (S[0] + .8, S[1] + .4), '$V_{out}$', fs=11)
lab(d, (x + 2.6, -4.7), T('(b) op-amp ile geri besleme ($K = 1$): $R_{out}$ / (1 + $A_0$)', '(b) feedback with an op amp ($K = 1$): $R_{out}$ / (1 + $A_0$)'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-35-hoparlor{SUF}.svg"))

# 3) Op-amp'i transistörlerle kurmak: aktif yüklü bipolar çift + emetör izleyici
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
W = 3.0; YT3 = 3.6
Q1 = Npn(d, (0, 0), a='collector'); Q2 = Nr(d, (W, 0), a='collector')
Q3 = d.add(elm.BjtPnp(circle=True).theta(0).at((0, YT3)).anchor('emitter').reverse()); Q4 = Pnp(d, (W, YT3), a='emitter')
rail(d, -.8, W + 4.0, YT3, '$V_{CC}$')
d.add(elm.Line().at(Q3.collector).toy(0)); d.add(elm.Line().at(Q4.collector).toy(0))
d.add(elm.Line().at(Q3.base).tox(Q4.base[0])); xb = (Q3.base[0] + Q4.base[0]) / 2
gy = Q3.collector[1] - .5
d.add(elm.Line().at((Q3.collector[0], gy)).tox(xb)); d.add(elm.Line().toy(Q3.base[1])); d.add(elm.Dot().at((Q3.collector[0], gy))); d.add(elm.Dot().at((xb, Q3.base[1])))
P = (W / 2, Q1.emitter[1] - .4)
d.add(elm.Line().at(Q1.emitter).toy(P[1])); d.add(elm.Line().tox(Q2.emitter[0])); d.add(elm.Line().toy(Q2.emitter[1])); d.add(elm.Dot().at(P))
d.add(elm.SourceI().at(P).down(1.3).label('$I_{EE}$', loc='bottom', fontsize=10)); d.add(elm.Ground())
vin(d, Q1.base)
N = (W, .0); d.add(elm.Dot().at(N)); xq5 = W + 1.4
d.add(elm.Line().at(N).tox(xq5))
Q5 = Npn(d, (xq5, 0), a='base'); d.add(elm.Line().at(Q5.collector).toy(YT3))
d.add(elm.Line().at(Q5.emitter).down(.3)); E = d.here; d.add(elm.Dot()); d.add(elm.SourceI().down(1.3).label('$I_1$', loc='bottom', fontsize=10)); d.add(elm.Ground())
d.add(elm.Line().at(E).right(1.2)); S = d.here; d.add(elm.Dot()); spk(d, S); lab(d, (S[0] + .2, S[1] + .4), '$V_{out}$', fs=11)
d.add(elm.Line().at(S).right(.7)); d.add(elm.Line().toy(-4.4)); d.add(elm.Line().tox(Q2.base[0] + .5)); d.add(elm.Line().toy(Q2.base[1])); d.add(elm.Line().tox(Q2.base[0]))
for q, t, h in ((Q1, '$Q_1$', 'right'), (Q2, '$Q_2$', 'left'), (Q3, '$Q_3$', 'right'), (Q4, '$Q_4$', 'left'), (Q5, '$Q_5$', 'left')):
    c = q.center; lab(d, (c[0] + (-.75 if h == 'right' else .75), c[1] + (-.95 if q in (Q1, Q2) else 0)), t, h, fs=10)
lab(d, (W / 2, -5.2), T('$A_0 \\approx g_{m,N} (r_{O,N} \\parallel r_{O,P})$; $Q_5$ hoparlörü sürer, çıkış $Q_2$ bazına döner', '$A_0 \\approx g_{m,N} (r_{O,N} \\parallel r_{O,P})$; $Q_5$ drives the speaker, the output returns to the base of $Q_2$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-35-opamp{SUF}.svg"))

# 4) Geri besleme ağında emetör izleyici
def ce2(d, x0, qf):
    YT = 2.6; Q1 = Npn(d, (x0, 0), a='base'); vin(d, Q1.base)
    d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_{C1}$', loc='bottom'))
    C1 = Q1.collector; xq2 = C1[0] + 1.4; d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(xq2))
    Q2 = Npn(d, (xq2, C1[1]), a='base'); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_{C2}$', loc='bottom')); d.add(elm.Ground().at(Q2.emitter))
    O = Q2.collector; xr = O[0] + (2.7 if qf else 1.5)
    d.add(elm.Dot().at(O)); d.add(elm.Line().at(O).tox(xr)); P = d.here; outd(d, P, '$V_{out}$', .7)
    d.add(elm.Resistor().at(P).down().toy(YU).label('$R_1$', loc='bottom')); U = d.here; d.add(elm.Dot())
    d.add(elm.Resistor().down(1.4).label('$R_2$', loc='bottom')); d.add(elm.Ground())
    lab(d, (U[0] + .3, U[1] + .35), '$U$', fs=11)
    if qf:
        QF = d.add(elm.BjtNpn(circle=True).theta(0).at((U[0] - .9, U[1])).anchor('base').reverse())
        d.add(elm.Line().at(U).tox(QF.base[0]))
        d.add(elm.Line().at(QF.collector).toy(YT)); rail(d, x0 - .3, xr + .6, YT, '$V_{CC}$')
        d.add(elm.Line().at(QF.emitter).down(.3)); E = d.here; d.add(elm.Dot())
        d.add(elm.SourceI().down(1.2).label('$I_F$', loc='bottom', fontsize=10)); d.add(elm.Ground())
        d.add(elm.Line().at(E).tox(Q1.emitter[0])); d.add(elm.Line().toy(Q1.emitter[1]))
        lab(d, (QF.center[0] - .75, QF.center[1]), '$Q_F$', 'right', fs=10)
        d.add(elm.Arrow().at((E[0] - .9, E[1] - .5)).right(.7).color(COB)); lab(d, (E[0] - 1.0, E[1] - .5), '$\\approx \\frac{1}{g_{mF}} + \\frac{R_1 \\parallel R_2}{\\beta + 1}$', 'right', c=COB, fs=10)
    else:
        rail(d, x0 - .3, xr + .6, YT, '$V_{CC}$')
        d.add(elm.Line().at(U).tox(Q1.emitter[0])); d.add(elm.Line().toy(Q1.emitter[1]))
        d.add(elm.Arrow().at((U[0] - 1.6, U[1] - .5)).left(.7).color(COB)); lab(d, (U[0] - 1.5, U[1] - .5), '$R_1 \\parallel R_2$', c=COB, fs=10)
    return Q1
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
ce2(d, 0, False); lab(d, (2.2, -6.0), T('(a) bölücü $Q_1$ emetörüne doğrudan döner', '(a) the divider returns directly to the emitter of $Q_1$'), 'center', c=GRY, fs=10)
ce2(d, 10.0, True); lab(d, (12.2, -6.0), T('(b) $Q_F$ ile düşük çıkış dirençli geri dönüş', '(b) low output resistance return through $Q_F$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-35-efgeri{SUF}.svg"))

# 5) Kendi notumuz: yük direncine karşı kazanç (VARSAYIM)
A0, Ro = 100.0, 1e3 / 101 + .52
RL = np.logspace(0, 3, 300)
op = A0 * RL / (RL + Ro); cl = op / (1 + op)
fig, ax = plt.subplots(figsize=(5.6, 3.0))
ax.semilogx(RL, RL / (RL + Ro), color=ACC, lw=1.8, label=T('kuvvetlendirici + EF, $A_0$ = 1 alınmış', 'amplifier + EF, normalized to $A_0$ = 1'))
ax.semilogx(RL, cl, color=COB, lw=1.8, label=T('op-amp geri beslemeli, $A_0$ = 100', 'with op-amp feedback, $A_0$ = 100'))
ax.axvline(8, color=GRY, lw=.8, ls=':'); ax.text(8.6, .08, '8 Ω', color=GRY, fontsize=9)
ax.set_xlabel(T('yük direnci $R_L$ (Ω)', 'load resistance $R_L$ (Ω)')); ax.set_ylabel('$V_{out}/V_{in}$'); ax.set_ylim(0, 1.05); ax.legend(fontsize=8, frameon=False, loc='lower right'); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-35-yuk{SUF}.svg"))
