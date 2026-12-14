"""E2-27 şekilleri: hız sabitleyici örneği, genel negatif geri besleme sistemi, açık ve kapalı çevrim, kapalı çevrim kazancı."""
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

def fbloop(d, x0=0, y0=0, K='$K$', A='$A_1$', labels=True, open_=False):
    d.add(dsp.Arrow().at((x0, y0)).right(1.6).label('$X$', loc='top', fontsize=12))
    S = d.add(dsp.Sum().anchor('W').at((x0 + 1.6, y0)))
    lab(d, (x0 + 1.75, y0 + .45), '+', 'center', fs=11); lab(d, (x0 + 2.35, y0 - .55), '−', 'center', fs=13, c=ACC)
    d.add(dsp.Arrow().at(S.E).right(2.2).label(T('$X - U$\n(hata)', '$X - U$\n(error)') if labels else '', loc='top', fontsize=10))
    B = d.add(dsp.Box(w=2.0, h=1.4).anchor('W').label(A, fontsize=13).color(COB))
    d.add(dsp.Line().at(B.E).right(1.4)); P = d.here; d.add(dsp.Dot()); d.add(dsp.Arrow().right(1.4).label('$Y$', loc='top', fontsize=12))
    if labels: lab(d, (P[0] + .15, P[1] - .5), T('algılama', 'sensing'), 'left', fs=9, c=GRY)
    yb = y0 - 2.4
    d.add(dsp.Line().at(P).toy(yb)); d.add(dsp.Arrow().tox(B.center[0] + 1.0))
    Kb = d.add(dsp.Box(w=2.0, h=1.2).anchor('E').label(K, fontsize=13).color(GRN))
    if open_:
        d.add(dsp.Line().at(Kb.W).left(1.0).color(GRY)); lab(d, (Kb.W[0] - 1.5, yb), '×', 'center', fs=16, c=ACC)
    else:
        d.add(dsp.Line().at(Kb.W).tox(S.S[0])); d.add(dsp.Arrow().toy(S.S[1]).label(T('$U = KY$\n(geri besleme)', '$U = KY$\n(feedback)') if labels else '', loc='bottom', fontsize=10))
    if labels: lab(d, (B.center[0] + 1.0, yb - .95), T('geri besleme ağı', 'feedback network'), 'center', fs=9, c=GRY); lab(d, (S.center[0], y0 + .9), T('çıkarıcı', 'subtractor'), 'center', fs=9, c=GRY)
    return S, B

# 1) Hız sabitleyici
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
C = d.add(dsp.Box(w=3.0, h=1.4).at((6.0, 0)).anchor('W').label(T('motor + araç', 'engine + car'), fontsize=11).color(COB))
d.add(dsp.Arrow().at(C.E).right(1.4).label(T('hız', 'speed'), loc='top', fontsize=10))
Sp = d.add(dsp.Box(w=2.8, h=1.4).anchor('W').label(T('hız göstergesi', 'speedometer'), fontsize=10))
O = d.add(elm.Opamp(leads=True).right().anchor('out').at((4.4, -2.6)))
yb = -5.4
d.add(dsp.Line().at(Sp.S).toy(yb)); d.add(dsp.Line().tox(O.in1[0] - 1.8)); d.add(dsp.Line().toy(O.in1[1])); d.add(dsp.Arrow().tox(O.in1[0]))
lab(d, (8.0, yb + .35), '$V_{SP}$', 'center', fs=11)
d.add(dsp.Line().at(O.in2).left(.6)); d.add(elm.Battery().down(1.0).label('500 mV', loc='top', fontsize=10).reverse()); d.add(elm.Ground())
d.add(dsp.Line().at(O.out).tox(5.0)); d.add(dsp.Line().toy(0)); d.add(dsp.Arrow().tox(6.0))
lab(d, (8.8, -1.6), T('döngü: araç → gösterge → op-amp → motor', 'loop: car → speedometer → op amp → engine'), 'center', c=GRY, fs=9)
save_sd(d, str(OUT / f"e2-27-hiz{SUF}.svg"))

# 2) Genel negatif geri besleme sistemi
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
fbloop(d)
save_sd(d, str(OUT / f"e2-27-genel{SUF}.svg"))

# 3) Açık ve kapalı çevrim
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
fbloop(d, 0, 0, K='$K = 0$', labels=False, open_=True); lab(d, (5.0, -4.0), T('(a) açık çevrim: $Y/X = A_1$', '(a) open loop: $Y/X = A_1$'), 'center', c=GRY, fs=10)
fbloop(d, 11.0, 0, K='$K \\neq 0$', labels=False); lab(d, (16.0, -4.0), T('(b) kapalı çevrim: $Y/X = A_1/(1 + K A_1)$', '(b) closed loop: $Y/X = A_1/(1 + K A_1)$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-27-cevrim{SUF}.svg"))

# 4) Kendi örneğimiz: kapalı çevrim kazancı ve hata
K = .25; A = np.logspace(0, 4, 400)
fig, ax = plt.subplots(1, 2, figsize=(8.4, 2.9))
ax[0].semilogx(A, A / (1 + K * A), color=COB, lw=1.8); ax[0].axhline(1 / K, color=ACC, lw=.9, ls='--'); ax[0].text(1.3, 1 / K + .15, '$1/K = 4$', color=ACC, fontsize=9)
ax[0].set_xlabel(T('açık çevrim kazancı $A_1$', 'open-loop gain $A_1$')); ax[0].set_ylabel(T('kapalı çevrim kazancı', 'closed-loop gain')); ax[0].set_ylim(0, 4.6); clean(ax[0]); F(ax[0])
ax[0].set_title('$K$ = 0' + DEC('.25'), fontsize=9, color=GRY)
ax[1].loglog(A, 1 / (1 + K * A), color=ACC, lw=1.8); ax[1].set_xlabel(T('açık çevrim kazancı $A_1$', 'open-loop gain $A_1$')); ax[1].set_ylabel(T('hata / giriş', 'error / input')); clean(ax[1]); F(ax[1])
ax[1].set_title('$1/(1 + K A_1)$', fontsize=9, color=GRY)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-27-kazanc{SUF}.svg"))
