"""E2-15 şekilleri: akım kaynağı yüklü ve kaskodlu diferansiyel çift, teleskopik kaskod, tek uçlu çıkışın kazanç kaybı, akım aynası gözlemleri ve aktif yüklü diferansiyel çift."""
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

# 1) Akım kaynağı yüklü çift ve kaskodlu çift (ideal kaynaklar)
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
W = 3.2; M1 = Fet(d, (0, 0), a='drain'); M2 = NF(d, (W, 0))
for M, s, o in ((M1, -1, 'X'), (M2, 1, 'Y')): isup(d, M.drain, 2.4); oput(d, M.drain, s, o)
gin(d, M1, -1, '$V_{in1}$'); gin(d, M2, 1, '$V_{in2}$'); tail(d, M1, M2)
lab(d, (.3, -1.15), '$M_1$', fs=10); lab(d, (W - .3, -1.15), '$M_2$', 'right', fs=10)
x0 = 8.6; M1 = Fet(d, (x0, 0), a='drain'); M2 = NF(d, (x0 + W, 0))
M3 = Fet(d, (x0, M1.drain[1] + 2.2), a='drain'); M4 = NF(d, (x0 + W, M2.drain[1] + 2.2))
for A, B in ((M1, M3), (M2, M4)): d.add(elm.Line().at(A.drain).toy(B.source[1]))
bias(d, M3.gate, '$V_b$'); d.add(elm.Line().at(M4.gate).right(.4)); lab(d, (M4.gate[0] + .5, M4.gate[1]), '$V_b$', fs=11)
for M, s, o in ((M3, -1, 'X'), (M4, 1, 'Y')): isup(d, M.drain, M3.drain[1] + 2.2); oput(d, M.drain, s, o)
gin(d, M1, -1, '$V_{in1}$'); gin(d, M2, 1, '$V_{in2}$'); tail(d, M1, M2)
for M, n, s in ((M1, '$M_1$', 1), (M2, '$M_2$', -1), (M3, '$M_3$', 1), (M4, '$M_4$', -1)): lab(d, (M.drain[0] + .3 * s, M.drain[1] - 1.15), n, 'left' if s > 0 else 'right', fs=10)
lab(d, (1.6, -4.4), T('(a) ideal akım kaynağı yük: $A_v = -g_m r_o$', '(a) ideal current-source loads: $A_v = -g_m r_o$'), 'center', c=GRY, fs=10)
lab(d, (x0 + 1.6, -4.4), T('(b) kaskodlu çift: $A_v \\approx -g_{m1} r_{o1}\\, g_{m3} r_{o3}$', '(b) cascode pair: $A_v \\approx -g_{m1} r_{o1}\\, g_{m3} r_{o3}$'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-15-kaskod{SUF}.svg"))

# 2) Teleskopik kaskod
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
W = 3.4; M1 = Fet(d, (0, 0), a='drain'); M2 = NF(d, (W, 0))
M3 = Fet(d, (0, 2.2), a='drain'); M4 = NF(d, (W, 2.2))
for A, B in ((M1, M3), (M2, M4)): d.add(elm.Line().at(A.drain).toy(B.source[1]))
yX = M3.drain[1]
M7 = PFet(d, (0, yX + 2.2), a='source'); M8 = PFr(d, (W, yX + 2.2))
M5 = PFet(d, (0, M7.source[1] + 2.2), a='source'); M6 = PFr(d, (W, M7.source[1] + 2.2))
YT = M5.source[1]; rail(d, -.6, W + .6, YT)
for A, B in ((M7, M5), (M8, M6)): d.add(elm.Line().at(A.source).toy(B.drain[1]))
for A in (M7, M8): d.add(elm.Line().at(A.drain).toy(yX))
for M, t in ((M3, '$V_{b1}$'), (M7, '$V_{b2}$'), (M5, '$V_{b3}$')): bias(d, M.gate, t)
for M, t in ((M4, '$V_{b1}$'), (M8, '$V_{b2}$'), (M6, '$V_{b3}$')): d.add(elm.Line().at(M.gate).right(.4)); lab(d, (M.gate[0] + .5, M.gate[1]), t, fs=11)
oput(d, (0, yX), -1, 'X'); oput(d, (W, yX), 1, 'Y')
gin(d, M1, -1, '$V_{in1}$'); gin(d, M2, 1, '$V_{in2}$'); tail(d, M1, M2)
for M, n, s, dy in ((M1, '$M_1$', 1, -1.15), (M2, '$M_2$', -1, -1.15), (M3, '$M_3$', 1, -1.15), (M4, '$M_4$', -1, -1.15)): lab(d, (M.drain[0] + .3 * s, M.drain[1] + dy), n, 'left' if s > 0 else 'right', fs=10)
for M, n, s in ((M5, '$M_5$', 1), (M6, '$M_6$', -1), (M7, '$M_7$', 1), (M8, '$M_8$', -1)): lab(d, (M.source[0] + .3 * s, M.source[1] - .5), n, 'left' if s > 0 else 'right', fs=10)
lab(d, (W + 2.4, yX + 1.4), T('yukarı bakış:', 'looking up:'), c=GRN, fs=10); lab(d, (W + 2.4, yX + .9), '$(g_{m7} r_{o7} + 1) r_{o5} + r_{o7}$', c=GRN, fs=10)
lab(d, (W + 2.4, yX - 1.0), T('aşağı bakış:', 'looking down:'), c=COB, fs=10); lab(d, (W + 2.4, yX - 1.5), '$(g_{m3} r_{o3} + 1) r_{o1} + r_{o3}$', c=COB, fs=10)
save_sd(d, str(OUT / f"e2-15-teleskopik{SUF}.svg"))

# 3) Tek uçlu çıkış: kazancın yarısı kaybolur
t = np.linspace(0, 2, 400); a = .25
fig, ax = plt.subplots(figsize=(6.2, 2.9))
ax.plot(t, a * np.sin(2 * np.pi * t), color=COB, lw=2, label='$v_X$')
ax.plot(t, -a * np.sin(2 * np.pi * t), color=GRN, lw=2, label='$v_Y$')
ax.plot(t, 2 * a * np.sin(2 * np.pi * t), color=ACC, lw=2, ls='--', label='$v_X - v_Y$')
ax.axhline(0, color=GRY, lw=.5); ax.set_xticks([]); ax.set_xlabel(T('zaman', 'time')); ax.set_ylabel(T('küçük sinyal', 'small signal'))
ax.legend(frameon=False, loc='upper right', fontsize=9, ncol=3); ax.set_ylim(-.6, .7); F(ax); ax.set_yticks([])
fig.tight_layout(); save_mpl(fig, str(OUT / f"e2-15-tekuclu{SUF}.svg"))

# 4) Gözlemler
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
# (a) çiftte M2 tarafı
W = 3.0; M1 = Fet(d, (0, 0), a='drain'); M2 = NF(d, (W, 0)); tail(d, M1, M2)
d.add(elm.Line().at(M1.drain).up(.6)); lab(d, (0, M1.drain[1] + .9), '?', 'center', fs=14)
isup(d, M2.drain, 2.4); oput(d, M2.drain, 1, '$V_{out}$ ↑')
gin(d, M1, -1, '$+\\Delta V$'); gin(d, M2, 1, '$-\\Delta V$')
lab(d, (W - .3, -1.15), '$M_2$', 'right', fs=10)
lab(d, (1.5, -4.4), T('(a) $M_2$ daha az akım çeker → $V_{out}$ yükselir', '(a) $M_2$ draws less current → $V_{out}$ rises'), 'center', c=GRY, fs=10)
# (b) NMOS ayna + PMOS akım kaynağı
x = 8.0; Ma, Dn, gx = ndiode(d, x, 0, '$M_A$'); iref(d, Dn, 2.4, '$I_1 + \\Delta I$')
Mb = Fet(d, (x + 2.6, 0), a='drain'); d.add(elm.Line().at((gx, Ma.gate[1])).tox(Mb.gate[0])); d.add(elm.Ground().at(Mb.source))
Mp = PFr(d, (Mb.drain[0], 2.4)); rail(d, Mb.drain[0] - .5, Mb.drain[0] + .5, Mp.source[1], ''); d.add(elm.Line().at(Mp.gate).right(.4)); lab(d, (Mp.gate[0] + .5, Mp.gate[1]), '$V_b$')
d.add(elm.Line().at(Mp.drain).toy(Mb.drain[1])); oput(d, (Mb.drain[0], Mb.drain[1] + .3), 1, '$V_{out}$ ↓')
lab(d, (Mb.drain[0] + .3, -1.15), '$M_B$', fs=10)
lab(d, (x + 1.3, -4.4), T('(b) NMOS ayna: $I_1$ ↑ → $V_{out}$ düşer', '(b) NMOS mirror: $I_1$ ↑ → $V_{out}$ falls'), 'center', c=GRY, fs=10)
# (c) PMOS ayna + NMOS akım kaynağı
x = 15.0; YT = 2.4; Pa = PFr(d, (x, YT)); rail(d, x - .6, x + 3.2, YT); lab(d, (x - .35, YT - .9), '$M_A$', 'right', fs=10)
d.add(elm.Line().at(Pa.drain).down(.5)); Dp = d.here; d.add(elm.Dot())
gx = Pa.gate[0] + .4; d.add(elm.Line().at(Pa.gate).tox(gx)); d.add(elm.Line().toy(Dp[1])); d.add(elm.Line().tox(x)); d.add(elm.Dot().at((gx, Pa.gate[1])))
d.add(elm.SourceI().at(Dp).down(1.6).label('$I_1 + \\Delta I$', loc='bottom', color=GRN).color(GRN)); d.add(elm.Ground())
Pb = PFet(d, (x + 2.6, YT), a='source'); d.add(elm.Line().at((gx, Pa.gate[1])).tox(Pb.gate[0]))
On = (Pb.drain[0], Pb.drain[1] - .3); d.add(elm.Line().at(Pb.drain).toy(On[1])); oput(d, On, 1, '$V_{out}$ ↑')
Mn = NF(d, (On[0], On[1] - .2)); d.add(elm.Line().at(On).toy(Mn.drain[1])); d.add(elm.Line().at(Mn.gate).right(.4)); lab(d, (Mn.gate[0] + .5, Mn.gate[1]), '$V_b$'); d.add(elm.Ground().at(Mn.source))
lab(d, (Pb.source[0] + .3, YT - .9), '$M_B$', fs=10)
lab(d, (x + 1.3, -4.4), T('(c) PMOS ayna: $I_1$ ↑ → $V_{out}$ yükselir', '(c) PMOS mirror: $I_1$ ↑ → $V_{out}$ rises'), 'center', c=GRY, fs=10)
save_sd(d, str(OUT / f"e2-15-gozlem{SUF}.svg"))

# 5) Aktif yüklü diferansiyel çift
d = schemdraw.Drawing(show=False); d.config(fontsize=12, unit=2)
W = 3.4; M1 = Fet(d, (0, 0), a='drain'); M2 = NF(d, (W, 0)); tail(d, M1, M2)
YT = 3.6; M3 = PFr(d, (0, YT)); M4 = PFet(d, (W, YT), a='source'); rail(d, -.6, W + .6, YT)
d.add(elm.Line().at(M3.drain).toy(M1.drain[1])); d.add(elm.Line().at(M4.drain).toy(M2.drain[1]))
gx = M3.gate[0] + .35; Dn = (0, M3.drain[1] - .3)
d.add(elm.Line().at(M3.gate).tox(M4.gate[0])); d.add(elm.Dot().at((gx, M3.gate[1]))); d.add(elm.Line().at((gx, M3.gate[1])).toy(Dn[1])); d.add(elm.Line().tox(0)); d.add(elm.Dot().at(Dn))
oput(d, (W, M2.drain[1] + .5), 1, '$V_{out}$')
gin(d, M1, -1, '$V_{in1}$ (+ΔV)'); gin(d, M2, 1, '$V_{in2}$ (−ΔV)')
for M, n, s in ((M1, '$M_1$', 1), (M2, '$M_2$', -1)): lab(d, (M.drain[0] + .3 * s, -1.15), n, 'left' if s > 0 else 'right', fs=10)
lab(d, (-.35, YT - .9), '$M_3$', 'right', fs=10); lab(d, (W + .35, YT - .9), '$M_4$', fs=10)
lab(d, (-.15, .7), '$I_{D1}$ ↑', 'right', c=COB, fs=10); lab(d, (-.15, YT - 2.0), '$I_{D3}$ ↑', 'right', c=COB, fs=10)
lab(d, (W - .15, YT - 2.0), '$I_{D4}$ ↑', 'right', c=COB, fs=10); lab(d, (W - .15, .7), '$I_{D2}$ ↓', 'right', c=GRN, fs=10)
lab(d, (W + .8, -2.0), T('iki yol da $V_{out}$\'u yükseltir', 'both paths raise $V_{out}$'), c=ACC, fs=10)
save_sd(d, str(OUT / f"e2-15-aktif{SUF}.svg"))
