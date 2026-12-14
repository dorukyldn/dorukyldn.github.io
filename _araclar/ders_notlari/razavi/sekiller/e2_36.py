"""Razavi Elektronik 2, Ders 36: gerilim-gerilim geri beslemesi, acik cevrim parametreleri, bant genisligi, ozet"""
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
def spk(d, xy): pass

# 1) Açık çevrim A1: QF bazı AC toprak
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
Q1 = Npn(d, (0, 0), a='base'); vin(d, Q1.base)
d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_{C1}$', loc='bottom'))
C1 = Q1.collector; xq2 = C1[0] + 1.4; d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(xq2)); lab(d, (C1[0] + .3, C1[1] + .3), 'X', fs=10)
Q2 = Npn(d, (xq2, C1[1]), a='base'); d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_{C2}$', loc='bottom')); d.add(elm.Ground().at(Q2.emitter))
outd(d, Q2.collector, '$V_{out}$', .9)
xf = Q1.emitter[0] + 1.6
QF = d.add(elm.BjtNpn(circle=True).theta(0).at((xf, -2.6)).anchor('emitter').reverse())
d.add(elm.Line().at(Q1.emitter).toy(QF.emitter[1])); d.add(elm.Line().tox(QF.emitter[0])); E = (Q1.emitter[0], QF.emitter[1]); d.add(elm.Dot().at(QF.emitter))
d.add(elm.Line().at(QF.emitter).down(.2)); d.add(elm.SourceI().down(1.2).label('$I_F$', loc='bottom', fontsize=10)); d.add(elm.Ground())
d.add(elm.Line().at(QF.collector).up(.4)); rail(d, QF.collector[0] - .4, QF.collector[0] + .4, QF.collector[1] + .4, ''); lab(d, (QF.collector[0] - .5, QF.collector[1] + .45), '$V_{CC}$', 'right', fs=10); rail(d, -.3, Q2.collector[0] + 1.6, YT, '$V_{CC}$')
d.add(elm.Line().at(QF.base).right(.4)); d.add(elm.Ground()); lab(d, (QF.base[0] + .6, QF.base[1] + .3), T('AC toprak', 'AC ground'), fs=9, c=GRY)
lab(d, (QF.center[0] - .8, QF.center[1] - .2), '$Q_F$', 'right', fs=10)
d.add(elm.Arrow().at((Q1.emitter[0] - .9, -1.6)).right(.7).color(COB)); lab(d, (Q1.emitter[0] - 1.0, -1.6), '$1/g_{mF}$', 'right', c=COB, fs=11)
lab(d, (1.6, -5.6), T('(a) açık çevrim: döngü açılır, $Q_F$ bazı AC toprağa', '(a) open loop: loop opened, base of $Q_F$ at AC ground'), 'center', c=GRY, fs=10)
x = 10.0
Q1 = Npn(d, (x, 0), a='base'); vin(d, Q1.base)
d.add(elm.Resistor().at(Q1.collector).up().toy(YT).label('$R_{C1} \\parallel r_{\\pi 2}$', loc='bottom'))
d.add(elm.Dot().at(Q1.collector)); outd(d, Q1.collector, '$V_X$', .9)
d.add(elm.Resistor().at(Q1.emitter).down(1.6).label('$1/g_{mF}$', loc='bottom', color=COB).color(COB)); d.add(elm.Ground())
rail(d, x - .3, x + 1.6, YT, '$V_{CC}$')
d.add(elm.Arrow().at((Q1.base[0] - .3, Q1.base[1] - 1.0)).right(.7).color(COB)); lab(d, (Q1.base[0] - .4, Q1.base[1] - 1.0), '$R_{in} \\approx 2 r_{\\pi 1}$', 'right', c=COB, fs=11)
lab(d, (x + .6, -5.6), T('(b) ilk kat: dejenere CE', '(b) first stage: degenerated CE'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-36-acik{SUF}.svg"))

# 2) Kapasitif yüklü tampon
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
M1 = NF(d, (0, 0)); D = M1.drain
d.add(elm.Resistor().at(D).up().toy(YT).label('$R_D$', loc='bottom', fontsize=11)); d.add(elm.Dot().at(D))
d.add(elm.Line().at(D).left(1.0)); d.add(elm.Capacitor().down(1.4).label('$C_L$', loc='bottom', color=ACC).color(ACC)); d.add(elm.Ground())
x2 = M1.gate[0] + 1.6; M2 = Fet(d, (x2, D[1]), a='gate'); d.add(elm.Line().at(D).tox(M2.gate[0]))
d.add(elm.Line().at(M2.drain).toy(YT)); rail(d, -1.6, M2.drain[0] + 1.2, YT)
d.add(elm.Line().at(M2.source).down(.4)); O = d.here; d.add(elm.Dot())
d.add(elm.SourceI().down(1.4).label('$I_1$', loc='bottom', fontsize=10)); d.add(elm.Ground())
outd(d, O, '$V_{out}$', 1.0)
d.add(elm.Line().at(O).left(.4)); d.add(elm.Line().toy(M1.gate[1])); d.add(elm.Line().tox(M1.gate[0]))
d.add(elm.Line().at(M1.source).down(.6)); d.add(elm.Dot(open=True)); lab(d, (M1.source[0] - .25, M1.source[1] - .6), '$V_{in}$', 'right', c=ACC)
lab(d, (-.35, -1.3), '$M_1$', 'right'); lab(d, (M2.drain[0] + .35, M2.drain[1] - .9), '$M_2$')
save_sd(d, str(OUT / f"e2-36-tampon{SUF}.svg"))

# 3) Kendi notumuz: frekans yanıtı (VARSAYIM gm=5 mS, RD=2 kΩ, CL=1 pF)
gm, RD, CL = 5e-3, 2e3, 1e-12
f = np.logspace(6, 10.5, 400); s = 2j * np.pi * f
A = gm * RD / (1 + s * RD * CL); H = A / (1 + A)
fig, ax = plt.subplots(figsize=(5.6, 3.0))
ax.semilogx(f / 1e6, 20 * np.log10(np.abs(A) / (gm * RD)), color=ACC, lw=1.8, label=T('açık çevrim $A_1/A_1(0)$', 'open loop $A_1/A_1(0)$'))
ax.semilogx(f / 1e6, 20 * np.log10(np.abs(H) / np.abs(H[0])), color=COB, lw=1.8, label=T('kapalı çevrim (normalize)', 'closed loop (normalized)'))
for fp, c in ((1 / (2 * np.pi * RD * CL), ACC), ((1 + gm * RD) / (2 * np.pi * RD * CL), COB)): ax.axvline(fp / 1e6, color=c, lw=.8, ls=':')
ax.axhline(-3, color=GRY, lw=.6, ls='--')
ax.set_xlabel(T('frekans (MHz)', 'frequency (MHz)')); ax.set_ylabel(T('genlik (dB)', 'magnitude (dB)')); ax.set_ylim(-30, 3); ax.legend(fontsize=8, frameon=False, loc='lower left'); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-36-bant{SUF}.svg"))

# 4) Özet: iki katlı MOS, yanlış ve doğru bağlantı
def cs2(d, x0, ok):
    YT = 3.8
    M1 = Fet(d, (x0, 0))
    if ok: vin(d, M1.gate)
    d.add(elm.Resistor().at(M1.drain).up().toy(YT).label('$R_{D1}$', loc='bottom'))
    C1 = M1.drain; x2 = C1[0] + 1.4; d.add(elm.Dot().at(C1)); d.add(elm.Line().at(C1).tox(x2))
    M2 = Fet(d, (x2, C1[1]), a='gate'); d.add(elm.Resistor().at(M2.drain).up().toy(YT).label('$R_{D2}$', loc='bottom')); d.add(elm.Ground().at(M2.source))
    O = M2.drain; xr = O[0] + 1.5; rail(d, x0 - .3, xr + .6, YT, '$V_{DD}$')
    d.add(elm.Dot().at(O)); d.add(elm.Line().at(O).tox(xr)); P = d.here; outd(d, P, '$V_{out}$', .7)
    d.add(elm.Resistor().at(P).down().toy(-2.6).label('$R_1$', loc='bottom')); U = d.here; d.add(elm.Dot())
    d.add(elm.Resistor().down(1.4).label('$R_2$', loc='bottom')); d.add(elm.Ground())
    if ok:
        d.add(elm.Line().at(U).tox(M1.source[0])); d.add(elm.Line().toy(M1.source[1]))
    else:
        d.add(elm.Line().at(M1.source).down(.5)); d.add(elm.Dot(open=True)); lab(d, (M1.source[0] + .25, M1.source[1] - .5), '$V_{in}$', c=ACC)
        d.add(elm.Line().at(U).tox(M1.gate[0] - .8)); d.add(elm.Line().toy(M1.gate[1])); d.add(elm.Line().tox(M1.gate[0]))
    lab(d, (U[0] + .3, U[1] + .35), '$U$', fs=11)
    return M1, M2
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
cs2(d, 0, False); lab(d, (2.0, -5.0), T('(a) giriş kaynağa, dönüş kapıya + CS katı: pozitif ✗', '(a) input to the source, return to the gate + CS stage: positive ✗'), 'center', c=ACC, fs=10)
cs2(d, 9.5, True); lab(d, (11.5, -5.0), T('(b) giriş kapıya, dönüş kaynağa: negatif ✓', '(b) input to the gate, return to the source: negative ✓'), 'center', c=GRN, fs=10)
save_sd(d, str(OUT / f"e2-36-ozet{SUF}.svg"))
