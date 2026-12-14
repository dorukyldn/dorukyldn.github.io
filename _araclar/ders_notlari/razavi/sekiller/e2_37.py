"""Razavi Elektronik 2, Ders 37: gerilim-akim (paralel-paralel) geri besleme"""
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
def vi(d, x0, mode):
    X = lambda v: x0 + v
    d.add(dsp.Box(w=2.0, h=2.6).at((X(3), 0)).anchor('W').label('$A_1 = R_0$' if mode == 'gen' else '$R_0$', fontsize=12).color(COB))
    d.add(dsp.Box(w=2.0, h=1.6).at((X(3), -3.6)).anchor('W').label('$K$', fontsize=13).color(GRN))
    T2(d, (X(3), -1), (X(2.6), -1)); d.add(elm.Ground())
    T2(d, (X(3), -4.0), (X(2.6), -4.0)); d.add(elm.Ground())
    # geri dönüş: paralel, akım
    T2(d, (X(3), -3.2), (X(1.6), -3.2)); T2(d, (X(1.6), -3.2), (X(1.6), 1)); d.add(elm.Dot().at((X(1.6), 1)))
    if mode != 'rout':
        d.add(elm.SourceI().at((X(0), -1.2)).up(2.2).label('$I_{in}$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground().at((X(0), -1.2)))
        T2(d, (X(0), 1), (X(3), 1))
    else:
        T2(d, (X(1.6), 1), (X(3), 1)); lab(d, (X(1.4), 1.3), T('$I_{in}$ = 0 (açık)', '$I_{in}$ = 0 (open)'), 'right', c=ACC, fs=10)
    if mode == 'rin':
        d.add(elm.Resistor().at((X(2.2), 1)).down(1.6).label('$R_{in}$', loc='top', fontsize=10).color(COB)); d.add(elm.Ground()); d.add(elm.Dot().at((X(2.2), 1)))
        lab(d, (X(.5), 1.4), '$V_{in}$', 'center', c=ACC, fs=11)
        lab(d, (X(1.45), -2.2), '$K R_0 V_{in}/R_{in}$', 'right', c=GRN, fs=10)
        lab(d, (X(5.2), 1.45), '$R_0 V_{in}/R_{in}$', 'left', c=COB, fs=10)
    elif mode == 'rout':
        lab(d, (X(1.45), -2.2), '$K V_X$', 'right', c=GRN, fs=10); lab(d, (X(2.9), 1.45), '$I_1 = -K V_X$', 'right', c=COB, fs=10)
    else:
        lab(d, (X(1.45), -2.2), '$K V_{out}$', 'right', c=GRN, fs=10); lab(d, (X(2.95), 1.45), '$I_{in} - K V_{out}$', 'right', c=COB, fs=10)
        d.add(elm.Arrow().at((X(1.75), -1.4)).down(.8).color(GRN))
    # çıkış: paralel algılama
    if mode == 'rout':
        d.add(elm.Resistor().at((X(5), 1)).right(2.0).label('$R_{out}$', loc='top', fontsize=10).color(COB)); N = d.here
        lab(d, (X(5.1), .2), '$-K R_0 V_X$', 'left', c=COB, fs=10)
    else:
        T2(d, (X(5), 1), (X(7), 1)); N = (X(7), 1)
    d.add(elm.Dot().at(N)); T2(d, N, (N[0], -3.2)); T2(d, (N[0], -3.2), (X(5), -3.2)); T2(d, (X(5), -4.0), (X(5.6), -4.0)); d.add(elm.Ground())
    T2(d, (X(5), -1), (X(5.6), -1)); d.add(elm.Ground())
    if mode == 'rout':
        T2(d, N, (N[0] + 1.4, 1)); d.add(elm.SourceV().down(2.0).reverse().label('$V_X$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground())
        d.add(elm.Arrow().at((N[0] + 1.3, 1.35)).left(.8).color(ACC)); lab(d, (N[0] + .9, 1.75), '$I_X$', 'center', c=ACC, fs=11)
    elif mode == 'gen':
        T2(d, N, (N[0] + .9, 1)); d.add(elm.Dot(open=True)); lab(d, (N[0] + 1.1, 1), '$V_{out}$', 'left', fs=11)

d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
vi(d, 0, 'gen')
save_sd(d, str(OUT / f"e2-37-vi{SUF}.svg"))
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
vi(d, 0, 'rin'); lab(d, (3.8, -5.6), T('(a) giriş empedansı: $V_{in}/I_{in}$', '(a) input impedance: $V_{in}/I_{in}$'), 'center', c=GRY, fs=10)
vi(d, 11.0, 'rout'); lab(d, (15.0, -5.6), T('(b) çıkış empedansı: $V_X/I_X$', '(b) output impedance: $V_X/I_X$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-37-empedans{SUF}.svg"))

# CG geçiş empedansı kuvvetlendiricisi ve M2 geri beslemesi
def cgtia(d, x0, fb, YT=2.6, stage2=False):
    M1 = Fet(d, (x0, 0)); D = M1.drain
    d.add(elm.Resistor().at(D).up().toy(YT).label('$R_{D1}$' if stage2 else '$R_D$', loc='bottom', fontsize=11)); bias(d, M1.gate, '$V_b$')
    d.add(elm.Dot().at(D))
    d.add(elm.Line().at(M1.source).down(.4)); S = d.here; d.add(elm.Dot())
    d.add(elm.SourceI().at(S).down(1.4).reverse().label('$I_{in}$', loc='bottom', fontsize=11, color=ACC).color(ACC)); d.add(elm.Ground())
    lab(d, (x0 + .4, -1.0), '$M_1$', fs=11)
    if not fb:
        rail(d, x0 - .6, x0 + .6, YT); outd(d, D, '$V_{out}$', .9)
        d.add(elm.Arrow().at((S[0] - .9, S[1])).right(.7).color(COB)); lab(d, (S[0] - 1.0, S[1]), '$1/g_{m1}$', 'right', c=COB, fs=11)
        return M1
    O = D
    if stage2:
        x3 = D[0] + 1.4; d.add(elm.Line().at(D).tox(x3))
        M3 = Fet(d, (x3, D[1]), a='gate'); d.add(elm.Ground().at(M3.source))
        d.add(elm.Resistor().at(M3.drain).up().toy(YT).label('$R_{D2}$', loc='bottom', fontsize=11)); O = M3.drain; d.add(elm.Dot().at(O))
        lab(d, (M3.drain[0] + .35, M3.drain[1] - .9), '$M_3$', fs=11)
    xm = O[0] + 1.4
    M2 = NF(d, (xm, S[1]), a='drain')
    d.add(elm.Line().at(S).tox(M2.drain[0])); d.add(elm.Ground().at(M2.source))
    lab(d, (xm - .35, M2.center[1] - .9), '$M_2$', 'right', fs=11)
    G = M2.gate; xg = G[0] + .4
    d.add(elm.Line().at(G).tox(xg)); d.add(elm.Line().toy(O[1])); d.add(elm.Dot())
    d.add(elm.Line().at(O).tox(xg)); outd(d, (xg, O[1]), '$V_{out}$', .8)
    rail(d, x0 - .6, xg + .4, YT)
    return M1, O, S

d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
cgtia(d, 0, False); lab(d, (0, -4.0), T('(a) açık çevrim CG: $R_0 = R_D$', '(a) open-loop CG: $R_0 = R_D$'), 'center', c=GRY, fs=10)
cgtia(d, 6.0, True); lab(d, (7.2, -4.0), T('(b) $M_2$ çıkışı algılar, akım döndürür: $K = g_{m2}$', '(b) $M_2$ senses the output, returns a current: $K = g_{m2}$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-37-cg{SUF}.svg"))

# Pozitif geri besleme: araya CS katı
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
M1, O, S = cgtia(d, 0, True, YT=3.4, stage2=True)
lab(d, (M1.drain[0] - .35, M1.drain[1] + .45), '↓', 'center', c=ACC, fs=14); lab(d, (O[0] - .35, O[1] + .45), '↑', 'center', c=ACC, fs=14)
lab(d, (2.4, -4.2), T('$M_2$ kapısı ↑ → $M_2$ akımı ↑ → $M_1$ savağı ↓ → $M_3$ savağı ↑: pozitif ✗', 'gate of $M_2$ ↑ → $M_2$ current ↑ → drain of $M_1$ ↓ → drain of $M_3$ ↑: positive ✗'), 'center', c=ACC, fs=10)
save_sd(d, str(OUT / f"e2-37-pozitif{SUF}.svg"))
