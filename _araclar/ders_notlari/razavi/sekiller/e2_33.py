"""E2-33 şekilleri: iki katlı geri besleme devreleri, akım geri dönüşü, geri beslemenin işareti."""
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
def twostage(d, x0, ef, mos=False, test=False):
    YT = 3.8 if mos else 2.6
    dev = (lambda xy: Fet(d, xy)) if mos else (lambda xy: Npn(d, xy, a='base'))
    g = (lambda q: q.gate) if mos else (lambda q: q.base)
    c = (lambda q: q.drain) if mos else (lambda q: q.collector)
    e = (lambda q: q.source) if mos else (lambda q: q.emitter)
    R1n, R2n = ('$R_{D1}$', '$R_{D2}$') if mos else ('$R_{C1}$', '$R_{C2}$')
    Q1 = dev((x0, 0))
    if test: d.add(elm.Line().at(g(Q1)).left(.4)); d.add(elm.Ground())
    else: vin(d, g(Q1))
    d.add(elm.Resistor().at(c(Q1)).up().toy(YT).label(R1n, loc='bottom'))
    C1 = c(Q1); xq2 = C1[0] + 1.4
    if test:
        d.add(elm.Line().at(C1).right(.5)); d.add(elm.Dot(open=True)); lab(d, (C1[0] + .5, C1[1] + .4), '$V_F$', 'center', c=ACC, fs=11)
        d.add(elm.Dot(open=True).at((C1[0] + 1.0, C1[1]))); d.add(elm.Line().at((C1[0] + 1.0, C1[1])).tox(xq2)); lab(d, (C1[0] + 1.1, C1[1] - .45), '$V_{test}$', 'center', c=COB, fs=11)
    else:
        d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(xq2))
    Q2 = dev((xq2, C1[1]))
    if ef:
        d.add(elm.Line().at(c(Q2)).toy(YT)); d.add(elm.Line().at(e(Q2)).down(.2)); O = d.here
        d.add(elm.SourceI().down(1.2).label('$I_1$', loc='bottom', fontsize=10)); d.add(elm.Ground())
    else:
        d.add(elm.Resistor().at(c(Q2)).up().toy(YT).label(R2n, loc='bottom')); d.add(elm.Ground().at(e(Q2))); O = c(Q2)
    rail(d, x0 - .3, O[0] + 2.0, YT, '$V_{DD}$' if mos else '$V_{CC}$')
    xr = O[0] + 1.5
    d.add(elm.Dot().at(O)); d.add(elm.Line().at(O).tox(xr)); P = d.here
    if not test: outd(d, P, '$V_{out}$', .7)
    d.add(elm.Resistor().at(P).down().toy(YU).label('$R_1$', loc='bottom')); U = d.here; d.add(elm.Dot())
    d.add(elm.Resistor().down(1.4).label('$R_2$', loc='bottom')); d.add(elm.Ground())
    d.add(elm.Line().at(U).tox(e(Q1)[0])); d.add(elm.Line().toy(e(Q1)[1]))
    lab(d, (U[0] - .4, U[1] + .35), '$U$', 'center', fs=11)
    return Q1, Q2, U

