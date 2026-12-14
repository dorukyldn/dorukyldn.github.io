"""E2-14 şekilleri: MOS çiftte P düğümünün AC toprak oluşu ve yarım devre; dejenere, diyot yüklü ve çıkışlar arası dirençli örneklerin yarım devreleri; p tipi çiftler; kazancın sıcaklıkla değişimi."""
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

def nhalf(d, x, YT=2.6, inl='$v_{in1}$', out='X'):
    """Kapıdan giriş, savaktan çıkış: NMOS yarım devre, savak düğümü döner."""
    M = Fet(d, (x, 0), a='drain'); d.add(elm.Line().at(M.gate).left(.4)); d.add(elm.Dot(open=True)); lab(d, (M.gate[0] - .6, M.gate[1]), inl, 'right', c=ACC)
    d.add(elm.Dot().at(M.drain)); d.add(elm.Line().at(M.drain).right(.6)); d.add(elm.Dot(open=True)); lab(d, (M.drain[0] + .8, M.drain[1]), out)
    lab(d, (x + .3, -1.15), '$M_1$', fs=10); return M

# 1) Diferansiyel küçük giriş, P sabit; yarım devre
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
P = mospair(d, 0, 'giris', W=3.4)
lab(d, (-1.1, -.55), '$+\\Delta V$', 'right', c=ACC, fs=10); lab(d, (4.5, -.55), '$-\\Delta V$', c=ACC, fs=10)
lab(d, (.12, .5), '$+g_m\\Delta V$ ↓', c=COB, fs=9); lab(d, (3.28, .5), '$-g_m\\Delta V$ ↓', 'right', c=COB, fs=9)
lab(d, (P[0] - .8, P[1] - .9), T('$\\Delta V_P = 0$ → AC toprak', '$\\Delta V_P = 0$ → AC ground'), 'right', c=GRN, fs=10)
x = 9.6; M = nhalf(d, x); d.add(elm.Resistor().at(M.drain).up().toy(2.6).label('$R_D$', loc='bottom')); rail(d, x - .6, x + .6, 2.6, T('AC toprak', 'AC ground'))
d.add(elm.Ground().at(M.source))
lab(d, (1.7, -5.3), T('(a) girişler zıt yönde ΔV kadar değişir', '(a) inputs move by ΔV in opposite directions'), 'center', c=GRY, fs=10)
lab(d, (9.6, -5.3), T('(b) yarım devre: $A_v = -g_m R_D$', '(b) half circuit: $A_v = -g_m R_D$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-14-yarim{SUF}.svg"))

# 2) Örneklerin yarım devreleri
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
M = nhalf(d, 0); d.add(elm.Resistor().at(M.drain).up().toy(2.6).label('$R_D$', loc='bottom')); rail(d, -.6, .6, 2.6)
d.add(elm.Resistor().at(M.source).down(1.4).label('$R_S$', loc='bottom')); d.add(elm.Ground())
lab(d, (0, -4.6), T('(a) kaynak dejenerasyonu', '(a) source degeneration'), 'center', c=GRY, fs=10)
lab(d, (0, -5.2), '$A_v = -R_D / (1/g_m + R_S)$', 'center', c=COB, fs=10)
x = 5.2; M = nhalf(d, x); d.add(elm.Ground().at(M.source))
YT = 3.4; P3 = PFr(d, (x, YT)); rail(d, x - .6, x + .6, YT); lab(d, (x - .35, YT - .9), '$M_3$', 'right', fs=10)
d.add(elm.Line().at(P3.drain).toy(M.drain[1]))
gx = P3.gate[0] + .4; Dn = (x, M.drain[1] + .5); d.add(elm.Line().at(P3.gate).tox(gx)); d.add(elm.Line().toy(Dn[1])); d.add(elm.Line().tox(x)); d.add(elm.Dot().at(Dn))
lab(d, (gx + .2, (P3.gate[1] + Dn[1]) / 2), '$\\approx 1/g_{m3}$', c=GRN, fs=10)
lab(d, (x, -4.6), T('(b) diyot bağlı yük', '(b) diode-connected load'), 'center', c=GRY, fs=10)
lab(d, (x, -5.2), '$A_v = -g_{m1}/g_{m3}$', 'center', c=COB, fs=10)
x = 10.6; YT = 2.6; Mp = PFet(d, (x, YT), a='source'); d.add(elm.Line().at(Mp.source).toy(YT + .3)); d.add(elm.Line().left(.6)); lab(d, (x - .7, YT + .3), T('AC toprak', 'AC ground'), 'right', c=GRN, fs=9)
d.add(elm.Line().at(Mp.gate).left(.4)); d.add(elm.Dot(open=True)); lab(d, (Mp.gate[0] - .6, Mp.gate[1]), '$v_{in1}$', 'right', c=ACC)
lab(d, (x + .3, YT - 1.0), '$M_1$', fs=10)
Xn = (x, Mp.drain[1] - .3); d.add(elm.Line().at(Mp.drain).toy(Xn[1])); d.add(elm.Dot())
d.add(elm.Resistor().at(Xn).down(1.6).label('$R_D$', loc='bottom')); d.add(elm.Ground())
d.add(elm.Resistor().at(Xn).right(1.8).label('$R_1/2$', loc='top')); d.add(elm.Ground()); lab(d, (x - .2, Xn[1] + .3), 'X', 'right', fs=10)
lab(d, (x + .6, -4.6), T('(c) PMOS çift, çıkışlar arası $R_1$', '(c) PMOS pair, $R_1$ between outputs'), 'center', c=GRY, fs=10)
lab(d, (x + .6, -5.2), '$A_v = -g_m (R_D \\parallel R_1/2)$', 'center', c=COB, fs=10)
save_sd(d, str(OUT / f"e2-14-ornekler{SUF}.svg"))

# 3) p tipi çiftler
def ppair(d, x0, bip, W=3.0):
    YT = 2.0
    if bip:
        A = d.add(elm.BjtPnp(circle=True).theta(0).at((x0, 0)).anchor('emitter')); B = d.add(elm.BjtPnp(circle=True).theta(0).reverse().at((x0 + W, 0)).anchor('emitter'))
        ta, tb, ia, rl, sup, nm = (A.emitter, B.emitter), (A.collector, B.collector), (A.base, B.base), '$R_C$', '$V_{CC}$', ('$Q_1$', '$Q_2$'); it = '$I_{EE}$'
    else:
        A = PFet(d, (x0, 0), a='source'); B = PFr(d, (x0 + W, 0), a='source')
        ta, tb, ia, rl, sup, nm = (A.source, B.source), (A.drain, B.drain), (A.gate, B.gate), '$R_D$', '$V_{DD}$', ('$M_1$', '$M_2$'); it = '$I_{SS}$'
    P = (x0 + W / 2, ta[0][1] + .4)
    d.add(elm.Line().at(ta[0]).toy(P[1])); d.add(elm.Line().tox(ta[1][0])); d.add(elm.Line().toy(ta[1][1])); d.add(elm.Dot().at(P)); lab(d, (P[0] + .2, P[1] - .3), 'P', fs=10)
    d.add(elm.SourceI().at(P).up().toy(P[1] + 1.4).reverse().label(it, loc='bottom')); rail(d, P[0] - .6, P[0] + .6, P[1] + 1.4, sup)
    for t, s, o in ((tb[0], -1, 'X'), (tb[1], 1, 'Y')):
        d.add(elm.Dot().at(t)); d.add(elm.Resistor().at(t).down(1.4).label(rl, loc='bottom' if s < 0 else 'top')); d.add(elm.Ground())
        d.add(elm.Line().at(t).right(.5) if s > 0 else elm.Line().at(t).left(.5)); d.add(elm.Dot(open=True)); lab(d, (t[0] + .7 * s, t[1]), o, 'left' if s > 0 else 'right')
    for g, s, t in ((ia[0], -1, '$V_{in1}$'), (ia[1], 1, '$V_{in2}$')):
        d.add(elm.Line().at(g).right(.4) if s > 0 else elm.Line().at(g).left(.4)); d.add(elm.Dot(open=True)); lab(d, (g[0] + .6 * s, g[1]), t, 'left' if s > 0 else 'right', c=ACC)
    lab(d, (x0 - .5, .25), nm[0], 'right', fs=10); lab(d, (x0 + W + .5, .25), nm[1], fs=10)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
ppair(d, 0, True); ppair(d, 8.0, False)
lab(d, (1.5, -4.4), T('(a) PNP çift: emetörler üstte', '(a) PNP pair: emitters on top'), 'center', c=GRY, fs=10)
lab(d, (9.5, -4.4), T('(b) PMOS çift: kaynaklar üstte', '(b) PMOS pair: sources on top'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-14-ptip{SUF}.svg"))

# 4) Kazancın sıcaklıkla değişimi (VARSAYIM: μn ∝ T^-1.5, I_SS ve R_D sabit)
Tc = np.linspace(-50, 125, 200); Tk = Tc + 273.15
A0 = np.sqrt(K * ISS) * RD; A = A0 * (Tk / 300) ** -.75
fig, ax = plt.subplots(figsize=(5.6, 3.1))
ax.plot(Tc, A, color=COB, lw=2)
for t in (27, 50, 100):
    a = A0 * ((t + 273.15) / 300) ** -.75; ax.plot(t, a, 'o', color=ACC); ax.annotate(DEC(f'{a:.2f}'), (t, a), xytext=(6, 6), textcoords='offset points', fontsize=9, color=ACC)
ax.set_xlabel(T('sıcaklık (°C)', 'temperature (°C)')); ax.set_ylabel('$|A_v|$'); F(ax)
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-14-sicaklik{SUF}.svg"))
