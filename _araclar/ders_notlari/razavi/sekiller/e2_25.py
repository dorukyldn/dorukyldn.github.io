"""E2-25 şekilleri: izleyici çıkış empedansının iki durumu, kaskodda Miller ayrıştırması, diferansiyel çiftin yarım devresi, geçiş frekansı ölçüm düzeni ve akım kazancı."""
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

def cg(d, xy, y2, t, c=COB, side='bottom'):
    d.add(elm.Dot().at(xy)); d.add(elm.Capacitor().at(xy).down().toy(y2).label(t, loc=side, color=c, fontsize=10).color(c)); d.add(elm.Ground())
def voutl(d, xy, l=2.0, t='$V_{out}$'):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); lab(d, (xy[0] + l + .2, xy[1]), t, fs=11)

# 1) Çıkış empedansının iki durumu (Bode asimptotları)
fig, ax = plt.subplots(1, 2, figsize=(8.4, 2.9), sharey=True)
w = np.logspace(-1, 2, 400)
for a, (z, p, t) in zip(ax, ((10, 1, T('durum 1: $g_m < 1/R_G$', 'case 1: $g_m < 1/R_G$')), (1, 10, T('durum 2: $g_m > 1/R_G$ (endüktif)', 'case 2: $g_m > 1/R_G$ (inductive)')))):
    Z = np.abs((1 + 1j * w / z) / (1 + 1j * w / p))
    a.loglog(w, Z, color=ACC if z < p else COB, lw=1.8)
    a.axvline(p, color=GRY, lw=.8, ls=':'); a.axvline(z, color=GRY, lw=.8, ls=':')
    a.text(p * 1.1, .13 if z > p else 12, T('kutup\n$g_m/C_{GS}$', 'pole\n$g_m/C_{GS}$'), fontsize=8, color=GRY)
    a.text(z * 1.1, 12 if z > p else .13, T('sıfır\n$1/(R_G C_{GS})$', 'zero\n$1/(R_G C_{GS})$'), fontsize=8, color=GRY)
    a.text(.12, 1.15, '$1/g_m$', fontsize=9); a.text(30, (p / z) * 1.15, '$R_G$', fontsize=9)
    a.set_title(t, fontsize=9, color=GRY); a.set_xlabel('$\\omega$ ' + T('(log)', '(log)')); a.set_xticks([]); a.set_yticks([]); clean(a)
ax[0].set_ylabel('$|Z_{out}|$ (log)'); ax[0].set_ylim(.08, 30)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-25-zout{SUF}.svg"))

