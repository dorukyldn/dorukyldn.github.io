"""E2-20 şekilleri: bipolar ve MOS devrelerde transistör kapasitanslarının yerleştirilmesi ve birleştirilmesi, MOSFET yapısındaki kapasitanslar ve yüksek frekans modeli."""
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
    """xy'den y2'ye dikey kapasitör (y2 genelde toprak)."""
    d.add(elm.Dot().at(xy)); d.add(elm.Capacitor().at(xy).down().toy(y2).label(t, loc=side, color=c, fontsize=10).color(c)); d.add(elm.Ground())
def cbr(d, a, bx, ytop, t, c=ACC):
    """a noktasından ytop'a çık, bx'e yatay kapasitör, aşağı in (köprü kapasitör)."""
    d.add(elm.Line().at(a).toy(ytop).color(c)); d.add(elm.Capacitor().tox(bx).label(t, loc='top', color=c, fontsize=10).color(c)); d.add(elm.Line().toy(a[1] if False else 0).color(c))
def vinl(d, xy, l=.8):
    d.add(elm.Line().at(xy).left(l)); d.add(elm.Dot(open=True)); lab(d, (xy[0] - l - .2, xy[1]), '$V_{in}$', 'right', c=ACC, fs=11)
def voutl(d, xy, l=2.0):
    d.add(elm.Line().at(xy).right(l)); d.add(elm.Dot(open=True)); lab(d, (xy[0] + l + .2, xy[1]), '$V_{out}$', fs=11)
cap = lambda s: lab  # yer tutucu

