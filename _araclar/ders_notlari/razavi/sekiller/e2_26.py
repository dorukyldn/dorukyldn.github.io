"""E2-26 şekilleri: MOS kaskodda Miller ayrıştırması, akım kaynağı yüklü CS katmanının sadeleştirilmiş modeli, ardışık iki CS katmanının kutupları, genişlik ve akımla f_T değişimi."""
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
def ginp(d, G, rl='$R_G$', l=1.2):
    d.add(elm.Line().at(G).left(l)); d.add(elm.Resistor().left(2.0).label(rl, loc='top')); d.add(elm.Dot(open=True)); lab(d, (G[0] - l - 2.2, G[1]), '$V_{in}$', 'right', c=ACC, fs=11)

# 1) MOS kaskod: Miller ayrıştırması sonrası
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M1 = Fet(d, (0, -1.3), a='drain'); d.add(elm.Ground().at(M1.source)); M2 = Fet(d, (0, 1.3), a='drain')
d.add(elm.Line().at(M1.drain).toy(M2.source[1])); Bn = (0, (M1.drain[1] + M2.source[1]) / 2); d.add(elm.Dot().at(Bn)); lab(d, (-.25, Bn[1]), 'B', 'right', fs=11, c=GRY)
bias(d, M2.gate, '$V_b$')
d.add(elm.Resistor().at(M2.drain).up().toy(3.8).label('$R_D$', loc='bottom')); rail(d, -.6, .6, 3.8)
d.add(elm.Dot().at(M2.drain)); voutl(d, M2.drain, 3.6)
A = (M1.gate[0] - .8, M1.gate[1]); d.add(elm.Line().at(M1.gate).tox(A[0])); d.add(elm.Dot().at(A)); lab(d, (A[0] + .1, A[1] + .4), 'A', 'center', fs=11, c=GRY); ginp(d, A, l=1.2)
cg(d, (A[0] - .6, A[1]), A[1] - 1.6, '$C_{GS1} + 2 C_{GD1}$', c=ACC, side='top')
d.add(elm.Line().at(Bn).right(1.4)); cg(d, (1.4, Bn[1]), Bn[1] - 1.5, '$C_{DB1} + C_{GS2} + C_{SB2} + 2 C_{GD1}$', c=ACC)
cg(d, (2.6, M2.drain[1]), M2.drain[1] - 1.3, '$C_{DB2} + C_{GD2}$', c=GRN)
lab(d, (4.2, -3.8), T('$(W/L)_1 = (W/L)_2$ ise $A \\to B$ kazancı $-g_{m1}/g_{m2} = -1$', 'if $(W/L)_1 = (W/L)_2$, gain $A \\to B$ is $-g_{m1}/g_{m2} = -1$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-26-moskaskod{SUF}.svg"))

# 2) Akım kaynağı yüklü CS: devre ve sadeleştirilmiş model
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = Fet(d, (0, 0), a='drain'); d.add(elm.Ground().at(M.source))
P = PFet(d, (0, 2.6), a='source'); rail(d, -.6, .6, 2.6); d.add(elm.Line().at(P.drain).toy(0)); bias(d, P.gate, '$V_b$')
d.add(elm.Dot().at(M.drain)); voutl(d, M.drain, 1.4)
ginp(d, M.gate, l=.4)
lab(d, (0, -3.0), T('(a) devre', '(a) circuit'), 'center', c=GRY, fs=10)
x = 6.0; Y = 1.6
d.add(elm.Resistor().at((x, Y)).right(2.0).label('$R_G$', loc='top')); d.add(elm.Dot(open=True).at((x, Y))); lab(d, (x - .2, Y), '$V_{in}$', 'right', c=ACC, fs=11)
G = (x + 2.0, Y); d.add(elm.Dot().at(G)); cg(d, G, Y - 2.4, '$C_{GS1}$', side='top')
d.add(elm.Line().at(G).up(1.0).color(ACC)); d.add(elm.Capacitor().right(2.6).label('$C_{GD1}$', loc='top', color=ACC).color(ACC)); d.add(elm.Line().toy(Y).color(ACC))
O = (x + 4.6, Y); d.add(elm.Dot().at(O)); d.add(elm.SourceControlledI().at(O).down(2.4).label('$g_{m1} v_1$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Line().at(O).right(2.4)); d.add(elm.Dot()); d.add(elm.Resistor().down(2.4).label('$r_{o1} \\| r_{o2}$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
d.add(elm.Line().at((O[0] + 2.4, Y)).right(2.0)); cg(d, (O[0] + 4.4, Y), Y - 2.4, '$C_{DB1} + C_{DB2} + C_{GD2}$', c=GRN)
d.add(elm.Line().at((O[0] + 4.4, Y)).right(.8)); d.add(elm.Dot(open=True)); lab(d, (O[0] + 5.4, Y), '$V_{out}$', fs=11)
lab(d, (x + 4.6, -1.9), T('(b) $M_2$ yalnız $r_{o2}$ olarak kalır; $C_{SB1}$, $C_{GS2}$, $C_{SB2}$ gider', '(b) $M_2$ remains only as $r_{o2}$; $C_{SB1}$, $C_{GS2}$, $C_{SB2}$ drop out'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-26-csakim{SUF}.svg"))

# 3) Ardışık iki CS katmanı ve Miller sonrası kapasitanslar
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
YT = 2.6
M1 = Fet(d, (0, 0), a='drain'); d.add(elm.Ground().at(M1.source)); d.add(elm.Resistor().at(M1.drain).up().toy(YT).label('$R_{D1}$', loc='bottom'))
x2 = 4.6; M2 = Fet(d, (x2, 0), a='drain'); d.add(elm.Ground().at(M2.source)); d.add(elm.Resistor().at(M2.drain).up().toy(YT).label('$R_{D2}$', loc='bottom'))
rail(d, -.6, x2 + .6, YT)
X = M1.drain; d.add(elm.Dot().at(X)); d.add(elm.Line().at(X).tox(M2.gate[0] - .9)); d.add(elm.Line().toy(M2.gate[1])); d.add(elm.Line().tox(M2.gate[0]))
lab(d, (X[0] + .2, X[1] + .3), 'X', fs=11, c=GRY)
d.add(elm.Dot().at(M2.drain)); voutl(d, M2.drain, 3.0)
A = (M1.gate[0] - .6, M1.gate[1]); d.add(elm.Line().at(M1.gate).tox(A[0])); ginp(d, A, l=.8)
cg(d, (A[0] - .4, A[1]), A[1] - 2.4, '$C_{GS1} + (1 + g_{m1} R_{D1}) C_{GD1}$', c=ACC, side='top')
cg(d, (X[0] + 1.2, X[1]), X[1] - 2.4, '', c=ACC)
lab(d, (X[0] + .3, X[1] - 3.5), T('X: $C_{DB1} + C_{GS2} + \\left(1 + \\frac{1}{g_{m1} R_{D1}}\\right) C_{GD1} + (1 + g_{m2} R_{D2}) C_{GD2}$', 'X: $C_{DB1} + C_{GS2} + \\left(1 + \\frac{1}{g_{m1} R_{D1}}\\right) C_{GD1} + (1 + g_{m2} R_{D2}) C_{GD2}$'), 'left', c=ACC, fs=10)
cg(d, (M2.drain[0] + 1.6, M2.drain[1]), M2.drain[1] - 1.4, '$C_{DB2} + \\left(1 + \\frac{1}{g_{m2} R_{D2}}\\right) C_{GD2}$', c=GRN)
save_sd(d, str(OUT / f"e2-26-kademeli{SUF}.svg"))

# 4) W/L ve akımla f_T (kendi örneğimiz)
fT0 = 5e-3 / (2 * np.pi * 20e-15) / 1e9
cases = [(T('başlangıç', 'start'), fT0), (T('$W$ ×2,\n$I_D$ sabit', '$W$ ×2,\nconstant $I_D$'), fT0 / np.sqrt(2)), (T('$W$ ×2,\n$I_D$ ×2', '$W$ ×2,\n$I_D$ ×2'), fT0), (T('$W$ sabit,\n$I_D$ ×4', 'constant $W$,\n$I_D$ ×4'), fT0 * 2)]
fig, ax = plt.subplots(figsize=(5.6, 2.8))
cols = [COB, ACC, GRN, COB]
b = ax.bar(range(4), [c[1] for c in cases], color=cols, width=.6)
for i, c in enumerate(cases): ax.text(i, c[1] + 1.5, DEC(f'{c[1]:.1f}'), ha='center', fontsize=9)
ax.set_xticks(range(4)); ax.set_xticklabels([c[0] for c in cases], fontsize=8); ax.set_ylabel('$f_T$ (GHz)'); ax.set_ylim(0, 92); clean(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-26-ft{SUF}.svg"))
