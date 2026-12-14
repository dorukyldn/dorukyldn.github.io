"""E2-28 şekilleri: evirmeyen kuvvetlendirici olarak geri besleme, birim dirençlerle oran, döngü kazancı hesabı, birim kazançlı tampon, kendi örneğimiz."""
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

import matplotlib.patches as mp

def noninv(d, x0=0, y0=0, labels=True, buffer=False):
    O = d.add(elm.Opamp(leads=True).right().flip().at((x0, y0)))
    d.add(dsp.Line().at(O.in2).left(1.2)); lab(d, (O.in2[0] - 1.35, O.in2[1]), '$X$', 'right', fs=12)
    d.add(dsp.Line().at(O.out).right(1.2)); P = d.here; d.add(dsp.Dot()); d.add(dsp.Arrow().right(1.2)); lab(d, (P[0] + 1.35, P[1]), '$Y$', 'left', fs=12)
    xl = O.in1[0] - .7
    if buffer:
        yb = O.in1[1] - 1.0
        d.add(dsp.Line().at(P).toy(yb)); d.add(dsp.Line().tox(xl)); d.add(dsp.Line().toy(O.in1[1])); d.add(dsp.Line().tox(O.in1[0]))
        return O
    R1 = d.add(elm.Resistor().at(P).down(2.2).label('$R_1$', loc='bottom', fontsize=12))
    U = d.here; d.add(dsp.Dot())
    d.add(elm.Resistor().down(2.2).label('$R_2$', loc='bottom', fontsize=12)); d.add(elm.Ground())
    d.add(dsp.Line().at(U).tox(xl)); d.add(dsp.Line().toy(O.in1[1])); d.add(dsp.Line().tox(O.in1[0]))
    lab(d, (xl + 1.0, U[1] - .35), '$U$', 'center', fs=12)
    if labels:
        lab(d, (O.center[0] + .3, O.center[1] + 1.6), T('$A_1$: çıkarıcı + kuvvetlendirici', '$A_1$: subtractor + amplifier'), 'center', fs=9, c=GRY)
        lab(d, (P[0] + .9, U[1] - 1.1), T('geri besleme ağı\n$K = R_2/(R_1 + R_2)$', 'feedback network\n$K = R_2/(R_1 + R_2)$'), 'left', fs=9, c=GRY)
    return O

# 1) Evirmeyen kuvvetlendirici
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
noninv(d)
save_sd(d, str(OUT / f"e2-28-noninv{SUF}.svg"))

# 2) Birim dirençler
fig, ax = plt.subplots(figsize=(5.6, 3.0))
w, h, s = .6, 3.0, 1.3
for i in range(4):
    x = i * s
    ax.add_patch(mp.Rectangle((x, 0), w, h, fc=(GRN if i == 0 else COB), alpha=.35, ec=(GRN if i == 0 else COB), lw=1.4))
    for yy in (.05, h - .35):
        ax.add_patch(mp.Rectangle((x + .12, yy), w - .24, .3, fc='#888888', ec='none'))
met = dict(color='#888888', lw=4, solid_capstyle='round')
ax.plot([w / 2, s + w / 2], [h + .3, h + .3], **met); ax.plot([w / 2, w / 2], [h - .2, h + .3], **met); ax.plot([s + w / 2, s + w / 2], [h - .2, h + .3], **met)
ax.plot([s + w / 2, 2 * s + w / 2], [-.3, -.3], **met); ax.plot([s + w / 2] * 2, [.2, -.3], **met); ax.plot([2 * s + w / 2] * 2, [.2, -.3], **met)
ax.plot([2 * s + w / 2, 3 * s + w / 2], [h + .3, h + .3], **met); ax.plot([2 * s + w / 2] * 2, [h - .2, h + .3], **met); ax.plot([3 * s + w / 2] * 2, [h - .2, h + .3], **met)
ax.plot([w / 2, w / 2], [.2, -.7], **met); ax.text(w / 2, -.95, T('toprak', 'ground'), ha='center', va='top', fontsize=9)
ax.plot([3 * s + w / 2] * 2, [.2, -.7], **met); ax.text(3 * s + w / 2, -.95, '$Y$', ha='center', va='top', fontsize=11)
ax.text(.7 * s / 2 + .1, h + .5, '$U$', ha='center', va='bottom', fontsize=11)
ax.text(w / 2, h / 2, '$R_2$', ha='center', va='center', fontsize=11, rotation=90)
for i in (1, 2, 3): ax.text(i * s + w / 2, h / 2, T('birim', 'unit'), ha='center', va='center', fontsize=8, rotation=90)
ax.annotate('', xy=(s - .1, -1.55), xytext=(3 * s + w + .1, -1.55), arrowprops=dict(arrowstyle='<->', color=ACC, lw=1))
ax.text(2 * s + w / 2, -1.7, '$R_1 = 3 R_2$', ha='center', va='top', color=ACC, fontsize=10)
ax.set_xlim(-.6, 3 * s + w + .6); ax.set_ylim(-2.3, h + 1.0); ax.set_aspect('equal'); ax.axis('off')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-28-birim{SUF}.svg"))

