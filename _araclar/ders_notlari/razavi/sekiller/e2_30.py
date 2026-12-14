"""E2-30 şekilleri: bant genişliğinin artması, çıkış empedansının değişmesi, doğrusallık, ideal ve gerçek kaynaklar, gerilim ve akım ölçümü."""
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


# 1) Bant genişliğinin artması
w = np.logspace(-1, 3, 500); A0, K, wp = 100, .09, 1.0
A = A0 / (1 + 1j * w / wp); H = A / (1 + K * A)
fig, ax = plt.subplots(figsize=(5.8, 3.0))
ax.loglog(w, abs(A), color=ACC, lw=1.8, label=T('açık çevrim $\\lvert A_1 \\rvert$', 'open loop $\\lvert A_1 \\rvert$').replace('\\lvert ', '|').replace(' \\rvert', '|'))
ax.loglog(w, abs(H), color=COB, lw=1.8, label=T('kapalı çevrim $|Y/X|$', 'closed loop $|Y/X|$'))
ax.axvline(wp, color=ACC, lw=.7, ls=':'); ax.axvline(wp * (1 + K * A0), color=COB, lw=.7, ls=':')
ax.text(wp * 1.1, .25, '$\\omega_{p0}$', color=ACC, fontsize=10); ax.text(wp * (1 + K * A0) * 1.1, .25, '$(1 + K A_0)\\,\\omega_{p0}$', color=COB, fontsize=10)
ax.set_xlabel(T('$\\omega / \\omega_{p0}$', '$\\omega / \\omega_{p0}$')); ax.set_ylabel(T('genlik', 'magnitude')); ax.legend(fontsize=8, frameon=False, loc='lower left'); clean(ax); F(ax)
ax.set_title(T('$A_0$ = 100, $K$ = 0,09: kazanç 10 kat düşer, bant genişliği 10 kat artar', '$A_0$ = 100, $K$ = 0.09: gain drops 10×, bandwidth grows 10×'), fontsize=9, color=GRY)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-30-bant{SUF}.svg"))

# 2) Çıkış direnci: CE katmanı, Thevenin eşdeğerleri
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
Q = Npn(d, (0, 0)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Resistor().at(Q.collector).up().toy(2.6).label('$R_C$', loc='bottom')); rail(d, -.6, .6, 2.6, '$V_{CC}$')
vin(d, Q.base)
d.add(elm.Line().at(Q.collector).right(1.6)); P = d.here; d.add(elm.Dot())
d.add(elm.Resistor().down().toy(Q.emitter[1] - .6).label('$R_L$', loc='bottom').color(ACC)); d.add(elm.Ground().color(ACC))
outp(d, P, '$V_{out}$', .8)
L(d, (.8, -3.0), T('(a) yüklü CE katmanı', '(a) loaded CE stage'), fontsize=10, color=GRY)
def thev(d, x0, vt, rt, cap):
    S = d.add(elm.SourceV().at((x0, -1.6)).up(2.2).label(vt, loc='bottom', fontsize=11))
    d.add(elm.Resistor().right(2.2).label(rt, loc='top', fontsize=11)); P = d.here; d.add(elm.Dot())
    d.add(elm.Resistor().down().toy(-1.6).label('$R_L$', loc='bottom').color(ACC)); d.add(elm.Line().tox(x0))
    d.add(elm.Ground().at((x0 + 1.1, -1.6)))
    outp(d, P, '$V_{out}$', .8)
    L(d, (x0 + 1.4, -3.0), cap, fontsize=10, color=GRY)
thev(d, 6.0, '$-g_m R_C V_{in}$', '$R_{out1} = R_C$', T('(b) açık çevrim eşdeğeri', '(b) open-loop equivalent'))
thev(d, 12.6, '$\\frac{A_1}{1 + K A_1} X$', '$R_{out2}$', T('(c) kapalı çevrim eşdeğeri', '(c) closed-loop equivalent'))
save_sd(d, str(OUT / f"e2-30-cikis{SUF}.svg"))