# 2) Bipolar kaskod: Miller ayrıştırması sonrası
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q1 = Npn(d, (0, -1.3)); d.add(elm.Ground().at(Q1.emitter)); Q2 = Npn(d, (0, 1.3))
d.add(elm.Line().at(Q1.collector).toy(Q2.emitter[1])); Bn = (0, (Q1.collector[1] + Q2.emitter[1]) / 2); d.add(elm.Dot().at(Bn))
lab(d, (-.25, Bn[1]), 'B', 'right', fs=11, c=GRY)
d.add(elm.Line().at(Q2.base).left(.5)); lab(d, (Q2.base[0] - .6, Q2.base[1]), '$V_b$', 'right', fs=11)
d.add(elm.Resistor().at(Q2.collector).up().toy(4.0).label('$R_C$', loc='bottom')); rail(d, -.6, .6, 4.0, '$V_{CC}$')
d.add(elm.Dot().at(Q2.collector)); voutl(d, Q2.collector, 3.6)
d.add(elm.Line().at(Q1.base).left(.8)); A = d.here; d.add(elm.Dot()); lab(d, (A[0] + .1, A[1] + .4), 'A', 'center', fs=11, c=GRY)
d.add(elm.Resistor().at((A[0] - 1.2, A[1])).left(2.0).label('$R_B$', loc='top')); d.add(elm.Dot(open=True)); lab(d, (A[0] - 3.4, A[1]), '$V_{in}$', 'right', c=ACC, fs=11)
d.add(elm.Line().at(A).left(1.2))
cg(d, (A[0] - .6, A[1]), A[1] - 1.6, '$C_{\\pi 1} + 2 C_{\\mu 1}$', c=ACC, side='top')
d.add(elm.Line().at(Bn).right(1.4)); cg(d, (1.4, Bn[1]), Bn[1] - 1.5, '$C_{CS1} + C_{\\pi 2} + 2 C_{\\mu 1}$', c=ACC)
cg(d, (2.6, Q2.collector[1]), Q2.collector[1] - 1.3, '$C_{CS2} + C_{\\mu 2}$', c=GRN)
lab(d, (4.6, -3.6), T('$A \\to B$ kazancı $\\approx -g_{m1}/g_{m2} = -1$: $C_{\\mu 1}$ yalnız 2 ile çarpılır', 'gain $A \\to B$ $\\approx -g_{m1}/g_{m2} = -1$: $C_{\\mu 1}$ multiplied by only 2'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-25-kaskod{SUF}.svg"))

# 3) Diferansiyel çift: P AC toprak, yarım devre = CS
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
P = mospair(d, 0, 'giris', W=3.4)
lab(d, (P[0] - .3, P[1] - .4), T('AC toprak', 'AC ground'), 'right', c=ACC, fs=10)
lab(d, (1.7, -4.4), T('$C_{SB1}$, $C_{SB2}$ gider; yarım devre: $R_G$ ile sürülen CS katmanı', '$C_{SB1}$, $C_{SB2}$ drop out; half circuit: CS stage driven through $R_G$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-25-difcift{SUF}.svg"))

# 4) Geçiş frekansı: ölçüm düzeni ve küçük sinyal modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Q = Npn(d, (0, 0)); d.add(elm.Ground().at(Q.emitter))
d.add(elm.Line().at(Q.collector).up(.8)); C0 = d.here; d.add(elm.Line().right(1.6)); d.add(elm.SourceV().down().toy(Q.emitter[1] - .3).label('$V_B$', loc='bottom', fontsize=11)); d.add(elm.Ground())
lab(d, (.15, C0[1] - .35), '$I_{out} \\downarrow$', 'left', c=ACC, fs=11)
d.add(elm.Line().at(Q.base).left(1.2)); B = d.here; d.add(elm.SourceSin().at(B).down(1.8).label('$I_{in}$', loc='top', fontsize=11).color(ACC)) if False else d.add(elm.SourceI().at((B[0], B[1] - 1.8)).up().to(B).label('$I_{in}$', loc='bottom', fontsize=11).color(ACC)); d.add(elm.Ground().at((B[0], B[1] - 1.8)))
lab(d, (0, -3.3), T('kutuplama gösterilmedi', 'biasing not shown'), 'center', c=GRY, fs=9)
x = 5.0
d.add(elm.SourceI().at((x, -1.2)).up(2.4).label('$I_{in}$', loc='bottom', fontsize=11).color(ACC)); d.add(elm.Ground().at((x, -1.2)))
d.add(elm.Line().at((x, 1.2)).right(1.4)); d.add(elm.Dot()); N = d.here
d.add(elm.Capacitor().at(N).down(2.4).label('$C_\\pi$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(N).right(1.4)); d.add(elm.Resistor().down(2.4).label('$r_\\pi$', loc='bottom')); d.add(elm.Ground())
lab(d, (x + 2.4, 1.6), '$v_\\pi$', 'center', fs=10, c=GRY)
d.add(elm.SourceControlledI().at((x + 4.6, 1.2)).down(2.4).label('$g_m v_\\pi$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at((x + 4.6, 1.2)).up(.6)); lab(d, (x + 4.9, 1.6), '$I_{out}$', 'left', c=ACC, fs=11); lab(d, (x + 4.6, 2.1), T('AC toprak', 'AC ground'), 'center', c=GRY, fs=9)
save_sd(d, str(OUT / f"e2-25-ftduzen{SUF}.svg"))

# 5) Akım kazancı ve f_T (kendi örneğimiz)
beta, fT = 100, 39.8
f = np.logspace(-2, 3, 400); fb = fT / beta
fig, ax = plt.subplots(figsize=(5.8, 2.9))
ax.loglog(f, beta / np.abs(1 + 1j * f / fb), color=COB, lw=1.8)
ax.axhline(1, color=GRY, lw=.8, ls=':'); ax.axvline(fT, color=ACC, lw=.9, ls='--'); ax.text(fT * 1.1, 20, '$f_T = g_m / (2\\pi C)$', color=ACC, fontsize=9)
ax.axvline(fb, color=GRY, lw=.8, ls=':'); ax.text(fb * 1.1, 1.5, '$f_T/\\beta$', color=GRY, fontsize=9); ax.text(.012, 115, '$\\beta$', fontsize=9)
ax.set_xlabel(T('frekans (GHz)', 'frequency (GHz)')); ax.set_ylabel('$|I_{out}/I_{in}|$'); ax.set_ylim(.1, 300); clean(ax); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-25-ft{SUF}.svg"))
