"""E2-16 şekilleri: PMOS aynada X ve çıkış düğümlerinin salınımı, aktif yüklü çiftin küçük sinyal modeli, tam diferansiyel ve tek uçlu çıkışlı çiftlerin karşılaştırması."""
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

def isup(d, xy, ytop, t=''):
    """VDD'den düğüme akan ideal akım kaynağı."""
    d.add(elm.SourceI().at(xy).up().toy(ytop).reverse().label(t, loc='bottom')); rail(d, xy[0] - .5, xy[0] + .5, ytop, '')
def tail(d, M1, M2):
    P = ((M1.source[0] + M2.source[0]) / 2, M1.source[1] - .4)
    d.add(elm.Line().at(M1.source).toy(P[1])); d.add(elm.Line().tox(M2.source[0])); d.add(elm.Line().toy(M2.source[1])); d.add(elm.Dot().at(P)); lab(d, (P[0] + .2, P[1] + .3), 'P', fs=10)
    d.add(elm.SourceI().at(P).down(1.3).label('$I_{SS}$', loc='bottom')); d.add(elm.Ground()); return P
def gin(d, M, s, t):
    d.add(elm.Line().at(M.gate).right(.4) if s > 0 else elm.Line().at(M.gate).left(.4)); d.add(elm.Dot(open=True)); lab(d, (M.gate[0] + .6 * s, M.gate[1]), t, 'left' if s > 0 else 'right', c=ACC)
def oput(d, xy, s, t):
    d.add(elm.Dot().at(xy)); d.add(elm.Line().at(xy).right(.5) if s > 0 else elm.Line().at(xy).left(.5)); d.add(elm.Dot(open=True)); lab(d, (xy[0] + .7 * s, xy[1]), t, 'left' if s > 0 else 'right')

def pmirror(d, x, YT, I='$I_1 + \\Delta I$'):
    Pa = PFr(d, (x, YT)); lab(d, (x - .35, YT - .9), '$M_3$', 'right', fs=10)
    d.add(elm.Line().at(Pa.drain).down(.5)); Dp = d.here; d.add(elm.Dot())
    gx = Pa.gate[0] + .4; d.add(elm.Line().at(Pa.gate).tox(gx)); d.add(elm.Line().toy(Dp[1])); d.add(elm.Line().tox(x)); d.add(elm.Dot().at((gx, Pa.gate[1])))
    Pb = PFet(d, (x + 2.6, YT), a='source'); d.add(elm.Line().at((gx, Pa.gate[1])).tox(Pb.gate[0])); lab(d, (x + 2.95, YT - .9), '$M_4$', fs=10)
    rail(d, x - .6, x + 3.2, YT); return Pa, Pb, Dp