# 3) Döngü kazancı hesabı
def brk(d, x0, mode):
    d.add(dsp.Arrow().at((x0, 0)).right(1.2)); lab(d, (x0 - .1, 0), '$0$', 'right', fs=12)
    S = d.add(dsp.Sum().anchor('W').at((x0 + 1.2, 0)))
    lab(d, (x0 + 1.35, .45), '+', 'center', fs=11); lab(d, (x0 + 1.95, -.55), '−', 'center', fs=13, c=ACC)
    d.add(dsp.Arrow().at(S.E).right(1.2)); B = d.add(dsp.Box(w=1.6, h=1.2).anchor('W').label('$A_1$', fontsize=13).color(COB))
    yb = -2.2
    if mode == 'a':
        d.add(dsp.Line().at(B.E).right(1.2)); P = d.here; d.add(dsp.Line().toy(yb)); d.add(dsp.Arrow().tox(B.center[0] + .8))
        Kb = d.add(dsp.Box(w=1.6, h=1.0).anchor('E').label('$K$', fontsize=13).color(GRN))
        d.add(dsp.Arrow().at(Kb.W).tox(S.S[0] + 1.0)); d.add(dsp.Dot(open=True)); lab(d, (S.S[0] + 1.0, yb - .45), '$V_F$', 'center', fs=11, c=ACC)
        d.add(dsp.Dot(open=True).at((S.S[0], yb))); d.add(dsp.Arrow().at((S.S[0], yb)).toy(S.S[1])); lab(d, (S.S[0], yb - .45), '$V_{test}$', 'center', fs=11, c=COB)
    else:
        d.add(dsp.Arrow().at(B.E).right(.9)); d.add(dsp.Dot(open=True)); lab(d, (d.here[0], .45), '$V_F$', 'center', fs=11, c=ACC)
        q = (d.here[0] + .7, 0); d.add(dsp.Dot(open=True).at(q)); lab(d, (q[0] + .1, .45), '$V_{test}$', 'center', fs=11, c=COB)
        d.add(dsp.Line().at(q).right(.8)); d.add(dsp.Line().toy(yb)); d.add(dsp.Arrow().tox(B.center[0] + .8))
        Kb = d.add(dsp.Box(w=1.6, h=1.0).anchor('E').label('$K$', fontsize=13).color(GRN))
        d.add(dsp.Line().at(Kb.W).tox(S.S[0])); d.add(dsp.Arrow().toy(S.S[1]))
    return S

d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
brk(d, 0, 'a'); lab(d, (3.4, -3.6), T('(a) döngü geri besleme yolunda kırıldı', '(a) loop broken in the feedback path'), 'center', c=GRY, fs=10)
brk(d, 9.0, 'b'); lab(d, (12.6, -3.6), T('(b) döngü $A_1$ çıkışında kırıldı', '(b) loop broken at the output of $A_1$'), 'center', c=GRY, fs=10)
lab(d, (8.0, -4.4), T('döngü kazancı $= -V_F / V_{test} = K A_1$', 'loop gain $= -V_F / V_{test} = K A_1$'), 'center', c=ACC, fs=11)
save_sd(d, str(OUT / f"e2-28-dongu{SUF}.svg"))

# 4) Birim kazançlı tampon
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
noninv(d, buffer=True)
save_sd(d, str(OUT / f"e2-28-tampon{SUF}.svg"))

# 5) Kendi örneğimiz: döngü kazancı ve kazanç hatası
Tl = np.logspace(0, 4, 400)
fig, ax = plt.subplots(figsize=(5.4, 3.0))
ax.loglog(Tl, 100 / (1 + Tl), color=COB, lw=1.8, label=T('$1/K$ değerinden sapma', 'deviation from $1/K$'))
ax.loglog(Tl, 100 / (2 + Tl), color=ACC, lw=1.4, ls='--', label=T('$A_1$ yarıya inince değişim', 'change when $A_1$ halves'))
for t in (10, 100, 1000): ax.plot(t, 100 / (1 + t), 'o', color=COB, ms=4)
ax.set_xlabel(T('döngü kazancı $K A_1$', 'loop gain $K A_1$')); ax.set_ylabel(T('sapma / değişim, %', 'deviation / change, %'))
ax.legend(fontsize=8, frameon=False); clean(ax); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-28-hata{SUF}.svg"))