# 1) Bipolar örnekler: CE ve kaskod
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 2.6; Q = Npn(d, (0, 0)); d.add(elm.Ground().at(Q.emitter)); d.add(elm.Resistor().at(Q.collector).up().toy(YT).label('$R_C$', loc='bottom')); rail(d, -.6, .6, YT, '$V_{CC}$')
d.add(elm.Dot().at(Q.collector)); voutl(d, Q.collector)
d.add(elm.Line().at(Q.base).left(.6)); B = d.here; d.add(elm.Dot()); vinl(d, B, 1.2)
cg(d, (B[0] - .6, B[1]), -2.6, '$C_{\\pi 1}$', side='top')
d.add(elm.Line().at(B).toy(0).color(ACC)); d.add(elm.Capacitor().tox(0).label('$C_{\\mu 1}$', loc='top', color=ACC, fontsize=10).color(ACC))
cg(d, (1.4, 0), -1.3, '$C_{CS1}$')
lab(d, (.2, -4.5), T('(a) ortak emetörlü katman', '(a) common-emitter stage'), 'center', c=GRY, fs=10)
x = 8.0; Q1 = Npn(d, (x, -1.2)); d.add(elm.Ground().at(Q1.emitter)); Q2 = Npn(d, (x, 1.4))
d.add(elm.Line().at(Q1.collector).toy(Q2.emitter[1])); Xn = (x, (Q1.collector[1] + Q2.emitter[1]) / 2)
d.add(elm.Line().at(Q2.base).left(.5)); lab(d, (Q2.base[0] - .6, Q2.base[1]), '$V_b$', 'right', fs=11)
YT = 4.0; d.add(elm.Resistor().at(Q2.collector).up().toy(YT).label('$R_C$', loc='bottom')); rail(d, x - .6, x + .6, YT, '$V_{CC}$')
voutl(d, Q2.collector)
d.add(elm.Line().at(Q1.base).left(.6)); B = d.here; d.add(elm.Dot()); vinl(d, B, 1.2)
cg(d, (B[0] - .6, B[1]), B[1] - 1.4, '$C_{\\pi 1}$', side='top')
d.add(elm.Line().at(B).toy(Xn[1]).color(ACC)); d.add(elm.Capacitor().tox(x).label('$C_{\\mu 1}$', loc='top', color=ACC, fontsize=10).color(ACC)); d.add(elm.Dot().at(Xn))
d.add(elm.Line().at(Xn).right(1.2)); cg(d, (x + 1.2, Xn[1]), Xn[1] - 1.3, '$C_{\\pi 2} + C_{CS1}$', c=GRN)
cg(d, (x + 1.4, Q2.collector[1]), Q2.collector[1] - 1.1, '$C_{\\mu 2} + C_{CS2}$', c=GRN)
lab(d, (x + .4, -4.5), T('(b) kaskod: birleşen kapasitanslar yeşil', '(b) cascode: merged capacitances in green'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-20-bipolar{SUF}.svg"))

# 2) MOSFET yapısı ve kapasitanslar
fig, ax = plt.subplots(figsize=(5.6, 2.8))
ax.add_patch(plt.Rectangle((0, 0), 6, 1.6, fc='#f7c4b5', ec='k', lw=1)); ax.text(5.6, .25, T('p alttaş', 'p substrate'), ha='right', fontsize=9)
for x0, t in ((.6, 'n⁺ S'), (4.0, 'n⁺ D')):
    ax.add_patch(plt.Rectangle((x0, 1.0), 1.4, .6, fc='#b9c8f7', ec='k', lw=1)); ax.text(x0 + .7, 1.3, t, ha='center', va='center', fontsize=9)
ax.add_patch(plt.Rectangle((1.8, 1.6), 2.4, .12, fc='#dddddd', ec='k', lw=.8)); ax.add_patch(plt.Rectangle((1.8, 1.72), 2.4, .4, fc='#9a9a9a', ec='k', lw=1)); ax.text(3.0, 1.92, T('kapı', 'gate'), ha='center', va='center', fontsize=9, color='w')
ax.annotate('$C_{GS}$', (2.1, 1.62), xytext=(1.0, 2.5), color=COB, fontsize=11, arrowprops=dict(arrowstyle='->', color=COB))
ax.annotate('$C_{GD}$', (3.9, 1.62), xytext=(4.6, 2.5), color=COB, fontsize=11, arrowprops=dict(arrowstyle='->', color=COB))
ax.annotate('$C_{SB}$', (1.3, 1.0), xytext=(.2, .35), color=ACC, fontsize=11, arrowprops=dict(arrowstyle='->', color=ACC))
ax.annotate('$C_{DB}$', (4.7, 1.0), xytext=(3.4, .35), color=ACC, fontsize=11, arrowprops=dict(arrowstyle='->', color=ACC))
ax.set_xlim(-.2, 6.2); ax.set_ylim(-.1, 2.9); ax.axis('off')
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-20-mosyapi{SUF}.svg"))

# 3) MOSFET yüksek frekans modeli
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
Y = 2.4; xg, xc, xm, xo, xd = 0, 1.4, 4.0, 6.2, 7.6
d.add(elm.Dot(open=True).at((xg, Y))); lab(d, (-.2, Y), 'G', 'right')
d.add(elm.Line().at((xg, Y)).tox(xc)); d.add(elm.Dot().at((xc, Y)))
d.add(elm.Capacitor().at((xc, Y)).down().toy(0).label('$C_{GS}$', loc='bottom'))
d.add(elm.Line().at((xc, Y)).up(1.2)); d.add(elm.Capacitor().right().tox(xm).label('$C_{GD}$', loc='top')); d.add(elm.Line().toy(Y))
d.add(elm.Line().at((xm, Y)).tox(xd + 1.0)); d.add(elm.Dot(open=True)); lab(d, (xd + 1.2, Y), 'D')
for x in (xm, xo, xd): d.add(elm.Dot().at((x, Y)))
d.add(elm.SourceControlledI().at((xm, Y)).down().toy(0).label('$g_m v_{GS}$', loc='bottom'))
d.add(elm.Resistor().at((xo, Y)).down().toy(0).label('$r_o$', loc='bottom'))
d.add(elm.Line().at((xc, 0)).tox(xo)); S = (2.7, 0); d.add(elm.Dot().at(S))
d.add(elm.Line().at(S).down(.6)); d.add(elm.Dot()); Sn = d.here; lab(d, (S[0] - .2, -.6), 'S', 'right')
d.add(elm.Capacitor().at(Sn).down(1.2).label('$C_{SB}$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Capacitor().at((xd, Y)).down().toy(0).label('$C_{DB}$', loc='bottom')); d.add(elm.Ground())
save_sd(d, str(OUT / f"e2-20-mosmodel{SUF}.svg"))

# 4) MOS örnekleri: sadeleştirilmiş kapasitanslar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
# (a) CS, direnç yük
YT = 2.6; M = Fet(d, (0, 0), a='drain'); d.add(elm.Ground().at(M.source)); d.add(elm.Resistor().at(M.drain).up().toy(YT).label('$R_D$', loc='bottom')); rail(d, -.6, .6, YT)
d.add(elm.Dot().at(M.drain)); voutl(d, M.drain)
d.add(elm.Line().at(M.gate).left(.6)); G = d.here; d.add(elm.Dot()); vinl(d, G, 1.2)
cg(d, (G[0] - .6, G[1]), -2.6, '$C_{GS}$', side='top')
d.add(elm.Line().at(G).toy(0).color(ACC)); d.add(elm.Capacitor().tox(0).label('$C_{GD}$', loc='top', color=ACC, fontsize=10).color(ACC))
cg(d, (1.4, 0), -1.3, '$C_{DB}$')
lab(d, (.2, -3.8), T('(a) CS, direnç yük', '(a) CS, resistive load'), 'center', c=GRY, fs=10)
# (b) CS, PMOS akım kaynağı yük
x = 7.6; M = Fet(d, (x, 0), a='drain'); d.add(elm.Ground().at(M.source))
P = PFet(d, (x, 2.6), a='source'); rail(d, x - .6, x + .6, 2.6); d.add(elm.Line().at(P.drain).toy(0)); bias(d, P.gate, '$V_b$')
d.add(elm.Dot().at(M.drain)); voutl(d, M.drain, 2.6)
d.add(elm.Line().at(M.gate).left(.6)); G = d.here; d.add(elm.Dot()); vinl(d, G, 1.2)
cg(d, (G[0] - .6, G[1]), -2.6, '$C_{GS1}$', side='top')
d.add(elm.Line().at(G).toy(0).color(ACC)); d.add(elm.Capacitor().tox(x).label('$C_{GD1}$', loc='top', color=ACC, fontsize=10).color(ACC))
cg(d, (x + 1.5, 0), -1.3, '$C_{DB1} + C_{GD2} + C_{DB2}$', c=GRN)
lab(d, (x + .4, -3.8), T('(b) CS, PMOS akım kaynağı yük', '(b) CS, PMOS current-source load'), 'center', c=GRY, fs=10)
# (c) kaynak izleyici
x = 0; y0 = -9.0; M = Fet(d, (x, y0), a='drain'); rail(d, x - .6, x + .6, y0 + .6); d.add(elm.Line().at(M.drain).up(.6))
On = (x, M.source[1] - .5); d.add(elm.Line().at(M.source).toy(On[1])); d.add(elm.Dot().at(On)); voutl(d, On, 2.6)
d.add(elm.SourceI().at(On).down(1.4).label('$I_1$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(M.gate).left(.6)); G = d.here; d.add(elm.Dot()); vinl(d, G, 1.4)
cg(d, (G[0] - .7, G[1]), G[1] - 2.4, '$C_{GD1}$', side='top')
d.add(elm.Line().at(G).toy(On[1]).color(ACC)); d.add(elm.Capacitor().tox(x).label('$C_{GS1}$', loc='bottom', color=ACC, fontsize=10).color(ACC))
cg(d, (x + 1.6, On[1]), On[1] - 1.3, '$C_{SB1} + C_{GD2} + C_{DB2}$', c=GRN)
lab(d, (.2, y0 - 5.0), T('(c) kaynak izleyici', '(c) source follower'), 'center', c=GRY, fs=10)
# (d) ortak kapılı
x = 10.0; y0 = -9.0; M = Fet(d, (x, y0), a='drain'); bias(d, M.gate, '$V_b$')
d.add(elm.Resistor().at(M.drain).up().toy(y0 + 2.6).label('$R_D$', loc='bottom')); rail(d, x - .6, x + .6, y0 + 2.6)
d.add(elm.Dot().at(M.drain)); voutl(d, M.drain, 2.4)
Sn = (x, M.source[1] - .5); d.add(elm.Line().at(M.source).toy(Sn[1])); d.add(elm.Dot().at(Sn))
d.add(elm.SourceI().at(Sn).down(1.4).label('$I_1$', loc='top')); d.add(elm.Ground())
d.add(elm.Line().at(Sn).left(2.4)); d.add(elm.Dot(open=True)); lab(d, (Sn[0] - 2.6, Sn[1]), '$V_{in}$', 'right', c=ACC, fs=11)
cg(d, (Sn[0] - 1.4, Sn[1]), Sn[1] - 1.4, '$C_{SB} + C_{GS}$', c=GRN, side='top')
cg(d, (x + 1.4, y0), y0 - 1.3, '$C_{DB} + C_{GD}$', c=GRN)
lab(d, (x + .4, y0 - 5.0), T('(d) ortak kapılı: Miller yok', '(d) common gate: no Miller'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-20-mosornek{SUF}.svg"))