# 1) PMOS aynada X ve çıkış salınımı
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
x = 0; YT = 2.4; Pa, Pb, Dp = pmirror(d, x, YT)
d.add(elm.SourceI().at(Dp).down(1.6).label('$I_1 + \\Delta I$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
lab(d, (Dp[0] - .2, Dp[1] + .05), 'X', 'right', fs=11)
On = (Pb.drain[0], Pb.drain[1] - .3); d.add(elm.Line().at(Pb.drain).toy(On[1])); oput(d, On, 1, '$V_{out}$')
Mn = NF(d, (On[0], On[1] - .2)); d.add(elm.Line().at(On).toy(Mn.drain[1])); d.add(elm.Line().at(Mn.gate).right(.4)); lab(d, (Mn.gate[0] + .5, Mn.gate[1]), '$V_b$'); d.add(elm.Ground().at(Mn.source))
lab(d, (-.7, Dp[1] - .75), '$\\Delta V_X \\approx -\\Delta I / g_{m3}$', 'right', c=COB, fs=11)
lab(d, (On[0] + 2.6, On[1] - .7), '$\\Delta V_{out} = \\Delta I\\,(r_{on} \\parallel r_{op})$', c=ACC, fs=11)
lab(d, (On[0] + 2.6, On[1] - 1.3), T('(küçük empedans → küçük salınım,', '(small impedance → small swing,'), c=GRY, fs=9)
lab(d, (On[0] + 2.6, On[1] - 1.75), T(' büyük empedans → büyük salınım)', ' large impedance → large swing)'), c=GRY, fs=9)
save_sd(d, str(OUT / f"e2-16-ayna{SUF}.svg"))

# 2) Küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
H = 3.0; Y2 = 5.6; xa, xb = 0, 6.0
rail(d, -.8, xb + 2.0, Y2, T('AC toprak', 'AC ground'))
for x0, gm, ro, vn, nd in ((xa, '$g_{m1} v_1$', '$r_{o1}$', '$v_1 = v_{in1} - v_P$', 'X'), (xb, '$g_{m2} v_2$', '$r_{o2}$', '$v_2 = v_{in2} - v_P$', '$v_{out}$')):
    d.add(elm.SourceControlledI().at((x0, H)).down().toy(0).label(gm, loc='top'))
    d.add(elm.Line().at((x0, H)).right(1.4)); d.add(elm.Resistor().down().toy(0).label(ro, loc='bottom')); d.add(elm.Line().tox(x0))
    d.add(elm.Dot().at((x0 + .7, H))); lab(d, (x0 + .85, H + .3), nd, fs=11)
    lab(d, (x0 + .7, -.55), vn, 'center', c=ACC, fs=10)
d.add(elm.Line().at((xa + 1.4, 0)).tox(xb)); d.add(elm.Dot().at((3.7, 0))); lab(d, (3.7, .3), 'P', 'center', fs=11)
d.add(elm.Line().at((xa + .7, H)).up(.4)); d.add(elm.Resistor().up().toy(Y2).label('$R_D = 1/g_{m3}$', loc='top'))
lab(d, (xa + 1.2, H + .3), '$(v_3)$', c=GRN, fs=10)
d.add(elm.Line().at((xb + .7, H)).up(.4)); A = d.here
d.add(elm.Line().at(A).left(.7)); d.add(elm.SourceControlledI().up().toy(Y2).label('$g_{m4} v_3$', loc='top'))
d.add(elm.Line().at(A).right(.7)); d.add(elm.Resistor().up().toy(Y2).label('$r_{o4}$', loc='bottom'))
lab(d, (3.7, -1.3), T('$I_{SS}$ küçük sinyalde açık devre; P AC toprak değil', '$I_{SS}$ is an open circuit for small signals; P is not an AC ground'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-16-model{SUF}.svg"))

# 3) Tam diferansiyel ve tek uçlu çıkışlı çift
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
W = 3.4; YT = 3.6
M1 = Fet(d, (0, 0), a='drain'); M2 = NF(d, (W, 0)); tail(d, M1, M2)
Pl = PFet(d, (0, YT), a='source'); Pr = PFr(d, (W, YT)); rail(d, -.6, W + .6, YT)
bias(d, Pl.gate, '$V_b$'); d.add(elm.Line().at(Pr.gate).right(.4)); lab(d, (Pr.gate[0] + .5, Pr.gate[1]), '$V_b$')
for P, M in ((Pl, M1), (Pr, M2)): d.add(elm.Line().at(P.drain).toy(M.drain[1]))
oput(d, (0, .5), -1, 'X'); oput(d, (W, .5), 1, 'Y'); gin(d, M1, -1, '$V_{in1}$'); gin(d, M2, 1, '$V_{in2}$')
lab(d, (W / 2, -4.4), T('(a) çift uçlu çıkış: $(V_X - V_Y)/(V_{in1} - V_{in2})$', '(a) differential output: $(V_X - V_Y)/(V_{in1} - V_{in2})$'), 'center', c=GRY, fs=10)
x0 = 9.4; M1 = Fet(d, (x0, 0), a='drain'); M2 = NF(d, (x0 + W, 0)); tail(d, M1, M2)
M3 = PFr(d, (x0, YT)); M4 = PFet(d, (x0 + W, YT), a='source'); rail(d, x0 - .6, x0 + W + .6, YT)
d.add(elm.Line().at(M3.drain).toy(M1.drain[1])); d.add(elm.Line().at(M4.drain).toy(M2.drain[1]))
gx = M3.gate[0] + .35; Dn = (x0, M3.drain[1] - .3)
d.add(elm.Line().at(M3.gate).tox(M4.gate[0])); d.add(elm.Dot().at((gx, M3.gate[1]))); d.add(elm.Line().at((gx, M3.gate[1])).toy(Dn[1])); d.add(elm.Line().tox(x0)); d.add(elm.Dot().at(Dn))
lab(d, (x0 - .2, Dn[1]), 'X', 'right', fs=11)
oput(d, (x0 + W, .5), 1, '$V_{out}$'); gin(d, M1, -1, '$V_{in1}$'); gin(d, M2, 1, '$V_{in2}$')
lab(d, (x0 - .3, .9), T('küçük salınım', 'small swing'), 'right', c=COB, fs=9); lab(d, (x0 + W + .3, 1.1), T('büyük salınım', 'large swing'), c=ACC, fs=9)
lab(d, (x0 + W / 2, -4.4), T('(b) aktif yük, tek uçlu çıkış: $V_{out}/(V_{in1} - V_{in2})$', '(b) active load, single-ended output: $V_{out}/(V_{in1} - V_{in2})$'), 'center', c=GRY, fs=10)
lab(d, (x0 / 2 + W / 2, -5.1), T('ikisinde de kazanç büyüklüğü $g_{mn}(r_{on} \\parallel r_{op})$', 'gain magnitude $g_{mn}(r_{on} \\parallel r_{op})$ in both'), 'center', c=COB, fs=11)
save_sd(d, str(OUT / f"e2-16-karsilastirma{SUF}.svg"))