# 1) İki katlı devreler
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
twostage(d, 0, False); lab(d, (2.4, -5.4), T('(a) CE + CE: $A_1 > 0$', '(a) CE + CE: $A_1 > 0$'), 'center', c=GRY, fs=10)
twostage(d, 8.5, True); lab(d, (10.9, -5.4), T('(b) CE + emetör izleyici: $A_1 < 0$', '(b) CE + emitter follower: $A_1 < 0$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-33-iki{SUF}.svg"))

# 2) Akım geri dönüşü
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
def norton(d, x, t, r, col):
    d.add(elm.SourceI().at((x, 0)).up(2.0).label(t, loc='bottom', fontsize=11, color=col).color(col)); d.add(elm.Resistor().at((x + 1.1, 2.0)).down(2.0).label(r, loc='bottom', fontsize=10))
norton(d, 0, '$I_{in}$', '$R_{out1}$', ACC); norton(d, 3.0, '$U$', '$R_{out2}$', GRN)
d.add(elm.Line().at((0, 2)).tox(5.4)); d.add(elm.Line().at((0, 0)).tox(5.4)); B = d.add(dsp.Box(w=1.4, h=2.6).at((5.4, 1.0)).anchor('W').label('$A_1$', fontsize=12).color(COB))
lab(d, (3.0, -1.0), T('(a) Norton: akımlar paralel toplanır', '(a) Norton: currents add in parallel'), 'center', c=GRY, fs=9)
x = 10.0
d.add(elm.SourceV().at((x, 0)).up(2.0).label('$V_{in}$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Resistor().right(2.0).label('$R_{out1}$', loc='top', fontsize=10)); N = d.here; d.add(elm.Dot())
d.add(elm.Line().right(1.0)); B2 = d.add(dsp.Box(w=1.4, h=2.6).at((x + 3.0, 1.0)).anchor('W').label('$A_1$', fontsize=12).color(COB))
d.add(elm.Resistor().at(N).down(1.0).label('$R_{out2}$', loc='bottom', fontsize=10)); d.add(elm.SourceV().down(1.0).reverse().label('$V_F$', loc='bottom', fontsize=10, color=GRN).color(GRN))
d.add(elm.Line().at((x, 0)).tox(x + 3.0))
lab(d, (x + 2.0, -1.0), T('(b) Thevenin: iki direnç aynı düğüme akım taşır', '(b) Thevenin: two resistors carry currents into one node'), 'center', c=GRY, fs=9)
x = 20.0
O = OA(d, (x, 1.0), a='in1'); d.add(elm.Line().at(O.in2).left(.3)); d.add(elm.Ground())
d.add(elm.Resistor().at(O.in1).left(2.0).label('$R_1$', loc='top', fontsize=10)); d.add(elm.Dot(open=True)); lab(d, (O.in1[0] - 2.2, O.in1[1]), '$V_{in}$', 'right', c=ACC, fs=11)
d.add(elm.Dot().at(O.in1)); d.add(elm.Line().at(O.in1).left(.6)); d.add(elm.Line().up(1.3)); d.add(elm.Resistor().tox(O.out[0] + .5).label('$R_2$', loc='top', fontsize=10)); d.add(elm.Line().toy(O.out[1])); d.add(elm.Line().tox(O.out[0]))
outd(d, (O.out[0] + .5, O.out[1]), '$V_{out}$', .6)
lab(d, (x + 1.0, -1.0), T('(c) eviren kuvvetlendirici: akım döner', '(c) inverting amplifier: a current returns'), 'center', c=GRY, fs=9)
save_sd(d, str(OUT / f"e2-33-akim{SUF}.svg"))

# 3) CE katmanında akım geri dönüşü
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
Q = Npn(d, (0, 0), a='base'); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Resistor().at(Q.collector).up().toy(YT).label('$R_C$', loc='bottom')); rail(d, -.6, .6, YT, '$V_{CC}$')
d.add(elm.Dot().at(Q.base)); d.add(elm.Resistor().at(Q.base).left(2.0).label('$R_1$', loc='top', fontsize=10)); d.add(elm.Dot(open=True)); lab(d, (Q.base[0] - 2.2, Q.base[1]), '$V_{in}$', 'right', c=ACC, fs=11)
d.add(elm.Line().at(Q.base).left(.5)); d.add(elm.Line().down(1.8)); d.add(elm.Resistor().tox(Q.collector[0] + 1.2).label('$R_2$', loc='bottom', fontsize=10)); d.add(elm.Line().toy(Q.collector[1])); d.add(elm.Line().tox(Q.collector[0]))
d.add(elm.Dot().at(Q.collector)); outd(d, (Q.collector[0] + 1.2, Q.collector[1]), '$V_{out}$', .6)
lab(d, (.4, -2.8), T('(a) bipolar', '(a) bipolar'), 'center', c=GRY, fs=10)
x = 7.5
M1 = Fet(d, (x, 0)); d.add(elm.Ground().at(M1.source)); d.add(elm.Resistor().at(M1.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, x - .3, M1.drain[0] + .6, YT, '$V_{DD}$')
d.add(elm.Dot().at(M1.gate)); d.add(elm.Resistor().at(M1.gate).left(2.0).label('$R_1$', loc='top', fontsize=10)); d.add(elm.Dot(open=True)); lab(d, (M1.gate[0] - 2.2, M1.gate[1]), '$V_{in}$', 'right', c=ACC, fs=11)
d.add(elm.Line().at(M1.gate).left(.5)); d.add(elm.Line().down(1.8)); d.add(elm.Resistor().tox(M1.drain[0] + 1.2).label('$R_2$', loc='bottom', fontsize=10)); d.add(elm.Line().toy(M1.drain[1])); d.add(elm.Line().tox(M1.drain[0]))
d.add(elm.Dot().at(M1.drain)); outd(d, (M1.drain[0] + 1.2, M1.drain[1]), '$V_{out}$', .6)
lab(d, (x + .4, -2.8), T('(b) MOS: giriş akımı çekilmez, toplama yine akımla', '(b) MOS: no input current, still current summing'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-33-ce{SUF}.svg"))

# 4) İşaret: döngüyü kır, değişimi izle
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
Q1, Q2, U = twostage(d, 0, False, mos=True, test=True)
lab(d, (Q2.gate[0] - .25, Q2.gate[1] + .45), '↑', 'center', c=COB, fs=14)
lab(d, (Q2.drain[0] + .3, Q2.drain[1] - .35), '↓', 'center', c=ACC, fs=14)
lab(d, (U[0] + .35, U[1] - .35), '↓', 'center', c=ACC, fs=14)
lab(d, (Q1.drain[0] - .3, Q1.drain[1] - .35), '↓', 'center', c=ACC, fs=14)
lab(d, (2.6, -5.2), T('$V_{test}$ ↑ ise $V_F$ ↓:\ndeğişime karşı koyar, negatif geri besleme', '$V_{test}$ ↑ gives $V_F$ ↓:\nit opposes the change, negative feedback'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-33-isaret{SUF}.svg"))