# 3) Doğrusallık: artımsal kazanç çıkış genliğine göre (kendi modelimiz)
y = np.linspace(0, .95, 300); A0, K = 100, .1
Ainc = A0 * (1 - y ** 2)               # Vout = Vm tanh(...) için artımsal kazanç, y = Vout/Vm
Gc = Ainc / (1 + K * Ainc)
fig, ax = plt.subplots(figsize=(5.4, 3.0))
ax.plot(100 * y, 100 * Ainc / A0, color=ACC, lw=1.8, label=T('açık çevrim (fark çifti)', 'open loop (differential pair)'))
ax.plot(100 * y, 100 * Gc / (A0 / (1 + K * A0)), color=COB, lw=1.8, label=T('kapalı çevrim, $K$ = 0,1', 'closed loop, $K$ = 0.1'))
ax.set_xlabel(T('çıkış genliği, doyma değerinin %\'si', 'output level, % of saturation')); ax.set_ylabel(T('artımsal kazanç, %', 'incremental gain, %'))
ax.set_title(T('küçük sinyal değerine göre (VARSAYIM: tanh modeli, $A_0$ = 100)', 'relative to the small-signal value (ASSUMPTION: tanh model, $A_0$ = 100)'), fontsize=9, color=GRY)
ax.set_ylim(0, 105); ax.legend(fontsize=8, frameon=False, loc='lower left'); clean(ax); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-30-dogrusal{SUF}.svg"))

# 4) İdeal ve gerçek kaynaklar
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
def vs(d, x0, real):
    d.add(elm.SourceV().at((x0, 0)).up(2.0)); 
    if real: d.add(elm.Resistor().right(1.6).label('$R_{out}$', loc='top', fontsize=11).color(ACC))
    else: d.add(elm.Line().right(1.6))
    d.add(elm.Dot(open=True)); d.add(elm.Line().at((x0, 0)).right(1.6)); d.add(elm.Dot(open=True))
def cs(d, x0, real):
    d.add(elm.SourceI().at((x0, 0)).up(2.0)); d.add(elm.Line().right(1.8)); d.add(elm.Dot(open=True)); d.add(elm.Line().at((x0, 0)).right(1.8)); d.add(elm.Dot(open=True))
    if real: d.add(elm.Resistor().at((x0 + 1.0, 2.0)).down(2.0).label('$R_{out}$', loc='bottom', fontsize=11).color(ACC))
vs(d, 0, False); vs(d, 3.6, True); cs(d, 8.2, False); cs(d, 11.8, True)
for x, t in ((.8, T('ideal gerilim\n$R_{out} = 0$', 'ideal voltage\n$R_{out} = 0$')), (4.4, T('gerçek gerilim\n$R_{out}$ küçük', 'real voltage\n$R_{out}$ small')), (9.1, T('ideal akım\n$R_{out} = \\infty$', 'ideal current\n$R_{out} = \\infty$')), (12.7, T('gerçek akım\n$R_{out}$ büyük', 'real current\n$R_{out}$ large'))):
    L(d, (x, -.9), t, fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-30-kaynak{SUF}.svg"))

# 5) Gerilim ve akım ölçümü
d = schemdraw.Drawing(show=False); d.config(fontsize=11, unit=2)
def ce(d, x0, meter):
    Q = Npn(d, (x0, 0)); d.add(elm.Resistor().at(Q.collector).up().toy(2.6).label('$R_C$', loc='bottom')); rail(d, x0 - .6, x0 + .6, 2.6, '$V_{CC}$'); vin(d, Q.base)
    if meter == 'V':
        d.add(elm.Line().at(Q.collector).right(1.6)); P = d.here; d.add(elm.Dot())
        d.add(elm.MeterV().down().toy(Q.emitter[1] - .8).color(COB)); d.add(elm.Ground())
        d.add(elm.Ground().at(Q.emitter))
        L(d, (P[0] + .6, (P[1] + Q.emitter[1]) / 2 - .4), T('$Z \\to \\infty$', '$Z \\to \\infty$'), halign='left', fontsize=11, color=COB)
    else:
        d.add(elm.MeterA().at(Q.emitter).down(1.6).color(ACC)); d.add(elm.Ground())
        L(d, (Q.emitter[0] + .6, Q.emitter[1] - .8), T('$Z \\to 0$', '$Z \\to 0$'), halign='left', fontsize=11, color=ACC)
ce(d, 0, 'V'); L(d, (.8, -3.6), T('(a) gerilim: paralel, yüksek empedans', '(a) voltage: in parallel, high impedance'), fontsize=10, color=GRY)
ce(d, 6.5, 'A'); L(d, (6.6, -3.6), T('(b) akım: seri, düşük empedans', '(b) current: in series, low impedance'), fontsize=10, color=GRY)
save_sd(d, str(OUT / f"e2-30-olcum{SUF}.svg"))
